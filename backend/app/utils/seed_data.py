from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import User, Ticket, UserRole, TicketPriority, TicketStatus
from auth import get_password_hash
from datetime import datetime, timedelta
import random


async def seed_database(db: AsyncSession):
    """Seed the database with initial data"""
    
    # Check if data already exists
    result = await db.execute(select(User).where(User.email == "admin@company.com"))
    if result.scalar_one_or_none():
        print("Database already seeded. Skipping...")
        return
    
    print("🌱 Seeding database...")
    
    # Create admin user
    admin = User(
        name="Admin User",
        email="admin@company.com",
        password=get_password_hash("admin123"),
        role=UserRole.admin
    )
    db.add(admin)
    
    # Create regular user
    user = User(
        name="John Doe",
        email="user@company.com",
        password=get_password_hash("user123"),
        role=UserRole.user
    )
    db.add(user)
    
    # Create additional users for testing
    users = [admin, user]
    additional_users = [
        User(name="Sarah Johnson", email="sarah@company.com", password=get_password_hash("password123"), role=UserRole.user),
        User(name="Mike Wilson", email="mike@company.com", password=get_password_hash("password123"), role=UserRole.user),
        User(name="Emily Brown", email="emily@company.com", password=get_password_hash("password123"), role=UserRole.admin),
    ]
    
    for u in additional_users:
        db.add(u)
        users.append(u)
    
    await db.commit()
    
    # Refresh to get IDs
    for u in users:
        await db.refresh(u)
    
    # Create demo tickets
    ticket_data = [
        {
            "title": "Login page not loading",
            "description": "The login page shows a blank screen after the recent deployment. Multiple users are reporting this issue.",
            "priority": TicketPriority.High,
            "status": TicketStatus.Open,
            "created_at": datetime.utcnow() - timedelta(hours=2)
        },
        {
            "title": "Slow database queries",
            "description": "Database queries are taking longer than usual. Need to optimize the queries or add indexes.",
            "priority": TicketPriority.Medium,
            "status": TicketStatus.InProgress,
            "created_at": datetime.utcnow() - timedelta(hours=5)
        },
        {
            "title": "Email notifications not working",
            "description": "Users are not receiving email notifications for password reset requests.",
            "priority": TicketPriority.High,
            "status": TicketStatus.Open,
            "created_at": datetime.utcnow() - timedelta(minutes=45)
        },
        {
            "title": "Update user profile documentation",
            "description": "Need to update the documentation for the user profile feature with new screenshots.",
            "priority": TicketPriority.Low,
            "status": TicketStatus.Resolved,
            "created_at": datetime.utcnow() - timedelta(days=1)
        },
        {
            "title": "Mobile app crashes on iOS 17",
            "description": "The mobile app crashes immediately after launch on devices running iOS 17.",
            "priority": TicketPriority.High,
            "status": TicketStatus.InProgress,
            "created_at": datetime.utcnow() - timedelta(hours=8)
        },
        {
            "title": "Add dark mode to settings",
            "description": "Users are requesting a dark mode option in the application settings.",
            "priority": TicketPriority.Low,
            "status": TicketStatus.Open,
            "created_at": datetime.utcnow() - timedelta(days=3)
        },
        {
            "title": "API rate limiting implementation",
            "description": "Implement rate limiting for public API endpoints to prevent abuse.",
            "priority": TicketPriority.Medium,
            "status": TicketStatus.Resolved,
            "created_at": datetime.utcnow() - timedelta(days=2)
        },
        {
            "title": "Password reset link expired error",
            "description": "Some users are reporting that password reset links expire too quickly.",
            "priority": TicketPriority.Medium,
            "status": TicketStatus.Open,
            "created_at": datetime.utcnow() - timedelta(hours=12)
        },
        {
            "title": "Dashboard charts not displaying",
            "description": "Charts on the analytics dashboard are not rendering properly in Chrome browser.",
            "priority": TicketPriority.High,
            "status": TicketStatus.Resolved,
            "created_at": datetime.utcnow() - timedelta(days=1)
        },
        {
            "title": "Export feature missing for reports",
            "description": "Need to add CSV/PDF export functionality for generated reports.",
            "priority": TicketPriority.Low,
            "status": TicketStatus.InProgress,
            "created_at": datetime.utcnow() - timedelta(hours=20)
        }
    ]
    
    for data in ticket_data:
        # Randomly assign creator and potentially assign to someone
        creator = random.choice([u for u in users if u.role == UserRole.user])
        assigned_to = random.choice([None, None, admin, additional_users[-1]]) if data["status"] != TicketStatus.Open else None
        
        ticket = Ticket(
            title=data["title"],
            description=data["description"],
            priority=data["priority"],
            status=data["status"],
            created_by=creator.id,
            assigned_to=assigned_to.id if assigned_to else None,
            created_at=data["created_at"],
            updated_at=data["created_at"]
        )
        db.add(ticket)
    
    await db.commit()
    
    print("✅ Database seeded successfully!")
    print(f"   - Created {len(users)} users")
    print(f"   - Created {len(ticket_data)} demo tickets")
    print("\n📧 Login credentials:")
    print("   Admin: admin@company.com / admin123")
    print("   User:  user@company.com / user123")
