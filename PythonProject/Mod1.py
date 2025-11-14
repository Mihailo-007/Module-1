import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 500)
y_sin = np.sin(x)
y_cos = np.cos(x)
y_tan = np.tan(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y_sin, label='sin(x)')
plt.plot(x, y_cos, label='cos(x)')
plt.plot(x, y_tan, label='tan(x)')
plt.ylim(-3, 3)

plt.title("Графіки тригонометричних функцій")
plt.xlabel("x")
plt.ylabel("Значення функції")
plt.grid(True)
plt.legend()
plt.show()


specialties = ['Інформатика', 'Математика', 'Англ мова', 'Історія', 'Біологія']
students = [45, 32, 28, 15, 20]

max_index = students.index(max(students))
explode = [0.1 if i == max_index else 0 for i in range(len(students))]

plt.figure(figsize=(8, 8))
plt.pie(
    students,
    labels=specialties,
    autopct='%1.1f%%',
    shadow=True,
    explode=explode,
    startangle=90
)
plt.title("Розподіл студентів за спеціальностями")
plt.show()

fig, axs = plt.subplots(2, 2, figsize=(14, 10))

axs[0, 0].plot(x, y_sin, label='sin(x)')
axs[0, 0].plot(x, y_cos, label='cos(x)')
axs[0, 0].plot(x, y_tan, label='tan(x)')
axs[0, 0].set_ylim(-3, 3)
axs[0, 0].set_title("Тригонометричні функції")
axs[0, 0].set_xlabel("x")
axs[0, 0].set_ylabel("Значення")
axs[0, 0].grid(True)
axs[0, 0].legend()
#сектор
axs[0, 1].pie(
    students,
    labels=specialties,
    autopct='%1.1f%%',
    shadow=True,
    explode=explode,
    startangle=90
)
axs[0, 1].set_title("Спеціальності студентів")
#стовпчаста
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Нд"]
temps = [3, 5, 4, 7, 8, 6, 5]
axs[1, 0].bar(days, temps, color='orange')
axs[1, 0].set_title("Температура по днях тижня")
axs[1, 0].set_ylabel("Температура (°C)")
axs[1, 0].grid(axis='y')

#населкння України
years = np.arange(2015, 2025)
population = [42.8, 42.6, 42.4, 42.1, 41.9, 41.7, 41.5, 41.2, 41.0, 40.5]

axs[1, 1].plot(years, population, marker='o')
axs[1, 1].set_title("Населення України (2015–2024)")
axs[1, 1].set_xlabel("Рік")
axs[1, 1].set_ylabel("Млн людей")
axs[1, 1].grid(True)

plt.tight_layout()
plt.show()