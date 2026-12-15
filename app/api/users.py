from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.schemas.user import UserCreate,UserResponse
from app.services.user_service import create_user

router=APIRouter(prefix="/users",tags=["Users"])

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data:UserCreate,
    db:Session=Depends(get_db)
):
    try:
        return create_user(db,user_data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )
