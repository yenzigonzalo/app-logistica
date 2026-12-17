from modulefinder import test

from flask import Flask, request
from flask_cors import CORS
import sqlite3
from geopy.geocoders import Nominatim
from geopy.distance import geodesic


app = Flask(__name__)

CORS(app)

# Función que crea la base de datos y la tabla si no existen
def init_db():
    conn = sqlite3.connect('entregas_demo.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS entregas (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Cliente TEXT NOT NULL,
            Direccion TEXT NOT NULL,
            Peso REAL NOT NULL, 
            Horario TEXT NOT NULL,
            Estado TEXT DEFAULT 'Pendiente',
            Telefono TEXT,
            Latitud REAL,
            Longitud REAL

        )
    ''')
    conn.commit()
    conn.close()

# Iniciamos la base de datos al arrancar el servidor
init_db()

def cargar_datos_demo():
    conn = sqlite3.connect('entregas_demo.db')
    cursor = conn.cursor()

    cursor.execute('SELECT COUNT(*) FROM entregas')
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        entregas_demo = [
            ('Cliente A', 'Av. Rivadavia 1000, Buenos Aires', 5.0, '09:00-12:00', 'Pendiente', None, -34.6037, -58.3816),
            ('Cliente B', 'Av. Corrientes 1500, Buenos Aires', 3.0, '10:00-13:00', 'Pendiente', None, -34.6045, -58.3920),
            ('Cliente C', 'Av. Santa Fe 2000, Buenos Aires', 7.0, '14:00-17:00', 'Pendiente', None, -34.5950, -58.3980),
            ('Cliente D', 'Av. Belgrano 800, Buenos Aires', 2.0, '09:00-11:00', 'Pendiente', None, -34.6130, -58.3770),
            ('Cliente E', 'Av. Callao 500, Buenos Aires', 4.0, '12:00-15:00', 'Pendiente', None, -34.5990, -58.3900)
        ]

        cursor.executemany('''
            INSERT INTO entregas
            (Cliente, Direccion, Peso, Horario, Estado, Telefono, Latitud, Longitud)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', entregas_demo)

        conn.commit()

    conn.close()

cargar_datos_demo()    

@app.route('/api/saludo', methods=['GET'])
def saludo():
    return {'mensaje': 'HOLA GONZA'}

@app.route('/api/info', methods=['GET'])
def info():
    return {"NOMBRE": "GONZALO", "APELLIDO": "YENZI", "EDAD": 26}

@app.route('/api/saludar', methods=['POST'])
def saludar():
    datos = request.get_json()
    nombre = datos['nombre']
    return {'mensaje': 'Hola ' + nombre}

@app.route('/api/entregas', methods=['GET'])
def ver_entregas():
    conn = sqlite3.connect('entregas_demo.db')
    cursor = conn.cursor()
    cursor.execute('SELECT ID, Cliente, Direccion, Peso, Horario, Estado, Telefono, Latitud, Longitud FROM entregas')
    filas = cursor.fetchall()
    conn.close()

    entregas = []
    for fila in filas:
        entregas.append({
            "id": fila[0],
            "cliente": fila[1],
            "direccion": fila[2],
            "peso": fila[3],
            "horario": fila[4],
            "estado": fila[5],
            "telefono": fila[6],
            "latitud": fila[7],
            "longitud": fila[8]
        })

    return {"entregas": entregas}

@app.route('/api/entregas', methods=['POST'])
def nueva_entrega():
    datos = request.get_json()

    if 'cliente' not in datos or 'direccion' not in datos or 'peso' not in datos or 'horario' not in datos:
        return {'error': 'Faltan datos, necesito CLIENTE, DIRECCION, PESO y HORARIO'}, 400

    #Buscamos la direccion con el geolocaliador
    geolocator = Nominatim(user_agent="app-logistica")
    ubicacion = geolocator.geocode(datos['direccion'])

    latitud = ubicacion.latitude if ubicacion else None
    longitud = ubicacion.longitude if ubicacion else None

    conn = sqlite3.connect('entregas_demo.db')

    conn = sqlite3.connect('entregas_demo.db')
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO entregas (Cliente, Direccion, Peso, Horario, Estado, Telefono, Latitud, Longitud) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
        (datos['cliente'], datos['direccion'], datos['peso'], datos['horario'], datos.get('estado', 'Pendiente'), datos.get('telefono'), latitud, longitud)
    )
    conn.commit()
    conn.close()

    return {'mensaje': 'Entrega guardada correctamente', 'latitud': latitud, 'longitud': longitud}

@app.route('/api/entregas/<int:id>/estado', methods=['PUT'])
def actualizar_estado(id):
    datos = request.get_json()

    if 'estado' not in datos:
        return {'error': 'Falta el estado'}, 400

    conn = sqlite3.connect('entregas_demo.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE entregas SET Estado = ? WHERE ID = ?', (datos['estado'], id))
    conn.commit()
    conn.close()

    return {'mensaje': 'Estado actualizado correctamente'}

@app.route('/api/entregas/<int:id>', methods=['DELETE'])
def eliminar_entrega(id):

    conn = sqlite3.connect('entregas.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM entregas WHERE ID = ?', (id,))
    conn.commit()
    conn.close()

    return {'mensaje': 'Entrega eliminada correctamente'}

@app.route('/api/ruta', methods=['GET'])
def calcular_ruta():
    conn = sqlite3.connect('entregas_demo.db')
    cursor = conn.cursor()
    cursor.execute('SELECT ID, Cliente, Direccion, Latitud, Longitud, Horario, Estado FROM entregas WHERE Estado = "Pendiente"')
    filas = cursor.fetchall()
    conn.close()

    entregas = []
    for fila in filas:
        entregas.append({
            "id": fila[0],
            "cliente": fila[1],
            "direccion": fila[2],
            "latitud": fila[3],
            "longitud": fila[4],
            "horario": fila[5],
            "estado": fila[6]
        })

    #PUNTO DE PARTIDA (DEPOSITO)
    deposito = ((-34.6100, -58.4000))

    ruta = []
    pendientes = entregas.copy()
    posicion_actual = deposito

    while pendientes: #BUSCAMOS LA ENTREGA MAS CERCANA DESDE DONDE ESTAMOS
        mas_cercana = None
        menor_distancia = float('inf')
    
        for entrega in pendientes:
            if entrega['latitud'] and entrega['longitud']:
                coords = (entrega['latitud'], entrega['longitud'])
                distancia = geodesic(posicion_actual, coords).km
                if distancia < menor_distancia:
                    menor_distancia = distancia
                    mas_cercana = entrega
                    

        if mas_cercana:
            mas_cercana['distancia'] = round(menor_distancia,2)
            ruta.append(mas_cercana)
            posicion_actual = (mas_cercana['latitud'], mas_cercana['longitud'])
            pendientes.remove(mas_cercana)
        else:
            break

    return {"ruta": ruta, "total_entregas": len(ruta)}


if __name__ == '__main__':
    app.run(debug=True, port=5000)