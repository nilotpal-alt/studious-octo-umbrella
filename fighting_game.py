import pygame
import sys

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
GRAY = (128, 128, 128)

# Fighter properties
FIGHTER_WIDTH = 60
FIGHTER_HEIGHT = 100
GRAVITY = 1
JUMP_STRENGTH = -20
MOVE_SPEED = 8
ATTACK_RANGE = 80
ATTACK_DAMAGE = 10
ATTACK_COOLDOWN = 500  # milliseconds

class Fighter:
    def __init__(self, x, y, color, controls):
        self.rect = pygame.Rect(x, y, FIGHTER_WIDTH, FIGHTER_HEIGHT)
        self.color = color
        self.controls = controls
        self.vel_y = 0
        self.jumping = False
        self.health = 100
        self.max_health = 100
        self.attacking = False
        self.attack_timer = 0
        self.facing_right = True
        self.attack_rect = None
        
    def move(self, keys, screen_width, opponent):
        dx = 0
        
        # Movement
        if keys[self.controls['left']]:
            dx = -MOVE_SPEED
            self.facing_right = False
        if keys[self.controls['right']]:
            dx = MOVE_SPEED
            self.facing_right = True
            
        # Jumping
        if keys[self.controls['jump']] and not self.jumping:
            self.vel_y = JUMP_STRENGTH
            self.jumping = True
            
        # Apply gravity
        self.vel_y += GRAVITY
        dy = self.vel_y
        
        # Keep fighter on screen
        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > screen_width:
            dx = screen_width - self.rect.right
            
        # Ground collision
        if self.rect.bottom + dy > SCREEN_HEIGHT - 50:
            self.vel_y = 0
            self.jumping = False
            dy = SCREEN_HEIGHT - 50 - self.rect.bottom
            
        # Update position
        self.rect.x += dx
        self.rect.y += dy
        
    def attack(self, keys, opponent):
        current_time = pygame.time.get_ticks()
        
        # Check if attack cooldown has passed
        if current_time - self.attack_timer > ATTACK_COOLDOWN:
            if keys[self.controls['attack1']] or keys[self.controls['attack2']]:
                self.attacking = True
                self.attack_timer = current_time
                
                # Create attack hitbox
                if self.facing_right:
                    self.attack_rect = pygame.Rect(
                        self.rect.right, 
                        self.rect.y + 20, 
                        ATTACK_RANGE, 
                        40
                    )
                else:
                    self.attack_rect = pygame.Rect(
                        self.rect.left - ATTACK_RANGE, 
                        self.rect.y + 20, 
                        ATTACK_RANGE, 
                        40
                    )
                
                # Check if attack hits opponent
                if self.attack_rect.colliderect(opponent.rect):
                    opponent.health -= ATTACK_DAMAGE
                    if opponent.health < 0:
                        opponent.health = 0
        else:
            self.attacking = False
            self.attack_rect = None
            
    def draw(self, surface):
        # Draw fighter body
        pygame.draw.rect(surface, self.color, self.rect)
        
        # Draw head
        head_radius = 20
        head_x = self.rect.centerx
        head_y = self.rect.top - head_radius
        pygame.draw.circle(surface, self.color, (head_x, head_y), head_radius)
        
        # Draw attack hitbox if attacking
        if self.attacking and self.attack_rect:
            pygame.draw.rect(surface, YELLOW, self.attack_rect, 2)
            
    def draw_health_bar(self, surface, x, y):
        # Background bar
        pygame.draw.rect(surface, GRAY, (x, y, 400, 30))
        
        # Health bar
        health_width = int((self.health / self.max_health) * 400)
        if self.health > 60:
            bar_color = GREEN
        elif self.health > 30:
            bar_color = YELLOW
        else:
            bar_color = RED
        pygame.draw.rect(surface, bar_color, (x, y, health_width, 30))
        
        # Border
        pygame.draw.rect(surface, BLACK, (x, y, 400, 30), 3)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Python Fighting Game")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_state = "menu"  # menu, playing, game_over
        
        # Player controls
        player1_controls = {
            'left': pygame.K_a,
            'right': pygame.K_d,
            'jump': pygame.K_w,
            'attack1': pygame.K_r,
            'attack2': pygame.K_t
        }
        
        player2_controls = {
            'left': pygame.K_LEFT,
            'right': pygame.K_RIGHT,
            'jump': pygame.K_UP,
            'attack1': pygame.K_KP1,
            'attack2': pygame.K_KP2
        }
        
        # Create fighters
        self.player1 = Fighter(200, SCREEN_HEIGHT - 150, RED, player1_controls)
        self.player2 = Fighter(700, SCREEN_HEIGHT - 150, BLUE, player2_controls)
        
        self.winner = None
        
    def reset_game(self):
        self.player1 = Fighter(200, SCREEN_HEIGHT - 150, RED, self.player1.controls)
        self.player2 = Fighter(700, SCREEN_HEIGHT - 150, BLUE, self.player2.controls)
        self.winner = None
        self.game_state = "playing"
        
    def draw_text(self, text, size, color, x, y, center=False):
        font = pygame.font.Font(None, size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
        self.screen.blit(text_surface, text_rect)
        
    def draw_menu(self):
        self.screen.fill(BLACK)
        self.draw_text("PYTHON FIGHTING GAME", 80, WHITE, SCREEN_WIDTH // 2, 150, center=True)
        self.draw_text("Press SPACE to Start", 50, YELLOW, SCREEN_WIDTH // 2, 300, center=True)
        self.draw_text("Press Q to Quit", 40, WHITE, SCREEN_WIDTH // 2, 380, center=True)
        
        # Controls
        self.draw_text("PLAYER 1 (RED)", 35, RED, 100, 450)
        self.draw_text("Move: A/D  Jump: W  Attack: R/T", 25, WHITE, 100, 490)
        
        self.draw_text("PLAYER 2 (BLUE)", 35, BLUE, 550, 450)
        self.draw_text("Move: Arrows  Jump: UP  Attack: Numpad 1/2", 25, WHITE, 550, 490)
        
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        winner_color = RED if self.winner == "Player 1" else BLUE
        self.draw_text(f"{self.winner} WINS!", 80, winner_color, SCREEN_WIDTH // 2, 200, center=True)
        self.draw_text("Press SPACE to Play Again", 40, WHITE, SCREEN_WIDTH // 2, 320, center=True)
        self.draw_text("Press Q to Quit", 40, WHITE, SCREEN_WIDTH // 2, 380, center=True)
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    self.running = False
                    
                if event.key == pygame.K_SPACE:
                    if self.game_state == "menu":
                        self.game_state = "playing"
                    elif self.game_state == "game_over":
                        self.reset_game()
                        
    def update(self):
        if self.game_state == "playing":
            keys = pygame.key.get_pressed()
            
            # Update fighters
            self.player1.move(keys, SCREEN_WIDTH, self.player2)
            self.player2.move(keys, SCREEN_WIDTH, self.player1)
            
            self.player1.attack(keys, self.player2)
            self.player2.attack(keys, self.player1)
            
            # Check for winner
            if self.player1.health <= 0:
                self.winner = "Player 2"
                self.game_state = "game_over"
            elif self.player2.health <= 0:
                self.winner = "Player 1"
                self.game_state = "game_over"
                
    def draw(self):
        if self.game_state == "menu":
            self.draw_menu()
        else:
            # Draw background
            self.screen.fill(WHITE)
            
            # Draw ground
            pygame.draw.rect(self.screen, GRAY, (0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50))
            
            # Draw fighters
            self.player1.draw(self.screen)
            self.player2.draw(self.screen)
            
            # Draw health bars
            self.draw_text("PLAYER 1", 30, RED, 50, 20)
            self.player1.draw_health_bar(self.screen, 50, 50)
            
            self.draw_text("PLAYER 2", 30, BLUE, 550, 20)
            self.player2.draw_health_bar(self.screen, 550, 50)
            
            # Draw game over screen
            if self.game_state == "game_over":
                self.draw_game_over()
                
        pygame.display.flip()
        
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
