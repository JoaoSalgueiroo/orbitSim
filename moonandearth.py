import pygame
from visviva import visviva
import time
import math

pygame.init()

width, height = 1920, 1080

screen = pygame.display.set_mode((width, height))

clock = pygame.time.Clock()


earth_img = pygame.image.load("images/earth.png")
moon_img = pygame.image.load("images/moon.png")

run = True

start_time = time.time()

G = 6.6743e-2 #Scaled down

class Planet:
    def __init__(self,radius, mass, color, position, velocity, sprite):
        self.color = color
        self.position = list(position)
        self.mass = mass
        self.radius = radius
        self.velocity = list(velocity)
        self.prev = []        
        self.sprite = pygame.transform.smoothscale(sprite, (radius*2, radius*2))
    def create(self):
        x = self.position[0]
        y = self.position[1]
        image = pygame.transform.smoothscale(self.sprite, (self.radius*2, self.radius*2))
        circle_surface = pygame.Surface((self.radius*2, self.radius*2), pygame.SRCALPHA)        
        pygame.draw.circle(circle_surface, (250,250,250,250), (x,y), self.radius)
        masked_img = image.copy()
        masked_img.blit(circle_surface, (x, y))
        screen.blit(masked_img, (x - self.radius, y - self.radius))
    def gravity(self,other):
        dx = other.position[0] - self.position[0]
        dy = other.position[1] - self.position[1]
        distance = math.sqrt(dx ** 2 + dy **2)
        Gforce = (G * self.mass * other.mass)/distance**2

        fx = Gforce * dx / distance
        fy = Gforce * dy / distance

        ax = fx / self.mass
        ay = fy / self.mass

        self.velocity[0] += ax
        self.velocity[1] += ay

    def move(self):
        self.position[0] += self.velocity[0]
        self.position[1] += self.velocity[1]
        if self.position[0] <= 0 or self.position[0] >= width:
            self.velocity[0] *= -1
        if self.position[1] <= 0 or self.position[1] >= height:
            self.velocity[1] *= -1
    def trace(self):
        x = self.position[0]
        y = self.position[1]
        self.prev.append((x,y))
        if len(self.prev) > 30000:
            del self.prev[0]
        for a, b in zip(self.prev, self.prev[1:]):
            pygame.draw.line(screen, (255,255,255), a, b, 3)
        
earthRadius = 63.78
earthMass = 597.22
moonRadius = 17.37
moonMass = 0.73476
pos1 = (width//2, height//2)
pos2 = (width//2 + 200, height //2)
initialDistance = math.hypot(pos1[0] - pos2[0], pos1[1] - pos2[1]) # Initial distance between the two objects
moonVelocity = visviva(gravconst=G, centralMass=earthMass, orbitMass=moonMass, radius=initialDistance, smaxis=initialDistance+300)

earth = Planet(radius=63.78, mass = 597.22, color = (0,0,200), position = (pos1[0], pos1[1]), velocity=(0,0), sprite = earth_img)
moon = Planet(radius=17.37, mass = 0.73476, color = (190,180,180), position = (pos2[0], pos2[1]), velocity=(0,moonVelocity), sprite = moon_img)

while run:
    screen.fill((0,0,0))

    moon.trace()

    earth.create()
    moon.create()

    earth.gravity(moon)
    moon.gravity(earth)

    earth.move()
    moon.move()
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
