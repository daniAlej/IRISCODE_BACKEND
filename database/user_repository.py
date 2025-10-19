from datetime import datetime
from typing import List, Union
from uuid import UUID, uuid4

from beanie import Document, PydanticObjectId
from fastapi import HTTPException,status
from pydantic import BaseModel, Field

from models.User import User, UserDTO, UserRequest

user_collection = User

async def retrieve_users() -> List[User]:
    print("/////////////////////////////")   
    print("wwwwwwwwwwwwwwwwwwwwwww")   

    users = await user_collection.all().project(UserDTO).to_list()
    print("users")
    print("users")
    print("users")
    print("users")
    print(users)
    #users = await user_collection.find_all().project({"_id":1,"fileUUID":1,"filename":1,"fileCreated":1,"fileUpdated":1}).to_list()
    print("+++++++++++++++++++++++++++++++++++")
    return users

async def add_user(new_user: User) -> User:
    user = await new_user.create()
    return user

async def login_user(user_request: UserRequest) -> User:
    user = await user_collection.find_one(User.userName == user_request.userName)
    if user and user.userPassword==user_request.userPassword:
        return user
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def retrieve_user(id: PydanticObjectId) -> User:
    user = await user_collection.get(id)
    if user:
        return user


async def delete_user(id: PydanticObjectId) -> bool:
    user = await user_collection.get(id)
    if user:
        await user.delete()
        return True


async def update_user_data(id: PydanticObjectId, updated_user: User) -> User:
    des_body = {k: v for k, v in updated_user if v is not None}
    update_query = {"$set": {field: value for field, value in des_body.items()}}
    user = await user_collection.get(id)
    if user:
        await user.update(update_query)
        return user
    return False
