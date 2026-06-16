from fastapi import APIRouter
import aiosqlite

router = APIRouter(prefix="/users", tags=["users"])
DB_PATH = "../dormitory.db"

# Barcha foydalanuvchilar (admin uchun)
@router.get("/")
async def get_users():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM users ORDER BY created_at DESC")
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

# Foydalanuvchilar soni
@router.get("/count")
async def get_users_count():
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute("SELECT COUNT(*) FROM users")
        count = await cursor.fetchone()
        return {"count": count[0]}