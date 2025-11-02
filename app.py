"""
OG Fortnite Backend - Python FastAPI Version
Main application entry point
"""

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from contextlib import asynccontextmanager
import uvicorn
import os
from typing import Optional

# MongoDB connection
mongodb_client: Optional[AsyncIOMotorClient] = None
database: Optional[AsyncIOMotorDatabase] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan context manager"""
    global mongodb_client, database
    
    # Startup
    mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    db_name = os.getenv("DATABASE_NAME", "fortnite_backend")
    
    try:
        mongodb_client = AsyncIOMotorClient(mongodb_uri)
        database = mongodb_client[db_name]
        print(f"✅ Connected to MongoDB database: {db_name}")
    except Exception as e:
        print(f"⚠️ Could not connect to MongoDB: {e}")
        database = None
    
    yield
    
    # Shutdown
    if mongodb_client:
        mongodb_client.close()
        print("✅ MongoDB connection closed")


# Create FastAPI app
app = FastAPI(
    title="OG Fortnite Backend API",
    description="Comprehensive Fortnite backend with stats, achievements, ranked play, tournaments, and more",
    version="2.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "database": "connected" if database else "disconnected",
        "version": "2.0.0"
    }


# Dependency to get database
def get_database():
    """Get database dependency"""
    return database


# Import and include routers
try:
    from routes.auth import router as auth_router
    app.include_router(auth_router, prefix="/account")
    # Inject database dependency
    from routes.auth import router
    router.dependencies.append(Depends(get_database))
except ImportError as e:
    print(f"⚠️ Could not import auth router: {e}")

try:
    from routes.stats import router as stats_router
    app.include_router(stats_router, prefix="/stats")
except ImportError as e:
    print(f"⚠️ Could not import stats router: {e}")

try:
    from routes.achievements import router as achievements_router
    app.include_router(achievements_router, prefix="/achievements")
except ImportError as e:
    print(f"⚠️ Could not import achievements router: {e}")

# Optional routes
for route_name in ["moderation", "gifting", "ranked", "dailyrewards", 
                   "tournaments", "admin", "analytics", "matchmaking", "friends"]:
    try:
        router_module = __import__(f"routes.{route_name}", fromlist=["router"])
        router = getattr(router_module, "router", None)
        if router:
            prefix = f"/{route_name.replace('dailyrewards', 'rewards').replace('moderation', 'moderation')}"
            app.include_router(router, prefix=prefix)
    except ImportError:
        pass


# Run application
if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=port,
        reload=True
    )
