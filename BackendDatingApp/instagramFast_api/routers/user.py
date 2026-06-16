from  fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from auth.oauth2 import get_current_user
from database import db_user
from database.database import get_db
from routers.schemas import UserDisplay, UserBase, UserAuth

router = APIRouter(
    tags=["user"],
    prefix="/user",
)

@router.post('', response_model=UserDisplay)
async def create_user(request:UserBase,db:Session = Depends(get_db)):

    return db_user.create_user(db,request)

@router.get('/all', response_model=list[UserDisplay])
def get_all_users(db:Session = Depends(get_db)):
    return db_user.get_all_users(db)

@router.get('/{id}', response_model=UserDisplay)
def get_user_by_id(id:int,db:Session = Depends(get_db)):
    return db_user.get_user_by_id(db,id)

@router.delete('/all')
def delete_all_users(db:Session = Depends(get_db)):
    return db_user.delete_all_users(db)

@router.delete('/{id}')
def delete_user_by_id(id:int,db:Session = Depends(get_db)):
    return db_user.delete_user_by_id(db,id)

