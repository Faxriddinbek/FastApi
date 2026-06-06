from fastapi import APIRouter

router = APIRouter(prefix="", tags=["index"])# prefix="" bu URL qo'yiladi tags=["index"] svager doc uchun

@router.get("/")
async def index():
    return {"message": "Website is working!!!"}