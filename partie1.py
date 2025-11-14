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






#3 Ma version
def f(x):
    return x**2 - 2
    
def df(x):
    return 2*x

# point de depar
x0 = 1.5
# 1ère itération
x1 = x0 - f(x0)/df(x0)
print("x1 =", x1)
# 2ème itération
x2 = x1 - f(x1)/df(x1)
print("x2 =", x2)
# comparaison avec sqrt(2)
import math
print("sqrt(2) =", math.sqrt(2))
