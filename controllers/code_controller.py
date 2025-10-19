from fastapi import APIRouter, FastAPI, WebSocket, WebSocketDisconnect
from IPython.core.interactiveshell import InteractiveShell

from IPython.utils import io


import json
import sys


class ConnectionManager:
    """Class defining socket events"""
    def __init__(self):
        """init method, keeping track of connections"""
        self.active_connections = []
    
    async def connect(self, websocket: WebSocket):
        """connect event"""
        await websocket.accept()
        self.active_connections.append(websocket)

    async def send_message(self, message: str, websocket: WebSocket):
        """Direct Message"""
        await websocket.send_text(message)

    async def send_json_message(self, message: str, websocket: WebSocket):
        """Send my Json Data"""
        await websocket.send_json(message)
    
    def disconnect(self, websocket: WebSocket):
        """disconnect event"""
        self.active_connections.remove(websocket)

manager = ConnectionManager()

router = APIRouter()


# @router.websocket("/communicate")
# async def websocket_endpoint(websocket: WebSocket):
#     await manager.connect(websocket)
#     try:
#         while True:
#             data = await websocket.receive_text()
#             print(data)
#             await manager.send_personal_message(f"Received:{data}",websocket)
#     except WebSocketDisconnect:
#         manager.disconnect(websocket)
#         await manager.send_personal_message("Bye!!!",websocket)


@router.websocket("/interactive")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            print(data)
            await manager.send_message(f"Received:{data}",websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.send_message("Bye!!!",websocket)


@router.websocket("/communicate")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    ipython_shell = InteractiveShell()

    variables_ejecucion = {}

    #codigo = request.json.get('codigo')
    variables_serializables = {}
    #consola_interactiva = code.InteractiveConsole()
    try:
        while True:
            data = await websocket.receive_text()
            print(data)
            stdout_lines=""

            try:
                
                #resultado = consola_interactiva.push(data)
                # print("resultado")
                # print(resultado)
                # if resultado is not None:
                #     await manager.send_personal_message(f"Received:{resultado}",websocket)
                with io.capture_output() as captured:
                    resultado = ipython_shell.run_cell(data)
                    salida = resultado.result

                variables_ejecucion.clear()  # Limpiamos el diccionario
                variables_ejecucion.update({k: v for k, v in ipython_shell.user_ns.items() if not k.startswith('_')})

                variables_serializables.clear()
                for nombre, valor in variables_ejecucion.items():
                    try:
                        json.dumps({nombre: valor})  # Intentamos serializar el valor a JSON
                        variables_serializables[nombre] = valor
                    except TypeError:
                        pass  # Ignoramos las variables que no son serializables a JSON

                # Capturar la salida de stdout
                print("captured")
                print(captured)
                stdout_lines = captured.stdout.split('\n')




            except Exception as e:
                print("Error:", e)
                salida = str(e)
                
            print(json.dumps({'variables_serializables':variables_serializables,'salida_stdout':stdout_lines}))

            await manager.send_json_message({'variables_serializables':variables_serializables,'salida_stdout':stdout_lines},websocket)


            #await manager.send_personal_message(f"Received:{data}",websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.send_message("Bye!!!",websocket)
        