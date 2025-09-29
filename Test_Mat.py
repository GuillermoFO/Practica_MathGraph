import matplotlib.pyplot as plt

categories =['Rojo', 'Azul', 'Verde', 'Amarillo', 'Morado']
values = [13, 2, 17, 10, 8]

colors=['red', 'blue', 'green', 'orange', 'purple']

plt.bar(categories, values, color=colors)

plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Colored Bar Graph')
plt.show()