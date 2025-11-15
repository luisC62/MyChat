from dotenv import load_dotenv
import sys

def getAPIkey():
    # Se cargan las variables de entorno que contienen la API key de Google AI
    if load_dotenv():
        print("Environment variables loaded from .env file")
        print("="*100)
        print("\n")
    else:
        print("Error loading environment variables")
        sys.exit(0)

getAPIkey()

from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from websockets.exceptions import ConnectionClosed
from google import genai

# Creación de la api con fastapi
app = FastAPI()
# Se indica donde están los ficheros html estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")
# Creación del cliente chat de gemini
client = genai.Client()
chat = client.chats.create(model="gemini-2.5-flash")

# Cuando se invoca la raiz se cargan la información estática
@app.get("/", response_class=HTMLResponse)
async def root( request: Request ):
    return RedirectResponse("/static/index.html")

@app.websocket("/init")
async def init( websocket: WebSocket ):
    await websocket.accept()
    
    try:
        while True:
            data = await websocket.receive_json()
            print(data[len(data)-1]['content'])
            await websocket.send_json( { "action": "init_system_response" } )
            response = await process_messages( data[len(data)-1]['content'], websocket )
            print(data[len(data)-1]['content'])
            await websocket.send_json( { "action": "finish_system_response" } )
    except (WebSocketDisconnect, ConnectionClosed):
        print( "Conexión cerrada" )

async def process_messages( messages, websocket ):
    completion_payload = {
        "messages": messages
    }
    response = chat.send_message_stream(messages)
    
    respStr = ""

    for chunk in response:
        respStr = respStr + chunk.text
        print(chunk.text, end="")


    await websocket.send_json( { "action": "append_system_response", "content": respStr } )

    return respStr



# To run the server type: python -m uvicorn app:app --reload