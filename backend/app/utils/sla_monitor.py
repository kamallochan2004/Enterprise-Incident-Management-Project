import asyncio
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import Ticket, TicketPriority, TicketStatus


async def check_sla_violations(db: AsyncSession):
    """Check for High Priority tickets that have been open for more than 30 seconds"""
    thirty_seconds_ago = datetime.utcnow() - timedelta(seconds=30)
    
    result = await db.execute(
        select(Ticket).where(
            Ticket.priority == TicketPriority.High,
            Ticket.status == TicketStatus.Open,
            Ticket.created_at <= thirty_seconds_ago
        )
    )
    
    tickets = result.scalars().all()
    
    for ticket in tickets:
        print(f"⚠️  ALERT: High Priority Ticket #{ticket.id} has not been addressed!")
        print(f"   Title: {ticket.title}")
        print(f"   Created: {ticket.created_at}")
        print(f"   Time elapsed: {(datetime.utcnow() - ticket.created_at).seconds} seconds")
        print("-" * 60)


async def start_sla_monitoring(db: AsyncSession):
    """Start background SLA monitoring (runs every 30 seconds)"""
    while True:
        try:
            await check_sla_violations(db)
            await asyncio.sleep(30)  # Check every 30 seconds
        except Exception as e:
            print(f"Error in SLA monitoring: {e}")
            await asyncio.sleep(30)
