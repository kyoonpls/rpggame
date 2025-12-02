#https://www.youtube.com/watch?v=G_LXB5C-r20

import pygame
from sprites import *
from maps import *
class Game: #Our game object.  This is where all the basic mechanics of the game go.

    def __init__(self): #Constructor for the Game object. This code gets run whenever we make a new Game object, like: Game().
        self.screen = pygame.display.set_mode((768, 768)) #Sets the size f the display in terms of number of pixels. Width, then height.
        self.clock = pygame.time.Clock() #Starts the gameclock, which sets the speed of the game.
        self.running = True #A variable we can use a switch to shut the game off if we need to.
        self.terrain_spritesheet = Spritesheet('terrain.png') #To save time, we load our images together in batches, called Spritesheets. This one has terrain.
        self.player_spritesheet = Spritesheet('cats.png') #This one has various animations of a player.
        self.fireball_spritesheet = Spritesheet('powerball.png')
        self.npc_spritesheet = Spritesheet('AnimationSheet_Character.png')
        self.all_sprites = pygame.sprite.LayeredUpdates() #Sprites are small 2D images that we can move around and combine to make larger images.
        self.blocks = pygame.sprite.LayeredUpdates()
        self.grasses = pygame.sprite.LayeredUpdates()
        self.stairs = pygame.sprite.LayeredUpdates()
        self.stairs2 = pygame.sprite.LayeredUpdates()
        self.homemaps = pygame.sprite.LayeredUpdates()
        self.dungeons = pygame.sprite.LayeredUpdates()
        self.players = pygame.sprite.LayeredUpdates()
        self.npcs = pygame.sprite.LayeredUpdates()
        self.homemap = STARTMAP #Our game map. Letters are code for differnt terrain types. Each string is a row starting at the top.
        self.dungeon = DUNGEONMAP
        self.cm = self.homemap
        self.player = None
        self.messages = []
        
    def main(self): #The heart of our game. This is what the computer is executing while our game is running.
        while self.running: #Infinite loop. We will do these things over and over on repeat until our self.running variable gets set to False.
            self.events() #Check for any new events we need to act on
            self.update() #Update all of the things that move/change
            self.draw() #Redraw the screen, since things may have moved/changed.
            self.clock.tick(60) #60FPS. This just tells python to wait. The game is only allowed to execute this line 60 times per second.

    def events(self): #When called, Game checks if any input (clicking the x button, hitting a specific key, etc) needs acting on, and acts on it.
        for event in pygame.event.get(): #For each event pygame has as occuring...
            if event.type == pygame.QUIT: #If that event is the type of event that comes when the user hits the x button....
                self.running=False #Flips our switch to stop running the game. This closes the game, and the window.
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.player.fireball(event.pos[0], event.pos[1])
                elif event.key == pygame.K_e:
                    self.player.interactWith()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    print('left click')
                    #if 350 < event.pos[0] < 450 and 350 < event.pos[1] < 450: #our screen goes from 0-768, so 350-450 is about the middle
                    #    print('left clicked the middle of the screen') # you would use lines like these two to have a button.
                elif event.button == 3:
                    print('right click')
                    self.player.fireball(event.pos[0], event.pos[1])
                #print(event)
                



        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_LEFT] == True:
            self.player.move('left')
        elif pressed[pygame.K_RIGHT] == True:
            self.player.move('right')
        elif pressed[pygame.K_UP] == True:
            self.player.move('up')
        elif pressed[pygame.K_DOWN] == True:
            self.player.move('down')
        
    def update(self): #Anything that changes in the game, happens here. Player movement, enemy movement, water animation, etc. 
        self.all_sprites.update()
        for message in self.messages:
            message.update()

    def draw(self): #A method Games can do. It draws everything that should be on the screen to the screen, then updates the screen.
        self.screen.fill((0, 0, 0)) #black out the screen. This removes the last drawing we made, so we start with a fresh black canvas.
        if self.cm == self.homemap:
            self.homemaps.draw(self.screen) #Draws everything in the "all_sprites" group. Draws on the screen object.
        elif self.cm == self.dungeon:
            self.dungeons.draw(self.screen)
        self.players.draw(self.screen)
        for message in self.messages:
            message.show()
        pygame.display.update() #Updates what is shown on the computer's display to be what is currently drawn on the screen object.

    def create(self): #Where we build our world initially, and set everything up as it should start.
        
        for i in range(len(self.homemap)):
            for j in range(len(self.homemap[i])):
                Ground(self,self.homemap,j,i) #All tiles start with a ground tile being drawn there.
                if self.homemap[i][j] == "B":
                    Block(self,self.homemap,j,i) #We put a block on top of the ground at that location.
                if self.homemap[i][j] == "L":
                    Lava(self, self.homemap, j,i)
                if self.homemap[i][j] == "W":
                    Water(self,self.homemap,j,i)
                if self.homemap[i][j] == "P":
                    self.player = Player(self,self.homemap,j,i)
                if self.homemap[i][j] == "G":
                    Grass(self,self.homemap, j,i)
                if self.homemap[i][j] == "S":
                    Stairs1(self,self.homemap, j,i)
                if self.homemap[i][j] == "3":
                    Stairs3(self,self.homemap, j,i)
                if self.homemap[i][j] == "4":
                    Stairs4(self,self.homemap, j,i)
                if self.homemap[i][j] == "5":
                    Stairs5(self,self.homemap, j,i)
                if self.homemap[i][j] == "6":
                    Stairs6(self,self.homemap, j,i)
                if self.homemap[i][j] == "F":
                    Fireball(self,self.homemap, j,i)
                if self.homemap[i][j] == "N":
                    NPC(self,self.homemap, j,i)
        for i in range(len(self.dungeon)):
            for j in range(len(self.dungeon[i])):
                Ground(self,self.dungeon, j,i) #All tiles start with a ground tile being drawn there.
                if self.dungeon[i][j] == "B":
                    Block(self,self.dungeon, j,i) #We put a block on top of the ground at that location.
                if self.dungeon[i][j] == "L":
                    Lava(self, self.dungeon, j,i)
                if self.dungeon[i][j] == "W":
                    Water(self,self.dungeon, j,i)
                if self.dungeon[i][j] == "P":
                    self.player = Player(self,j,i)
                if self.dungeon[i][j] == "G":
                    Grass(self, self.dungeon, j,i)
                if self.dungeon[i][j] == "S":
                    Stairs1(self,self.dungeon, j,i)
                if self.dungeon[i][j] == "3":
                    Stairs3(self,self.dungeon, j,i)
                if self.dungeon[i][j] == "4":
                    Stairs4(self,self.dungeon, j,i)
                if self.dungeon[i][j] == "5":
                    Stairs5(self,self.dungeon, j,i)
                if self.dungeon[i][j] == "6":
                    Stairs6(self,self.dungeon, j,i)
                if self.dungeon[i][j] == "F":
                    Fireball(self,self.dungeon, j,i)
                if self.dungeon[i][j] == "N":
                    NPC(self,self.dungeon, j,i)

    def createMessage(self, text, x, y, width, height, game, color,  duration=10, permanent=False, backgroundColor=(100, 100, 100)):
        if len(self.messages) < 20:
            Message(text, x, y, width, height, game, color, duration, permanent, backgroundColor)

    def draw_text(self, text, font, textColor, x, y):
        img = font.render(text, True, textColor)
        #x -= img.get_width()//2 
        #y -= img.get_height()//2
        self.screen.blit(img, (x, y))

