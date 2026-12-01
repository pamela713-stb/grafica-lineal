#importa la libreria para crear graficas
import matplotlib.pyplot as  plt


#guarda los datos que aparecen en el eje x
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
#guarda los datos que aparecen en el eje y
y = [10, 15, 13, 18, 22, 25, 16, 23, 55, 34, 12, 19, 24, 33, 11, 21, 18, 7, 29, 20]


#dibuja una grafica lineal de color rojo con circulos y linea puntada
plt.plot(x, y, color="red", marker="o",linestyle="-",linewidth=2)


#coloca el titulo de la grafica
plt.title("grafica lineal de ejemplo")
#coloca el nombe del eje horizontal
plt.xlabel("eje x")
#coloca el nombre del eje vertical 
plt.ylabel("eje y")


#activa la cuadricula de la grafica 
plt.grid(True)


#muestra la grafica en pantalla
plt.show()