from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from auth.oauth2 import get_current_user
from database.database import get_db
from database import db_like
router = APIRouter(
    prefix="/likes",
    tags=["Likes"]
)

@router.post("/{liked_profile_id}")
def like_profile(
    liked_profile_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db_like.like_profile(
        db,
        current_user.id,
        liked_profile_id
    )