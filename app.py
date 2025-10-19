from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware


from auth.jwt_bearer import JWTBearer
from config.config import initiate_database
from controllers import admin_controller
from controllers import student_controller
from controllers import code_controller
from controllers import code_file_controller
from controllers import user_controller
#from controllers import * # se pueder importar todos porque basicamente los controladores son los encargados de la funcionalidad

#from controllers.admin_controller import router as AdminRouter
#from controllers.student_controller import router as StudentRouter



### set jwt auth
#token_listener = JWTBearer()
###

async def init():
    await initiate_database()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init()
    yield

app = FastAPI(lifespan=lifespan)

origins = [
    "http://localhost:9000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# @app.on_event("startup")
# async def start_database():
#     await initiate_database()


@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to this fantastic app."}


app.include_router(admin_controller.router, tags=["Administrator"], prefix="/admin")

### set jwt auth
#app.include_router(StudentController.router,tags=["Students"],prefix="/student",dependencies=[Depends(token_listener)],)
###

app.include_router(student_controller.router,tags=["Students"],prefix="/api/student")
app.include_router(code_controller.router,tags=["Code"],prefix="/api/code")
app.include_router(code_file_controller.router,tags=["CodeFile"],prefix="/api/codefile")
app.include_router(user_controller.router,tags=["User"],prefix="/api/user")
