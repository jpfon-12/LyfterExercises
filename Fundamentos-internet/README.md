# Fundamentos de Internet 

## 1. Del Cliente al Servidor

Explique paso a paso qué ocurre cuando usted escribe www.youtube.com en el navegador hasta que el video aparece en pantalla.

1. La computadora revisa la URL y busca localmente si la direccion IP asociada a esa URL esta guardada en memoria cache. Si es asi, entonces inicia la conexion con el servidor web para obtener el contenido de Youtube.

2. Si la computadora no tiene la direccion IP en memoria cache, inicia el proceso de buscarla y para ello hace uso de loa diferentes tipos de servidores DNS.

    a) Servidor DNS recursivo que usualmente es el ISP o proveedor de internet, si este tiene la IP, responde de inmediato a la computadora
    b) Si el servidor DNS recursivo no tiene la IP en su cache, se envia una solicitud al servidor DNS raiz. Este servidor no da la IP final, pero indica que servidor TLD administra la extension del dominio, en este caso el .com
    c) El servidor TLD (Top Level Domain): a este servidor responde indicando cual es el servidor DNS autoritativo para el dominio
    d) El servidor DNS autoritativo guarda los registros oficiales del dominio y entrega la IP final al servidor recursivo.
    e) El servidor recursivo guarda la IP en cache y se la envia a la computadora

3. Una vez la computadora tiene la IP para comunicarse con el servidor web de Youtube, inicia una conexion segura por medio de TCP y TLS lo que se traduce a HTTPS
4. Una vez que se establece la conexion segura entre la computadora (cliente) y el servidor, se inicia una peticion HTTP enviando un GET al servidor.
5. El servidor procesa la peticion y responde por medio de HTML, JS, los datos del video.
6. La computadora recibe la respuesta, la renderiz y muestra el video.


## 2. Frontend y Backend en acción

Suponga que está construyendo una app web para agendar citas médicas.

1. Indique qué parte del sistema correspondería al frontend y cuál al backend.

La interfaz grafica corresponde al frontend, por lo general se utiliza Javascript, HTML y CSS. La gestion de datos, la logica y validaciones corresponden al backend, y esto incluye cualquier sistema desarrollado usando cualquuier lenguaje como Python, Java, C++, etc. La comunicacion entre ambas partes se realiza a traves de APIs.

2. Mencione tres tecnologías posibles para cada uno.

Frontend:
-React
-Angular
-Vue

Backend:
-Python
-Dyango
-MySQL

3. Explique brevemente cómo el frontend se comunicaría con el backend (mencione los conceptos de API, HTTP y request/response).

El frontend se comunicaria con el backend por medio de APIs. La API permite la comunicacion a traves de un conjunto de reglas, protocolos y herramientas que logran que dos sistemas diferentes se comuniquen e intecambien datos entre si. Entre los protocolos utilizados tenemos HTTP que es por donde viajan los mensajes o datos y utiliza peticiones como GET, POST, PUT, DELETE. Y finalmente los request/response son interacciones entre el frontend y el backend para comunicar el estatus de una accion, por ejemplo 200, 401, 505 dependiendo si pertenece al lado del cliente o del servidor.

Para el ejemplo de la app de citas medicas, un paciente elige fecha y hora en el formulario (frontend), aqui el frontend envía POST /api/citas con un JSON como {"paciente_id": 12, "fecha": "2026-12-10", "hora": "10:00"}. El backend valida los datos, revisa que el horario esté libre y guarda la cita en la base de datos.

Luego el backend responde con response 201 y un JSON con la cita creada, y el frontend lee la respuesta y muestra "Cita agendada".


## 3. REST vs SOAP vs GraphQL

| Tipo de API | Formato de datos usado | Nivel de flexibilidad | Dificultad de implementación | Uso actual (Alta / Media / Baja) |
|-------------|------------------------|------------------------|-------------------------------|-----------------------------------|
| REST        |  JSON                  |   Media                |    Baja                       |           Alto                    |
| SOAP        |  XML                   |   Baja                 |    Alta                       |           Bajo                    |
| GraphQL     |  JSON + lenguaje propio|   Alta                 |    Media                      |           Medio                   |

**¿Cuál es más apropiada para una startup moderna? ¿Por qué?**

Para un startup moderna diria que REST porque es el tipo de API web mas comun y por ende hay facilidad para encontrar desarrolladores que ya la conozcan, ademas que su curva de aprendizaje es baja. REST es bastante fiel al funcionamiento de HTTP: `GET` para consultar disponibilidad, `POST` para crear una reserva, `PUT/PATCH` para modificarla y `DELETE` para cancelarla.

