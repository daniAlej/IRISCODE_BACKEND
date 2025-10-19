from beanie import Document, Indexed, PydanticObjectId
from typing import Any,Optional
from fastapi.security import HTTPBasicCredentials
from pydantic import BaseModel, Field,Json
from uuid import UUID



class CodeFile(Document):
    #id:PydanticObjectId = Field(alias='_id')
    fileUUID:UUID
    fileUserOwnerUUID:PydanticObjectId
    filename: Indexed(str,unique=True) # type: ignore
    fileCreated:str
    fileUpdated:str
    fileContents:Json|dict
    
    

    class Config:
        json_schema_extra = {
            "example": {
                "fileUUID":"cd71d3ac-12da-58ca-99ed-61f951a94148",
                "fileUserOwnerUUID":"cd71d3ac-12da-58ca-99ed-61f951a94148",
                "filename": "file1.iriscode",
                "fileCreated": "",
                "fileUpdated": "",
                "fileContents": "{}",
            }
        }

    class Settings:
        name = "codefile"
        #projection = {"fileUUID":1,"filename":1,"fileCreated":1,"fileUpdated":1}



# class CodeFileResponse(BaseModel):
#     fileUUID:UUID
#     filename: str
#     fileContents:Optional[Json[Any]]

#     class Config:
#         json_schema_extra = {
#             "example": {
#                 "fileUUID":"cd71d3ac-12da-58ca-99ed-61f951a94148",
#                 "filename": "file1.iriscode",
#                 "fileContents": "fileContents:{}",
#             }
#         }

class CodeFileResponse(BaseModel):
    status_code: int
    response_type: str
    description: str
    codefiles: Optional[Any]

    class Config:
        json_schema_extra = {
            "response": {
                "status_code": 200,
                "response_type": "success",
                "description": "Operation successful",
                "codefiles": "{}",
            }
        }
