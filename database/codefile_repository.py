from typing import List, Union
from uuid import UUID, uuid4

from beanie import Document, PydanticObjectId
from pydantic import BaseModel, Field

from models.CodeFile import CodeFile

codefile_collection = CodeFile

async def retrieve_codefiles() -> List[CodeFile]:
    print("/////////////////////////////")   
    print("wwwwwwwwwwwwwwwwwwwwwww")   
    class CodefileDTO(BaseModel):
        id:PydanticObjectId = Field(alias='_id')
        fileUUID:UUID
        fileUserOwnerUUID:PydanticObjectId
        filename: str
        fileCreated:str
        fileUpdated:str
    codefiles = await codefile_collection.all().project(CodefileDTO).to_list()
    print("codefiles")
    print("codefiles")
    print("codefiles")
    print("codefiles")
    print(codefiles)
    #codefiles = await codefile_collection.find_all().project({"_id":1,"fileUUID":1,"filename":1,"fileCreated":1,"fileUpdated":1}).to_list()
    print("+++++++++++++++++++++++++++++++++++")
    return codefiles

async def add_codefile(new_codefile: CodeFile) -> CodeFile:
    codefile = await new_codefile.create()
    return codefile


async def retrieve_codefile(id: PydanticObjectId) -> CodeFile:
    codefile = await codefile_collection.get(id)
    if codefile:
        return codefile


async def delete_codefile(id: PydanticObjectId) -> bool:
    codefile = await codefile_collection.get(id)
    if codefile:
        await codefile.delete()
        return True


async def update_codefile_data(id: PydanticObjectId, updated_codefile: CodeFile) -> CodeFile:
    des_body = {k: v for k, v in updated_codefile if v is not None}
    update_query = {"$set": {field: value for field, value in des_body.items()}}
    codefile = await codefile_collection.get(id)
    if codefile:
        await codefile.update(update_query)
        return codefile
    return False
