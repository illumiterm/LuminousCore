#!/usr/bin/env python3

# MIT License

# Copyright (c) 2026 Louis Phoenix (ShRP69) <shrp69@proton.me>

# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import pygame
import math
import random

pygame.init()
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Ultimate Colorful Fractal Spiral Visualizer")
clock = pygame.time.Clock()

CENTER = (WIDTH // 2, HEIGHT // 2)

time = 0.0
running = True

speed = 0.03
arms = 6
points_per_arm = 220
base_radius = 80
spread = 2.2

particles = []
NUM_PARTICLES = 200
for _ in range(NUM_PARTICLES):
    particles.append({
        'x': CENTER[0],
        'y': CENTER[1],
        'angle': random.uniform(0, 2 * math.pi),
        'speed': random.uniform(1, 5),
        'radius': random.randint(1, 3),
        'life': random.randint(50, 150),
        'hue': random.randint(0, 360)
    })

pulse_layers = 6
pulse_colors = [(255, 255, 255), (100, 200, 255), (150, 50, 255), (255, 100, 200)]

while running:
    clock.tick(60)
    time += speed

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_UP:
                arms += 1
            if event.key == pygame.K_DOWN:
                arms = max(1, arms - 1)
            if event.key == pygame.K_RIGHT:
                speed += 0.01
            if event.key == pygame.K_LEFT:
                speed = max(0.005, speed - 0.01)

    fade = pygame.Surface((WIDTH, HEIGHT))
    fade.set_alpha(20)
    fade.fill((5, 5, 20))
    screen.blit(fade, (0, 0))

    cx, cy = CENTER

    for a in range(arms):
        base_angle = (2 * math.pi / arms) * a + time
        for i in range(points_per_arm):
            t = i / points_per_arm
            r = base_radius + (t * 220)
            angle = base_angle + t * spread * 6 + math.sin(time + t * 6) * 0.35

            x = cx + math.cos(angle) * r
            y = cy + math.sin(angle) * r

            hue = (time * 70 + i * 3 + a * 50) % 360
            c = pygame.Color(0)
            c.hsva = (hue, 100, 100, 100)

            size = max(1, int(4 * (1 - t)))
            pygame.draw.circle(screen, c, (int(x), int(y)), size)

    for p in particles:
        p['x'] += math.cos(p['angle']) * p['speed']
        p['y'] += math.sin(p['angle']) * p['speed']
        p['life'] -= 1
        c = pygame.Color(0)
        c.hsva = (p['hue'] + time*50) % 360, 100, 100, 100
        pygame.draw.circle(screen, c, (int(p['x']), int(p['y'])), p['radius'])
        if p['life'] <= 0:
            p['x'], p['y'] = CENTER
            p['angle'] = random.uniform(0, 2 * math.pi)
            p['speed'] = random.uniform(1, 5)
            p['radius'] = random.randint(1, 3)
            p['life'] = random.randint(50, 150)
            p['hue'] = random.randint(0, 360)

    pulse_base = 80 + 40 * math.sin(time * 3)
    for i in range(pulse_layers):
        layer_r = pulse_base + i * 15 + math.sin(time*2 + i) * 5
        color = pulse_colors[i % len(pulse_colors)]
        alpha = max(10, 80 - i*10)
        glow_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, (*color, alpha), CENTER, int(layer_r), 2 + i)
        screen.blit(glow_surface, (0, 0))

    pygame.display.flip()

pygame.quit()

