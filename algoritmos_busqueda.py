class BusquedaSecuencial:
    """
    Clase que implementa el algoritmo de búsqueda secuencial.
    Recorre elemento por elemento hasta encontrar el valor buscado.
    """
    
    def __init__(self, datos):
        self.datos = datos
        self.comparaciones = 0
    
    def buscar(self, criterio, valor):
        """
        Realiza búsqueda secuencial en los datos.
        
        Args:
            criterio (str): Campo por el cual buscar (nombre, categoria, precio, etc.)
            valor: Valor a buscar
            
        Returns:
            list: Lista de elementos que coinciden con la búsqueda
        """
        self.comparaciones = 0
        resultados = []
        
        for item in self.datos:
            self.comparaciones += 1
            
            # Buscar en el campo especificado
            if criterio in item:
                if self._comparar_valores(item[criterio], valor):
                    resultados.append(item)
        
        return resultados
    
    def _comparar_valores(self, valor_item, valor_busqueda):
        """
        Compara valores considerando diferentes tipos de datos.
        """
        # Si el valor de búsqueda es numérico
        if isinstance(valor_busqueda, (int, float)):
            return valor_item == valor_busqueda
        # Si es string, hacer búsqueda parcial (case-insensitive)
        elif isinstance(valor_busqueda, str):
            if isinstance(valor_item, str):
                return valor_busqueda.lower() in valor_item.lower()
            else:
                return str(valor_item).lower() == valor_busqueda.lower()
        else:
            return valor_item == valor_busqueda
    
    def obtener_comparaciones(self):
        """Retorna el número de comparaciones realizadas."""
        return self.comparaciones


class BusquedaBinaria:
    """
    Clase que implementa el algoritmo de búsqueda binaria.
    Requiere que los datos estén ordenados por el criterio de búsqueda.
    """
    
    def __init__(self, datos):
        self.datos = datos
        self.comparaciones = 0
    
    def buscar(self, criterio, valor):
        """
        Realiza búsqueda binaria en los datos.
        
        Args:
            criterio (str): Campo por el cual buscar
            valor: Valor a buscar
            
        Returns:
            list: Lista de elementos que coinciden con la búsqueda
        """
        self.comparaciones = 0
        resultados = []
        
        # Ordenar los datos por el criterio especificado
        datos_ordenados = sorted(self.datos, key=lambda x: self._obtener_valor_ordenamiento(x, criterio))
        
        # Realizar búsqueda binaria
        indices_encontrados = self._busqueda_binaria_recursiva(datos_ordenados, criterio, valor, 0, len(datos_ordenados) - 1)
        
        # Obtener los elementos encontrados
        for indice in indices_encontrados:
            if 0 <= indice < len(datos_ordenados):
                resultados.append(datos_ordenados[indice])
        
        return resultados
    
    def _busqueda_binaria_recursiva(self, datos, criterio, valor, inicio, fin):
        """
        Implementación recursiva de búsqueda binaria.
        """
        if inicio > fin:
            return []
        
        medio = (inicio + fin) // 2
        valor_medio = self._obtener_valor_ordenamiento(datos[medio], criterio)
        self.comparaciones += 1
        
        # Comparar valores
        if self._comparar_valores(valor_medio, valor):
            # Encontrar todos los elementos iguales
            indices = [medio]
            
            # Buscar hacia la izquierda
            i = medio - 1
            while i >= 0 and self._comparar_valores(self._obtener_valor_ordenamiento(datos[i], criterio), valor):
                indices.append(i)
                i -= 1
            
            # Buscar hacia la derecha
            i = medio + 1
            while i < len(datos) and self._comparar_valores(self._obtener_valor_ordenamiento(datos[i], criterio), valor):
                indices.append(i)
                i += 1
            
            return indices
        elif self._es_menor(valor_medio, valor):
            return self._busqueda_binaria_recursiva(datos, criterio, valor, medio + 1, fin)
        else:
            return self._busqueda_binaria_recursiva(datos, criterio, valor, inicio, medio - 1)
    
    def _obtener_valor_ordenamiento(self, item, criterio):
        """Obtiene el valor para ordenamiento del item."""
        if criterio in item:
            valor = item[criterio]
            if isinstance(valor, str):
                return valor.lower()
            return valor
        return ""
    
    def _comparar_valores(self, valor_item, valor_busqueda):
        """Compara valores para búsqueda binaria."""
        if isinstance(valor_busqueda, (int, float)):
            return valor_item == valor_busqueda
        elif isinstance(valor_busqueda, str):
            if isinstance(valor_item, str):
                return valor_busqueda.lower() == valor_item.lower()
            else:
                return valor_busqueda.lower() == str(valor_item).lower()
        else:
            return valor_item == valor_busqueda
    
    def _es_menor(self, valor1, valor2):
        """Compara si valor1 es menor que valor2."""
        if isinstance(valor2, (int, float)):
            return valor1 < valor2
        elif isinstance(valor2, str):
            if isinstance(valor1, str):
                return valor1.lower() < valor2.lower()
            else:
                return str(valor1).lower() < valor2.lower()
        else:
            return valor1 < valor2
    
    def obtener_comparaciones(self):
        """Retorna el número de comparaciones realizadas."""
        return self.comparaciones 