# Algoritmos de Búsqueda - Aplicación Web

Este proyecto implementa dos algoritmos de búsqueda fundamentales (Búsqueda Secuencial y Búsqueda Binaria) en un caso práctico de vida real: un catálogo de productos de tecnología.

## 🚀 Características

- **Búsqueda Secuencial**: Algoritmo que recorre elemento por elemento
- **Búsqueda Binaria**: Algoritmo que divide el conjunto por la mitad en cada iteración
- **Interfaz Web Moderna**: Diseño responsive con Bootstrap
- **Caso Práctico**: Catálogo de productos de tecnología
- **Búsquedas Flexibles**: Por nombre, categoría, precio y stock

## 📋 Requisitos

- Python 3.7+
- Flask 2.3.3
- Navegador web moderno

## 🛠️ Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone <url-del-repositorio>
   cd algoritmos-busqueda
   ```

2. **Crear entorno virtual:**
   ```bash
   python -m venv venv
   ```

3. **Activar entorno virtual:**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Ejecutar la aplicación:**
   ```bash
   python app.py
   ```

6. **Abrir en el navegador:**
   ```
   http://localhost:5000
   ```

## 🏗️ Estructura del Proyecto

```
├── app.py                      # Aplicación principal Flask
├── algoritmos_busqueda.py     # Módulo con las clases de búsqueda
├── requirements.txt           # Dependencias del proyecto
├── README.md                  # Este archivo
└── templates/                 # Plantillas HTML
    ├── base.html              # Template base con Bootstrap
    ├── index.html             # Página principal
    ├── busqueda_secuencial.html
    └── busqueda_binaria.html
```

## 🔍 Algoritmos Implementados

### Búsqueda Secuencial
- **Complejidad**: O(n)
- **Ventajas**: Simple, funciona con datos no ordenados
- **Desventajas**: Lento para conjuntos grandes
- **Casos de uso**: Listas pequeñas, datos no ordenados

### Búsqueda Binaria
- **Complejidad**: O(log n)
- **Ventajas**: Muy eficiente para datos grandes
- **Desventajas**: Requiere datos ordenados
- **Casos de uso**: Listas grandes, datos ordenados

## 📊 Caso Práctico: Catálogo de Productos

La aplicación simula un catálogo de productos de tecnología con:
- **Productos**: Laptops, mouses, teclados, monitores, etc.
- **Criterios de búsqueda**: Nombre, categoría, precio, stock
- **Filtros dinámicos**: Búsqueda por cualquier criterio

## 🎯 Funcionalidades

### Página Principal
- Información sobre los algoritmos
- Comparación de características
- Enlaces a las búsquedas
- Vista del catálogo completo

### Búsqueda Secuencial
- Formulario de búsqueda interactivo
- Resultados en tiempo real
- Información del algoritmo
- Métricas de rendimiento

### Búsqueda Binaria
- Formulario de búsqueda interactivo
- Ordenamiento automático de datos
- Resultados optimizados
- Explicación del funcionamiento

## 👥 Equipo de Desarrollo

**INTEGRANTES:**
- **23230768** Aquino Callejas Andry Yair 
- **23230205** Antonio Martínez Teresa de Jesús 
- **23230213** Cruz Morales Jesús Daniel 
- **23230232** Jiménez Pelayo Erika Vieney
- **22230717** Torres Martínez Xitlaly Yoshimara

## 🧪 Uso de la Aplicación

1. **Navegar a la página principal** para ver el catálogo completo
2. **Seleccionar un algoritmo** (Secuencial o Binaria)
3. **Elegir criterio de búsqueda** (nombre, categoría, precio, stock)
4. **Ingresar valor a buscar** y hacer clic en "Buscar"
5. **Ver resultados** con información detallada

## 🔧 Tecnologías Utilizadas

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Algoritmos**: Búsqueda Secuencial, Búsqueda Binaria
- **Interfaz**: Responsive design, AJAX para búsquedas dinámicas

## 📈 Comparación de Rendimiento

| Aspecto | Búsqueda Secuencial | Búsqueda Binaria |
|---------|-------------------|------------------|
| Complejidad | O(n) | O(log n) |
| Requisitos | Ninguno | Datos ordenados |
| Mejor caso | O(1) | O(1) |
| Peor caso | O(n) | O(log n) |
| Uso de memoria | O(1) | O(1) |

## 🎓 Aprendizaje

Este proyecto demuestra:
- Implementación práctica de algoritmos de búsqueda
- Diferencias entre complejidades temporales
- Casos de uso reales en aplicaciones web
- Interfaz de usuario moderna y funcional

## 📝 Licencia

Este proyecto es parte del curso de Estructuras de Datos y está destinado únicamente para fines educativos.

---

**Desarrollado con ❤️ por el equipo de Estructuras de Datos** 