from fastapi import APIRouter, Query, HTTPException
from typing import Optional
import aiosqlite
from models import DormitoryCreate

router = APIRouter(prefix="/dormitories", tags=["dormitories"])
DB_PATH = "../dormitory.db"

# Barcha uylar (filtrlash bilan)
@router.get("/")
async def get_dormitories(
    region: Optional[str] = None,
    min_price: Optional[int] = None,
    max_price: Optional[int] = None,
    room_type: Optional[str] = None,
    search: Optional[str] = None
):
    query = "SELECT * FROM dormitories WHERE 1=1"
    params = []

    if region and region != "all":
        query += " AND region = ?"
        params.append(region)
    if min_price:
        query += " AND price >= ?"
        params.append(min_price)
    if max_price:
        query += " AND price <= ?"
        params.append(max_price)
    if room_type and room_type != "all":
        query += " AND room_type = ?"
        params.append(room_type)
    if search:
        query += " AND (name LIKE ? OR address LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    query += " ORDER BY created_at DESC"

    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(query, params)
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

# Bitta uy
@router.get("/{dorm_id}")
async def get_dormitory(dorm_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM dormitories WHERE id = ?", (dorm_id,)
        )
        row = await cursor.fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Uy topilmadi")
        return dict(row)

# Uy qo'shish (admin)
@router.post("/")
async def create_dormitory(dorm: DormitoryCreate):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute("""
            INSERT INTO dormitories (name, region, price, room_type, amenities, phone, address)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (dorm.name, dorm.region, dorm.price, dorm.room_type,
              dorm.amenities, dorm.phone, dorm.address))
        await db.commit()
        return {"id": cursor.lastrowid, "message": "Uy qo'shildi!"}

# Uy o'chirish (admin)
@router.delete("/{dorm_id}")
async def delete_dormitory(dorm_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("DELETE FROM dormitories WHERE id = ?", (dorm_id,))
        await db.commit()
        return {"message": "Uy o'chirildi!"}