from flask import Flask, render_template, request, jsonify
from algoritmos_busqueda import BusquedaSecuencial, BusquedaBinaria
import json


app = Flask(__name__)

# Datos de ejemplo - catálogo de productos
productos = [
    {"id": 1, "nombre": "Laptop HP", "precio": 1200, "categoria": "Electrónicos", "stock": 15},
    {"id": 2, "nombre": "Mouse Logitech", "precio": 25, "categoria": "Accesorios", "stock": 50},
    {"id": 3, "nombre": "Teclado Mecánico", "precio": 150, "categoria": "Accesorios", "stock": 30},
    {"id": 4, "nombre": "Monitor Samsung", "precio": 300, "categoria": "Electrónicos", "stock": 20},
    {"id": 5, "nombre": "Auriculares Sony", "precio": 80, "categoria": "Audio", "stock": 40},
    {"id": 6, "nombre": "Tablet iPad", "precio": 500, "categoria": "Electrónicos", "stock": 10},
    {"id": 7, "nombre": "Cámara Canon", "precio": 400, "categoria": "Fotografía", "stock": 8},
    {"id": 8, "nombre": "Impresora HP", "precio": 200, "categoria": "Oficina", "stock": 12},
    {"id": 9, "nombre": "Disco Duro 1TB", "precio": 60, "categoria": "Almacenamiento", "stock": 25},
    {"id": 10, "nombre": "Memoria RAM 8GB", "precio": 45, "categoria": "Componentes", "stock": 35}
]

@app.route('/')
def index():
    return render_template('index.html', productos=productos)

@app.route('/busqueda_secuencial')
def busqueda_secuencial():
    return render_template('busqueda_secuencial.html', productos=productos)

@app.route('/busqueda_binaria')
def busqueda_binaria():
    return render_template('busqueda_binaria.html', productos=productos)

@app.route('/api/buscar_secuencial', methods=['POST'])
def api_busqueda_secuencial():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Datos JSON no válidos'}), 400
            
        criterio = data.get('criterio', '')
        valor = data.get('valor', '')
        
        if not criterio or not valor:
            return jsonify({'error': 'Criterio y valor son requeridos'}), 400
        
        busqueda = BusquedaSecuencial(productos)
        resultados = busqueda.buscar(criterio, valor)
        
        return jsonify({
            'resultados': resultados,
            'total_encontrados': len(resultados),
            'algoritmo': 'Búsqueda Secuencial',
            'comparaciones': busqueda.obtener_comparaciones()
        })
    except Exception as e:
        return jsonify({'error': f'Error en la búsqueda: {str(e)}'}), 500

@app.route('/api/buscar_binaria', methods=['POST'])
def api_busqueda_binaria():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Datos JSON no válidos'}), 400
            
        criterio = data.get('criterio', '')
        valor = data.get('valor', '')
        
        if not criterio or not valor:
            return jsonify({'error': 'Criterio y valor son requeridos'}), 400
        
        busqueda = BusquedaBinaria(productos)
        resultados = busqueda.buscar(criterio, valor)
        
        return jsonify({
            'resultados': resultados,
            'total_encontrados': len(resultados),
            'algoritmo': 'Búsqueda Binaria',
            'comparaciones': busqueda.obtener_comparaciones()
        })
    except Exception as e:
        return jsonify({'error': f'Error en la búsqueda: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True) 