
import pygame
import math

class Robot:
    def __init__(self, x, y, angle=0, speed=2):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = speed
        self.width = 20
        self.height = 20
        self.sensors = [(-10, 15), (0, 15), (10, 15)]
    def move(self):
        rad = math.radians(self.angle)
        self.x += self.speed * math.cos(rad)
        self.y += self.speed * math.sin(rad)
    def sense_line(self, surface):
        readings = []
        for sx, sy in self.sensors:
            rad = math.radians(self.angle)
            sensor_x = self.x + sx * math.cos(rad) - sy * math.sin(rad)
            sensor_y = self.y + sx * math.sin(rad) + sy * math.cos(rad)
            try:
                color = surface.get_at((int(sensor_x), int(sensor_y)))[:3]
            except IndexError:
                color = (255, 255, 255)
            readings.append(1 if color == (0, 0, 0) else 0)
        return readings
    def update(self, surface):
        sensor_values = self.sense_line(surface)
        left, center, right = sensor_values
        if center == 1:
            pass
        elif left == 1:
            self.angle -= 5
        elif right == 1:
            self.angle += 5
        else:
            self.angle += 5
        self.move()
    def draw(self, screen):
        rect = pygame.Rect(0, 0, self.width, self.height)
        rect.center = (self.x, self.y)
        rotated_image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        pygame.draw.rect(rotated_image, (0, 0, 255), (0, 0, self.width, self.height))
        rotated_image = pygame.transform.rotate(rotated_image, -self.angle)
        screen.blit(rotated_image, rotated_image.get_rect(center=(self.x, self.y)))
        for sx, sy in self.sensors:
            rad = math.radians(self.angle)
            sensor_x = self.x + sx * math.cos(rad) - sy * math.sin(rad)
            sensor_y = self.y + sx * math.sin(rad) + sy * math.cos(rad)
            pygame.draw.circle(screen, (255, 0, 0), (int(sensor_x), int(sensor_y)), 3)
