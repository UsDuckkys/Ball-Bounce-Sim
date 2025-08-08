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

# Rotation
rotation_angle = 0
ROTATION_SPEED = 0.02  # radians per frame

# Red region parameters
REGION_FRACTION = 1 / 5  # 1/5th of the circumference
REGION_ANGLE = 2 * math.pi * REGION_FRACTION  # in radians
REGION_CENTER_ANGLE = math.pi / 2  # Directly below center (downwards, 90 degrees)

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

def draw_red_region(surface, rotation_angle):
    # Draw only the arc at the edge, not a sector, and rotate it
    center_angle = (REGION_CENTER_ANGLE + rotation_angle) % (2 * math.pi)
    start_angle = center_angle - REGION_ANGLE / 2
    end_angle = center_angle + REGION_ANGLE / 2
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

def draw_rotated_circle(surface, angle):
    # Draw the main circle
    pygame.gfxdraw.aacircle(surface, WIDTH // 2, HEIGHT // 2, RADIUS, CIRCLE_EDGE_COLOR)
    pygame.gfxdraw.filled_circle(surface, WIDTH // 2, HEIGHT // 2, RADIUS, BACKGROUND_COLOR)
    pygame.gfxdraw.aacircle(surface, WIDTH // 2, HEIGHT // 2, RADIUS, CIRCLE_EDGE_COLOR)
    # Draw the red arc at the edge, rotated
    draw_red_region(surface, angle)

def main():
    global rotation_angle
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
        # Draw the rotating circle with the rotating red region
        draw_rotated_circle(screen, rotation_angle)
        # Draw the ball
        pygame.draw.circle(screen, BALL_COLOR, (int(ball_pos[0]), int(ball_pos[1])), BALL_RADIUS)
        pygame.display.flip()

        # Update rotation angle (clockwise)
        rotation_angle += ROTATION_SPEED
        if rotation_angle > 2 * math.pi:
            rotation_angle -= 2 * math.pi

        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()