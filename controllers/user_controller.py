from fastapi import APIRouter, Body, Depends
from typing import Annotated

from services.UserService import *
from models.User import *

router = APIRouter()

user_service = UserService

def inject_service():
    return user_service


@router.get("/", response_description="Users retrieved"
            #, response_model=UserResponse
            )
async def get_users(user_service: Annotated [object,Depends(inject_service)]):
    users =await user_service.getUsers()
    print("----------------------------------------------------------------------")
    print(users)
    return {
        # "status_code": 200,
        # "response_type": "success",
        # "description": "Users data retrieved successfully",
        "users": users,
    }

@router.get(
    "/{id}", response_description="User data retrieved"
    #, response_model=UserResponse
) 
async def get_userById(id: PydanticObjectId,user_service: Annotated [object,Depends(inject_service)]):
    user =await user_service.getUserById(id)
    
    return {
        # "status_code": 200,
        # "response_type": "success",
        # "description": "Users data retrieved successfully",
        "user": user,
    }

@router.post(
    "/",
    response_description="User data added into the database"
    #,response_model=UserResponse,
)
async def add_user_data(user: User = Body(...)):
    new_user = await user_service.addUser(user)
    return {
        # "status_code": 200,
        # "response_type": "success",
        # "description": "User created successfully",
        "new_user": new_user,
    }


@router.put("/{id}"
            #,response_model=UserResponse,
            )
async def update_user(id: PydanticObjectId, user: User = Body(...)):
    updated_user = await user_service.updateUser(id, user)
    if updated_user:
        return {
            # "status_code": 200,
            # "response_type": "success",
            # "description": "User created successfully",
            "updated_user": updated_user,
        }
    return {
        # "status_code": 404,
        # "response_type": "error",
        # "description": "An error occurred. User with ID: {} not found".format(id),
        # "users": {},
        "updated_user":None
    }


@router.delete("/{id}", response_description="User data deleted from the database",
               )
async def delete_user_data(id: PydanticObjectId):
    delete_ok = await user_service.deleteUserById(id)
    if delete_ok:
        return {
            # "status_code": 200,
            # "response_type": "success",
            "description": "User with ID: {} removed".format(id),
        }
    return {
        # "status_code": 404,
        # "response_type": "error",
        "description": "User with id {0} doesn't exist".format(id),
    }


@router.post("/login",
               )
async def login_user(user_request: UserRequest):
    user_response = await user_service.loginUser(user_request)
    if user_response:
        return {
            "user": user_response,
        }
    return {
        "description": "Login error",
    }


