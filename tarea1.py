"""
Programa: Libro de biblioteca
Descripción: 
Representa un libro del mundo real mediante una clase en Python,
aplicando los conceptos de Programación Orientada a Objetos:
clase, atributos, métodos y creación de objetos.

Nombre: Marco Ambo
"""


class Libro:
    """Clase que representa un libro de una biblioteca."""

    def __init__(self, titulo, autor, anio_publicacion, numero_paginas):
        # Atributos del libro
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
        self.numero_paginas = numero_paginas
        self.disponible = True  # Todo libro nuevo inicia disponible

    def prestar(self, usuario):
        """Presta el libro a un usuario si está disponible."""
        if self.disponible:
            self.disponible = False
            print(f"  El libro '{self.titulo}' fue prestado a {usuario}.")
        else:
            print(f"  [Aviso] '{self.titulo}' no está disponible: ya fue prestado.")

    def devolver(self):
        """Registra la devolución del libro."""
        if not self.disponible:
            self.disponible = True
            print(f"  El libro '{self.titulo}' fue devuelto y está disponible.")
        else:
            print(f"  [Aviso] '{self.titulo}' ya se encontraba en la biblioteca.")

    def mostrar_informacion(self):
        """Muestra los datos principales del libro."""
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"  Título:      {self.titulo}")
        print(f"  Autor:       {self.autor}")
        print(f"  Año:         {self.anio_publicacion}")
        print(f"  Páginas:     {self.numero_paginas}")
        print(f"  Estado:      {estado}")


# ----- Programa principal: creación y uso de objetos -----
if __name__ == "__main__":
    # Creación de dos objetos diferentes a partir de la clase
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967, 471)
    libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 1605, 863)

    print("=== Libro 1 ===")
    libro1.mostrar_informacion()
    libro1.prestar("Ana Torres")
    libro1.prestar("Juan Pérez")   # Prueba: el libro ya está prestado

    print("\n=== Libro 2 ===")
    libro2.mostrar_informacion()
    libro2.devolver()              # Prueba: el libro no estaba prestado
    libro2.prestar("María López")
    libro2.devolver()

    print("\n=== Estado final ===")
    libro1.mostrar_informacion()
    print()
    libro2.mostrar_informacion()