## 4. Explorando APIs con Postman

### 4.1 Selección de la API
- **Nombre de la API:** JSONPlaceholder
- **Descripción:** es una REST API simulada y gratuita en línea que entrega datos falsos en formato JSON para hacer pruebas, prototipos, tutoriales o practicar peticiones HTTP sin tener que armar un backend, y permite probar los métodos GET, POST, PUT, PATCH y DELETE sin necesidad de autenticación.

### 4.2 Configuración en Postman
- **Nombre de la colección:** JSONPlaceholder
- **Solicitudes agregadas:** 
  - GET - Obtener detalle de un post (https://jsonplaceholder.typicode.com/posts/1)
  - POST - Crear un post (https://jsonplaceholder.typicode.com/posts)
  - PUT/PATCH/DELETE - Actualizar un post (https://jsonplaceholder.typicode.com//posts/1)

### 4.3 Ejecución y análisis

|                  Solicitud         |   Método  |    Endpoint   | Código de estado |                                              Notas                                                            |
|------------------------------------|-----------|---------------|------------------|---------------------------------------------------------------------------------------------------------------|
|  GET - Obtner detalle de un post   |  GET      |   posts/1     |        200 OK    |  Devuelve json con `userId`, `id`, `title` y `body`. Header `Content-Type: application/json; charset=utf-8    |
|  POST - Crear un post              |  POST     |   posts       |    201 Created   |  Envia json en el body, el servidor responde con el post y `id: 101`.                                         |
|  PUT - Actualizar un post          |  PUT      |   posts/1     |     200 OK       |  Reemplaza el post completo, responde con los datos enviados                                                  |

### 4.4 Explicación técnica

**Descripcion general de la API:** JSONPlaceholder es una API REST gratuita que simula un backend con datos de prueba. Acepta GET, POST, PUT, PATCH y DELETE

#### GET - Obtener detalle de un post
- **Método HTTP:** GET
- **Endpoint:** https://jsonplaceholder.typicode.com/posts/1
- **Parámetros / body:** ninguno. El 1 en la ruta es el id del post.
- **Descripción de la respuesta:** devuelve 200 OK y un JSON con los datos del post: userId, id, title y body

#### POST - Crear un post
- **Método HTTP:** POST
- **Endpoint:** https://jsonplaceholder.typicode.com/posts
- **Parámetros / body:** JSON con title, body y userId
- **Descripción de la respuesta:** devuelve 201 Created y el post con un id nuevo (101) asignado por el servidor

#### PUT - Actualizar un post
- **Método HTTP:** PUT
- **Endpoint:** https://jsonplaceholder.typicode.com/posts/1
- **Parámetros / body:** JSON completo con id, title, body y userId. PUT reemplaza el recurso entero.
- **Descripción de la respuesta:** devuelve 200 OK y los datos enviados


**¿Qué aprendiste del proceso?**

La utilizacion de Postman para probar los diferentes metodos HTTP asi como los resultados obtenidos. Me gusto poder ver en practica la ejecucion de GET, POST y PUT, asi como los mensajes de respuesta 200, 201, etc. Por otro lado, la utilizacion de la herramienta Postman me parece de gran utilidad para poder entender el funcionamiento de las APIS al igual que el testeo.


### 4.5 Reflexión final

Sobre el funcionamiento de las APIs en general, aprendí que son el intermediario entre el frontend y el backend y permiten una óptima comunicación entre ambos sistemas, en especial si corren en lenguajes distintos. También aprendí su relación con HTTP, uno de los protocolos más importantes de la web para las comunicaciones, lo que me ayudó a expandir mi conocimiento sobre el mismo. Este estudio de APIs me fue muy útil para ver en práctica los diferentes métodos HTTP (GET, POST, PUT, etc.), entender cómo funcionan y cómo se relacionan con las APIs. Asimismo, los códigos de estado como 200, 300 y 400 amplían la relación cliente-servidor, ya que me permiten ubicar por un lado las peticiones que hace el cliente y por otro las respuestas del servidor.

También entendí la importancia de escribir las peticiones correctamente para obtener el resultado esperado y evitar errores como un código 404 Not Found, que indica que la URL o el recurso no existe. Me encantó ver en práctica cómo se crea un recurso en la web con un POST, y cómo se actualizan los datos con una petición PUT.

Respecto a Postman, me parece una herramienta basta util para aprender y entender la relacion ciente-servidor pues me permitio actuar como el cliente y entender las distintas partes como el header, body, parametros. En conclusion, el poder de ver y probar el tiempo real la comunicacion cliente-servidor sin necesidad de programar un cliente. 