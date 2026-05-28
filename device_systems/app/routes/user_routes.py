from datetime import datetime, timezone
from typing import Optional
from fastapi import APIRouter, Header, HTTPException, Query, status
from app.schemas.response_schema import StandardResponse
from app.schemas.user_schema import UserCreate, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])

fake_db: list[dict] = []
_id_counter: int = 1


@router.get("/", response_model=StandardResponse)
def list_users(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Max records to return"),
    role: Optional[str] = Query(None, description="Filter by role"),
    is_active: Optional[bool] = Query(None, description="Filter by active status"),
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID"),
):
    results = fake_db[skip: skip + limit]
    if role:
        results = [u for u in results if u["role"] == role.lower()]
    if is_active is not None:
        results = [u for u in results if u["is_active"] == is_active]
    return {
        "data": results,
        "message": "Users retrieved successfully",
        "status_code": status.HTTP_200_OK,
    }


@router.get("/{user_id}", response_model=StandardResponse)
def get_user(
    user_id: int,
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID"),
):
    for user in fake_db:
        if user["id"] == user_id:
            return {
                "data": user,
                "message": "User retrieved successfully",
                "status_code": status.HTTP_200_OK,
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User with id {user_id} not found",
    )


@router.post("/", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user_data: UserCreate,
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID"),
):
    global _id_counter
    for existing in fake_db:
        if existing["email"] == user_data.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Email '{user_data.email}' already exists",
            )
    new_user = user_data.model_dump()
    new_user["id"] = _id_counter
    new_user["created_at"] = datetime.now(timezone.utc)
    new_user.pop("password", None)
    fake_db.append(new_user)
    _id_counter += 1
    return {
        "data": new_user,
        "message": "User created successfully",
        "status_code": status.HTTP_201_CREATED,
    }


@router.put("/{user_id}", response_model=StandardResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID"),
):
    for idx, user in enumerate(fake_db):
        if user["id"] == user_id:
            update_fields = user_data.model_dump(exclude_unset=True)
            if "email" in update_fields:
                for other in fake_db:
                    if other["id"] != user_id and other["email"] == update_fields["email"]:
                        raise HTTPException(
                            status_code=status.HTTP_400_BAD_REQUEST,
                            detail=f"Email '{update_fields['email']}' already exists",
                        )
            fake_db[idx].update(update_fields)
            return {
                "data": fake_db[idx],
                "message": "User updated successfully",
                "status_code": status.HTTP_200_OK,
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User with id {user_id} not found",
    )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID"),
):
    for idx, user in enumerate(fake_db):
        if user["id"] == user_id:
            fake_db.pop(idx)
            return None
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User with id {user_id} not found",
    )
