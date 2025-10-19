from typing import Annotated
from beanie import PydanticObjectId
from fastapi import Depends
from models import User
from models import UserRequest

from database import user_repository


class UserService:
    MSG_USER_CREATED_SUCCESS = "USER created successfully"
    MSG_USER_LOGIN_SUCCESS = "Login successful"
    MSG_USER_SUSPENDED = "USER is suspended successfully"

    ERROR_INVALID_CREDENTIALS = "Invalid credentials"
    ERROR_USER_NOT_FOUND = "USER not found"

    @staticmethod
    async def getUsers():
        print("####################")
        users = await user_repository.retrieve_users()
        return users
    
    @staticmethod
    async def addUser(user:User):
        users = await user_repository.add_user(user)
        return users

    @staticmethod
    async def getUserById(id: PydanticObjectId):
        user = await user_repository.retrieve_user(id)
        return user
    
    @staticmethod
    async def deleteUserById(id: PydanticObjectId):
        delete_ok = await user_repository.delete_user(id)
        return delete_ok
    
    @staticmethod
    async def updateUser(id: PydanticObjectId,user:User):
        user = await user_repository.update_user_data(id,user)
        return user

    @staticmethod
    async def loginUser(user_request:UserRequest):
        user = await user_repository.login_user(user_request)
        return user
