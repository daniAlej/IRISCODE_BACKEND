from datetime import datetime

from beanie import Document, Indexed, PydanticObjectId
from typing import Any, List,Optional
from fastapi.security import HTTPBasicCredentials
from pydantic import BaseModel, Field,Json
from uuid import UUID



class User(Document):
    #id:PydanticObjectId = Field(alias='_id')
    userName:str
    userCompleteName: str
    userPassword:str
    userEmail:str
    createdAt:datetime = Field(default_factory=datetime.now)
    updatedAt:datetime = Field(default_factory=datetime.now)
    userType:int
    userState:str    
    

    class Config:
        json_schema_extra = {
            "example": {
                "userName":"",
                "userCompleteName": "",
                "userPassword":"",
                "userEmail":"",
                "createdAt":datetime.now(),
                "updatedAt":datetime.now(),
                "userType":"",
                "userState":"",
            }
        }

    class Settings:
        name = "user"
        


# class UserResponse(BaseModel):
#     status_code: int
#     response_type: str
#     description: str
#     users: Optional[List[User]]

#     class Config:
#         json_schema_extra = {
#             "response": {
#                 "status_code": 200,
#                 "response_type": "success",
#                 "description": "Operation successful",
#                 "users": "User",
#             }
#         }

class UserRequest(Document):
    userName: str
    userPassword: str
    class Config:
        json_schema_extra = {
            "example": {
                "userName":"",
                "userPassword":"",
            }
        }

    class Settings:
        name = "user"

class UserDTO(BaseModel):
    userName:str
    userCompleteName: str
    userEmail:str
    createdAt:datetime = Field(default_factory=datetime.now)
    updatedAt:datetime = Field(default_factory=datetime.now)
    userType:int
    userState:str    

