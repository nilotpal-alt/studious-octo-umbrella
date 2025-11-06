import pygame
import sys

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
FPS = 60

# Colors
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)

# Game Variables
GRAVITY = 1
MAX_HEALTH = 100

# Create game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Python Fighting Game")
clock = pygame.time.Clock()

# Load font
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 36)


class Fighter:
    def __init__(self, x, y, color, facing_right=True):
        self.x = x
        self.y = y
        self.color = color
        self.width = 60
        self.height = 100
        self.vel_x = 0
        self.vel_y = 0
        self.jumping = False
        self.attacking = False
        self.attack_type = 0
        self.attack_cooldown = 0
        self.health = MAX_HEALTH
        self.alive = True
        self.facing_right = facing_right
        self.hit_cooldown = 0

    def move(self, keys, left_key, right_key, jump_key):
        """Handle player movement"""
        SPEED = 8
        JUMP_STRENGTH = 20

        dx = 0
        dy = 0

        # Movement
        if keys[left_key]:
            dx = -SPEED
            self.facing_right = False
        if keys[right_key]:
            dx = SPEED
            self.facing_right = True

        # Jumping
        if keys[jump_key] and not self.jumping:
            self.vel_y = -JUMP_STRENGTH
            self.jumping = True

        # Apply gravity
        self.vel_y += GRAVITY
        dy += self.vel_y

        # Keep player on screen
        if self.x + dx < 0:
            dx = -self.x
        if self.x + dx + self.width > SCREEN_WIDTH:
            dx = SCREEN_WIDTH - self.width - self.x

        # Keep player on ground
        if self.y + dy + self.height > SCREEN_HEIGHT - 50:
            self.y = SCREEN_HEIGHT - 50 - self.height
            self.jumping = False
            self.vel_y = 0
            dy = 0

        # Update position
        self.x += dx
        self.y += dy

    def attack(self, target):
        """Perform attack and check for hits"""
        if self.attack_cooldown == 0:
            self.attacking = True
            self.attack_cooldown = 20

            # Create attack hitbox
            attack_range = 80
            attack_width = 60
            attack_height = 40

            if self.facing_right:
                attack_rect = pygame.Rect(self.x + self.width,
                                         self.y + self.height // 2 - attack_height // 2,
                                         attack_width, attack_height)
            else:
                attack_rect = pygame.Rect(self.x - attack_width,
                                         self.y + self.height // 2 - attack_height // 2,
                                         attack_width, attack_height)

            # Check collision with target
            target_rect = pygame.Rect(target.x, target.y, target.width, target.height)
            if attack_rect.colliderect(target_rect) and target.hit_cooldown == 0:
                target.health -= 10
                target.hit_cooldown = 20
                return True
        return False

    def draw(self, surface):
        """Draw the fighter"""
        # Draw body (with hit flash effect)
        body_color = self.color
        if self.hit_cooldown > 0:
            body_color = WHITE

        pygame.draw.rect(surface, body_color, (self.x, self.y, self.width, self.height))

        # Draw head
        head_radius = 20
        pygame.draw.circle(surface, body_color,
                          (int(self.x + self.width // 2), int(self.y - head_radius)),
                          head_radius)

        # Draw attack visualization
        if self.attacking and self.attack_cooldown > 15:
            attack_color = (255, 200, 0)
            attack_width = 60
            attack_height = 40

            if self.facing_right:
                pygame.draw.rect(surface, attack_color,
                               (self.x + self.width,
                                self.y + self.height // 2 - attack_height // 2,
                                attack_width, attack_height))
            else:
                pygame.draw.rect(surface, attack_color,
                               (self.x - attack_width,
                                self.y + self.height // 2 - attack_height // 2,
                                attack_width, attack_height))

        # Draw direction indicator (eyes)
        eye_size = 5
        if self.facing_right:
            pygame.draw.circle(surface, BLACK,
                             (int(self.x + self.width // 2 + 8), int(self.y - head_radius)),
                             eye_size)
        else:
            pygame.draw.circle(surface, BLACK,
                             (int(self.x + self.width // 2 - 8), int(self.y - head_radius)),
                             eye_size)

    def update(self):
        """Update fighter state"""
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        else:
            self.attacking = False

        if self.hit_cooldown > 0:
            self.hit_cooldown -= 1

        if self.health <= 0:
            self.alive = False


def draw_bg():
    """Draw background"""
    # Sky
    screen.fill((135, 206, 235))

    # Ground
    pygame.draw.rect(screen, (34, 139, 34), (0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50))

    # Center line
    pygame.draw.line(screen, WHITE, (SCREEN_WIDTH // 2, 0),
                    (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50), 2)


def draw_health_bar(x, y, health, max_health):
    """Draw health bar"""
    bar_width = 400
    bar_height = 30
    health_ratio = health / max_health

    # Background
    pygame.draw.rect(screen, BLACK, (x - 2, y - 2, bar_width + 4, bar_height + 4))

    # Red background
    pygame.draw.rect(screen, RED, (x, y, bar_width, bar_height))

    # Green health
    pygame.draw.rect(screen, GREEN, (x, y, bar_width * health_ratio, bar_height))


def draw_text(text, font, color, x, y, center=True):
    """Draw text on screen"""
    img = font.render(text, True, color)
    if center:
        rect = img.get_rect(center=(x, y))
        screen.blit(img, rect)
    else:
        screen.blit(img, (x, y))


def main():
    """Main game loop"""
    # Create fighters
    fighter_1 = Fighter(200, 400, RED, facing_right=True)
    fighter_2 = Fighter(700, 400, BLUE, facing_right=False)

    # Game state
    game_over = False
    winner = None

    running = True
    while running:
        clock.tick(FPS)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Get keys
        keys = pygame.key.get_pressed()

        if not game_over:
            # Player 1 controls (WASD + F to attack)
            fighter_1.move(keys, pygame.K_a, pygame.K_d, pygame.K_w)
            if keys[pygame.K_f]:
                fighter_1.attack(fighter_2)

            # Player 2 controls (Arrow keys + Enter to attack)
            fighter_2.move(keys, pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP)
            if keys[pygame.K_RETURN] or keys[pygame.K_KP_ENTER]:
                fighter_2.attack(fighter_1)

            # Update fighters
            fighter_1.update()
            fighter_2.update()

            # Check for game over
            if not fighter_1.alive:
                game_over = True
                winner = "PLAYER 2"
            elif not fighter_2.alive:
                game_over = True
                winner = "PLAYER 1"
        else:
            # Restart game
            if keys[pygame.K_SPACE]:
                fighter_1 = Fighter(200, 400, RED, facing_right=True)
                fighter_2 = Fighter(700, 400, BLUE, facing_right=False)
                game_over = False
                winner = None

        # Drawing
        draw_bg()

        # Draw health bars
        draw_health_bar(50, 20, fighter_1.health, MAX_HEALTH)
        draw_health_bar(550, 20, fighter_2.health, MAX_HEALTH)

        # Draw player labels
        draw_text("P1", small_font, WHITE, 250, 60)
        draw_text("P2", small_font, WHITE, 750, 60)

        # Draw fighters
        fighter_1.draw(screen)
        fighter_2.draw(screen)

        # Draw game over screen
        if game_over:
            draw_text(f"{winner} WINS!", font, YELLOW, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
            draw_text("Press SPACE to restart", small_font, WHITE, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)

        # Draw controls hint
        if not game_over:
            controls_text = "P1: WASD+F | P2: ARROWS+ENTER"
            draw_text(controls_text, small_font, WHITE, SCREEN_WIDTH // 2, SCREEN_HEIGHT - 25)

        pygame.display.update()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
