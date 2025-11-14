#1
import numpy as np
import matplotlib.pyplot as plt

# Fonction
def f(x):
    return np.log(x) - 1

# Crée un vecteur de points entre 1 et 6 avec un pas de 0.01
X = np.linspace(1, 6, 500)  # de 1 à 6 en 500 point
Y = f(X)

# Tracer de la courbe
plt.plot(X, Y, 'b-', label="f(x) = ln(x) - 1")
plt.axhline(0, color='black')  # ax de abscisse
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Courbe lisse de f(x) = ln(x) - 1")
plt.legend()
plt.grid()
plt.show()

# Q2  Vérif en x = 2.7
n = 2.7
f_n = f(n)
print(f"f({n}) = {f_n}")
