from pydantic import BaseModel, Field
from typing import Literal, Optional


class room(BaseModel):
    room_id: str = Field(
        min_length=6,
        max_length=15
    )
    action: Literal["create", "join"]
    # ip_address: Optional[str] = None



class room_out(BaseModel):
    room_id: str = Field(
        min_length=6,
        max_length=15
    )
    session_token: str = Field(
        min_length=1
    )


class TransferAdminRequest(BaseModel):
    room_id: str
    session_token: str
    user_name: str

class DeleteRoomRequest(BaseModel):
    room_id: str = Field(..., min_length=6, max_length=15)
    session_token: str = Field(..., min_length=1)



class ChangeRoomTypeRequest(BaseModel):
    room_id: str = Field(..., min_length=6, max_length=15)
    session_token: str = Field(..., min_length=1)
    new_type: bool

class RemoveUserRequest(BaseModel):
    room_id: str = Field(..., min_length=6, max_length=15)
    session_token: str = Field(..., min_length=1)
    user_name: str = Field(..., min_length=1)
