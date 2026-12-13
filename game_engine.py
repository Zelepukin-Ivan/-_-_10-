import pygame
import random
import math
import config

class EpidemicSimulation:
    def __init__(self):
        self.reset()

    def reset(self):
        self.pos_x = []
        self.pos_y = []
        self.speed_x = []
        self.speed_y = []
        self.point_color = []
        self.sick_timer = []
        self.quarantine_started = False

        for i in range(config.COUNT):
            self.pos_x.append(random.randint(20, config.WIDTH - 20))
            self.pos_y.append(random.randint(20, config.HEIGHT - 20))
            self.speed_x.append(random.choice([-config.SPEED, config.SPEED]))
            self.speed_y.append(random.choice([-config.SPEED, config.SPEED]))
            self.point_color.append(config.GREEN)
            self.sick_timer.append(0)


        self.point_color[0] = config.RED
        self.sick_timer[0] = 1

    def update(self):

        sick_count = sum(1 for c in self.point_color if c == config.RED)


        if sick_count >= config.QUARANTINE_LIMIT and not self.quarantine_started:
            self.quarantine_started = True


        if self.quarantine_started and sick_count <= (config.QUARANTINE_LIMIT // 5):
            self.quarantine_started = False

        for i in range(config.COUNT):

            if not (self.quarantine_started and self.point_color[i] == config.GREEN):
                self.pos_x[i] += self.speed_x[i]
                self.pos_y[i] += self.speed_y[i]


                if self.pos_x[i] < config.RADIUS or self.pos_x[i] > config.WIDTH - config.RADIUS:
                    self.speed_x[i] = -self.speed_x[i]
                if self.pos_y[i] < config.RADIUS or self.pos_y[i] > config.HEIGHT - config.RADIUS:
                    self.speed_y[i] = -self.speed_y[i]


            if self.point_color[i] == config.RED:
                self.sick_timer[i] += 1
                if self.sick_timer[i] > config.RECOVERY_TIME:
                    self.point_color[i] = config.GREEN
                    self.sick_timer[i] = 0


            if not self.quarantine_started and self.point_color[i] == config.GREEN:
                for j in range(config.COUNT):
                    if self.point_color[j] == config.RED:
                        dist = math.sqrt((self.pos_x[i] - self.pos_x[j]) ** 2 + (self.pos_y[i] - self.pos_y[j]) ** 2)
                        if dist < config.RADIUS * 2:
                            if random.randint(1, 100) <= config.INFECTION_CHANCE:
                                self.point_color[i] = config.RED
                                self.sick_timer[i] = 1
                                break

    def draw(self, screen):
        for i in range(config.COUNT):
            color = config.BLUE if (self.quarantine_started and self.point_color[i] == config.GREEN) else self.point_color[i]
            pygame.draw.circle(screen, color, (self.pos_x[i], self.pos_y[i]), config.RADIUS)