from typing import Annotated
from beanie import PydanticObjectId
from fastapi import Depends
from models import CodeFile

from database import codefile_repository


class CodeFileService:
    MSG_CODEFILE_CREATED_SUCCESS = "CODEFILE created successfully"
    MSG_CODEFILE_LOGIN_SUCCESS = "Login successful"
    MSG_CODEFILE_SUSPENDED = "CODEFILE is suspended successfully"

    ERROR_INVALID_CREDENTIALS = "Invalid credentials"
    ERROR_CODEFILE_NOT_FOUND = "CODEFILE not found"

    @staticmethod
    async def getCodeFiles():
        print("####################")
        codefiles = await codefile_repository.retrieve_codefiles()
        return codefiles
    
    @staticmethod
    async def addCodeFile(codeFile:CodeFile):
        codefiles = await codefile_repository.add_codefile(codeFile)
        return codefiles

    @staticmethod
    async def getCodeFileById(id: PydanticObjectId):
        codefile = await codefile_repository.retrieve_codefile(id)
        return codefile
    
    @staticmethod
    async def deleteCodeFileById(id: PydanticObjectId):
        delete_ok = await codefile_repository.delete_codefile(id)
        return delete_ok
    
    @staticmethod
    async def updateCodeFile(id: PydanticObjectId,codeFile:CodeFile):
        codefile = await codefile_repository.update_codefile_data(id,codeFile)
        return codefile

    # @staticmethod
    # def create_codefile(codefile: CodeFile) -> GenericResponseModel:
    #     """
    #     Sign up codefile
    #     :param codefile: codefile details to add
    #     :return: GenericResponseModel
    #     """
    #     hashed_password = PasswordHasher.get_password_hash(codefile.password)
    #     codefile_to_create = codefile.create_db_entity(password_hash=hashed_password)
    #     codefile_data = CODEFILE.create_codefile(codefile_to_create)
    #     logger.info(extra=context_log_meta.get(),
    #                 msg="CODEFILE created successfully with uuid {}".format(codefile_to_create.uuid))
    #     return GenericResponseModel(status_code=http.HTTPStatus.CREATED, message=CODEFILEService.MSG_CODEFILE_CREATED_SUCCESS,
    #                                 data=codefile_data.build_response_model())
