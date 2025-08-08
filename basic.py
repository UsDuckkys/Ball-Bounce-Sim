import pygame
import math
import pygame.gfxdraw  # Add this import

# Constants
WIDTH, HEIGHT = 800, 600
RADIUS = 250
BALL_RADIUS = 10
BALL_COLOR = (255, 255, 0)         # Yellow ball for visibility
BACKGROUND_COLOR = (0, 0, 0)       # Black background
CIRCLE_EDGE_COLOR = (100, 200, 255) # Light blue for the big circle edge
FPS = 60

# Ball properties
ball_pos = [WIDTH // 2, HEIGHT // 2]
ball_velocity = [5, 3]
simulation_paused = False

# Load bounce sound (make sure the file is in the same directory)
BOUNCE_SOUND_PATH = "Bounce SFX.wav"  # or .ogg, adjust extension as needed

def update_ball_position(bounce_sound):
    global ball_pos, ball_velocity, simulation_paused

    if simulation_paused:
        return

    # Apply gravity (downwards, positive y direction)
    gravity = 0.2
    ball_velocity[1] += gravity

    # Update ball position
    ball_pos[0] += ball_velocity[0]
    ball_pos[1] += ball_velocity[1]

    # Vector from center to ball
    dx = ball_pos[0] - WIDTH // 2
    dy = ball_pos[1] - HEIGHT // 2
    distance_from_center = math.hypot(dx, dy)

    if distance_from_center + BALL_RADIUS > RADIUS:
        # Normalize the vector
        nx = dx / distance_from_center
        ny = dy / distance_from_center

        # Move the ball to the edge of the circle
        ball_pos[0] = WIDTH // 2 + nx * (RADIUS - BALL_RADIUS)
        ball_pos[1] = HEIGHT // 2 + ny * (RADIUS - BALL_RADIUS)

        # Reflect the velocity vector about the normal
        v_dot_n = ball_velocity[0] * nx + ball_velocity[1] * ny
        ball_velocity[0] -= 2 * v_dot_n * nx
        ball_velocity[1] -= 2 * v_dot_n * ny

        # Play bounce sound
        bounce_sound.play()

def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bouncing Ball Animation")
    clock = pygame.time.Clock()

    # Load bounce sound
    bounce_sound = pygame.mixer.Sound(BOUNCE_SOUND_PATH)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        update_ball_position(bounce_sound)

        screen.fill(BACKGROUND_COLOR)
        # Draw anti-aliased big circle
        pygame.gfxdraw.aacircle(screen, WIDTH // 2, HEIGHT // 2, RADIUS, CIRCLE_EDGE_COLOR)
        pygame.gfxdraw.filled_circle(screen, WIDTH // 2, HEIGHT // 2, RADIUS, BACKGROUND_COLOR)
        pygame.gfxdraw.aacircle(screen, WIDTH // 2, HEIGHT // 2, RADIUS, CIRCLE_EDGE_COLOR)
        # Draw the ball
        pygame.draw.circle(screen, BALL_COLOR, (int(ball_pos[0]), int(ball_pos[1])), BALL_RADIUS)
        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()