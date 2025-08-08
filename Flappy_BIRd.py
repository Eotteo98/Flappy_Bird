import pygame
from pygame.locals import *
import random
pygame.init()
clock = pygame.time.Clock()
fps = 60
screen_width = 864
screen_height = 936
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Bird')
#define font
font = pygame.font.SysFont('Bauhaus 93', 60)
#define colours
white = (255, 255, 255)
ground_scroll = 0
scroll_speed = 5
flying = False
game_over = False
pipe_gap = 150
pipe_frequency = 1500
last_pipe = pygame.time.get_ticks() - pipe_frequency
pass_pipe = False


bg = pygame.image.load("images/background_3.png")
ground  = pygame.image.load("images/rat.png")
restart = pygame.image.load("images/restart.png")

def draw_text(text, font, clr, x,y):
    txt = font.render(text, True, clr)
    screen.blit(txt, (x,y))
