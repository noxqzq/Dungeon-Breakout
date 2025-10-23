import pygame
import math
from sys import exit
from PIL import Image
import random

pygame.init()
WIDTH = 2048
HEIGHT = 2048
PLAYER_START_X = 350
PLAYER_START_Y = 350
PLAYER_SPEED = 12
FPS = 60
IMAGE_SIZE = 64
JESUS_DIALOGUE_DISTANCE = 64
TORCH_FIRE_RADIUS = 300
PLAYER_FIRE_RADIUS = 500
DROP_RADIUS_HALF = 150
PLAYER_ATTACK_COOLDOWN = 800
HIT_FLASH_DURATION = 300
MOB_MAX_HP = 20
MOB_DAMAGE = 4
MOB_ATTACK_COOLDOWN = 1000
GUARD_KILL_ZONE_WIDTH = 64
GUARD_KILL_ZONE_HEIGHT = 64
difficulty_hp = 300
screen = pygame.display.set_mode((0,0))
pygame.display.set_caption("Dungeon Breakout")
clock = pygame.time.Clock()
font = pygame.font.Font("Assets/ThaleahFat.ttf", 32)
medusa_damage_sounds = [pygame.mixer.Sound(f"Assets/medusa_damage{i}.wav") for i in range(5)]
attack_hit_sound = pygame.mixer.Sound("Assets/attack_hit.wav")
attack_miss_sound = pygame.mixer.Sound("Assets/attack_miss.wav")
key_drop_sound = pygame.mixer.Sound("Assets/key_drop.wav")
mob5_damaged_sound = pygame.mixer.Sound("Assets/mob5_damaged.wav")
mob_damage_sound = pygame.mixer.Sound("Assets/mob_damage.wav")
mob4_damaged_sound = pygame.mixer.Sound("Assets/mob4_damaged.wav")
mob7_damaged_sound = pygame.mixer.Sound("Assets/mob7_damaged.wav")
water_droplet_sound = pygame.mixer.Sound("Assets/water_droplet.wav")
door_open_sound = pygame.mixer.Sound("Assets/door_open.wav")
chest_open_sound = pygame.mixer.Sound("Assets/chest_open.wav")
toilet_flush_sound = pygame.mixer.Sound("Assets/toilet_flush.wav")
background_music = "Assets/lvl1_bg_music.mp3"
battle_music = "Assets/battle_music.mp3"
lvl3_bg_music = "Assets/lvl3_bg_music.mp3"
lvl3_battle_music = "Assets/lvl3_battlemusic.mp3"
in_battle_music = False
water_droplet_timer = random.randint(5000, 8000)
for s in [mob5_damaged_sound, mob_damage_sound, mob4_damaged_sound, mob7_damaged_sound]:
    s.set_volume(0.3)
for s in medusa_damage_sounds:
    s.set_volume(1.0)
light = pygame.image.load("Assets/circle.png").convert_alpha()
background_lvl1 = pygame.transform.scale(pygame.image.load("Assets/lvl1.png").convert_alpha(), (WIDTH, HEIGHT))
background_lvl2 = pygame.transform.scale(pygame.image.load("Assets/lvl2.png").convert_alpha(), (WIDTH, HEIGHT))
background_lvl3 = pygame.transform.scale(pygame.image.load("Assets/lvl3.png").convert_alpha(), (WIDTH, HEIGHT))
player_base_image = pygame.image.load("Assets/char.png").convert_alpha()
player_image_right = pygame.transform.scale(player_base_image, (64, 64))
player_image_left = pygame.transform.flip(player_image_right, True, False)
player_dead_image = pygame.transform.scale(pygame.image.load("Assets/char_dead.png").convert_alpha(), (64, 64))
jesus_image = pygame.transform.scale(pygame.image.load("Assets/Jesus.png").convert_alpha(), (IMAGE_SIZE, IMAGE_SIZE))
chest_closed_image_lvl1 = pygame.transform.scale(pygame.image.load("Assets/chest_closed.png").convert_alpha(), (64, 64))
chest_open_image_lvl1 = pygame.transform.scale(pygame.image.load("Assets/chest_open.png").convert_alpha(), (64, 64))
chest_closed_image_lvl2 = pygame.transform.scale(pygame.image.load("Assets/lvl2_chest_closed.png").convert_alpha(), (64, 64))
chest_open_image_lvl2 = pygame.transform.scale(pygame.image.load("Assets/lvl2_chest_open.png").convert_alpha(), (64, 64))
chest_closed_image_lvl3 = pygame.transform.scale(pygame.image.load("Assets/lvl3_chest_closed.png").convert_alpha(), (64, 64))
chest_open_image_lvl3 = pygame.transform.scale(pygame.image.load("Assets/lvl3_chest_open.png").convert_alpha(), (64, 64))
torch_flame_images = [pygame.transform.scale(pygame.image.load(f"Assets/torch{i}.png").convert_alpha(), (32, 32)) for i in range(1, 6)]
KEY_IMG = pygame.image.load("Assets/key.png").convert_alpha()
lvl1mob1_img = pygame.transform.scale(pygame.image.load("Assets/lvl1mob1.png"), (128, 128))
lvl1mob2_img = pygame.transform.scale(pygame.image.load("Assets/lvl1mob2.png"), (128, 128))
lvl1mob3_img = pygame.transform.scale(pygame.image.load("Assets/lvl1mob3.png"), (128, 128))
mob4_img = pygame.transform.scale(pygame.image.load("Assets/mob4.png").convert_alpha(), (128, 128))
mob5_img = pygame.transform.scale(pygame.image.load("Assets/mob5.png").convert_alpha(), (128, 128))
mob6_img = pygame.transform.scale(pygame.image.load("Assets/mob6.png").convert_alpha(), (128, 128))
mob7_img = pygame.transform.scale(pygame.image.load("Assets/mob7.png").convert_alpha(), (128, 128))
mob8_img = pygame.transform.scale(pygame.image.load("Assets/mob8.png").convert_alpha(), (128, 128))
closed_door_images = {str(i): pygame.transform.scale(pygame.image.load(f"Assets/closed_door_{i}.png").convert_alpha(), (64, 64)) for i in range(1, 5)}
open_door_images = {str(i): pygame.transform.scale(pygame.image.load(f"Assets/open_door_{i}.png").convert_alpha(), (64, 64)) for i in range(1, 5)}
waterU_frames = [pygame.transform.scale(pygame.image.load("Assets/W1U.png").convert_alpha(), (128, 64)),
                 pygame.transform.scale(pygame.image.load("Assets/W2U.png").convert_alpha(), (128, 64)),
                 pygame.transform.scale(pygame.image.load("Assets/W3U.png").convert_alpha(), (128, 64))]
waterM_frames = [pygame.transform.scale(pygame.image.load("Assets/W1M.png").convert_alpha(), (128, 64)),
                 pygame.transform.scale(pygame.image.load("Assets/W2M.png").convert_alpha(), (128, 64)),
                 pygame.transform.scale(pygame.image.load("Assets/W3M.png").convert_alpha(), (128, 64))]
waterB_frames = [pygame.transform.scale(pygame.image.load("Assets/W1B.png").convert_alpha(), (128, 64)),
                 pygame.transform.scale(pygame.image.load("Assets/W2B.png").convert_alpha(), (128, 64)),
                 pygame.transform.scale(pygame.image.load("Assets/W3B.png").convert_alpha(), (128, 64))]
toilet_img = pygame.transform.scale(pygame.image.load("Assets/toilet.png").convert_alpha(), (64, 64))
decor_left_square = pygame.transform.scale(pygame.image.load("Assets/[.png").convert_alpha(), (64, 64))
decor_right_square = pygame.transform.scale(pygame.image.load("Assets/].png").convert_alpha(), (64, 64))
decor_left_curly = pygame.transform.scale(pygame.image.load("Assets/{.png").convert_alpha(), (64, 64))
decor_right_curly = pygame.transform.scale(pygame.image.load("Assets/}.png").convert_alpha(), (64, 64))
vignette_img = pygame.transform.scale(pygame.image.load("Assets/vignette.png").convert_alpha(), screen.get_size())
lvl3trees = pygame.transform.scale(pygame.image.load("Assets/lvl3trees.png").convert_alpha(), (2048, 2048))
arrow_image = pygame.image.load("Assets/arrow.png").convert_alpha()
def load_gif_frames(gif_path):
    frames = []
    pil_gif = Image.open(gif_path)
    try:
        while True:
            frame = pil_gif.copy()
            frame_rgba = frame.convert("RGBA")
            frame_data = frame_rgba.tobytes("raw", "RGBA")
            py_image = pygame.image.fromstring(frame_data, frame_rgba.size, "RGBA")
            frames.append(py_image)
            pil_gif.seek(pil_gif.tell() + 1)
    except EOFError:
        pass
    return frames
def scale_frames(frames, new_size):
    return [pygame.transform.scale(f, new_size) for f in frames]
raw_attack_frames = load_gif_frames("Assets/attack.gif")
scaled_attack_frames = scale_frames(raw_attack_frames, (96, 96))
attack_frames_right = scaled_attack_frames
attack_frames_left = [pygame.transform.flip(f, True, False) for f in scaled_attack_frames]
def tile_is_wall(px, py, level_map):
    if px < 0 or py < 0:
        return True
    col = px // 64
    row = py // 64
    if row < 0 or row >= len(level_map):
        return True
    if col < 0 or col >= len(level_map[0]):
        return True
    return level_map[row][col] == "#"
