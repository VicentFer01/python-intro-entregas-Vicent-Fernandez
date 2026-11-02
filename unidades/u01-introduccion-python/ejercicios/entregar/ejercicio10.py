#Un alumno desea saber cuál será su calificación final en la materia de Algoritmos. Dicha calificación se compone de los siguientes porcentajes:

#55% del promedio de sus tres calificaciones parciales.
#30% de la calificación del examen final.
#15% de la calificación de un trabajo final.

parcial1 = float(input("Introduce la nota del parcial 1 \n"))
parcial2 = float(input("Introduce la nota del parcial 2 \n"))
parcial3 = float(input("Introduce la nota del parcial 3 \n"))

examen_final = float(input("Introduce la nota del examen final \n"))

trabajo = float(input("Introduce la nota del trabajo \n"))

media_parcial = ((parcial1 + parcial2 + parcial3) / 3)
total_parcial = media_parcial * 0.55

total_examen = examen_final * 0.3
total_trabajo = trabajo * 0.15

nota_final = total_parcial + total_examen + total_trabajo

print(f"Tu nota final es {nota_final:.2f}")
