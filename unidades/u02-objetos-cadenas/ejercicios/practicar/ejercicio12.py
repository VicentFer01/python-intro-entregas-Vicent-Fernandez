#Pide al usuario que escriba el nombre de su asignatura favorita, su número de créditos y su calificación. Muestra un mensaje como este usando un f-string:
#Mi asignatura favorita es [asignatura], tiene [créditos] créditos y obtuve una calificación de [calificación].

asignatura = input("Introduce tu asignatura favorita:")
creditos = input("Numero de creditos:")
calificacion = input("Nota: ")

print(f"Mi asignatura favorita es {asignatura}, tiene {creditos} creditos y obtuve una calificación de {calificacion}")