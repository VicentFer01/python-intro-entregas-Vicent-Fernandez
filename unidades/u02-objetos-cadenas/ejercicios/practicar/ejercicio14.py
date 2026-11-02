#Crea una cadena multilínea que contenga los siguientes datos de un libro (ingresados por el usuario): Título, Autor, Año de publicación, Género.
#Imprime el resultado con este formato:
#Título: [título]
#Autor: [autor]
#Año: [año]
#Género: [género]

titulo = input("Titulo: ")
autor = input("Autor: ")
anyo_publicacion = input("Año publicacion: ")
genero = input("Genero: ")

libro = f"""Título: {titulo}
Autor: {autor}
Año: {anyo_publicacion}
Género: {genero}"""

# el triple """" lo he tenido que buscar porque con saltos de linea no se me formateaba bien

print(libro)