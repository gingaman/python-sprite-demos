"""02 — Independent sprites, elapsed-time movement and AABB collisions."""
import argparse
from dataclasses import dataclass
import pygame
from sprites import load_frames, clamp, overlaps

WIDTH, HEIGHT, SIZE = 640, 360, 64

@dataclass
class Sprite:
    x: float
    y: float
    vx: float=0
    vy: float=0
    phase: float=0

def initial_sprites():
    return [Sprite(40,145), Sprite(260,50,95,60,.15),
            Sprite(480,235,-80,-75,.3), Sprite(310,180,-60,90,.45)]

def update(sprites, dt, direction, target):
    player=sprites[0]
    dx,dy=direction
    if dx or dy:
        target=None
    if target is not None:
        delta=target-pygame.Vector2(player.x,player.y)
        if delta.length()<=160*dt:
            player.x,player.y=target
            target=None
        else:
            dx,dy=delta
    v=pygame.Vector2(dx,dy)
    if v.length_squared():
        v.scale_to_length(160)
    player.vx,player.vy=v
    for i,s in enumerate(sprites):
        s.x+=s.vx*dt
        s.y+=s.vy*dt
        if i and not 0<=s.x<=WIDTH-SIZE:
            s.vx*=-1
        if i and not 0<=s.y<=HEIGHT-SIZE:
            s.vy*=-1
        s.x=clamp(s.x,0,WIDTH-SIZE)
        s.y=clamp(s.y,0,HEIGHT-SIZE)
        if s.vx or s.vy:
            s.phase+=dt
    return target

def collision_pairs(sprites):
    return [(i,j) for i,a in enumerate(sprites)
            for j in range(i+1,len(sprites)) if overlaps(a,sprites[j],SIZE)]

def main(max_frames=0):
    pygame.init()
    try:
        screen=pygame.display.set_mode((WIDTH,HEIGHT+70))
        pygame.display.set_caption("02 - Sprite movement and collisions")
        frames=load_frames(SIZE)
        font=pygame.font.Font(None,24)
        clock=pygame.time.Clock()
        sprites=initial_sprites()
        target=None
        running,paused,boxes,rendered=True,False,True,0
        while running:
            dt=min(clock.tick(60)/1000,.05)
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    running=False
                elif event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_ESCAPE: running=False
                    elif event.key==pygame.K_SPACE: paused=not paused
                    elif event.key==pygame.K_b: boxes=not boxes
                    elif event.key==pygame.K_r: sprites=initial_sprites(); target=None
                elif event.type==pygame.MOUSEBUTTONDOWN and event.button==1 and event.pos[1]<HEIGHT:
                    target=pygame.Vector2(clamp(event.pos[0]-SIZE/2,0,WIDTH-SIZE),
                                          clamp(event.pos[1]-SIZE/2,0,HEIGHT-SIZE))
            keys=pygame.key.get_pressed()
            direction=(int(keys[pygame.K_RIGHT] or keys[pygame.K_d])-int(keys[pygame.K_LEFT] or keys[pygame.K_a]),
                       int(keys[pygame.K_DOWN] or keys[pygame.K_s])-int(keys[pygame.K_UP] or keys[pygame.K_w]))
            if not paused: target=update(sprites,dt,direction,target)
            pairs=collision_pairs(sprites)
            hits={i for pair in pairs for i in pair}
            screen.fill((228,238,246))
            for i,s in enumerate(sprites):
                pos=(round(s.x),round(s.y))
                screen.blit(frames[int(s.phase*6)%len(frames)],pos)
                if boxes:
                    colour=(195,34,34) if i in hits else (6,116,71) if i==0 else (99,120,141)
                    pygame.draw.rect(screen,colour,(*pos,SIZE,SIZE),3 if i in hits or i==0 else 1)
            pygame.draw.rect(screen,(30,49,78),(0,HEIGHT,WIDTH,70))
            for y,text in [(HEIGHT+8,f"4 sprites | {len(pairs)} overlapping pair(s) | {'Paused' if paused else 'Running'}"),
                           (HEIGHT+36,"Arrows/WASD/click: move | Space: pause | B: boxes | R: reset")]:
                screen.blit(font.render(text,True,(255,255,255)),(10,y))
            pygame.display.flip()
            rendered+=1
            if max_frames and rendered>=max_frames: running=False
    finally:
        pygame.quit()

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames",type=int,default=0,help="Exit after N frames (smoke test)")
    main(parser.parse_args().frames)
