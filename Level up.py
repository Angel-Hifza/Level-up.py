import pygame
import random

# Constants for eaiser ajustments
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
MOVEMENT_SPEED = 5
FONT_SIZE = 72

# Initialize Pygame
pygame.init()

# Load and transforms the background image
background_image = pygame.transform.scale(pygame.image.load("bg.jpg"),   (SCREEN_WIDTH, SCREEN_HEIGHT))

# Load font once at th beginning
font = pygame.font.SysFont("Times New Roman", FONT_SIZE)


class sprite(pygame.sprite.Sprite):

    def _init_(self, color, height, width):
        super().__init__
        self.image = pygame.Surface([width, height])
        self.image.fill(pygame.Color('dodgerblue')) # Background color of sprite
        pygame.draw.rect(self.image)