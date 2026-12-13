import pygame  # для визуализации
import random  # для рандомности движения точек
import math  # для расчета расстояния

pygame.init()
window = pygame.display.set_mode((1280, 720)) # вводим игровое поле, где есть ширина и высота в hd качестве
pygame.display.set_caption("симуляция карантина в школе") # ну и называем мое творение

COUNT = 28  # количество учеников, пока начнем с класса
pos_x = []
pos_y = []
speed_x = []
speed_y = [] # координаты и скорости по х и у
point_color = [] # также добавляем цвет
sick_timer = [] # список для отслеживания времени болезни каждого ученика

base_speed_x = [] # списки для сохранения начальных скоростей (на будущее)
base_speed_y = []

for i in range(COUNT):
    pos_x.append(random.randint(20, 1260)) # 20 и 1260 чтобы точка не появилась вне поля
    pos_y.append(random.randint(20, 700))

    sp_x = random.choice([-3, 3]) # для каждой точки даем значение скорости
    sp_y = random.choice([-3, 3])

    speed_x.append(sp_x)
    speed_y.append(sp_y)
    base_speed_x.append(sp_x)
    base_speed_y.append(sp_y)

    point_color.append((0, 200, 0)) # ну и цвет по ргб
    sick_timer.append(0) # все здоровы

point_color[0] = (200, 0, 0) # первый зараженный
sick_timer[0] = 1 # он уже болеет, таймер пошел


def try_infect(chance_percent): # выносим вероятность заражения в отдельную функцию
    random_number = random.randint(1, 100)
    if random_number <= chance_percent: # если выпавшее число меньше или равно заданному шансу, то заражаем
        return True
    else:
        return False


quarantine_started = False # запоминаем, что карантин уже был введен

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #на случай чтобы пользователь не закрыл мою симуляцию и цикл не работал вечно
            running = False

    window.fill((255, 255, 255)) # пусть будет белое поле

    sick_count = 0  # считаем количество больных для карантина
    for color in point_color:
        if color == (200, 0, 0): # если красный
            sick_count += 1

    # если больных 25% и карантин еще не введен, то включаем его
    if sick_count >= 7 and quarantine_started == False:
        quarantine_started = True # карантин теперь активен навсегда

    for i in range(COUNT):
        # если карантин и точка здоровая, то она не двигается
        if quarantine_started == True and point_color[i] == (0, 200, 0):
            pass  # ничего не делаем, точка стоит на месте
        else:
            pos_x[i] += speed_x[i] # добавляем движение точек
            pos_y[i] += speed_y[i]

            if pos_x[i] < 10 or pos_x[i] > 1270: # если от центра точки до границы поля меньше 10 или больше 1270, то меняем направление, чтобы точки не убегали
                speed_x[i] = -speed_x[i]
            if pos_y[i] < 10 or pos_y[i] > 710:
                speed_y[i] = -speed_y[i]

        if point_color[i] == (200, 0, 0): # если ученик болеет
            sick_timer[i] += 1 # таймер болезни тикает

            if sick_timer[i] > 600:  # выздоровление
                point_color[i] = (0, 200, 0) # становится зеленым
                sick_timer[i] = 0 # таймер сбрасывается

        if quarantine_started == False:
            if point_color[i] == (0, 200, 0):
                for j in range(COUNT): # проверяем всех остальных
                    if point_color[j] == (200, 0, 0): # если j болеет
                        dist = math.sqrt((pos_x[i] - pos_x[j]) ** 2 + (pos_y[i] - pos_y[j]) ** 2) # считаем расстояние по теореме Пифагора

                        if dist < 16: # если расстояние меньше 16 (сумма радиусов 8+8)
                            if try_infect(30) == True: # шанс заражения 30%, дальше буду менять значение
                                point_color[i] = (200, 0, 0) # i заражается
                                sick_timer[i] = 1 # таймер пошел
                                break # прерываем цикл, он уже болен

        if quarantine_started == True and point_color[i] == (0, 200, 0): # если карантин включен, мы красим здоровых точек в синий цвет, чтобы визуально показать, что они "на карантине"
            pygame.draw.circle(window, (0, 0, 255), (pos_x[i], pos_y[i]), 8)  # рисуем синим тех, кто на карантине
        else:
            pygame.draw.circle(window, point_color[i], (pos_x[i], pos_y[i]), 8)  # рисуем обычным цветом

    pygame.display.update() # показываем нашу симуляцию
    pygame.time.delay(10) # замедляем скорости точек чтобы они не бегали оооочень быстро

pygame.quit() # конец симуляции