class Arrow(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.transform.scale(arrow_image, (64, 64))
        self.rect = self.image.get_rect(center=(x + 32, y + 32))
class ArrowTrigger(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.rect = pygame.Rect(x, y, 64, 64)
class FlashingArrow(pygame.sprite.Sprite):
    def __init__(self, position, duration=5000, blink_interval=500):
        super().__init__()
        self.image_full = pygame.transform.scale(arrow_image, (64, 64))
        self.image = self.image_full.copy()
        self.rect = self.image.get_rect(center=position)
        self.duration = duration
        self.blink_interval = blink_interval
        self.start_time = pygame.time.get_ticks()
        self.visible = True
    def update(self):
        now = pygame.time.get_ticks()
        elapsed = now - self.start_time
        if elapsed > self.duration:
            self.kill()
        self.visible = ((elapsed // self.blink_interval) % 2) == 0
    def draw(self, surface):
        if self.visible:
            surface.blit(self.image, self.rect)
arrow_trigger_group = pygame.sprite.Group()
arrow_group = pygame.sprite.Group()
arrow_flash_group = pygame.sprite.Group()
class Toilet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = toilet_img
        self.rect = self.image.get_rect(topleft=(x, y))
    def interact(self):
        toilet_flush_sound.play()
class PatrolGuard(pygame.sprite.Sprite):
    def __init__(self, patrol_path, initial_facing_left=False):
        super().__init__()
        self.patrol_path = patrol_path
        self.current_target_index = 0
        self.speed = 2
        self.image_right = pygame.transform.scale(pygame.image.load("Assets/guard.png").convert_alpha(), (64,64))
        self.image_left = pygame.transform.flip(self.image_right, True, False)
        self.image = self.image_left if initial_facing_left else self.image_right
        self.rect = self.image.get_rect(center=patrol_path[0])
        self.visibility_radius = 100
        self.kill_zone = pygame.Rect(0, 0, GUARD_KILL_ZONE_WIDTH, GUARD_KILL_ZONE_HEIGHT)
        self.update_kill_zone()
    def update_kill_zone(self):
        if self.image == self.image_left:
            self.kill_zone = pygame.Rect(self.rect.left - GUARD_KILL_ZONE_WIDTH, self.rect.top, GUARD_KILL_ZONE_WIDTH, GUARD_KILL_ZONE_HEIGHT)
        else:
            self.kill_zone = pygame.Rect(self.rect.right, self.rect.top, GUARD_KILL_ZONE_WIDTH, GUARD_KILL_ZONE_HEIGHT)
    def update(self):
        target_pos = pygame.math.Vector2(self.patrol_path[self.current_target_index])
        current_center = pygame.math.Vector2(self.rect.center)
        direction = target_pos - current_center
        if direction.length() != 0:
            direction = direction.normalize()
        move = direction * self.speed
        self.rect.centerx += move.x
        self.rect.centery += move.y
        if move.x < 0:
            self.image = self.image_left
        elif move.x > 0:
            self.image = self.image_right
        if pygame.math.Vector2(self.rect.center).distance_to(target_pos) < 5:
            self.current_target_index = (self.current_target_index + 1) % len(self.patrol_path)
        self.update_kill_zone()
        if player and player.alive():
            if player.hitbox.colliderect(self.kill_zone):
                player.hp = 0
                player.dead = True
class PortalTrigger(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h):
        super().__init__()
        self.rect = pygame.Rect(x, y, w, h)
class Portal(pygame.sprite.Sprite):
    def __init__(self, digit, pos):
        super().__init__()
        self.digit = digit
        self.initial_frames = scale_frames(load_gif_frames(f"Assets/{digit}.1.gif"), (64,64))
        self.loop_frames = scale_frames(load_gif_frames(f"Assets/{digit}.2.gif"), (64,64))
        self.state = "initial"
        self.animation_index = 0
        self.animation_speed = 0.2
        self.active = False
        self.image = self.initial_frames[0] if self.initial_frames else None
        self.rect = self.image.get_rect(topleft=pos) if self.image else pygame.Rect(pos, (64,64))
        self.hitbox = self.rect.copy()
    def update(self):
        if not self.active:
            return
        self.animation_index += self.animation_speed
        if self.state == "initial":
            if self.animation_index >= len(self.initial_frames):
                self.state = "loop"
                self.animation_index = 0
                frames = self.loop_frames
            else:
                frames = self.initial_frames
        else:
            frames = self.loop_frames
            if self.animation_index >= len(frames):
                self.animation_index = 0
        self.image = frames[int(self.animation_index)]
class Decoration(pygame.sprite.Sprite):
    def __init__(self, x, y, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))
class Layer:
    def __init__(self):
        self.sprites = pygame.sprite.Group()
    def add(self, *sprites):
        self.sprites.add(*sprites)
    def remove(self, sprite):
        self.sprites.remove(sprite)
    def draw(self, surface, offset=(0, 0)):
        for sprite in self.sprites:
            offset_pos = sprite.rect.topleft - offset
            surface.blit(sprite.image, offset_pos)
    def update(self, *args, **kwargs):
        self.sprites.update(*args, **kwargs)
class Weapon:
    def __init__(self, image_path):
        self.original_image = pygame.image.load(image_path).convert_alpha()
        self.image = None
        self.name = image_path
        self.damage = 0
        self.attack_animation_frames = None
        if self.name.lower() == "Assets/weapon4.png":
            self.attack_sound = pygame.mixer.Sound("weapon4_attack.wav")
        else:
            self.attack_sound = None
    def scale_to_fit(self, slot_size):
        if self.name.lower() == "Assets/weapon4.png":
            self.image = pygame.transform.scale(self.original_image, (72,72))
        else:
            self.image = pygame.transform.scale(self.original_image, slot_size)
class InventorySlot:
    def __init__(self, pos, size):
        self.image = pygame.Surface(size, pygame.SRCALPHA)
        self.image.fill((200, 200, 200, 255))
        self.rect = self.image.get_rect(topleft=pos)
        self.item = None
    def add_item(self, weapon):
        self.item = weapon
        self.item.scale_to_fit(self.rect.size)
    def remove_item(self):
        tmp = self.item
        self.item = None
        return tmp
    def render(self, display):
        display.blit(self.image, self.rect)
        if self.item and self.item.image:
            r = self.item.image.get_rect(center=self.rect.center)
            display.blit(self.item.image, r)
class Inventory:
    def __init__(self, screen_size=(HEIGHT, WIDTH), slot_size=(64, 64), slot_count=6):
        self.slot_size = slot_size
        self.slot_count = slot_count
        self.screen_size = screen_size
        self.total_width = self.slot_count * (self.slot_size[0] + 10) - 10
        self.total_height = self.slot_size[1] + 40
        self.pos = (765, 970)
        self.border_offset = 10
        self.slots = [InventorySlot((self.pos[0] + i * (slot_size[0] + 10), self.pos[1] + 40), slot_size) for i in range(slot_count)]
        self.font = pygame.font.Font("Assets/ThaleahFat.ttf", 36)
    def pick_up(self, weapon):
        for s in self.slots:
            if s.item is None:
                s.add_item(weapon)
                return True
        return False
    def render(self, surf):
        t = self.font.render("Assets/INVENTORY", True, "white")
        tr = t.get_rect(center=(self.pos[0] + (self.total_width + self.border_offset * 2) // 2, self.pos[1] + 10))
        surf.blit(t, tr)
        pygame.draw.rect(surf, (255,255,255), (self.pos[0] - self.border_offset, self.pos[1] + 30, self.total_width + self.border_offset * 2, self.total_height), 2)
        for i, slot in enumerate(self.slots):
            slot.render(surf)
            if i == player.active_slot_index:
                border_surf = pygame.Surface((slot.rect.width, slot.rect.height), pygame.SRCALPHA)
                pygame.draw.rect(border_surf, (255, 255, 0), border_surf.get_rect(), 3)
                surf.blit(border_surf, slot.rect.topleft)
class DroppedItem(pygame.sprite.Sprite):
    def __init__(self, weapon, x, y):
        super().__init__()
        self.weapon = weapon
        self.image = pygame.transform.scale(weapon.original_image, (48, 48))
        self.rect = self.image.get_rect(center=(x, y))
    def update(self, walls=None, t_tiles=None, collision_group=None, inv=None):
        pass
class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, image_surface, can_drop_key=False, max_hp=MOB_MAX_HP, damage=MOB_DAMAGE, attack_cooldown=MOB_ATTACK_COOLDOWN):
        super().__init__()
        self.image_left = image_surface.copy()
        self.image_right = pygame.transform.flip(self.image_left, True, False)
        self.image = self.image_left
        self.facing_left = True
        self.rect = self.image.get_rect(topleft=(x, y))
        self.old_rect = self.rect.copy()
        self.max_hp = max_hp
        self.hp = max_hp
        self.damage = damage
        self.attack_cooldown = attack_cooldown
        self.speed = 1
        self.last_attack_time = 0
        self.is_hit = False
        self.hit_flash_start = 0
        self.aggro_radius = 500
        self.hitbox = self.rect.inflate(8, 20)
        self.can_drop_key = can_drop_key
        self.key_dropped = False
        self.enemy_type = None
    def update(self, walls=None, t_tiles=None, collision_group=None, inv=None):
        if walls is None: walls = []
        if t_tiles is None: t_tiles = []
        if collision_group is None: collision_group = []
        if self.hp <= 0:
            if self.can_drop_key and not self.key_dropped:
                key_drop_sound.play()
                new_key = Weapon("key.png")
                dropped_key = DroppedItem(new_key, self.rect.centerx, self.rect.centery)
                dropped_items.add(dropped_key)
                layer_player.add(dropped_key)
                self.key_dropped = True
            self.kill()
            return
        self.old_rect = self.rect.copy()
        if player.alive():
            vec = pygame.math.Vector2(player.rect.center) - self.rect.center
            dist = vec.length()
            aggro = 100 if current_level == 3 else self.aggro_radius
            if dist < aggro and dist != 0:
                vec.normalize_ip()
                self.rect.x += vec.x * self.speed
                self.rect.y += vec.y * self.speed
                self.hitbox.center = self.rect.center
                if player.rect.centerx < self.rect.centerx:
                    self.facing_left = True
                    if not self.is_hit:
                        self.image = self.image_left
                else:
                    self.facing_left = False
                    if not self.is_hit:
                        self.image = self.image_right
        for w in walls:
            if self.rect.colliderect(w.rect):
                self.rect = self.old_rect.copy()
                self.hitbox.center = self.rect.center
                break
        for t in t_tiles:
            if self.rect.colliderect(t.hitbox):
                self.rect = self.old_rect.copy()
                self.hitbox.center = self.rect.center
                break
        if player.alive() and self.hitbox.colliderect(player.hitbox):
            now = pygame.time.get_ticks()
            if now - self.last_attack_time >= self.attack_cooldown:
                self.last_attack_time = now
                player.take_damage(self.damage)
        if self.is_hit:
            if pygame.time.get_ticks() - self.hit_flash_start > HIT_FLASH_DURATION:
                self.is_hit = False
                self.image = self.image_left if self.facing_left else self.image_right
    def draw_hp_bar(self, surf, offset):
        pos = self.rect.topleft - offset
        bx, by = pos[0] + 20, pos[1] + 20
        bw, bh = 80, 10
        pygame.draw.rect(surf, (200, 0, 0), (bx, by, bw, bh))
        ratio = max(0, self.hp / self.max_hp)
        green_w = int(bw * ratio)
        pygame.draw.rect(surf, (0, 200, 0), (bx, by, green_w, bh))
    def take_damage(self, amt):
        self.hp -= amt
        self.is_hit = True
        self.hit_flash_start = pygame.time.get_ticks()
        tinted = self.image_left.copy() if self.facing_left else self.image_right.copy()
        arr = pygame.surfarray.pixels3d(tinted)
        arr[:, :, 1:] //= 2
        self.image = tinted
        if self.enemy_type == "mob5":
            mob5_damaged_sound.play()
        elif self.enemy_type in ["mob4", "mob6"]:
            mob4_damaged_sound.play()
        elif self.enemy_type == "mob7":
            mob7_damaged_sound.play()
        elif self.enemy_type in ["mob1", "mob2", "mob3"]:
            mob_damage_sound.play()
class Medusa(pygame.sprite.Sprite):
    def __init__(self, x, y, player_ref):
        super().__init__()
        self.player = player_ref
        self.attack_phase = 0
        self.attacking = False
        self.attack_start_time = 0
        self.attack_delay = 2000
        self.animations = {
            'attack1': self.load_sprites('medusa_attack1', 6),
            'attack2': self.load_sprites('medusa_attack2', 7),
            'death': self.load_sprites('medusa_death', 6),
            'hurt': self.load_sprites('medusa_hurt', 3),
            'idle': self.load_sprites('medusa_idle', 6),
            'move': self.load_sprites('medusa_move', 4)
        }
        for key in self.animations:
            self.animations[key] = [pygame.transform.flip(frame, True, False) for frame in self.animations[key]]
        self.current_animation = 'idle'
        self.animation_index = 0
        self.animation_speed = 0.15
        self.image = self.animations[self.current_animation][int(self.animation_index)]
        self.rect = self.image.get_rect(topleft=(x, y))
        self.old_rect = self.rect.copy()
        self.facing_left = False
        self.hp = 150
        self.max_hp = 150
        self.regen_rate = 1
        self.last_regen = pygame.time.get_ticks()
        self.speed = 1
        self.aggro_range = 450
        self.dead = False
        self.is_hurt = False
        self.hit_flash_start = 0
        self.hitbox = pygame.Rect(0, 0, 90, 90)
        self.hitbox.center = self.rect.center
        self.damage = 30
        self.last_attack_time = 0
    def load_sprites(self, base_name, count):
        frames = []
        for i in range(count):
            img_path = f"Assets/{base_name}_{i}.png"
            img = pygame.image.load(img_path).convert_alpha()
            img = pygame.transform.scale(img, (img.get_width() * 3, img.get_height() * 3))
            frames.append(img)
        return frames
    def update(self, walls=None, t_tiles=None, collision_group=None, inv=None):
        if walls is None: walls = []
        if t_tiles is None: t_tiles = []
        if collision_group is None: collision_group = []
        now = pygame.time.get_ticks()
        if now - self.last_regen >= 1000 and not self.dead:
            self.last_regen = now
            self.hp = min(self.hp + self.regen_rate, self.max_hp)
        if self.dead:
            self.current_animation = 'death'
            self.animate()
            return
        if self.is_hurt and self.current_animation not in ['attack1', 'attack2']:
            if self.current_animation != 'hurt':
                self.current_animation = 'hurt'
                self.animation_index = 0
            if self.animation_index < len(self.animations["hurt"]) - 1:
                self.animate()
                return
            else:
                self.is_hurt = False
                self.current_animation = 'idle'
        if self.player and self.player.alive():
            direction = pygame.math.Vector2(self.player.rect.center) - self.rect.center
            dist = direction.length()
        else:
            direction = pygame.math.Vector2(0, 0)
            dist = float('inf')
        if dist > 150:
            self.attacking = False
            self.attack_phase = 0
            self.current_animation = 'move'
            if dist > 0:
                if direction.length() != 0:
                    direction.normalize_ip()
                self.rect.x += direction.x * self.speed
                self.rect.y += direction.y * self.speed
                self.facing_left = (self.player.rect.centerx < self.rect.centerx)
            else:
                self.current_animation = 'idle'
        else:
            if self.attack_phase == 0:
                self.attack_phase = 1
                self.attacking = True
                self.attack_start_time = now
                self.animation_index = 0
                self.current_animation = "attack1"
                self.animation_speed = 0.15
                self.player.take_damage(20)
            elif self.attack_phase == 1:
                if self.animation_index >= len(self.animations["attack1"]) - 1:
                    self.attacking = False
            elif self.attack_phase == 2:
                if self.animation_index >= len(self.animations["attack2"]) - 1:
                    self.attacking = False
                    self.attack_phase = 0
            if not self.attacking:
                if self.attack_phase == 1:
                    self.attack_phase = 2
                    self.attacking = True
                    self.attack_start_time = now
                    self.animation_index = 0
                    self.current_animation = "attack2"
                    self.animation_speed = 0.15
                    self.player.take_damage(10)
                elif self.attack_phase == 0:
                    self.attack_phase = 1
                    self.attacking = True
                    self.attack_start_time = now
                    self.animation_index = 0
                    self.current_animation = "attack1"
                    self.animation_speed = 0.15
                    self.player.take_damage(20)
        self.hitbox.center = self.rect.center
        for w in walls:
            if self.hitbox.colliderect(w.rect):
                self.rect = self.old_rect.copy()
                self.hitbox.center = self.rect.center
                break
        for t in t_tiles:
            if self.hitbox.colliderect(t.hitbox):
                self.rect = self.old_rect.copy()
                self.hitbox.center = self.rect.center
                break
        self.animate()
        if self.player.alive() and self.hitbox.colliderect(self.player.hitbox):
            if now - self.last_attack_time >= 1000:
                self.last_attack_time = now
                self.player.take_damage(self.damage)
    def animate(self):
        self.animation_index += self.animation_speed
        frames_list = self.animations[self.current_animation]
        if self.current_animation == 'death':
            if self.animation_index >= len(frames_list):
                self.kill()
                return
        else:
            if self.current_animation in ["attack1", "attack2"]:
                if self.animation_index >= len(frames_list):
                    self.animation_index = len(frames_list) - 1
            else:
                if self.animation_index >= len(frames_list):
                    self.animation_index = 0
        frame_surf = frames_list[int(self.animation_index)]
        if self.facing_left:
            frame_surf = pygame.transform.flip(frame_surf, True, False)
        self.image = frame_surf
    def take_damage(self, dmg):
        if self.dead:
            return
        self.hp -= dmg
        self.is_hit = True
        self.hit_flash_start = pygame.time.get_ticks()
        tinted = self.image.copy()
        arr = pygame.surfarray.pixels3d(tinted)
        arr[:, :, 1:] //= 2
        self.image = tinted
        random.choice(medusa_damage_sounds).play()
        if self.hp <= 0:
            self.dead = True
            self.current_animation = 'death'
class DoorTile(pygame.sprite.Sprite):
    def __init__(self, idx, x, y):
        super().__init__()
        self.index_str = str(idx)
        self.image_closed = closed_door_images[self.index_str]
        self.image_open = open_door_images[self.index_str]
        self.image = self.image_closed
        self.passable = True
        self.is_open = False
        self.rect = self.image.get_rect(topleft=(x, y))
    def update(self, *args, **kwargs):
        pass
    def open_tile(self):
        self.is_open = True
        self.image = self.image_open
class Barrier(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((64, 64), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.passable = False
    def update(self, *args, **kwargs):
        if not (mob1.alive() or mob2.alive() or mob3.alive()):
            self.passable = True
        else:
            self.passable = False
class Jesus(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = jesus_image
        self.rect = self.image.get_rect(topleft=(x, y))
    def update(self, walls=None, t_tiles=None, collision_group=None, inv=None):
        pass
class Torch(pygame.sprite.Sprite):
    def __init__(self, p):
        super().__init__()
        self.player = p
        self.images = torch_flame_images
        self.index = 0
        self.frame_count = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect(center=self.player.rect.center)
    def update(self, walls=None, t_tiles=None, collision_group=None, inv=None):
        self.frame_count += 1
        if self.frame_count > 5:
            self.frame_count = 0
            self.index = (self.index + 1) % len(self.images)
            self.image = self.images[self.index]
        offx = -10 if self.player.facing_left else 10
        offy = 10
        self.rect.centerx = self.player.rect.centerx + offx
        self.rect.centery = self.player.rect.centery + offy
class TTile(pygame.sprite.Sprite):
    def __init__(self, x, y, w=64, h=64):
        super().__init__()
        self.image = pygame.Surface((w, h), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.hitbox = self.rect.inflate(0, 0)
    def update(self, *args, **kwargs):
        pass
class ChestClosedSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, image_surf):
        super().__init__()
        self.image = image_surf
        self.rect = self.image.get_rect(topleft=(x, y))
class ChestOpenSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, image_surf):
        super().__init__()
        self.image = image_surf
        self.rect = self.image.get_rect(topleft=(x, y))
    def update(self, *args, **kwargs):
        pass
class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((64, 64), pygame.SRCALPHA)
        self.image.fill((255, 255, 255, 0))
        self.rect = self.image.get_rect(topleft=(x, y))
    def update(self, *args, **kwargs):
        pass
class Escape(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.frames = scale_frames(load_gif_frames("Assets/sparkles.gif"), (64,64))
        self.animation_index = 0
        self.animation_speed = 0.2
        self.image = self.frames[int(self.animation_index)]
        self.rect = self.image.get_rect(topleft=(x, y))
    def update(self, *args, **kwargs):
        self.animation_index += self.animation_speed
        if self.animation_index >= len(self.frames):
            self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]
class BossTrigger(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((128, 64), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.passable = True
    def update(self, *args, **kwargs):
        pass
class WaterSegment(pygame.sprite.Sprite):
    def __init__(self, x, y, part_type='M'):
        super().__init__()
        if part_type == 'U':
            self.frames = waterU_frames
        elif part_type == 'B':
            self.frames = waterB_frames
        else:
            self.frames = waterM_frames
        self.index = 0
        self.frame_count = 0
        self.image = self.frames[self.index]
        self.rect = self.image.get_rect(topleft=(x, y))
    def update(self, *args, **kwargs):
        self.frame_count += 1
        if self.frame_count > 10:
            self.frame_count = 0
            self.index = (self.index + 1) % len(self.frames)
            self.image = self.frames[self.index]
class AttackAnimation(pygame.sprite.Sprite):
    def __init__(self, player):
        super().__init__()
        self.player = player
        active_weapon = inventory.slots[player.active_slot_index].item
        if active_weapon is not None and active_weapon.attack_animation_frames is not None:
            if player.facing_left:
                self.frames = [pygame.transform.flip(f, True, False) for f in active_weapon.attack_animation_frames]
            else:
                self.frames = active_weapon.attack_animation_frames
        elif active_weapon is not None:
            self.frames = attack_frames_left if player.facing_left else attack_frames_right
        else:
            self.frames = []
        self.frame_index = 0
        self.animation_cooldown = 60
        self.image = self.frames[self.frame_index] if self.frames else None
        self.offset_x = -30 if player.facing_left else 30
        self.offset_y = 0
        if self.image:
            self.rect = self.image.get_rect(center=(player.rect.centerx + self.offset_x, player.rect.centery + self.offset_y))
        else:
            self.rect = pygame.Rect(0,0,0,0)
        self.last_update = pygame.time.get_ticks()
    def update(self, *args, **kwargs):
        if not self.frames:
            self.kill()
            return
        self.rect.center = (self.player.rect.centerx + self.offset_x, self.player.rect.centery + self.offset_y)
        now = pygame.time.get_ticks()
        if now - self.last_update > self.animation_cooldown:
            self.last_update = now
            self.frame_index += 1
            if self.frame_index >= len(self.frames):
                self.kill()
            else:
                center = self.rect.center
                self.image = self.frames[self.frame_index]
                self.rect = self.image.get_rect(center=center)
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.original_right = player_image_right
        self.original_left = player_image_left
        self.image_right = self.original_right.copy()
        self.image_left = self.original_left.copy()
        self.image = self.image_right
        self.rect = self.image.get_rect(center=(PLAYER_START_X, PLAYER_START_Y))
        self.pos = pygame.math.Vector2(PLAYER_START_X, PLAYER_START_Y)
        self.hitbox = self.rect.inflate(8, 20)
        self.speed = PLAYER_SPEED
        self.facing_left = False
        self.velocity = pygame.math.Vector2(0, 0)
        self.hp = difficulty_hp
        self.max_hp = difficulty_hp
        self.last_attack_time = 0
        self.is_hit = False
        self.hit_flash_start = 0
        self.active_slot_index = 0
        self.hp_regen_timer = 0
        self.dead = False
        self.torch_spr = None
    def alive(self):
        return not self.dead
    def set_torch_sprite(self, t):
        self.torch_spr = t
    def adjust_speed(self):
        global level3_map, PLAYER_SPEED, current_level
        if current_level == 3:
            row = int(self.pos.y // 64)
            col = int(self.pos.x // 64)
            if row < len(level3_map) and col < len(level3_map[row]) and level3_map[row][col] == "Y":
                self.speed = PLAYER_SPEED * 0.7
            else:
                self.speed = PLAYER_SPEED
        else:
            self.speed = PLAYER_SPEED
    def update(self, walls=None, t_tiles=None, collision_group=None, inv=None):
        if self.dead:
            if self.torch_spr and self.torch_spr.alive():
                self.torch_spr.kill()
            return
        if walls is None: walls = []
        if t_tiles is None: t_tiles = []
        if collision_group is None: collision_group = []
        dt = clock.get_time()
        self.adjust_speed()
        self.user_input()
        self.move(walls, t_tiles, collision_group)
        if self.hp < self.max_hp:
            self.hp_regen_timer += dt
            if self.hp_regen_timer >= 1000:
                self.hp = min(self.hp + 15, self.max_hp)
                self.hp_regen_timer -= 1000
        if self.is_hit:
            if pygame.time.get_ticks() - self.hit_flash_start > HIT_FLASH_DURATION:
                self.is_hit = False
                self.image = self.image_left if self.facing_left else self.image_right
        if inv:
            hits = pygame.sprite.spritecollide(self, dropped_items, False)
            for it in hits:
                if inv.pick_up(it.weapon):
                    it.kill()
    def draw_healthbar(self, surface):
        bar_width = 500
        bar_height = 30
        bar_x = 731
        bar_y = 900
        pygame.draw.rect(surface, (155, 0, 0), (bar_x, bar_y, bar_width, bar_height))
        hp_ratio = self.hp / self.max_hp
        pygame.draw.rect(surface, (0, 155, 0), (bar_x, bar_y, int(bar_width * hp_ratio), bar_height))
        pygame.draw.rect(surface, (200, 200, 200), (bar_x, bar_y, bar_width, bar_height), 4)
    def user_input(self):
        vx, vy = 0, 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            vy = -self.speed
        if keys[pygame.K_s]:
            vy = self.speed
        if keys[pygame.K_a]:
            vx = -self.speed
            if not self.facing_left:
                self.facing_left = True
                self.image = self.image_left
        if keys[pygame.K_d]:
            vx = self.speed
            if self.facing_left:
                self.facing_left = False
                self.image = self.image_right
        if vx and vy:
            vx /= math.sqrt(2)
            vy /= math.sqrt(2)
        self.velocity.x = vx
        self.velocity.y = vy
        if keys[pygame.K_1]:
            self.active_slot_index = 0
        if keys[pygame.K_2]:
            self.active_slot_index = 1
        if keys[pygame.K_3]:
            self.active_slot_index = 2
        if keys[pygame.K_4]:
            self.active_slot_index = 3
        if keys[pygame.K_5]:
            self.active_slot_index = 4
        if keys[pygame.K_6]:
            self.active_slot_index = 5
        if keys[pygame.K_SPACE]:
            now = pygame.time.get_ticks()
            if now - self.last_attack_time >= PLAYER_ATTACK_COOLDOWN:
                self.last_attack_time = now
                self.attack()
    def get_active_weapon_damage(self):
        s = inventory.slots[self.active_slot_index]
        if not s.item:
            return 2
        n = s.item.name.lower()
        if "sword1" in n:
            return 1000
        elif "sword2" in n:
            return 10
        elif "weapon3" in n:
            return 35
        elif "weapon4" in n:
            return 80
        return 2
    def attack(self):
        dmg = self.get_active_weapon_damage()
        weapon_item = inventory.slots[self.active_slot_index].item
        if weapon_item is not None:
            if hasattr(weapon_item, "attack_sound") and weapon_item.attack_sound:
                weapon_item.attack_sound.play()
            attack_anim = AttackAnimation(self)
            layer_player.add(attack_anim)
        hits = pygame.sprite.spritecollide(self, mob_group, False)
        hit_any = False
        for m in hits:
            if hasattr(m, 'take_damage'):
                m.take_damage(dmg)
                hit_any = True
            if hasattr(m, 'damage') and m.hp > 0:
                self.take_damage(m.damage)
        if hit_any:
            attack_hit_sound.play()
        else:
            attack_miss_sound.play()
    def take_damage(self, amt):
        self.hp -= amt
        if self.hp <= 0:
            self.hp = 0
            self.dead = True
            self.image = player_dead_image
            return
        if not self.is_hit:
            self.is_hit = True
            self.hit_flash_start = pygame.time.get_ticks()
        self.image = self.image_left if self.facing_left else self.image_right
    def move(self, walls, t_tiles, collision_group):
        np = self.pos + self.velocity
        self.hitbox.center = np
        for w in walls:
            if self.hitbox.colliderect(w.rect):
                return
        for t in t_tiles:
            if self.hitbox.colliderect(t.hitbox):
                return
        for c in collision_group:
            if hasattr(c, 'passable') and c.passable:
                continue
            if self.hitbox.colliderect(c.rect):
                return
        for p in portal_group.sprites():
            if self.hitbox.colliderect(p.rect):
                return
        self.pos = np
        self.rect.center = self.pos
        self.hitbox.center = self.pos
class TitleScreen:
    def __init__(self):
        self.font = pygame.font.Font("Assets/ThaleahFat.ttf", 64)
        self.title_text = self.font.render("Dungeon Breakout", True, (255, 255, 255))
        self.title_rect = self.title_text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 3))
        self.start_font = pygame.font.Font("Assets/ThaleahFat.ttf", 32)
        self.diff_text = self.start_font.render("Select Difficulty", True, (255, 255, 255))
        self.diff_rect = self.diff_text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
        self.enter_text = self.start_font.render("Press Enter to Start", True, (255,255,255))
        self.enter_rect = self.enter_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 + 80))
        self.text_alpha = 255
        self.fade_out_step = 255 // FPS
        self.easy_button = pygame.Rect(screen.get_width()//2 - 220, screen.get_height()//2 + 100, 150, 50)
        self.medium_button = pygame.Rect(screen.get_width()//2 - 70, screen.get_height()//2 + 100, 150, 50)
        self.hard_button = pygame.Rect(screen.get_width()//2 + 80, screen.get_height()//2 + 100, 150, 50)
        self.easy_color = (0,255,0)
        self.medium_color = (255,255,0)
        self.hard_color = (255,0,0)
        self.selected_difficulty = None
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN and self.selected_difficulty is not None:
            return 'fade_out_text'
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if self.easy_button.collidepoint((mx, my)):
                self.selected_difficulty = 'easy'
            if self.medium_button.collidepoint((mx, my)):
                self.selected_difficulty = 'medium'
            if self.hard_button.collidepoint((mx, my)):
                self.selected_difficulty = 'hard'
    def render(self, surface):
        surface.fill((0, 0, 0))
        title = self.title_text.copy()
        diff = self.diff_text.copy()
        enter = self.enter_text.copy()
        title.set_alpha(self.text_alpha)
        diff.set_alpha(self.text_alpha)
        enter.set_alpha(self.text_alpha)
        surface.blit(title, self.title_rect)
        surface.blit(diff, self.diff_rect)
        surface.blit(enter, self.enter_rect)
        for button, color, label in [(self.easy_button, self.easy_color, "Easy"),
                                     (self.medium_button, self.medium_color, "Medium"),
                                     (self.hard_button, self.hard_color, "Hard")]:
            btn_surf = pygame.Surface((button.width, button.height), pygame.SRCALPHA)
            btn_surf.fill(color)
            btn_surf.set_alpha(self.text_alpha)
            surface.blit(btn_surf, button.topleft)
            text = self.start_font.render(label, True, (0,0,0))
            text.set_alpha(self.text_alpha)
            surface.blit(text, text.get_rect(center=button.center))
            if ((self.selected_difficulty == 'easy' and button == self.easy_button) or
                (self.selected_difficulty == 'medium' and button == self.medium_button) or
                (self.selected_difficulty == 'hard' and button == self.hard_button)):
                border_surf = pygame.Surface((button.width, button.height), pygame.SRCALPHA)
                pygame.draw.rect(border_surf, (255, 255, 255, self.text_alpha), border_surf.get_rect(), 3)
                surface.blit(border_surf, button.topleft)
    def fade_out_text(self):
        if self.text_alpha > 0:
            self.text_alpha -= self.fade_out_step
            if self.text_alpha < 0:
                self.text_alpha = 0
            return False
        else:
            return True
def fade_in_screen(surface, alpha_step=4, delay=16):
    overlay = pygame.Surface(surface.get_size())
    overlay.fill((0, 0, 0))
    alpha = 255
    while alpha > 0:
        alpha = max(alpha - alpha_step, 0)
        overlay.set_alpha(alpha)
        surface.blit(overlay, (0, 0))
        pygame.display.flip()
        pygame.time.delay(delay)
class Camera:
    def __init__(self):
        self.offset = pygame.math.Vector2()
        self.floor_rect = None
    def custom_draw(self):
        if not self.floor_rect:
            return
        layer_water.draw(screen, self.offset)
        floor_offset_pos = self.floor_rect.topleft - self.offset
        screen.blit(current_background, floor_offset_pos)
        layer_background.draw(screen, self.offset)
        if layer_guards is not None:
            layer_guards.draw(screen, self.offset)
        layer_player.draw(screen, self.offset)
        if current_level == 3 and layer_trees is not None:
            layer_trees.draw(screen, self.offset)
        layer_above_player.draw(screen, self.offset)
        for portal in portal_group.sprites():
            screen.blit(portal.image, portal.rect.topleft - self.offset)
def draw_guard_visibility():
    pass
def remove_key_from_inventory():
    for s in inventory.slots:
        if s.item and "Assets/key.png" in s.item.name.lower():
            s.remove_item()
            door_open_sound.play()
            return
def player_has_key_in_inventory():
    for s in inventory.slots:
        if s.item and "Assets/key.png" in s.item.name.lower():
            return True
    return False
def check_and_open_doors():
    if mob3.alive():
        return
    if not player_has_key_in_inventory():
        return
    for d in door_tiles:
        pv = pygame.math.Vector2(player.rect.center)
        dv = pygame.math.Vector2(d.rect.center)
        if pv.distance_to(dv) < 64:
            for dt in door_tiles:
                dt.open_tile()
            remove_key_from_inventory()
            return
def draw_fire_effect():
    fire_filter = pygame.Surface((screen.get_width(), screen.get_height()), pygame.SRCALPHA)
    fire_filter.fill((128, 128, 128, 60))
    for (tx, ty) in torch_positions:
        tc = pygame.math.Vector2(tx, ty) - camera.offset
        cx = tc.x - TORCH_FIRE_RADIUS
        cy = tc.y - TORCH_FIRE_RADIUS
        circ = pygame.transform.scale(light, (TORCH_FIRE_RADIUS * 2, TORCH_FIRE_RADIUS * 2))
        fire_filter.blit(circ, (cx, cy))
    px, py = player.rect.center
    px -= camera.offset.x
    py -= camera.offset.y
    px -= PLAYER_FIRE_RADIUS
    py -= PLAYER_FIRE_RADIUS
    circ = pygame.transform.scale(light, (PLAYER_FIRE_RADIUS * 2, PLAYER_FIRE_RADIUS * 2))
    fire_filter.blit(circ, (px, py))
    screen.blit(fire_filter, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)
def draw_dialogue_box(surf, txt):
    bw, bh = 1000, 80
    x = (surf.get_width() - bw) // 2
    y = 200
    pygame.draw.rect(surf, (0, 0, 0), (x, y, bw, bh))
    pygame.draw.rect(surf, (255, 255, 255), (x, y, bw, bh), 2)
    t_surf = font.render(txt, True, (255, 255, 255))
    t_rect = t_surf.get_rect(center=(x + bw // 2, y + bh // 2))
    surf.blit(t_surf, t_rect)
def draw_error_message(surf, txt):
    bw, bh = 600, 50
    x = (surf.get_width() - bw) // 2
    y = 300
    pygame.draw.rect(surf, (50, 0, 0), (x, y, bw, bh))
    pygame.draw.rect(surf, (255, 255, 255), (x, y, bw, bh), 2)
    t_surf = font.render(txt, True, (255, 255, 255))
    t_rect = t_surf.get_rect(center=(x + bw // 2, y + bh // 2))
    surf.blit(t_surf, t_rect)
def draw_dead_menu():
    dead_font = pygame.font.Font("Assets/ThaleahFat.ttf", 48)
    text = dead_font.render("You died...", True, (255, 255, 255))
    text_rect = text.get_rect(topleft=(10, 10))
    screen.blit(text, text_rect)
    retry_text = dead_font.render("Press Enter to Retry", True, (255, 255, 255))
    retry_rect = retry_text.get_rect(topleft=(10, text_rect.bottom + 10))
    screen.blit(retry_text, retry_rect)
def check_if_player_dead():
    return (player.dead or player.hp <= 0)
def draw_boss_hp_bar(surf, boss):
    if not boss or boss.dead:
        return
    if pygame.math.Vector2(player.rect.center).distance_to(boss.rect.center) > boss.aggro_range:
        return
    boss_bar_width = 800
    boss_bar_height = 30
    bar_x_ui = (surf.get_width() - boss_bar_width) // 2
    bar_y_ui = 50
    pygame.draw.rect(surf, (155, 0, 0), (bar_x_ui, bar_y_ui, boss_bar_width, boss_bar_height))
    ratio = max(0, boss.hp / boss.max_hp)
    green_w = int(boss_bar_width * ratio)
    pygame.draw.rect(surf, (0, 155, 0), (bar_x_ui, bar_y_ui, green_w, boss_bar_height))
    pygame.draw.rect(surf, (255, 255, 255), (bar_x_ui, bar_y_ui, boss_bar_width, boss_bar_height), 3)
    name_surf = font.render("Medusa", True, (255, 255, 255))
    name_rect = name_surf.get_rect(midtop=(bar_x_ui + boss_bar_width // 2, bar_y_ui + boss_bar_height + 10))
    surf.blit(name_surf, name_rect)
def get_item_description(item):
    if not item:
        return ""
    n = item.name.lower()
    if "key.png" in n:
        return "Key: Opens locked doors."
    elif "sword1" in n:
        return "Wooden Sword: Deals 5 damage."
    elif "sword2" in n:
        return "Steel Sword: Deals 10 damage."
    elif "weapon3" in n:
        return "Tungsten Sword: Deals 35 damage."
    elif "weapon4" in n:
        return "Amethyst Trident: Deals 80 damage."
    return "Unknown item."
def draw_item_description(surf, description, mx, my):
    if not description:
        return
    text_surf = desc_font.render(description, True, (255, 255, 255))
    text_rect = text_surf.get_rect(topleft=(mx + 15, my - text_surf.get_height() - 15))
    bg_rect = text_rect.inflate(20, 20)
    pygame.draw.rect(surf, (0, 0, 0), bg_rect)
    pygame.draw.rect(surf, (255, 255, 255), bg_rect, 2)
    surf.blit(text_surf, text_rect)
desc_font = pygame.font.Font("Assets/ThaleahFat.ttf", 22)
level1_map = [
    "################################",
    "#######################........#",
    "##........##..##...0T..........#",
    "##........##.......0...........#",
    "##........##J......0...........#",
    "##........##.......0T..........#",
    "####....######....#####........#",
    "####T..T######T..T#####........#",
    "####....######....#####........#",
    "####....######....#####........#",
    "####....######....#######BBBB###",
    "####....######....#######....###",
    "####....######....#######T..T###",
    "####T..T######T..T#######....###",
    "####...A..........#######....###",
    "####...A..........#######.12.###",
    "####...A..........########34####",
    "####...A..........#######....###",
    "########....#############.E..###",
    "########....#############....###",
    "########T..T#############....###",
    "###...##....####################",
    "###.C.##....####################",
    "###...##....####################",
    "###...T.....####################",
    "#...........####################",
    "#...........####################",
    "#.....T.....####################",
    "################################",
    "################################",
    "################################",
    "################################",
    "################################"
]
level2_map = [
    "################################",
    "################################",
    "################################",
    "###.....########..######...#####",
    "###.....####...................#",
    "###AAAAA####...................#",
    "###.......#....................#",
    "###............................#",
    "###............................#",
    "####...........................#",
    "###.....#####..## ####UU..UU####",
    "###...#####UU..UU#####WW..WW####",
    "###...#####WW..WW#####WW..WW####",
    "###.....###BB..BB#####WW..WW####",
    "###.....#####..#######WW..WW####",
    "###.....###......#####WW..WW####",
    "####....###......#####WW..WW####",
    "###.....##############WW..WW####",
    "###....###############WW[]WW####",
    "###.....################{}######",
    "###.....################..######",
    "###.....##########.E....MM...###",
    "###.....##########.............#",
    "###.....##########.............#",
    "###.....##########.............#",
    "###.....##########.............#",
    "###.....##########.............#",
    "###.....###..#####.............#",
    "###...........C.##.............#",
    "#...............##.............#",
    "#...............##.............#",
    "################################",
    "################################"
]
level3_map = [
    "################################",
    "################################",
    "#########76#####################",
    "#########89#######......########",
    "#######..EE..#####......##..S.##",
    "#######......#####......##....##",
    "#########HH#######......##....##",
    "#########YY#######......##....##",
    "#########YY#######......##....##",
    "#########YY#######......##....##",
    "#########YY#######......##FXXN##",
    "#########..#######......##....##",
    "##..........######......##....##",
    "##..........######......##....##",
    "##..........######......##....##",
    "##...#############LL######FXXN##",
    "##...############...######....##",
    "##....###########...######....##",
    "##..................#######...##",
    "##..................###.C.#...##",
    "##...##################.......##",
    "##...##################.......##",
    "##...#####################....##",
    "##...#####################....##",
    "##...#####################....##",
    "##............................##",
    "##............................##",
    "##########D.####################",
    "##########..####################",
    "################################"
]
layer_water = Layer()
layer_background = Layer()
layer_player = Layer()
layer_above_player = Layer()
layer_trees = None
portal_trigger_group = pygame.sprite.Group()
toilet_group = pygame.sprite.Group()
dropped_items = pygame.sprite.Group()
walls = pygame.sprite.Group()
jesus_group = pygame.sprite.Group()
chest_collision_group = pygame.sprite.Group()
t_tiles = pygame.sprite.Group()
torch_positions = []
chests = []
door_tiles = pygame.sprite.Group()
barrier_group = pygame.sprite.Group()
escape_group = pygame.sprite.Group()
boss_trigger_tiles = pygame.sprite.Group()
current_level = 1
current_background = background_lvl1
camera = Camera()
mob1, mob2, mob3 = None, None, None
medusa_boss = None
layer_guards = Layer()
guard_group = pygame.sprite.Group()
portal_group = pygame.sprite.Group()
portal_positions = []
portals_spawned = False
class TreeOverlay(pygame.sprite.Sprite):
    def __init__(self, image, pos=(0, 0)):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)
def build_level_from_map(level_map):
    global portal_positions
    walls.empty()
    jesus_group.empty()
    chest_collision_group.empty()
    t_tiles.empty()
    torch_positions.clear()
    chests.clear()
    door_tiles.empty()
    barrier_group.empty()
    escape_group.empty()
    layer_water.sprites.empty()
    boss_trigger_tiles.empty()
    portal_trigger_group.empty()
    toilet_group.empty()
    layer_guards.sprites.empty()
    guard_group.empty()
    portal_positions = []
    arrow_trigger_group.empty()
    portal_group.empty()
    for row_num, row in enumerate(level_map):
        col_num = 0
        while col_num < len(row):
            if row[col_num:col_num+2] == "HH":
                x = col_num * 64
                y = row_num * 64
                pt = PortalTrigger(x, y, 128, 64)
                portal_trigger_group.add(pt)
                col_num += 2
                continue
            if row[col_num] in "6789":
                x = col_num * 64
                y = row_num * 64
                portal_positions.append((row[col_num], x, y))
            x = col_num * 64
            y = row_num * 64
            tile = row[col_num]
            if tile == "#":
                w = Wall(x, y)
                walls.add(w)
                layer_background.add(w)
            elif tile == "J":
                j = Jesus(x, y)
                jesus_group.add(j)
                layer_player.add(j)
            elif tile == "T":
                t_tile = TTile(x, y)
                t_tiles.add(t_tile)
                layer_background.add(t_tile)
                torch_positions.append((x + 32, y + 32))
            elif tile == "C":
                if current_level == 1:
                    c_img_closed = chest_closed_image_lvl1
                elif current_level == 2:
                    c_img_closed = chest_closed_image_lvl2
                elif current_level == 3:
                    c_img_closed = chest_closed_image_lvl3
                c_sprite = ChestClosedSprite(x, y, c_img_closed)
                layer_background.add(c_sprite)
                chest_collision_group.add(c_sprite)
                chests.append({"pos": (x, y), "opened": False, "sprite": c_sprite})
            elif tile in "1234":
                d = DoorTile(tile, x, y)
                door_tiles.add(d)
                chest_collision_group.add(d)
                if tile in ("1", "2"):
                    layer_above_player.add(d)
                else:
                    layer_background.add(d)
            elif current_level == 2 and tile in "[{]}":
                if tile == "[":
                    decor = Decoration(x, y, decor_left_square)
                elif tile == "]":
                    decor = Decoration(x, y, decor_right_square)
                elif tile == "{":
                    decor = Decoration(x, y, decor_left_curly)
                elif tile == "}":
                    decor = Decoration(x, y, decor_right_curly)
                layer_above_player.add(decor)
            elif tile == "B":
                b = Barrier(x, y)
                barrier_group.add(b)
                chest_collision_group.add(b)
                layer_background.add(b)
            elif tile == "E":
                e = Escape(x, y)
                escape_group.add(e)
                layer_player.add(e)
            elif tile == "D":
                t_sprite = Toilet(x, y)
                toilet_group.add(t_sprite)
                layer_background.add(t_sprite)
            elif tile == "S":
                if current_level == 3:
                    player.pos = pygame.math.Vector2(x + 32, y + 32)
                    player.rect.center = player.pos
                    player.hitbox.center = player.pos
            elif tile == "A":
                at = ArrowTrigger(x, y)
                arrow_trigger_group.add(at)
            if current_level == 3 and row[col_num] == 'F':
                if col_num + 3 < len(row) and row[col_num:col_num+4] == "FXXN":
                    patrol_path = []
                    for j in range(col_num, col_num+4):
                        pos = (j*64 + 32, row_num*64 + 32)
                        patrol_path.append(pos)
                    guard = PatrolGuard(patrol_path, initial_facing_left=True)
                    layer_guards.add(guard)
                    guard_group.add(guard)
                    col_num += 4
                    continue
            if current_level == 2 and col_num < len(row) - 1:
                two_chars = row[col_num:col_num+2]
                if two_chars == "UU":
                    wseg = WaterSegment(x, y, part_type='U')
                    layer_water.add(wseg)
                    water_block = TTile(x, y, 128, 64)
                    t_tiles.add(water_block)
                    layer_background.add(water_block)
                    col_num += 2
                    continue
                elif two_chars == "WW":
                    wseg = WaterSegment(x, y, part_type='M')
                    layer_water.add(wseg)
                    water_block = TTile(x, y, 128, 64)
                    t_tiles.add(water_block)
                    layer_background.add(water_block)
                    col_num += 2
                    continue
                elif two_chars == "BB":
                    wseg = WaterSegment(x, y, part_type='B')
                    layer_water.add(wseg)
                    water_block = TTile(x, y, 128, 64)
                    t_tiles.add(water_block)
                    layer_background.add(water_block)
                    col_num += 2
                    continue
                elif two_chars == "MM":
                    mm = BossTrigger(x, y)
                    boss_trigger_tiles.add(mm)
                    col_num += 2
                    continue
            col_num += 1
    if portal_positions:
        for digit, x, y in portal_positions:
            p = Portal(digit, (x, y))
            portal_group.add(p)
def check_portal_triggers():
    for trigger in portal_trigger_group.copy():
        if player.hitbox.colliderect(trigger.rect):
            for portal in portal_group.sprites():
                portal.active = True
            portal_trigger_group.remove(trigger)
def handle_level3_music():
    global in_battle_music
    row = int(player.pos.y // 64)
    col = int(player.pos.x // 64)
    if row == 15 and level3_map[row][col:col+2] == "LL":
        if not in_battle_music:
            in_battle_music = True
            pygame.mixer.music.stop()
            pygame.mixer.music.load(lvl3_battle_music)
            pygame.mixer.music.play(-1)
    else:
        if in_battle_music and len(mob_group.sprites()) == 0:
            in_battle_music = False
            pygame.mixer.music.stop()
            pygame.mixer.music.load(lvl3_bg_music)
            pygame.mixer.music.play(-1)
def open_chest(chest_info):
    cx, cy = chest_info["pos"]
    if "sprite" in chest_info and chest_info["sprite"]:
        chest_info["sprite"].kill()
    if current_level == 1:
        co_img = chest_open_image_lvl1
        w2 = Weapon("Assets/sword2.png")
        dd = DroppedItem(w2, cx + 32, cy + 64 + 32)
    elif current_level == 2:
        co_img = chest_open_image_lvl2
        w3 = Weapon("Assets/weapon3.png")
        dd = DroppedItem(w3, cx + 32, cy + 64 + 32)
    elif current_level == 3:
        co_img = chest_open_image_lvl3
        w4 = Weapon("Assets/weapon4.png")
        w4.damage = 80
        w4.attack_animation_frames = scale_frames(load_gif_frames("Assets/weapon4_attack.gif"), (128,128))
        dd = DroppedItem(w4, cx + 32, cy + 64 + 32)
    co = ChestOpenSprite(cx, cy, co_img)
    layer_player.add(co)
    chest_collision_group.add(co)
    chest_info["opened"] = True
    chest_open_sound.play()
    dropped_items.add(dd)
    layer_player.add(dd)
def initialize_level1():
    global layer_water, layer_background, layer_player, layer_above_player, dropped_items, mob_group, walls, jesus_group, chest_collision_group, t_tiles, torch_positions, chests, door_tiles, barrier_group, escape_group, boss_trigger_tiles, player, inventory, camera, mob1, mob2, mob3, current_background, current_level, medusa_boss, in_battle_music
    current_level = 1
    medusa_boss = None
    current_background = background_lvl1
    layer_water = Layer()
    layer_background = Layer()
    layer_player = Layer()
    layer_above_player = Layer()
    dropped_items = pygame.sprite.Group()
    mob_group = pygame.sprite.Group()
    walls = pygame.sprite.Group()
    jesus_group = pygame.sprite.Group()
    chest_collision_group = pygame.sprite.Group()
    t_tiles = pygame.sprite.Group()
    door_tiles = pygame.sprite.Group()
    barrier_group = pygame.sprite.Group()
    escape_group = pygame.sprite.Group()
    boss_trigger_tiles = pygame.sprite.Group()
    inventory = Inventory()
    camera = Camera()
    new_player = Player()
    new_player.hp = difficulty_hp
    new_player.max_hp = difficulty_hp
    new_player.pos = pygame.math.Vector2(PLAYER_START_X, PLAYER_START_Y)
    new_player.rect.center = (PLAYER_START_X, PLAYER_START_Y)
    new_player.hitbox.center = (PLAYER_START_X, PLAYER_START_Y)
    player = new_player
    player_init_sword = Weapon("Assets/sword1.png")
    inventory.slots[0].add_item(player_init_sword)
    torch_spr = Torch(player)
    player.set_torch_sprite(torch_spr)
    layer_player.add(player, torch_spr)
    mob1_ = Enemy(1600, 200, lvl1mob1_img, can_drop_key=False, max_hp=20, damage=4, attack_cooldown=1000)
    mob1_.enemy_type = "mob1"
    mob2_ = Enemy(1700, 350, lvl1mob2_img, can_drop_key=False, max_hp=20, damage=4, attack_cooldown=1000)
    mob2_.enemy_type = "mob2"
    mob3_ = Enemy(1800, 500, lvl1mob3_img, can_drop_key=True, max_hp=20, damage=4, attack_cooldown=1000)
    mob3_.enemy_type = "mob3"
    mob1, mob2, mob3 = mob1_, mob2_, mob3_
    mob_group.add(mob1, mob2, mob3)
    layer_player.add(mob1, mob2, mob3)
    build_level_from_map(level1_map)
    camera.floor_rect = pygame.Rect(0, 0, WIDTH, HEIGHT)
    pygame.mixer.music.load(background_music)
    pygame.mixer.music.play(-1)
    in_battle_music = False
def initialize_level2():
    global layer_water, layer_background, layer_player, layer_above_player, dropped_items, mob_group, walls, jesus_group, chest_collision_group, t_tiles, door_tiles, barrier_group, escape_group, boss_trigger_tiles, current_background, current_level, player, camera, medusa_boss, inventory
    current_level = 2
    current_background = background_lvl2
    layer_water = Layer()
    layer_background = Layer()
    layer_player = Layer()
    layer_above_player = Layer()
    dropped_items = pygame.sprite.Group()
    mob_group = pygame.sprite.Group()
    walls = pygame.sprite.Group()
    jesus_group = pygame.sprite.Group()
    chest_collision_group = pygame.sprite.Group()
    t_tiles = pygame.sprite.Group()
    door_tiles = pygame.sprite.Group()
    barrier_group = pygame.sprite.Group()
    escape_group = pygame.sprite.Group()
    boss_trigger_tiles = pygame.sprite.Group()
    camera = Camera()
    player.pos = pygame.math.Vector2(350, 350)
    player.rect.center = (350, 350)
    player.hitbox.center = (350, 350)
    player.dead = False
    player.hp = difficulty_hp
    player.max_hp = difficulty_hp
    torch_spr = Torch(player)
    player.set_torch_sprite(torch_spr)
    layer_player.add(player, torch_spr)
    build_level_from_map(level2_map)
    camera.floor_rect = pygame.Rect(0, 0, WIDTH, HEIGHT)
    mob5 = Enemy(1650, 350, mob5_img, max_hp=120, damage=25, attack_cooldown=2000)
    mob5.enemy_type = "mob5"
    mob_group.add(mob5)
    layer_player.add(mob5)
    mob_specs = [(mob4_img, 60, 10, 1000), (mob6_img, 20, 10, 1000), (mob7_img, 40, 10, 1000)]
    all_positions = [(360, 1000), (260, 1333), (360, 1470), (420, 1800), (1000, 330), (1000, 450), (1370, 370), (1370, 470), (1650, 300), (1600, 500), (1800, 300), (1850, 500), (1230, 1500)]
    others_positions = [pos for pos in all_positions if pos != (1650,350)]
    for i, (mx, my) in enumerate(others_positions):
        img, hp, dmg, cd = mob_specs[i % 3]
        mm = Enemy(mx, my, img, max_hp=hp, damage=dmg, attack_cooldown=cd)
        if i % 3 == 0:
            mm.enemy_type = "mob4"
        elif i % 3 == 1:
            mm.enemy_type = "mob6"
        elif i % 3 == 2:
            mm.enemy_type = "mob7"
        mob_group.add(mm)
        layer_player.add(mm)
    medusa_boss_obj = Medusa(1500, 1600, player)
    mob_group.add(medusa_boss_obj)
    layer_player.add(medusa_boss_obj)
    medusa_boss = medusa_boss_obj
    pygame.mixer.music.load("Assets/lvl2_music.wav")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)
def initialize_level3():
    global layer_water, layer_background, layer_player, layer_above_player, layer_trees, dropped_items, mob_group, walls, jesus_group, chest_collision_group, t_tiles, door_tiles, barrier_group, escape_group, boss_trigger_tiles, current_background, current_level, player, camera, medusa_boss, inventory, layer_guards, guard_group, in_battle_music
    current_level = 3
    current_background = background_lvl3
    layer_water = Layer()
    layer_background = Layer()
    layer_player = Layer()
    layer_above_player = Layer()
    layer_trees = Layer()
    dropped_items = pygame.sprite.Group()
    mob_group = pygame.sprite.Group()
    walls = pygame.sprite.Group()
    jesus_group = pygame.sprite.Group()
    chest_collision_group = pygame.sprite.Group()
    t_tiles = pygame.sprite.Group()
    door_tiles = pygame.sprite.Group()
    barrier_group = pygame.sprite.Group()
    escape_group = pygame.sprite.Group()
    boss_trigger_tiles = pygame.sprite.Group()
    camera = Camera()
    player.dead = False
    player.hp = difficulty_hp
    player.max_hp = difficulty_hp
    torch_spr = Torch(player)
    player.set_torch_sprite(torch_spr)
    layer_player.add(player, torch_spr)
    build_level_from_map(level3_map)
    tree_overlay_sprite = TreeOverlay(lvl3trees, pos=(0, 0))
    layer_trees = Layer()
    layer_trees.add(tree_overlay_sprite)
    camera.floor_rect = pygame.Rect(0, 0, WIDTH, HEIGHT)
    mob8_a = Enemy(1272, 410, mob8_img, max_hp=160, damage=30, attack_cooldown=1000)
    mob8_a.enemy_type = "mob8"
    mob8_a.aggro_radius = 800
    mob8_b = Enemy(1396, 562, mob8_img, max_hp=160, damage=30, attack_cooldown=1000)
    mob8_b.enemy_type = "mob8"
    mob8_b.aggro_radius = 800
    mob8_c = Enemy(1288, 732, mob8_img, max_hp=160, damage=30, attack_cooldown=1000)
    mob8_c.enemy_type = "mob8"
    mob8_c.aggro_radius = 800
    mob_group.add(mob8_a, mob8_b, mob8_c)
    layer_player.add(mob8_a, mob8_b, mob8_c)
    pygame.mixer.music.load(lvl3_bg_music)
    pygame.mixer.music.play(-1)
    in_battle_music = False
initialize_level1()
title_screen = TitleScreen()
current_state = 'title'
fade_in_progress = False
dragging_item = None
drag_offset = (0, 0)
dragged_slot = None
error_message = None
msg_timer = 0
waiting_for_escape_confirm = False
boss_triggered = False
end_screen_start_time = None
while True:
    dt = clock.tick(FPS)
    show_dialogue = False
    if current_level == 2:
        water_droplet_timer -= dt
        if water_droplet_timer <= 0:
            water_droplet_sound.play()
            water_droplet_timer = random.randint(5000, 8000)
    if error_message and pygame.time.get_ticks() - msg_timer > 2000:
        error_message = None
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if current_state == 'title':
            new_state = title_screen.handle_event(event)
            if new_state == 'fade_out_text':
                if title_screen.selected_difficulty == 'easy':
                    difficulty_hp = 300
                elif title_screen.selected_difficulty == 'medium':
                    difficulty_hp = 200
                elif title_screen.selected_difficulty == 'hard':
                    difficulty_hp = 100
                current_state = 'fade_out_text'
        elif current_state == 'fade_out_text':
            pass
        elif current_state == 'fade_in_screen':
            pass
        elif current_state == 'playing':
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                for slot in inventory.slots:
                    if slot.rect.collidepoint(mouse_pos) and slot.item:
                        dragging_item = slot.remove_item()
                        dragged_slot = slot
                        drag_offset = (mouse_pos[0] - slot.rect.x, mouse_pos[1] - slot.rect.y)
                        break
            elif event.type == pygame.MOUSEBUTTONUP:
                if dragging_item:
                    mouse_pos = pygame.mouse.get_pos()
                    released_in_slot = False
                    for slot in inventory.slots:
                        if slot.rect.collidepoint(mouse_pos):
                            if slot.item is None:
                                slot.add_item(dragging_item)
                            else:
                                if slot == dragged_slot:
                                    slot.add_item(dragging_item)
                                else:
                                    temp = slot.remove_item()
                                    slot.add_item(dragging_item)
                                    dragged_slot.add_item(temp)
                            released_in_slot = True
                            break
                    if not released_in_slot:
                        inv_rect = pygame.Rect(inventory.pos[0] - inventory.border_offset, inventory.pos[1] + 30, inventory.total_width + inventory.border_offset * 2, inventory.total_height)
                        if not inv_rect.collidepoint(mouse_pos):
                            dx = mouse_pos[0] + camera.offset.x
                            dy = mouse_pos[1] + camera.offset.y
                            distx = abs(dx - player.pos.x)
                            disty = abs(dy - player.pos.y)
                            if distx <= DROP_RADIUS_HALF and disty <= DROP_RADIUS_HALF:
                                this_map = level1_map if current_level == 1 else level2_map
                                if tile_is_wall(int(dx), int(dy), this_map):
                                    error_message = "You can't drop onto a wall"
                                    msg_timer = pygame.time.get_ticks()
                                    dragged_slot.add_item(dragging_item)
                                else:
                                    nd = DroppedItem(dragging_item, dx, dy)
                                    dropped_items.add(nd)
                                    layer_player.add(nd)
                            else:
                                error_message = "You can't drop that far away."
                                msg_timer = pygame.time.get_ticks()
                                dragged_slot.add_item(dragging_item)
                        else:
                            dragged_slot.add_item(dragging_item)
                    dragging_item = None
                    dragged_slot = None
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                for toilet in toilet_group:
                    if player.hitbox.colliderect(toilet.rect):
                        toilet.interact()
                if waiting_for_escape_confirm:
                    if current_level == 2 and medusa_boss is not None and not medusa_boss.dead:
                        error_message = "You have not killed Medusa yet."
                        msg_timer = pygame.time.get_ticks()
                    else:
                        if current_level == 3:
                            current_state = "end_screen"
                            end_screen_start_time = pygame.time.get_ticks()
                        else:
                            current_state = "level_transition"
        elif current_state == 'dead_menu':
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                initialize_level1()
                title_screen = TitleScreen()
                current_state = 'title'
        elif current_state == 'level_transition':
            pass
    for trigger in portal_trigger_group.copy():
        if player.hitbox.colliderect(trigger.rect):
            for portal in portal_group.sprites():
                portal.active = True
            portal_trigger_group.remove(trigger)
    for trigger in arrow_trigger_group.copy():
        if player.hitbox.colliderect(trigger.rect):
            if current_level in [1, 2]:
                flashing_arrow = FlashingArrow((981, 800), duration=5000, blink_interval=500)
                arrow_flash_group.add(flashing_arrow)
            else:
                arrow = Arrow(trigger.rect.x, trigger.rect.y)
                arrow_group.add(arrow)
            arrow_trigger_group.remove(trigger)
    if current_state == 'title':
        title_screen.render(screen)
    elif current_state == 'fade_out_text':
        done = title_screen.fade_out_text()
        title_screen.render(screen)
        if done:
            screen.fill((0,0,0))
            pygame.display.flip()
            pygame.time.delay(1000)
            fade_in_progress = True
            current_state = 'fade_in_screen'
    elif current_state == 'fade_in_screen':
        if fade_in_progress:
            fade_in_screen(screen, alpha_step=255 // FPS, delay=1000 // FPS)
            fade_in_progress = False
            current_state = 'playing'
    elif current_state == 'playing':
        portal_group.update()
        layer_player.update(walls, t_tiles, chest_collision_group, inventory)
        for mob in mob_group:
            mob.update(walls, t_tiles, chest_collision_group, inventory)
        barrier_group.update()
        layer_water.update()
        layer_above_player.update()
        if current_level == 3:
            layer_guards.update()
        boss_hits = pygame.sprite.spritecollide(player, boss_trigger_tiles, False)
        if boss_hits:
            boss_triggered = True
        camera.offset.x = player.rect.centerx - WIDTH // 2 + 50
        camera.offset.y = player.rect.centery - HEIGHT // 2 + 450
        if current_level == 1:
            row = int(player.pos.y // 64)
            col = int(player.pos.x // 64)
            if row < len(level1_map) and col < len(level1_map[row]):
                if level1_map[row][col] == "0" and len(mob_group.sprites()) > 0:
                    if not in_battle_music:
                        in_battle_music = True
                        pygame.mixer.music.stop()
                        pygame.mixer.music.load(battle_music)
                        pygame.mixer.music.play(-1)
                elif in_battle_music and len(mob_group.sprites()) == 0:
                    in_battle_music = False
                    pygame.mixer.music.stop()
                    pygame.mixer.music.load(background_music)
                    pygame.mixer.music.play(-1)
        if current_level == 3:
            handle_level3_music()
        if check_if_player_dead():
            current_state = 'dead_menu'
        for j in jesus_group:
            if pygame.math.Vector2(player.hitbox.center).distance_to(j.rect.center) < JESUS_DIALOGUE_DISTANCE:
                show_dialogue = True
                break
        for c_info in chests:
            if not c_info["opened"]:
                cx, cy = c_info["pos"]
                cvec = pygame.math.Vector2(cx + 32, cy + 32)
                if pygame.math.Vector2(player.hitbox.center).distance_to(cvec) < 100:
                    open_chest(c_info)
        if current_level == 1:
            check_and_open_doors()
        waiting_for_escape_confirm = False
        for esc in escape_group:
            if pygame.math.Vector2(player.hitbox.center).distance_to(esc.rect.center) < 64:
                waiting_for_escape_confirm = True
                break
        screen.fill((0, 0, 0))
        camera.custom_draw()
        if current_level == 3:
            draw_guard_visibility()
        draw_boss_hp_bar(screen, medusa_boss)
        for mob in mob_group:
            if isinstance(mob, Enemy) and mob != medusa_boss:
                mob.draw_hp_bar(screen, camera.offset)
        screen.blit(vignette_img, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        draw_fire_effect()
        inventory.render(screen)
        player.draw_healthbar(screen)
        for arrow in arrow_group:
            screen.blit(arrow.image, arrow.rect.topleft - camera.offset)
        for flashing_arrow in arrow_flash_group:
            flashing_arrow.update()
            flashing_arrow.draw(screen)
        if dragging_item and dragging_item.image:
            mx, my = pygame.mouse.get_pos()
            dx = mx - drag_offset[0] + inventory.slot_size[0] // 2
            dy = my - drag_offset[1] + inventory.slot_size[1] // 2
            screen.blit(dragging_item.image, (dx, dy))
        if show_dialogue:
            draw_dialogue_box(screen, "My son, destroy the evil lurking in this land...")
        if error_message:
            draw_error_message(screen, error_message)
        if waiting_for_escape_confirm:
            if current_level == 2 and medusa_boss is not None and not medusa_boss.dead:
                draw_dialogue_box(screen, "You have not killed Medusa yet.")
            else:
                draw_dialogue_box(screen, "Press Enter to escape this level...")
        mx, my = pygame.mouse.get_pos()
        if not dragging_item:
            for slot in inventory.slots:
                if slot.rect.collidepoint((mx, my)) and slot.item:
                    desc = get_item_description(slot.item)
                    draw_item_description(screen, desc, mx, my)
                    break
    elif current_state == 'dead_menu':
        draw_dead_menu()
    elif current_state == 'level_transition':
        overlay = pygame.Surface(screen.get_size())
        overlay.fill((0, 0, 0))
        alpha = 0
        while alpha < 255:
            alpha += 4
            overlay.set_alpha(alpha)
            screen.blit(overlay, (0, 0))
            pygame.display.flip()
            pygame.time.delay(16)
        if current_level == 1:
            initialize_level2()
        elif current_level == 2:
            initialize_level3()
        elif current_level == 3:
            initialize_level3()
        fade_in_screen(screen, alpha_step=4, delay=16)
        current_state = 'playing'
    elif current_state == 'end_screen':
        screen.fill((0,0,0))
        lore_text_lines = [
            "Congratulations, brave soul!",
            "In the final moments, as the cursed castle crumbled,",
            "a hidden portal revealed your escape.",
            "Guided by the sparkles of hope and your unyielding courage,",
            "you returned to your realm forever changed."
        ]
        y_offset = screen.get_height() // 2 - (len(lore_text_lines) * 40) // 2
        for line in lore_text_lines:
            text_surf = font.render(line, True, (255,255,255))
            text_rect = text_surf.get_rect(center=(screen.get_width() // 2, y_offset))
            screen.blit(text_surf, text_rect)
            y_offset += 40
        if pygame.time.get_ticks() - end_screen_start_time > 30000:
            pygame.quit()
            exit()
    pygame.display.flip()
    clock.tick(FPS)

#bim bim bam bam