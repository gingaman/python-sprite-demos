"""01 — Sprite-sheet animation. Space pauses; N steps; +/- adjust FPS."""
import argparse
import pygame
from sprites import load_frames

def main(max_frames=0):
    pygame.init()
    try:
        screen = pygame.display.set_mode((640, 360))
        pygame.display.set_caption("01 - Sprite-sheet animation")
        frames = load_frames(128)
        clock = pygame.time.Clock()
        font = pygame.font.Font(None, 25)
        frame, fps, elapsed = 0, 5, 0.0
        running, playing, rendered = True, True, 0
        while running:
            dt = min(clock.tick(60)/1000, 0.25)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE:
                        playing = not playing
                    elif event.key == pygame.K_n:
                        playing = False
                        frame, elapsed = (frame+1)%len(frames), 0
                    elif event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                        fps = min(12, fps+1)
                    elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                        fps = max(1, fps-1)
            if playing:
                elapsed += dt
                while elapsed >= 1/fps:
                    elapsed -= 1/fps
                    frame = (frame+1)%len(frames)
            screen.fill((228,238,246))
            # Show the whole sheet as four separate thumbnails.
            for i, image in enumerate(frames):
                screen.blit(pygame.transform.scale(image,(48,48)), (224+i*48,20))
            pygame.draw.rect(screen,(6,116,71),(224+frame*48,20,48,48),2)
            screen.blit(frames[frame],(256,100))
            for y,text in [(270,f"Frame {frame+1}/4 | {fps} FPS | {'Playing' if playing else 'Paused'}"),
                           (310,"Space: pause   N: step   +/-: speed   Esc: quit")]:
                screen.blit(font.render(text,True,(30,49,78)),(20,y))
            pygame.display.flip()
            rendered += 1
            if max_frames and rendered >= max_frames:
                running = False
    finally:
        pygame.quit()

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames",type=int,default=0,help="Exit after N frames (smoke test)")
    main(parser.parse_args().frames)
