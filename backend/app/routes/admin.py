from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_, and_
from typing import List, Optional
from database import get_db
from models import Ticket, User, TicketStatus, TicketPriority
from schemas import TicketResponse, TicketStatusUpdate, TicketAssign
from auth import get_current_admin_user
from datetime import datetime
import csv
import os

router = APIRouter(prefix="/admin", tags=["admin"])


async def _user_name_map(db: AsyncSession, user_ids: List[int]) -> dict:
    ids = [uid for uid in set(user_ids) if uid is not None]
    if not ids:
        return {}
    result = await db.execute(select(User.id, User.name).where(User.id.in_(ids)))
    return {uid: name for uid, name in result.all()}


@router.get("/tickets", response_model=List[TicketResponse])
async def get_all_tickets(
    priority: Optional[str] = None,
    status: Optional[str] = None,
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Get all tickets with optional filters (Admin only)"""
    query = select(Ticket)
    
    conditions = []
    
    # Apply filters
    if priority:
        conditions.append(Ticket.priority == priority)
    if status:
        conditions.append(Ticket.status == status)
    if search:
        conditions.append(Ticket.title.ilike(f"%{search}%"))
    
    if conditions:
        query = query.where(and_(*conditions))
    
    query = query.order_by(Ticket.created_at.desc())
    
    result = await db.execute(query)
    tickets = result.scalars().all()

    name_map = await _user_name_map(
        db,
        [t.created_by for t in tickets] + [t.assigned_to for t in tickets if t.assigned_to is not None]
    )
    
    ticket_responses = []
    for ticket in tickets:
        ticket_responses.append(TicketResponse(
            id=ticket.id,
            title=ticket.title,
            description=ticket.description,
            priority=ticket.priority,
            status=ticket.status,
            created_by=ticket.created_by,
            assigned_to=ticket.assigned_to,
            created_at=ticket.created_at,
            updated_at=ticket.updated_at,
            creator_name=name_map.get(ticket.created_by),
            assignee_name=name_map.get(ticket.assigned_to) if ticket.assigned_to else None
        ))
    
    return ticket_responses


@router.put("/tickets/{ticket_id}/status", response_model=TicketResponse)
async def update_ticket_status(
    ticket_id: int,
    status_update: TicketStatusUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Update ticket status (Admin only)"""
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalar_one_or_none()
    
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )
    
    ticket.status = status_update.status
    ticket.updated_at = datetime.utcnow()
    
    await db.commit()
    await db.refresh(ticket)
    name_map = await _user_name_map(
        db,
        [ticket.created_by] + ([ticket.assigned_to] if ticket.assigned_to else [])
    )
    
    return TicketResponse(
        id=ticket.id,
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status=ticket.status,
        created_by=ticket.created_by,
        assigned_to=ticket.assigned_to,
        created_at=ticket.created_at,
        updated_at=ticket.updated_at,
        creator_name=name_map.get(ticket.created_by),
        assignee_name=name_map.get(ticket.assigned_to) if ticket.assigned_to else None
    )


@router.put("/tickets/{ticket_id}/assign", response_model=TicketResponse)
async def assign_ticket(
    ticket_id: int,
    assignment: TicketAssign,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Assign ticket to a user (Admin only)"""
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalar_one_or_none()
    
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )
    
    # Verify the user exists if assigning
    if assignment.assigned_to:
        user_result = await db.execute(select(User).where(User.id == assignment.assigned_to))
        user = user_result.scalar_one_or_none()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
    
    ticket.assigned_to = assignment.assigned_to
    ticket.updated_at = datetime.utcnow()
    
    await db.commit()
    await db.refresh(ticket)
    name_map = await _user_name_map(
        db,
        [ticket.created_by] + ([ticket.assigned_to] if ticket.assigned_to else [])
    )
    
    return TicketResponse(
        id=ticket.id,
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status=ticket.status,
        created_by=ticket.created_by,
        assigned_to=ticket.assigned_to,
        created_at=ticket.created_at,
        updated_at=ticket.updated_at,
        creator_name=name_map.get(ticket.created_by),
        assignee_name=name_map.get(ticket.assigned_to) if ticket.assigned_to else None
    )


@router.delete("/tickets/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_ticket_admin(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Delete any ticket (Admin only)"""
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalar_one_or_none()
    
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )
    
    await db.delete(ticket)
    await db.commit()
    
    return None


@router.get("/report")
async def export_resolved_tickets(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Export resolved tickets to CSV (Admin only)"""
    # Get all resolved tickets
    result = await db.execute(
        select(Ticket).where(Ticket.status == TicketStatus.Resolved)
    )
    tickets = result.scalars().all()

    name_map = await _user_name_map(
        db,
        [t.created_by for t in tickets] + [t.assigned_to for t in tickets if t.assigned_to is not None]
    )
    
    # Create CSV file
    filename = "resolved_tickets_report.csv"
    filepath = os.path.join(os.getcwd(), filename)
    
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['ID', 'Title', 'Description', 'Priority', 'Status', 
                     'Created By', 'Assigned To', 'Created At', 'Resolved At']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for ticket in tickets:
            writer.writerow({
                'ID': ticket.id,
                'Title': ticket.title,
                'Description': ticket.description,
                'Priority': ticket.priority.value,
                'Status': ticket.status.value,
                'Created By': name_map.get(ticket.created_by, 'N/A'),
                'Assigned To': name_map.get(ticket.assigned_to, 'Unassigned') if ticket.assigned_to else 'Unassigned',
                'Created At': ticket.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                'Resolved At': ticket.updated_at.strftime('%Y-%m-%d %H:%M:%S')
            })
    
    return FileResponse(
        filepath,
        media_type='text/csv',
        filename=filename,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )


@router.get("/users", response_model=List[dict])
async def get_all_users(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Get all users for assignment (Admin only)"""
    result = await db.execute(select(User))
    users = result.scalars().all()
    
    return [{"id": user.id, "name": user.name, "email": user.email, "role": user.role} for user in users]
