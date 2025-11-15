# Chat con GeminiIA
## Tabla de contenidos
- [Descripción del proyecto](#Descripción-del-proyecto)
- [Obtener una API Key de Google](#Obtener-una-API-Key-de-Google)
- [Creación de un entorno virtual](#Creación-de-un-entorno-virtual)
- [Instalación de paquetes](#Instalación-de-paquetes)
- [Ejecución del programa](#Ejecución-del-programa)
- [Software de otros desarrolladores](#Software-de-otros-desarrolladores)

## Descripción del proyecto
El propósito de este proyecto es ver cómo se puede crear un ChatBot con una aplicación escrita en Python para insertarlo en una página web.

La aplicación utiliza varias tecnologías como son Websockets (para comunicar con scripts escritos en JavaScript e insertados en una página web) FastApi (para hacer peticiones a una api en una url determinada), uvicorn (que lanza el servidor web) además de la librería google-genai (librería de google para geminiAI. Concretamente se utiliza el modelo gemini-flash-2.5).
## Obtener una API Key de Google
1. Para utilizar la inteligencia artificial de Google, hay que obtener una clave API. Para ello es necesario visitar la página de [Google AIStudio](https://aistudio.google.com/).
2. Copiar la clave al portapapeles.
3. Crear un fichero de texto con el nombre **.env** en el directorio del proyecto. La primera línea de texto será:
```
GOOGLE_API_KEY="Tu-API-key-copiada"
```


## Creación de un entorno virtual
Para trabajar con Python y no tener conflicto con otras librerías instaladas crearemos un entorno virtual con el siguiente comando:
```
# directorio_proyecto>python -m venv chat
```
En este caso el entorno virtual se llama "chat".

Para activar el entorno virtual ejecutaremos el siguiente comando.
```
# directorio_proyecto>.\chat\Scripts\activate
```
Para desactivarlo simplemente ejecutaremos:
```
# (chat)directorio_proyecto> deactivate
```

## Instalación de paquetes
Los paquetes a instalar están especificados en el fichero de texto **requirements.txt**:
```
dotenv
google-genai
fastapi
uvicorn
websocket
```
Para instalr los paquetes ejecutaremos, dentro siempre del entorno virtual, el siguiente comando:
```
# (chat)directorio_proyecto> pip install -r requirements.txt
```
## Ejecución del programa
Para ejecutar la aplicacion ejecutaremos en el entorno virtual:
```
# (chat)directorio_proyecto> python -m uvicorn app:app --reload
```
A continuación, dentro del navegador, solicitamos la url:
```
https:\\localhost:8000
```
Se abrirá una página web en donde podemos chatear con la inteligencia artificial.
## Software de otros desarrolladores
La aplicación web descrita en el directorio **static** se ha copiado de [albertcoronado.com](https://www.albertcoronado.com/). Su repositoriod e GitHub contiene un proyecto similar [chatbot-sample](https://github.com/acoronadoc/chatbot-sample.git)
