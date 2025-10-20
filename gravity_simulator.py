import pygame
import math

WIDTH, HEIGHT = 800, 800
FPS = 60
G = 6.67430e-3

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

class Planet:
    def __init__(self, x, y, radius, color, mass, vx=0, vy=0):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.mass = mass
        self.vx = vx
        self.vy = vy
        self.orbit = []

    def draw(self, win):
        if len(self.orbit) > 2:
            pygame.draw.lines(win, self.color, False, self.orbit, 1)
        pygame.draw.circle(win, self.color, (int(self.x), int(self.y)), self.radius)

    def attraction(self, other):
        dx = other.x - self.x
        dy = other.y - self.y
        distance = math.sqrt(dx ** 2 + dy ** 2)
        if distance == 0:
            return 0, 0
        force = G * self.mass * other.mass / distance**2
        angle = math.atan2(dy, dx)
        fx = math.cos(angle) * force
        fy = math.sin(angle) * force
        return fx, fy

    def update_position(self, planets, dt):
        total_fx, total_fy = 0, 0
        for planet in planets:
            if planet == self:
                continue
            fx, fy = self.attraction(planet)
            total_fx += fx
            total_fy += fy

        self.vx += total_fx / self.mass * dt
        self.vy += total_fy / self.mass * dt
        self.x += self.vx * dt
        self.y += self.vy * dt

        self.orbit.append((int(self.x), int(self.y)))
        if len(self.orbit) > 300:
            self.orbit.pop(0)

def main():
    pygame.init()
    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Gravity Simulator with Mouse Controls")
    clock = pygame.time.Clock()

    sun = Planet(WIDTH/2, HEIGHT/2, 20, YELLOW, 1.98892e6)
    planets = [sun]

    running = True
    placing = False
    start_pos = None

    while running:
        clock.tick(FPS)
        win.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                placing = True
                start_pos = pygame.mouse.get_pos()
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and placing:
                end_pos = pygame.mouse.get_pos()
                dx = (end_pos[0] - start_pos[0]) * 0.05
                dy = (end_pos[1] - start_pos[1]) * 0.05
                new_planet = Planet(start_pos[0], start_pos[1], 6, (200, 200, 255), 5e3, vx=dx, vy=dy)
                planets.append(new_planet)
                placing = False

        if placing:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            pygame.draw.circle(win, WHITE, start_pos, 6, 1)
            pygame.draw.line(win, WHITE, start_pos, (mouse_x, mouse_y), 1)

        for planet in planets:
            planet.update_position(planets, 1)
            planet.draw(win)

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()