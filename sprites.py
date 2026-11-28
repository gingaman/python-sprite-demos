"""Shared artwork and simple collision maths for both demonstrations."""
from pathlib import Path
import pygame

FRAME_SIZE = 32

def load_frames(size):
    """Crop four frames from one PNG, scaling each only once."""
    sheet = pygame.image.load(str(Path(__file__).with_name("robot-sheet.png"))).convert_alpha()
    return [
        pygame.transform.scale(sheet.subsurface((i*FRAME_SIZE, 0, FRAME_SIZE, FRAME_SIZE)), (size,size))
        for i in range(4)
    ]

def clamp(value, low, high):
    return max(low, min(high, value))

def overlaps(a, b, size):
    """Strict AABB overlap; touching edges do not count."""
    return (a.x < b.x + size and a.x + size > b.x
            and a.y < b.y + size and a.y + size > b.y)
