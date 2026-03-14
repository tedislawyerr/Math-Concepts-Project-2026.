import numpy as np
import matplotlib.pyplot as plt

def linear_algebra_section():
    print("--- 1. Linear Algebra ---")
    # Дефиниране на матрица за трансформация
    matrix = np.array([[1, 2], [3, 4]])
    # Изчисляване на детерминанта (ключова концепция)
    det = np.linalg.det(matrix)
    print(f"Matrix:\n{matrix}")
    print(f"Determinant: {det:.2f}\n")

def calculus_section():
    print("--- 2. Calculus & Functions ---")
    # Генериране на данни за функция f(x) = x^2
    x = np.linspace(-10, 10, 100)
    y = x**2
    
    plt.figure(figsize=(7, 4))
    plt.plot(x, y, label='f(x) = x^2', color='blue')
    plt.title("Quadratic Function Visualization")
    plt.grid(True)
    plt.legend()
    plt.savefig('function_plot.png') # Запазваме графиката като файл
    print("Function plot saved as function_plot.png\n")

def probability_section():
    print("--- 3. Probability & Statistics ---")
    # Симулация на хвърляне на зарчета
    rolls = np.random.randint(1, 7, 1000)
    mean_roll = np.mean(rolls)
    print(f"Average from 1000 dice rolls: {mean_roll:.2;f}")

if __name__ == "__main__":
    print("Math Concepts for Developers - Final Project\n")
    linear_algebra_section()
    calculus_section()
    probability_section()