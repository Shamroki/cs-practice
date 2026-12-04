import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path(__file__).parent / 'charts'
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig1,ax1 = plt.subplots(figsize = (7,4))
ax1.plot(days,visitors,marker='o')
ax1.set_title("Посещения библиотеки за неделю")
ax1.set_xlabel("День недели")
ax1.set_ylabel('Посетители, чел.')
ax1.grid(True,alpha = 0.3)

plt.savefig(charts / '01_library.png',dpi=120)
plt.show()

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]


fig2 , ax2 = plt.subplots(figsize = (7,4))
ax2.set_title("Запись на факультативы")
ax2.set_xlabel('Факультатив')
ax2.set_ylabel('Студенты, чел')
ax2.set_ylim(0,40)
st = ax2.bar(courses, students)
ax2.bar_label(st)
plt.savefig(charts / '02_courses.png',dpi=120)
plt.show()

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])
fig3 , ax3 = plt.subplots(figsize = (7,4))
ax3.hist(travel_minutes,bins=6)
ax3.set_title("Время на дорогу до университета")
ax3.set_xlabel('Время, мин')
ax3.set_ylabel('Число студентов')
ax3.grid(True,alpha = 0.3,axis='y')
plt.savefig(charts/'03_travel_time.png',dpi = 120)
plt.show()


study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig4 , ax4 = plt.subplots(figsize = (7,4))
ax4.scatter(study_hours,test_score,s=70,alpha=0.7)
ax4.set_title("Подготовка и результат теста")
ax4.set_xlabel('Подготовка, часы')
ax4.set_ylabel('Баллы')

plt.savefig(charts/'04_study_score.png',dpi = 120)
plt.show()


fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].plot(days,visitors,marker='o')
axes[1].bar(courses, students)
fig.suptitle('Данные студенческого кампуса')
plt.savefig(charts/'05_two_panels.png')
plt.show()
























