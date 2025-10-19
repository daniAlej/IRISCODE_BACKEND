from typing import Annotated
from fastapi import Depends

from database import student_repository


class StudentService:
    MSG_USER_CREATED_SUCCESS = "User created successfully"
    MSG_USER_LOGIN_SUCCESS = "Login successful"
    MSG_USER_SUSPENDED = "User is suspended successfully"

    ERROR_INVALID_CREDENTIALS = "Invalid credentials"
    ERROR_USER_NOT_FOUND = "User not found"

    @staticmethod
    async def getStudents():
        students = await student_repository.retrieve_students()
        return students

    # @staticmethod
    # def signup_user(user: UserInsertModel) -> GenericResponseModel:
    #     """
    #     Sign up user
    #     :param user: user details to add
    #     :return: GenericResponseModel
    #     """
    #     hashed_password = PasswordHasher.get_password_hash(user.password)
    #     user_to_create = user.create_db_entity(password_hash=hashed_password)
    #     user_data = User.create_user(user_to_create)
    #     logger.info(extra=context_log_meta.get(),
    #                 msg="User created successfully with uuid {}".format(user_to_create.uuid))
    #     return GenericResponseModel(status_code=http.HTTPStatus.CREATED, message=UserService.MSG_USER_CREATED_SUCCESS,
    #                                 data=user_data.build_response_model())
