from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from contextlib import asynccontextmanager
import asyncio
import os

from database import engine, Base, get_db, AsyncSessionLocal
from models import User
from schemas import UserCreate, UserLogin, Token, UserResponse
from auth import authenticate_user, create_access_token, get_password_hash
from routes import tickets, admin
from utils.seed_data import seed_database
from utils.sla_monitor import start_sla_monitoring


# Background task for SLA monitoring
sla_task = None

ENABLE_SEED = os.getenv("ENABLE_SEED", "false").lower() == "true"
ENABLE_SLA_MONITOR = os.getenv("ENABLE_SLA_MONITOR", "false").lower() == "true"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle manager for startup and shutdown events"""
    # Startup
    print("🚀 Starting Enterprise Incident Management System...")
    
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    print("✅ Database tables created")
    
    # Seed database (optional)
    if ENABLE_SEED:
        try:
            async with AsyncSessionLocal() as db:
                await seed_database(db)
        except Exception as exc:
            print(f"⚠️ Seed step failed: {exc}")
            print("↪ Continuing startup without seeding")
    else:
        print("⏭️ Seeding skipped (set ENABLE_SEED=true to enable)")

    # Start SLA monitoring in background (optional)
    global sla_task
    if ENABLE_SLA_MONITOR:
        async def sla_monitor_wrapper():
            async with AsyncSessionLocal() as db:
                await start_sla_monitoring(db)

        sla_task = asyncio.create_task(sla_monitor_wrapper())
        print("🔍 SLA monitoring started")
    else:
        print("⏭️ SLA monitor skipped (set ENABLE_SLA_MONITOR=true to enable)")
    
    yield
    
    # Shutdown
    print("\n👋 Shutting down...")
    if sla_task:
        sla_task.cancel()


# Create FastAPI app
app = FastAPI(
    title="Enterprise Incident Management System",
    description="A production-quality incident management system with FastAPI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Authentication routes
@app.post("/auth/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    """Register a new user"""
    # Check if user already exists
    result = await db.execute(select(User).where(User.email == user.email))
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    new_user = User(
        name=user.name,
        email=user.email,
        password=get_password_hash(user.password),
        role=user.role
    )
    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    # Create access token
    access_token = create_access_token(data={"sub": str(new_user.id)})
    
    return Token(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse(
            id=new_user.id,
            name=new_user.name,
            email=new_user.email,
            role=new_user.role,
            created_at=new_user.created_at
        )
    )


@app.post("/auth/login", response_model=Token)
async def login(credentials: UserLogin, db: AsyncSession = Depends(get_db)):
    """Login user"""
    user = await authenticate_user(db, credentials.email, credentials.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": str(user.id)})
    
    return Token(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse(
            id=user.id,
            name=user.name,
            email=user.email,
            role=user.role,
            created_at=user.created_at
        )
    )


# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Enterprise Incident Management System API",
        "version": "1.0.0",
        "status": "running"
    }


# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# Include routers
app.include_router(tickets.router)
app.include_router(admin.router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
