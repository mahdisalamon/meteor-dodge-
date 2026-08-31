import pygame
import random
import sys

pygame.init()

# حجم الشاشة
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Meteor Dodge")

clock = pygame.time.Clock()

# الألوان
BLACK = (10, 10, 20)
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
RED = (220, 60, 60)
GRAY = (70, 70, 80)
GREEN = (50, 200, 100)

# اللاعب
player = pygame.Rect(
    WIDTH // 2 - 25,
    HEIGHT - 130,
    50,
    50
)

player_speed = 8

# أزرار التحكم
left_button = pygame.Rect(30, HEIGHT - 80, 150, 60)
right_button = pygame.Rect(WIDTH - 180, HEIGHT - 80, 150, 60)

# النيازك
meteors = []
meteor_speed = 5
spawn_timer = 0

# النقاط
score = 0
font = pygame.font.Font(None, 40)
big_font = pygame.font.Font(None, 70)

running = True
game_over = False

while running:

    clock.tick(60)

    # الأحداث
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # عند لمس الشاشة
        if event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos

            # زر إعادة اللعب
            if game_over:

                restart_button = pygame.Rect(
                    WIDTH // 2 - 120,
                    HEIGHT // 2 + 50,
                    240,
                    70
                )

                if restart_button.collidepoint(x, y):

                    player.x = WIDTH // 2 - 25
                    meteors.clear()
                    score = 0
                    meteor_speed = 5
                    spawn_timer = 0
                    game_over = False

    # إذا اللعبة شغالة
    if not game_over:

        # معرفة مكان اللمس
        mouse_pressed = pygame.mouse.get_pressed()[0]

        if mouse_pressed:

            x, y = pygame.mouse.get_pos()

            # تحريك لليسار
            if left_button.collidepoint(x, y):
                player.x -= player_speed

            # تحريك لليمين
            if right_button.collidepoint(x, y):
                player.x += player_speed

        # منع اللاعب من الخروج
        if player.left < 0:
            player.left = 0

        if player.right > WIDTH:
            player.right = WIDTH

        # إنشاء النيازك
        spawn_timer += 1

        if spawn_timer >= 30:

            spawn_timer = 0

            x = random.randint(
                0,
                WIDTH - 40
            )

            meteor = pygame.Rect(
                x,
                -40,
                40,
                40
            )

            meteors.append(meteor)

        # تحريك النيازك
        for meteor in meteors[:]:

            meteor.y += meteor_speed

            # إذا خرج النيزك
            if meteor.top > HEIGHT:

                meteors.remove(meteor)
                score += 1

                # زيادة الصعوبة
                if score % 10 == 0:
                    meteor_speed += 1

            # اصطدام
            elif player.colliderect(meteor):

                game_over = True

    # الرسم
    screen.fill(BLACK)

    # اللاعب
    pygame.draw.rect(
        screen,
        BLUE,
        player
    )

    # النيازك
    for meteor in meteors:

        pygame.draw.circle(
            screen,
            RED,
            meteor.center,
            20
        )

    # النقاط
    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(
        score_text,
        (20, 20)
    )

    # أزرار التحكم
    pygame.draw.rect(
        screen,
        GRAY,
        left_button,
        border_radius=15
    )

    pygame.draw.rect(
        screen,
        GRAY,
        right_button,
        border_radius=15
    )

    left_text = big_font.render(
        "◀",
        True,
        WHITE
    )

    right_text = big_font.render(
        "▶",
        True,
        WHITE
    )

    screen.blit(
        left_text,
        (
            left_button.centerx - left_text.get_width() // 2,
            left_button.centery - left_text.get_height() // 2
        )
    )

    screen.blit(
        right_text,
        (
            right_button.centerx - right_text.get_width() // 2,
            right_button.centery - right_text.get_height() // 2
        )
    )

    # شاشة الخسارة
    if game_over:

        game_over_text = big_font.render(
            "GAME OVER",
            True,
            WHITE
        )

        screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                HEIGHT // 2 - 80
            )
        )

        restart_button = pygame.Rect(
            WIDTH // 2 - 120,
            HEIGHT // 2 + 50,
            240,
            70
        )

        pygame.draw.rect(
            screen,
            GREEN,
            restart_button,
            border_radius=15
        )

        restart_text = font.render(
            "PLAY AGAIN",
            True,
            WHITE
        )

        screen.blit(
            restart_text,
            (
                restart_button.centerx -
                restart_text.get_width() // 2,
                restart_button.centery -
                restart_text.get_height() // 2
            )
        )

    pygame.display.flip()

pygame.quit()
sys.exit()