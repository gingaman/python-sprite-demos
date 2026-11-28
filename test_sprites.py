import unittest
from movement import Sprite, collision_pairs, initial_sprites, update
from sprites import overlaps, clamp, load_frames
import pygame

class SpriteTests(unittest.TestCase):
    def test_overlap(self):
        self.assertTrue(overlaps(Sprite(0,0),Sprite(63,0),64))
        self.assertFalse(overlaps(Sprite(0,0),Sprite(64,0),64))
        self.assertFalse(overlaps(Sprite(0,0),Sprite(0,64),64))
    def test_pairs(self):
        self.assertEqual(collision_pairs([Sprite(0,0),Sprite(30,30),Sprite(300,300)]),[(0,1)])
    def test_clamp(self):
        self.assertEqual(clamp(-1,0,10),0)
        self.assertEqual(clamp(11,0,10),10)
    def test_motion(self):
        sprites=initial_sprites()
        update(sprites,.1,(1,0),None)
        self.assertAlmostEqual(sprites[0].x,56)
    def test_diagonal(self):
        sprites=initial_sprites()
        update(sprites,.1,(1,1),None)
        self.assertAlmostEqual(pygame.Vector2(sprites[0].x-40,sprites[0].y-145).length(),16)
    def test_art(self):
        pygame.init()
        try:
            pygame.display.set_mode((1,1))
            frames=load_frames(64)
            self.assertEqual(len(frames),4)
            self.assertTrue(all(f.get_size()==(64,64) for f in frames))
        finally: pygame.quit()
if __name__=="__main__": unittest.main()
