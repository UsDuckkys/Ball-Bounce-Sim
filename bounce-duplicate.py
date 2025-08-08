import pygame
import math
import pygame.gfxdraw

# Constants
WIDTH, HEIGHT = 800, 600
RADIUS = 250
BALL_RADIUS = 10
BALL_COLOR = (255, 255, 0)         # Yellow ball for visibility
BACKGROUND_COLOR = (0, 0, 0)       # Black background
CIRCLE_EDGE_COLOR = (100, 200, 255) # Light blue for the big circle edge
RED_REGION_COLOR = (255, 0, 0)     # Red for the special region
FPS = 60

# Sound
BOUNCE_SOUND_PATH = "Bounce SFX.wav"  # or .ogg, adjust extension as needed

# Red region parameters
REGION_FRACTION = 1 / 5  # 1/5th of the circumference
REGION_ANGLE = 2 * math.pi * REGION_FRACTION  # in radians
REGION_CENTER_ANGLE = math.pi / 2  # Directly below center (downwards, 90 degrees)

def is_in_red_region(collision_angle):
    # Normalize angles to [0, 2*pi)
    a = (collision_angle - REGION_CENTER_ANGLE) % (2 * math.pi)
    return abs(a) < REGION_ANGLE / 2 or abs(a - 2 * math.pi) < REGION_ANGLE / 2

class Ball:
    def __init__(self, pos, velocity):
        self.pos = pos[:]
        self.velocity = velocity[:]

    def update(self, bounce_sound, balls):
        # Apply gravity (downwards, positive y direction)
        gravity = 0.2
        self.velocity[1] += gravity

        # Update ball position
        self.pos[0] += self.velocity[0]
        self.pos[1] += self.velocity[1]

        # Vector from center to ball
        dx = self.pos[0] - WIDTH // 2
        dy = self.pos[1] - HEIGHT // 2
        distance_from_center = math.hypot(dx, dy)

        if distance_from_center + BALL_RADIUS > RADIUS:
            # Normalize the vector
            nx = dx / distance_from_center
            ny = dy / distance_from_center

            # Move the ball to the edge of the circle
            self.pos[0] = WIDTH // 2 + nx * (RADIUS - BALL_RADIUS)
            self.pos[1] = HEIGHT // 2 + ny * (RADIUS - BALL_RADIUS)

            # Reflect the velocity vector about the normal
            v_dot_n = self.velocity[0] * nx + self.velocity[1] * ny
            self.velocity[0] -= 2 * v_dot_n * nx
            self.velocity[1] -= 2 * v_dot_n * ny

            # Play bounce sound
            bounce_sound.play()

            # Calculate collision angle (0 is to the right, pi/2 is down)
            collision_angle = math.atan2(ny, nx) % (2 * math.pi)

            # Only spawn a new ball if bounced in the red region
            if is_in_red_region(collision_angle):
                new_ball = Ball([WIDTH // 2, HEIGHT // 2], [5, 3])  # Always default velocity
                balls.append(new_ball)
                print(f"Ball count: {len(balls)}")

def draw_red_region(surface):
    # Draw only the arc at the edge, not a sector
    start_angle = REGION_CENTER_ANGLE - REGION_ANGLE / 2
    end_angle = REGION_CENTER_ANGLE + REGION_ANGLE / 2
    steps = 120
    points = []
    for i in range(steps + 1):
        angle = start_angle + (end_angle - start_angle) * i / steps
        x = WIDTH // 2 + int(RADIUS * math.cos(angle))
        y = HEIGHT // 2 + int(RADIUS * math.sin(angle))
        points.append((x, y))
    # Draw the arc as a thick line (by drawing circles along the arc)
    for point in points:
        pygame.draw.circle(surface, RED_REGION_COLOR, point, 4)

def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bouncing Ball Animation")
    clock = pygame.time.Clock()

    # Load bounce sound
    bounce_sound = pygame.mixer.Sound(BOUNCE_SOUND_PATH)

    balls = [Ball([WIDTH // 2, HEIGHT // 2], [5, 3])]
    print(f"Ball count: {len(balls)}")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Update all balls (make a copy to avoid infinite loop on appending)
        for ball in balls[:]:
            ball.update(bounce_sound, balls)

        screen.fill(BACKGROUND_COLOR)
        # Draw anti-aliased big circle
        pygame.gfxdraw.aacircle(screen, WIDTH // 2, HEIGHT // 2, RADIUS, CIRCLE_EDGE_COLOR)
        pygame.gfxdraw.filled_circle(screen, WIDTH // 2, HEIGHT // 2, RADIUS, BACKGROUND_COLOR)
        pygame.gfxdraw.aacircle(screen, WIDTH // 2, HEIGHT // 2, RADIUS, CIRCLE_EDGE_COLOR)
        # Draw the red arc at the edge
        draw_red_region(screen)
        # Draw all balls
        for ball in balls:
            pygame.draw.circle(screen, BALL_COLOR, (int(ball.pos[0]), int(ball.pos[1])), BALL_RADIUS)
        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()