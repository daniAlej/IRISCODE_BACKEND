from fastapi import APIRouter, Body, Depends
from typing import Annotated

from services.CodeFileService import *
from models.CodeFile import *

router = APIRouter()

codefile_service = CodeFileService

def inject_service():
    return codefile_service


@router.get("/", response_description="Codefiles retrieved", response_model=CodeFileResponse)
async def get_codeFiles(codefile_service: Annotated [object,Depends(inject_service)]):
    codefiles =await codefile_service.getCodeFiles()
    print("----------------------------------------------------------------------")
    print(codefiles)
    return {
        "status_code": 200,
        "response_type": "success",
        "description": "Codefiles data retrieved successfully",
        "codefiles": codefiles,
    }

@router.get(
    "/{id}", response_description="Codefile data retrieved", response_model=CodeFileResponse
) 
async def get_codeFileById(id: PydanticObjectId,codefile_service: Annotated [object,Depends(inject_service)]):
    codefiles =await codefile_service.getCodeFileById(id)
    
    return {
        "status_code": 200,
        "response_type": "success",
        "description": "Codefiles data retrieved successfully",
        "codefiles": codefiles,
    }

@router.post(
    "/",
    response_description="Codefile data added into the database",
    response_model=CodeFileResponse,
)
async def add_codefile_data(codeFile: CodeFile = Body(...)):
    new_codefile = await codefile_service.addCodeFile(codeFile)
    return {
        "status_code": 200,
        "response_type": "success",
        "description": "Codefile created successfully",
        "codefiles": new_codefile,
    }


@router.put("/{id}",
            response_model=CodeFileResponse,)
async def update_codefile(id: PydanticObjectId, codeFile: CodeFile = Body(...)):
    updated_codefile = await codefile_service.updateCodeFile(id, codeFile)
    if updated_codefile:
        return {
            "status_code": 200,
            "response_type": "success",
            "description": "Codefile created successfully",
            "codefiles": updated_codefile,
        }
    return {
        "status_code": 404,
        "response_type": "error",
        "description": "An error occurred. Codefile with ID: {} not found".format(id),
        "codefiles": {},
    }


@router.delete("/{id}", response_description="Codefile data deleted from the database")
async def delete_codefile_data(id: PydanticObjectId):
    delete_ok = await codefile_service.deleteCodeFileById(id)
    if delete_ok:
        return {
            "status_code": 200,
            "response_type": "success",
            "description": "Codefile with ID: {} removed".format(id),
        }
    return {
        "status_code": 404,
        "response_type": "error",
        "description": "Codefile with id {0} doesn't exist".format(id),
    }


