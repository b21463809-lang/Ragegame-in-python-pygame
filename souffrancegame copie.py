import pygame
import sys
import random

# Initialisation
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("100 CHANCES... ET PAS UNE DE PLUS")
clock = pygame.time.Clock()
pygame.mixer.init()
game_over_sound = pygame.mixer.Sound("Fahh.mp3")
# Couleurs
BLACK, WHITE, RED, BLUE, GREEN = (5, 5, 5), (250, 250, 250), (255, 40, 40), (0, 150, 255), (0, 255, 100)
font = pygame.font.SysFont("Impact", 30)
victory_font = pygame.font.SysFont("Impact", 50)

# Variables

import sys
import random

# Initialisation
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("100 CHANCES... ET PAS UNE DE PLUS")
clock = pygame.time.Clock()
pygame.mixer.init()
game_over_sound = pygame.mixer.Sound("Fahh.mp3")
# Couleurs
BLACK, WHITE, RED, BLUE, GREEN = (5, 5, 5), (250, 250, 250), (255, 40, 40), (0, 150, 255), (0, 255, 100)
font = pygame.font.SysFont("Impact", 30)
victory_font = pygame.font.SysFont("Impact", 50)

# Variables
player = pygame.Rect(100, 300, 18, 18)
gravity, jump_force = 0.4, -7
vel_y = 0
current_level, deaths = 1, 0
game_won = True#False
game_over = False
game_started = False  # Nouvelle variable pour l'écran d'attente

def generate_obstacles(lvl):
    obs = []
    num = 15 if lvl == 10 else 3 + lvl
    
    if lvl >= 6:
        distance_horizontale = 450
    else:
        distance_horizontale = 350
        
    for i in range(num):
        gap_y = random.randint(150, 450)
        gap_size = 90 if lvl == 10 else max(120 - (lvl * 2), 75)
        obs.append(pygame.Rect(600 + i * distance_horizontale, 0, 40, gap_y - gap_size // 2))
        obs.append(pygame.Rect(600 + i * distance_horizontale, gap_y + gap_size // 2, 40, HEIGHT))
    return obs

obstacles = generate_obstacles(current_level)

def handle_death():
    global current_level, deaths, obstacles, vel_y, player, game_over
    deaths += 1
    if deaths >= 100:
        game_over_sound.play()
        game_over = True
        return
    player.y, vel_y = 300, 0
    if random.random() < 1 / current_level and current_level > 1:
        current_level -= 1
    elif random.random() < 0.01:
        current_level = 1
    obstacles = generate_obstacles(current_level)

# Boucle principale
while True:
    # 1. GESTION DES ÉVÉNEMENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:
            if not game_started:
                if event.key == pygame.K_SPACE:
                    game_started = True  # Lance le jeu
            elif not game_won and not game_over:
                if event.key == pygame.K_SPACE:
                    vel_y = jump_force

    # 2. PHYSIQUE ET MISE À JOUR
    if game_started and not game_won and not game_over:
        # Gravité et déplacement du joueur
        vel_y += gravity
        player.y += vel_y

        # Calcul de la vitesse de défilement selon le niveau
        if current_level >= 5:
            scroll_speed = 4 + (current_level * 0.64)
        else:
            scroll_speed = 4 + (current_level * 0.8)

        # Déplacement des obstacles
        for ob in obstacles:
            ob.x -= scroll_speed

        # Vérification des collisions et sorties d'écran
        collision = any(player.colliderect(ob) for ob in obstacles)
        if collision or player.top < 0 or player.bottom > HEIGHT:
            handle_death()

        # Changement de niveau si tous les obstacles sont dépassés
        if len(obstacles) > 0 and obstacles[-1].right < 0:
            if current_level == 10:
                game_won = True
            else:
                current_level += 1
                player.y, vel_y = 300, 0
                obstacles = generate_obstacles(current_level)

    # 3. RENDU ET DESSIN
    screen.fill(BLACK)

    if not game_started:
        # Écran d'attente
        title_txt = victory_font.render("100 CHANCES...", True, RED)
        subtitle_txt = font.render("Appuie sur ESPACE pour commencer", True, WHITE)
        screen.blit(title_txt, (WIDTH // 2 - title_txt.get_width() // 2, HEIGHT // 2 - 60))
        screen.blit(subtitle_txt, (WIDTH // 2 - subtitle_txt.get_width() // 2, HEIGHT // 2 + 20))
    elif game_over:
        txt = victory_font.render("T'ES SÉRIEUX ? 100 MORTS ?", True, RED)
        sub = font.render("Désinstalle ce jeu immédiatement sale licheux de poubelle.", True, WHITE)
        screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, HEIGHT // 2 - 50))
        screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, HEIGHT // 2 + 30))
        pygame.display.flip()
        pygame.time.delay(4000)
        pygame.quit()
        sys.exit()
    elif game_won:
        # Fond
        screen.fill(BLACK)

        # Titre
        title = f"VICTOIRE ! TU ES LIBRE ! {deaths} morts"

        # Ajustement automatique de la taille
        title_size = 50
        while title_size > 15:
            title_font = pygame.font.SysFont("Impact", title_size)
            title_surface = title_font.render(title, True, GREEN)

            if title_surface.get_width() <= WIDTH - 40:
                break

            title_size -= 1

        screen.blit(
            title_surface,
            (WIDTH // 2 - title_surface.get_width() // 2, 65)
        )

        # Dessin ASCII
        ascii_art = [
            " #",
            " ######",
            " #",
            " ,,,  $$$  ,,,",
            ' ,,=$   "$$$$$"   $=,,',
            " ,$$        $$$        $$,",
            " *>         <*>         <*",
            " $$         $$$         $$",
            ' "$$        $$$        $$"',
            '  "$$       $$$       $$"',
            "   *#########*#########*",
            "   *#########*#########*"
        ]

        ascii_font = pygame.font.SysFont("Courier New", 19, bold=True)

        y = 160

        for line in ascii_art:
            text_surface = ascii_font.render(line, True, GREEN)

            screen.blit(
                text_surface,
                (WIDTH // 2 - text_surface.get_width() // 2, y)
            )

            y += 23

        # Citation
        quote_font = pygame.font.SysFont("Impact", 23)

        quote1 = quote_font.render("Veni, Vidi, Vici!", True, GREEN)
        quote2 = quote_font.render(
        "I came, I saw, I conquered!", True, GREEN
        )
        quote3 = quote_font.render(
        "All Hail the Mighty", True, GREEN
        )

        screen.blit(quote1, (WIDTH // 2 - quote1.get_width() // 2, 475))
        screen.blit(quote2, (WIDTH // 2 - quote2.get_width() // 2, 505))
        screen.blit(quote3, (WIDTH // 2 - quote3.get_width() // 2, 535))
    else:
        # Dessin du jeu en cours
        pygame.draw.rect(screen, BLUE, player)
        for ob in obstacles:
            pygame.draw.rect(screen, RED, ob)

        # Interface
        status = font.render(f"LVL: {current_level}/10 | ÉCHECS: {deaths}/100", True, WHITE)
        screen.blit(status, (20, 20))

    pygame.display.flip()
    clock.tick(60)


