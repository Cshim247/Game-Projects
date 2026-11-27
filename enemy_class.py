import pygame as pg


SCALE = 3
BLEND = pg.BLEND_RGB_ADD


def load(file, name):  # Load and scale image from specified file and name
    img = pg.image.load(f"{file}/{name}.png").convert_alpha() # load image
    return pg.transform.scale(img, (img.get_width() * SCALE, img.get_height() * SCALE)) # scale image

class Grunt(pg.sprite.Sprite):
    MAX_HEALTH = 100
    SPEED = 2
    def __init__(self, x, y):
        super().__init__()
        self.health = 100

        self.image = load("enemies", "enemy_grunt" )
        self.flipped_image = pg.transform.flip(self.image, True, False)

        
        self.copy_image = self.image.copy()
        self.copied_flipped_image = self.flipped_image.copy()

        self.future_red_image = self.image.copy()
        self.future_flipped_red_image = self.flipped_image.copy()

        self.future_red_image.fill((255, 0, 0), special_flags=BLEND) # Store the original image
        self.future_flipped_red_image.fill((255, 0, 0), special_flags=BLEND)

        self.home_x = x
        self.rect = self.image.get_rect(topleft=(x, y))
        
        self.is_alive = True
        self.damage = 5
        self.detection_radius = 300
        self.stop_distance = self.detection_radius - 50
        self.patrol_range = 150
        self.direction = 1
        self.flash_duration = 0
        self.hit = False



    # fix this mess    
    def flash_red(self):
        if self.hit == True:
            # instantly reset hit to false so duration won't retrigger
            self.hit = False
            self.flash_duration = 15
            # based on if flash duration is > 0. It returns the images if that is true
        if self.flash_duration > 0:
            self.flash_duration -= 1
            self.image = self.future_red_image
            self.flipped_image = self.future_flipped_red_image
        else:
            self.image = self.copy_image
            self.flipped_image = self.copied_flipped_image
  


        # this must be after the self.hit checks 




    def update(self, player_rect):
        # patrol 
        self.flash_red()



        if self.health <= 0:
            self.kill()
            return
        
        distance_to_player = player_rect.centerx - self.rect.centerx  # calculate distance to player
        if abs(distance_to_player) > self.detection_radius:  # if player is outside detection radius
            offset = self.rect.x - self.home_x          # calculate distance from home position
            if offset >= self.patrol_range:      # reverse direction at patrol range
                self.direction = -1                 # move left
            elif offset <= -self.patrol_range:      # reverse direction at patrol range
                self.direction = 1                  # Move right
            self.rect.x += self.direction * self.SPEED      # move enemy in patrol direction

        # chase mode
        elif abs(distance_to_player) > self.stop_distance:   # if player is outside stop distance
            self.direction = 1 if distance_to_player > 0 else -1   # set direction toward player
            self.rect.x += self.direction * self.SPEED             # move enemy toward player


        # attack mode
        else:  # if player is within stop distance
            self.direction = 1 if distance_to_player > 0 else -1   # set direction toward player


        

