from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List
from database import get_db
from models import Ticket, User
from schemas import TicketCreate, TicketUpdate, TicketResponse
from auth import get_current_user
from datetime import datetime

router = APIRouter(prefix="/tickets", tags=["tickets"])


async def _user_name_map(db: AsyncSession, user_ids: List[int]) -> dict:
    ids = [uid for uid in set(user_ids) if uid is not None]
    if not ids:
        return {}
    result = await db.execute(select(User.id, User.name).where(User.id.in_(ids)))
    return {uid: name for uid, name in result.all()}


@router.post("", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)
async def create_ticket(
    ticket: TicketCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new ticket"""
    new_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        created_by=current_user.id
    )
    
    db.add(new_ticket)
    await db.commit()
    await db.refresh(new_ticket)

    name_map = await _user_name_map(db, [new_ticket.created_by])
    
    ticket_response = TicketResponse(
        id=new_ticket.id,
        title=new_ticket.title,
        description=new_ticket.description,
        priority=new_ticket.priority,
        status=new_ticket.status,
        created_by=new_ticket.created_by,
        assigned_to=new_ticket.assigned_to,
        created_at=new_ticket.created_at,
        updated_at=new_ticket.updated_at,
        creator_name=name_map.get(new_ticket.created_by),
        assignee_name=None
    )
    
    return ticket_response


@router.get("/my", response_model=List[TicketResponse])
async def get_my_tickets(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all tickets created by the current user"""
    result = await db.execute(
        select(Ticket)
        .where(Ticket.created_by == current_user.id)
        .order_by(Ticket.created_at.desc())
    )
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


@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific ticket by ID"""
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalar_one_or_none()
    
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )
    
    # Users can only view their own tickets unless they're admin
    if ticket.created_by != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this ticket"
        )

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


@router.put("/{ticket_id}", response_model=TicketResponse)
async def update_ticket(
    ticket_id: int,
    ticket_update: TicketUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a ticket"""
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalar_one_or_none()
    
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )
    
    # Users can only update their own tickets
    if ticket.created_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this ticket"
        )
    
    # Update fields if provided
    if ticket_update.title is not None:
        ticket.title = ticket_update.title
    if ticket_update.description is not None:
        ticket.description = ticket_update.description
    if ticket_update.priority is not None:
        ticket.priority = ticket_update.priority
    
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


@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a ticket"""
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalar_one_or_none()
    
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )
    
    # Users can only delete their own tickets
    if ticket.created_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this ticket"
        )
    
    await db.delete(ticket)
    await db.commit()
    
    return None
