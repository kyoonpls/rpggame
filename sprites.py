import pygame
import random
from constants import *

#Block object is used to stop player movement. It looks like a big boulder.
class Block(pygame.sprite.Sprite): 

    def __init__(self, game,tm, x,y): #Blocks need: A game they are a part of, a map they are a part of, an x coordinate, and a y coordinate.
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm 
        if tm == self.game.homemap: #set which map the block interacts with
            self.groups = self.game.all_sprites, self.game.blocks, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.blocks, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(992,542, self.width, self.height)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Ground(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=BACKROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(928,640, self.width, self.height)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
    
class Water(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.blocks, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.blocks, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(896,96, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        self.center = True
        self.animationCounter = random.uniform(0.0, 2.9)
       # tm = self.game.tilemap
        #tm[y][x]  <= current
        #  spot
        if tm[y-1][x] != 'W' and tm[y][x-1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(864,64, self.width, self.height) #top left sprite
        elif tm[y-1][x] != 'W' and tm[y][x+1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(928,64, self.width, self.height) #top right sprite 
        elif tm[y+1][x] != 'W' and tm[y][x+1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(928,128, self.width, self.height) #bottom right
        elif tm[y+1][x] != 'W' and tm[y][x-1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(864,128, self.width, self.height) #bottom left
        elif tm[y][x-1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(864,96, self.width, self.height) #center left
        elif tm[y][x+1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(928,96, self.width, self.height) #center right
        elif tm[y-1][x] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(896,64, self.width, self.height) #top center
        elif tm[y+1][x] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(896,128, self.width, self.height) #bottom center
        elif tm[y-1][x-1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(544,32, self.width, self.height)
        elif tm[y+1][x-1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(544,0, self.width, self.height)
        elif tm[y+1][x+1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(512,0, self.width, self.height)
        elif tm[y-1][x+1] != 'W':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(512,32, self.width, self.height)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
    
    def update(self):
        if self.center == True:
            self.animationCounter += random.uniform(0.0007, 0.008)
            animation = [self.game.terrain_spritesheet.get_image(864,160, self.width, self.height), 
                        self.game.terrain_spritesheet.get_image(896,160, self.width, self.height), 
                        self.game.terrain_spritesheet.get_image(928,160, self.width, self.height)] 
            if self.animationCounter - int(self.animationCounter) < 0.1:
                self.image = animation[int(self.animationCounter)] 
            else:
                self.image = self.game.terrain_spritesheet.get_image(896,96, self.width, self.height)
            if self.animationCounter >= 2:
                self.animationCounter = 0.0
        
class Lava(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.blocks, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.blocks, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(512,96, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        self.center = True
        self.animationCounter = random.uniform(0.0, 2.9)
        #tm = self.game.tilemap
        
        #tm[y][x]  <= current
        #  spot
        if tm[y-1][x] != 'L' and tm[y][x-1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(480,64, self.width, self.height) #top left sprite
        elif tm[y-1][x] != 'L' and tm[y][x+1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(544,64, self.width, self.height) #top right sprite 
        elif tm[y+1][x] != 'L' and tm[y][x+1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(544,128, self.width, self.height) #bottom right
        elif tm[y+1][x] != 'L' and tm[y][x-1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(480,128, self.width, self.height) #bottom left
        elif tm[y][x-1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(480,96, self.width, self.height) #center left
        elif tm[y][x+1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(544,96, self.width, self.height) #center right
        elif tm[y-1][x] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(512,64, self.width, self.height) #top center
        elif tm[y+1][x] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(512,128, self.width, self.height) #bottom center
        elif tm[y-1][x-1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(544,32, self.width, self.height)
        elif tm[y+1][x-1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(544,0, self.width, self.height)
        elif tm[y+1][x+1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(512,0, self.width, self.height)
        elif tm[y-1][x+1] != 'L':
            self.center = False
            self.image = self.game.terrain_spritesheet.get_image(512,32, self.width, self.height)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
    
    def update(self):
        if self.center == True:
            self.animationCounter += random.uniform(0.0007, 0.008)
            animation = [self.game.terrain_spritesheet.get_image(480,160, self.width, self.height), 
                        self.game.terrain_spritesheet.get_image(512,160, self.width, self.height), 
                        self.game.terrain_spritesheet.get_image(544,160, self.width, self.height)] 
            if self.animationCounter - int(self.animationCounter) < 0.1:
                self.image = animation[int(self.animationCounter)] 
            else:
                self.image = self.game.terrain_spritesheet.get_image(512,96, self.width, self.height)
            if self.animationCounter >= 2:
                self.animationCounter = 0.0

class Player(pygame.sprite.Sprite):
    def __init__(self, game, tm, x, y):
        self._layer=FORGROUND
        self.tm = tm
        self.game=game
        self.groups = self.game.all_sprites, self.game.players
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x
        self.y = y
        
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.player_spritesheet.get_image(32,0, self.width, self.height) #center center
        self.rect = self.image.get_rect()
        self.rect.x = self.x*32
        self.rect.y = self.y*32
        self.animationCounter = 0
        self.speed = 3.2
        self.direction = "down"
        self.onstairs = False
        self.displaying = False

    def fireball(self, clickx, clicky):
        Fireball(self.game, self.game.cm, self.x, self.y, clickx, clicky)

    def checkCollideGrass(self):
        collideGrasses = pygame.sprite.spritecollide(self,self.game.grasses, False, pygame.sprite.collide_rect_ratio(0.55))
        for grass in collideGrasses:
            if grass.tm == self.game.cm:
                grass.animationCounter = 0.0
                
    def checkCollideStairs(self):
        collideStairs = pygame.sprite.spritecollide(self,self.game.stairs, False, pygame.sprite.collide_rect_ratio(0.55))
        
        for stair in collideStairs:
            if stair.tm == self.game.cm:
                if len(collideStairs) > 0:
                    self.onstairs = True
                else:
                    self.onstairs = False
                if self.onstairs == True:
                    self.game.cm = self.game.dungeon
        collideStairs = pygame.sprite.spritecollide(self,self.game.stairs2, False, pygame.sprite.collide_rect_ratio(0.55))

        for stair in collideStairs :
            if stair.tm == self.game.cm:
                if len(collideStairs) > 0:
                    self.onstairs2 = True
                else:
                    self.onstairs2 = False
                if self.onstairs2 == True:
                    self.game.cm = self.game.homemap

    def adjRect(self, direction):
        #boldly move forwards regardless of if that is legal
        if direction == 'left':
            self.rect.x -= self.speed
            for sprite in self.game.all_sprites:
                sprite.rect.x += self.speed
            self.direction = 'left'
        elif direction == 'right':
            self.rect.x += self.speed
            for sprite in self.game.all_sprites:
                sprite.rect.x -= self.speed
            self.direction = 'right'
        elif direction == 'up':
            self.rect.y -= self.speed
            for sprite in self.game.all_sprites:
                sprite.rect.y += self.speed
            self.direction = 'up'
        elif direction == 'down':
            self.rect.y += self.speed
            for sprite in self.game.all_sprites:
                sprite.rect.y -= self.speed
            self.direction = 'down'
        collideBlock = pygame.sprite.spritecollide(self,self.game.blocks, False, pygame.sprite.collide_rect_ratio(0.55))
        for sprite in collideBlock:
            if sprite.tm == self.game.cm:      
                if direction == 'left':
                    self.rect.x += self.speed
                    for sprite in self.game.all_sprites:
                        sprite.rect.x -= self.speed
                    self.direction = 'left'
                elif direction == 'right':
                    self.rect.x -= self.speed
                    for sprite in self.game.all_sprites:
                        sprite.rect.x += self.speed
                    self.direction = 'right'
                elif direction == 'up':
                    self.rect.y += self.speed
                    for sprite in self.game.all_sprites:
                        sprite.rect.y -= self.speed
                    self.direction = 'up'
                elif direction == 'down':
                    self.rect.y -= self.speed
                    for sprite in self.game.all_sprites:
                        sprite.rect.y += self.speed
                    self.direction = 'down'
                break
    
    def Reaction(self):
        collideNPCs = pygame.sprite.spritecollide(self,self.game.npcs, False, pygame.sprite.collide_rect_ratio(0.55))
        for npc in collideNPCs:
            if npc.tm == self.game.cm and self.displaying == False:
                self.displaying = True
                self.game.createMessage("Hi", npc.rect.x + 50, npc.rect.y - 50, 80, 40, self.game, (255, 251,0), 10)
        if len(collideNPCs) == 0:
            self.displaying = False
        
    
    def setImage(self):
        pressed = pygame.key.get_pressed()
        if self.direction == 'left':
            self.image = self.game.player_spritesheet.get_image(32,32, self.width, self.height)
            if pressed[pygame.K_LEFT] == True:
                self.animationCounter += 0.1
                animation = [
                    self.game.player_spritesheet.get_image(0,32, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,32, self.width, self.height),
                    self.game.player_spritesheet.get_image(64,32, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,32, self.width, self.height)]
                if self.animationCounter >= 4:
                    self.animationCounter = 0.0
                self.image = animation[int(self.animationCounter)] 
        elif self.direction == 'right':
            self.image = self.game.player_spritesheet.get_image(32,64, self.width, self.height)
            if pressed[pygame.K_RIGHT] == True:
                self.animationCounter += 0.1
                animation = [
                    self.game.player_spritesheet.get_image(0,64, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,64, self.width, self.height),
                    self.game.player_spritesheet.get_image(64,64, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,64, self.width, self.height)]
                if self.animationCounter >= 4:
                    self.animationCounter = 0.0
                self.image = animation[int(self.animationCounter)]
        elif self.direction == 'up':
            self.image = self.game.player_spritesheet.get_image(32,96, self.width, self.height)
            if pressed[pygame.K_UP] == True:
                self.animationCounter += 0.1
                animation = [
                    self.game.player_spritesheet.get_image(0,96, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,96, self.width, self.height),
                    self.game.player_spritesheet.get_image(64,96, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,96, self.width, self.height)]
                if self.animationCounter >= 4:
                    self.animationCounter = 0.0
                self.image = animation[int(self.animationCounter)]
        elif self.direction == 'down':
            self.image = self.game.player_spritesheet.get_image(32,0, self.width, self.height)
            if pressed[pygame.K_DOWN] == True:
                self.animationCounter += 0.1
                animation = [
                    self.game.player_spritesheet.get_image(0,0, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,0, self.width, self.height),
                    self.game.player_spritesheet.get_image(64,0, self.width, self.height), 
                    self.game.player_spritesheet.get_image(32,0, self.width, self.height)]
                if self.animationCounter >= 4:
                    self.animationCounter = 0.0
                self.image = animation[int(self.animationCounter)]
    
    def move(self, direction):
       
        self.setImage()
        self.adjRect(direction)
        self.checkCollideGrass()
        self.checkCollideStairs()
    
    def interactWith(self):
        self.game.createMessage("meh", self.rect.x + 50, self.rect.y - 50, 80, 40, self.game, (112, 57, 148), permanent=True, backgroundColor=(255, 255, 255))
        
    def update(self):
        self.Reaction()
    
class Grass(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.grasses, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.grasses, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(413,352, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        self.center = True
        self.animationCounter = random.uniform(0.0, 2.9)
        #tm = self.game.tilemap
        #tm[y][x]  <= current
        #  spot
        #if tm[y-1][x] != 'G' and tm[y][x-1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(480,64, self.width, self.height) #top left sprite
        #elif tm[y-1][x] != 'G' and tm[y][x+1] != 'G':
            ##elf.image = self.game.terrain_spritesheet.get_image(544,64, self.width, self.height) #top right sprite 
        #elif tm[y+1][x] != 'G' and tm[y][x+1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(544,128, self.width, self.height) #bottom right
        #elif tm[y+1][x] != 'G' and tm[y][x-1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(480,128, self.width, self.height) #bottom left
        #elif tm[y][x-1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(480,96, self.width, self.height) #center left
        #elif tm[y][x+1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(544,96, self.width, self.height) #center right
        #elif tm[y-1][x] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(512,64, self.width, self.height) #top center
        #elif tm[y+1][x] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(512,128, self.width, self.height) #bottom center
        #elif tm[y-1][x-1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(544,32, self.width, self.height)
        #elif tm[y+1][x-1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(544,0, self.width, self.height)
        #elif tm[y+1][x+1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(512,0, self.width, self.height)
        #elif tm[y-1][x+1] != 'G':
            #self.center = False
            #self.image = self.game.terrain_spritesheet.get_image(512,32, self.width, self.height)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
    
    def update(self):
            
        animation = [self.game.terrain_spritesheet.get_image(413,352, self.width, self.height), 
                    self.game.terrain_spritesheet.get_image(447,352, self.width, self.height), 
                    self.game.terrain_spritesheet.get_image(416,288, self.width, self.height)] 
        self.image = animation[int(self.animationCounter)] 
        self.animationCounter += random.uniform(0.0001, 0.0009)
        if self.animationCounter >= 3:
            self.animationCounter = 2

class Stairs1(pygame.sprite.Sprite):
    def __init__(self, game, tm, x, y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        self.goingup = False
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.stairs, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.stairs, self.game.dungeons
        if self.goingup == True and tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.dungeons
        elif self.goingup == False and tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.stairs, self.game.homemaps
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        #tm = self.game.tilemap
        if tm[y][x-1] != 'S' and tm[y+1][x] != 'S' and tm[y-1][x] != 'S':
            self.image = self.game.terrain_spritesheet.get_image(224,640, self.width, self.height)
            self.goingup = False
        elif tm[y-1][x] != 'S' and tm[y][x+1] != 'S' and tm[y+1][x] != 'S':
            self.image = self.game.terrain_spritesheet.get_image(256,640, self.width, self.height)
            self.goingup = False
        elif tm[y-1] [x] != 'S' and tm[y][x+1] != 'S':# and tm[y-1][x+1] != 'S':
            self.image = self.game.terrain_spritesheet.get_image(256,576, self.width, self.height)
            self.goingup = True
        elif tm[y-1] [x] != 'S' and tm[y][x-1] != 'S' and tm[y-1][x-1] != 'S':
            self.image = self.game.terrain_spritesheet.get_image(224,576, self.width, self.height)
            self.goingup = True
        elif tm[y+1] [x] != 'S' and tm[y][x+1] != 'S' and tm[y+1][x+1] != 'S':
            self.image = self.game.terrain_spritesheet.get_image(256,608, self.width, self.height)
            self.goingup = True
        elif tm[y+1] [x] != 'S' and tm[y][x-1] != 'S' and tm[y+1][x-1] != 'S':
            self.image = self.game.terrain_spritesheet.get_image(224,608, self.width, self.height)
            self.goingup = True
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Stairs3(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(256,576, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        #tm = self.game.tilemap
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
    
class Stairs4(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(224,576, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        #tm = self.game.tilemap
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Stairs5(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(256,608, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        #tm = self.game.tilemap
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Stairs6(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y):
        self._layer=MIDGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.stairs2, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.terrain_spritesheet.get_image(224,608, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        #tm = self.game.tilemap
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Fireball(pygame.sprite.Sprite):
    def __init__(self, game, tm, x,y, clickx, clicky):
        self._layer=4
        self.game=game
    
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.homemaps
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.dungeons
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.fireball_spritesheet.get_image(0,0, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        lengthDirection = ((self.x - clickx)**2 + (self.y - clicky)**2)**0.5
        self.direction = [(clickx - self.x)/lengthDirection, (clicky - self.y)/lengthDirection]
        print(self.direction, self.x, self.y, clickx, clicky)
        #tm = self.game.tilemap
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.animationCounter = 180

    def update(self):
        speed = 3
        self.rect.x += self.direction[0]*speed
        self.rect.y += self.direction[1]*speed

       
        self.animationCounter -= 1
        if self.animationCounter <= 0: #fireballs disappear after a certain amount of time
            self.kill()
        collideGrasses = pygame.sprite.spritecollide(self,self.game.grasses, False, pygame.sprite.collide_rect_ratio(0.55))
        for grass in collideGrasses:
            if grass.tm == self.game.cm and grass.animationCounter > 0.5:
                grass.animationCounter = 0.0
        collideNPCs = pygame.sprite.spritecollide(self,self.game.npcs, False, pygame.sprite.collide_rect_ratio(0.55))
        for npc in collideNPCs:
            if npc.animation == 'disappear':
                pass
            else:
                npc.HP = npc.HP - 1
                self.game.createMessage("Ow!", npc.rect.x + 50, npc.rect.y - 50, 80, 40, self.game, (255, 251,0), 1)
                if npc.tm == self.game.cm and npc.HP == 0:
                    npc.animation = 'disappear'
                    npc.animationCounter = 0
                    self.game.createMessage("Bleh", npc.rect.x + 50, npc.rect.y - 50, 80, 40, self.game, (255, 0, 0), backgroundColor=(255, 255, 255))
            self.kill()


class NPC(pygame.sprite.Sprite):
    def __init__(self, game, tm, x, y):
        self._layer=FORGROUND
        self.game=game
        self.tm = tm
        if tm == self.game.homemap:
            self.groups = self.game.all_sprites, self.game.homemaps, self.game.npcs#, 
        elif tm == self.game.dungeon:
            self.groups = self.game.all_sprites, self.game.dungeons, self.game.npcs#, self.HP
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.width = TILEPIXELS
        self.height = TILEPIXELS
        self.image = self.game.npc_spritesheet.get_image(0,0, self.width, self.height) #center center
        self.x = x*TILEPIXELS
        self.y = y*TILEPIXELS
        #tm = self.game.tilemap
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.direction = 'down'
        self.directionnum = 1
        self.HP = 5
        self.animationCounter = 0
        self.speed = 3.2
        self.animation = 'walk'

    def move(self, direction):
        #boldly move forwards regardless of if that is legal
        if direction == 'left':
            self.rect.x -= self.speed
            self.direction = 'left'
        elif direction == 'right':
            self.rect.x += self.speed
            self.direction = 'right'
        elif direction == 'up':
            self.rect.y -= self.speed 
            self.direction = 'up'
        elif direction == 'down':
            self.rect.y += self.speed
            self.direction = 'down' 
        collideBlock = pygame.sprite.spritecollide(self,self.game.blocks, False, pygame.sprite.collide_rect_ratio(0.55))
        for sprite in collideBlock:
            if sprite.tm == self.game.cm:      
                if direction == 'left':
                    self.rect.x += self.speed
                    self.direction = 'left'
                elif direction == 'right':
                    self.rect.x -= self.speed
                    self.direction = 'right'
                elif direction == 'up':
                    self.rect.y += self.speed
                    self.direction = 'up'
                elif direction == 'down':
                    self.rect.y -= self.speed
                    self.direction = 'down'
       
                break

    def update(self):
        self.directionnum = random.uniform(1,100)
        if 1 < self.directionnum < 25:
            self.direction = 'down'
        if 26 < self.directionnum < 50:
            self.direction = 'left'
        if self.directionnum == (51,75):
                self.direction = 'right'
        if self.directionnum == (76,100):
            self.direction = 'up'
        #animation = [self.game.terrain_spritesheet.get_image(413,352, self.width, self.height), 
        #            self.game.terrain_spritesheet.get_image(447,352, self.width, self.height), 
        #            self.game.terrain_spritesheet.get_image(416,288, self.width, self.height)] 
        #self.image = animation[int(self.animationCounter)] 
        
        if self.animation == 'walk':
            self.walk()
        elif self.animation == 'disappear':
            self.disappear()
            
    
    def walk(self):
        self.animationCounter += 0.05 #random.uniform(0.0001, 0.0009)
        if self.animationCounter >= 3:
            if self.direction == 'down':
                self.direction = 'right'
            elif self.direction == 'right':
                self.direction= 'up'
            elif self.direction == 'up':
                self.direction = 'left'
            elif self.direction == 'left':
                self.direction = 'down'
            self.animationCounter = 0
        self.move(self.direction)

    


    def disappear(self):
        self.animationCounter += 0.5
        if self.animationCounter >= 8:
            self.animationCounter = 7
        animation = [self.game.npc_spritesheet.get_image(0,224, self.width, self.height), 
                    self.game.npc_spritesheet.get_image(32,224, self.width, self.height), 
                    self.game.npc_spritesheet.get_image(64,224, self.width, self.height), 
                    self.game.npc_spritesheet.get_image(96,224, self.width, self.height),
                    self.game.npc_spritesheet.get_image(128,224, self.width, self.height),
                    self.game.npc_spritesheet.get_image(160,224, self.width, self.height),
                    self.game.npc_spritesheet.get_image(192,224, self.width, self.height),
                    self.game.npc_spritesheet.get_image(224,224, self.width, self.height)] 
        self.image = animation[int(self.animationCounter)] 


