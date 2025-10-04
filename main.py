
import pygame
from robot import Robot

pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Line-Following Robot Simulation")
track = pygame.image.load("track.png").convert()
track = pygame.transform.scale(track, (WIDTH, HEIGHT))
robot = Robot(100, 50, angle=0, speed=2)
clock = pygame.time.Clock()
running = True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.blit(track, (0, 0))
    robot.update(track)
    robot.draw(screen)
    pygame.display.flip()
pygame.quit()
