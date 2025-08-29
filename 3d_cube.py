import pygame
import math
from pygame.locals import *

 
pygame.init()
width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("3D Rotating Cube")
clock = pygame.time.Clock()

 
points = [[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]

 
edges = [
    (0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(3,7),
    (4,5),(4,6),(5,7),(6,7)
]

angle = 0

 
def rotate(point, angle):
    x, y, z = point
    cos_theta = math.cos(angle)
    sin_theta = math.sin(angle)

 
    x, z = x * cos_theta - z * sin_theta, x * sin_theta + z * cos_theta

 
    y, z = y * cos_theta - z * sin_theta, y * sin_theta + z * cos_theta

    return x, y, z

 
def project(point):
    scale = 200 / (point[2] + 5)   
    x = int(point[0] * scale) + width // 2
    y = int(point[1] * scale) + height // 2
    return x, y

 
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

    screen.fill((0, 0, 0))   
    angle += 0.02   

     
    rotated_points = [rotate(p, angle) for p in points]
    projected_points = [project(p) for p in rotated_points]

  
    for edge in edges:
        pygame.draw.line(screen, (0, 255, 0), projected_points[edge[0]], projected_points[edge[1]], 2)

    pygame.display.flip()
    clock.tick(60) 