class Spritesheet: # A Spritesheet is a large image with a mosaic of images used in our game.
    
    def __init__(self, path): #Constructor for Spritesheet object. This code gets run when we make a new Spritesheet object, like: Spritesheet('terrain.png')
        self.spritesheet = pygame.image.load(path).convert_alpha() #Takes the path to the image file and loads the image into python
    
    def get_image(self, x,y, width, height): #Spritesheets are able to return individual images, if you provide the coordinates (x, y) and the size (width, height).
        sprite = pygame.Surface([width, height]) #Make a new surface of the right size
        sprite.blit(self.spritesheet,(0,0),(x,y,width,height)) #Copies the specified rectangular piece of the Spritesheet onto the surface
        sprite.set_colorkey((0, 0, 0)) #This makes all black color in the Spritesheet count as transparent
        return sprite #This sprite object is a pygame suface with the image we specified filling it.


class Message:
    #In order to create a message, we need to provide the text, the position (x and y).....
    def __init__(self, text, x, y, width, height, game, color, duration=10, permanent=False, backgroundColor=(100, 100, 100)):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.game = game
        self.text = text
        self.textColor = color
        self.backgroundColor = backgroundColor
        self.game.messages.append(self)
        self.duration = duration
        self.permanent = permanent 

    def show(self):
        pygame.draw.rect(self.game.screen, self.backgroundColor, pygame.Rect(self.x, self.y, self.width, self.height))
        messageFont = pygame.font.SysFont('arialblack', 30)
        self.game.draw_text(self.text, messageFont, self.textColor, self.x, self.y)

    def update(self):
        if self.permanent:
            pass #to be done later
        else:
            self.duration -= 0.15
            if self.duration < 0:
                self.game.messages.remove(self)
                del self

        




#This is the code that gets executed when we tell python to run this file.
pygame.init() #Helps pygame start up, and sets up things like fonts
game = Game() #First, we make a Game object, calling its constructor. We save it to a variable so can access it later.
game.create() #We point to our game object and tell it to execute its create method. This builds the initial world and sets things up.
game.main() #We point to our game objecvt and tell it to execute its main method. This method contains an infinite loop and will continue to run while they are playing.
pygame.quit() #We can only make it to here if the infinite loop from main ended, which means we want to stop playing the game, so we quit.
