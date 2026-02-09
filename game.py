import pygame
import random

from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, screen, clock,
    font, small_font, game_over_font, countdown_font, title_font, pause_title_font,
    SHIELD_COLOR, BUTTON_COLOR, BUTTON_HOVER_COLOR,
    QUIT_BUTTON_COLOR, QUIT_BUTTON_HOVER_COLOR,
    NEUTRAL_BUTTON_COLOR, NEUTRAL_BUTTON_HOVER_COLOR,
    TOGGLE_ON_COLOR, TOGGLE_ON_HOVER, TOGGLE_OFF_COLOR, TOGGLE_OFF_HOVER,
    PLAYER_SIZE, PLAYER_SPEED_START, PLAYER_SPEED_MAX, HP_MAX, SHIELD_MAX,
    AMMO_MAX, BULLET_WIDTH, BULLET_HEIGHT, BULLET_SPEED,
    ENEMY_SIZE, ENEMY_SPEED_START, ENEMY_SPEED_MAX,
    SPAWN_INTERVAL_START, SPAWN_INTERVAL_MIN, DIFFICULTY_RAMP,
    ENEMY_BULLET_W, ENEMY_BULLET_H, ENEMY_BULLET_SPEED_MULT, ENEMY_BURST_MAX, ENEMY_BURST_DELAY,
    DROP_CHANCE_START, DROP_CHANCE_MAX, DROP_RADIUS,
    SUPPLY_RADIUS, SUPPLY_LIFETIME, SUPPLY_MAX_ON_SCREEN,
    SUPPLY_CHANCE_START, SUPPLY_CHANCE_MAX,
    NOTIFICATION_DURATION,
    PLAYER_IMG_STOP, PLAYER_IMG_MOVING, SHIELD_IMG, BG_IMAGES,
    ENEMY_IMG, ENEMY_IMG_PRO, PLAYER_BULLET_IMG, ENEMY_BULLET_IMG,
    EXPLOSION_SIZE, EXPLOSION_DURATION, EXPLOSION_IMG,
    METEOROID_SIZE, METEOROID_SPAWN_START, METEOROID_SPAWN_MIN, METEOROID_IMG,
    AMMO_IMG, SUPPLY_IMG,
    start_button, settings_button, quit_button,
    reset_score_button, reset_time_button, bg_toggle_button, difficulty_button, mute_button, settings_back_button,
    enemy_bullets_toggle, player_shield_toggle, meteoroid_toggle, diff_back_button,
    go_menu_button, go_quit_button,
    pause_continue_button, pause_restart_button, pause_menu_button,
    BUTTON_SOUND, SHIP_SOUND, ship_channel,
    PLAYER_SHOOT_SOUND, ENEMY_SHOOT_SOUND,
    PICKUP_SOUND, EXPLOSION_SOUND, ALL_SOUNDS, STATE_BUTTONS,
)
from save_data import load_save_data, save_save_data, format_time
from helpers import draw_button, draw_heart


def draw_game_scene():
    """Draw all in-game objects and HUD (shared by playing, countdown, paused)."""
    text_color = (255, 255, 255)
    ammo_color = (255, 255, 0)
    shield_outline = (255, 255, 255)

    # Player
    if player_moving:
        # Flames extend below the ship body; align ship body top with player rect
        screen.blit(PLAYER_IMG_MOVING, (player.x, player.y))
    else:
        screen.blit(PLAYER_IMG_STOP, player)
    if shield > 0:
        shield_rect = SHIELD_IMG.get_rect(center=player.center)
        screen.blit(SHIELD_IMG, shield_rect)

    # Player bullets
    for bullet in bullets:
        screen.blit(PLAYER_BULLET_IMG, bullet)

    # Enemies
    for enemy in enemies:
        img = ENEMY_IMG_PRO if enemy["pro"] else ENEMY_IMG
        screen.blit(img, enemy["rect"])

    # Meteoroids
    for m in meteoroids:
        screen.blit(METEOROID_IMG, m)

    # Enemy bullets
    for eb in enemy_bullets:
        screen.blit(ENEMY_BULLET_IMG, eb)

    # Ammo drops
    for drop in ammo_drops:
        screen.blit(AMMO_IMG, drop["rect"])

    # Supply packs
    for pack in supply_packs:
        if pack["timer"] > 180 or pack["timer"] % 20 < 10:
            screen.blit(SUPPLY_IMG, pack["rect"])

    # Explosions
    for exp in explosions:
        screen.blit(EXPLOSION_IMG, (exp["x"], exp["y"]))

    # HUD
    score_text = font.render(f"Score: {score}", True, text_color)
    screen.blit(score_text, (10, 10))
    time_text = font.render(f"Time: {format_time(survive_frames)}", True, text_color)
    screen.blit(time_text, (200, 10))
    ammo_text = font.render(f"Ammo: {ammo}/{AMMO_MAX}", True, ammo_color)
    screen.blit(ammo_text, (10, 45))

    for i in range(hp):
        draw_heart(screen, SCREEN_WIDTH - 30 - i * 35, 20, 24)

    for i in range(shield):
        pygame.draw.circle(screen, SHIELD_COLOR, (SCREEN_WIDTH - 30 - i * 25, 50), 10)
        pygame.draw.circle(screen, shield_outline, (SCREEN_WIDTH - 30 - i * 25, 50), 10, 1)

    for notif in pickup_notifications:
        notif_text = small_font.render(notif["text"], True, notif["color"])
        notif_x = SCREEN_WIDTH - 130
        notif_y = 70 - notif["y_offset"]
        screen.blit(notif_text, (notif_x, notif_y))


# Game state: "menu", "settings", "difficulty", "countdown", "playing", "paused", "resuming", "game_over"
state = "menu"
countdown_timer = 0

# Game variables
player = pygame.Rect(0, 0, PLAYER_SIZE, PLAYER_SIZE)
hp = HP_MAX
shield = 1
ammo = AMMO_MAX
bullets = []
enemies = []
enemy_timer = 0
game_frame = 0
ammo_drops = []
supply_packs = []
pickup_notifications = []
score = 0
survive_frames = 0
player_moving = False
enemy_bullets = []          # List of Rect for enemy-fired bullets
enemy_burst_queues = []     # List of {"x", "y", "remaining", "delay"} for active bursts
meteoroids = []             # List of Rect for meteoroids
meteoroid_timer = 0
explosions = []             # List of {"x", "y", "timer"}


def reset_game():
    """Reset all game variables for a new game."""
    global player, hp, shield, ammo, bullets, enemies, enemy_timer
    global game_frame, ammo_drops, supply_packs, pickup_notifications, score, survive_frames
    global player_moving, enemy_bullets, enemy_burst_queues
    global meteoroids, meteoroid_timer, explosions
    player_moving = False
    player = pygame.Rect(
        SCREEN_WIDTH // 2 - PLAYER_SIZE // 2,
        SCREEN_HEIGHT // 2 - PLAYER_SIZE // 2,
        PLAYER_SIZE, PLAYER_SIZE,
    )
    hp = HP_MAX
    shield = 1 if player_shield_enabled else 0
    ammo = AMMO_MAX
    bullets = []
    enemies = []
    enemy_timer = 0
    game_frame = 0
    ammo_drops = []
    supply_packs = []
    pickup_notifications = []
    score = 0
    survive_frames = 0
    enemy_bullets = []
    enemy_burst_queues = []
    meteoroids = []
    meteoroid_timer = 0
    explosions = []


def run_game():
    """Main game loop."""
    global state, countdown_timer
    global player, hp, shield, ammo, bullets, enemies, enemy_timer
    global game_frame, ammo_drops, supply_packs, pickup_notifications, score, survive_frames
    global player_moving, enemy_bullets, enemy_burst_queues
    global meteoroids, meteoroid_timer, explosions
    global best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted

    best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted = load_save_data()
    # Apply saved mute state
    for snd in ALL_SOUNDS:
        snd.set_volume(0 if muted else 1)

    running = True

    while running:
        # --- Step 1: Handle events ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if state == "playing":
                        state = "paused"
                    elif state == "paused":
                        countdown_timer = 180
                        state = "resuming"
                if state == "playing" and event.key == pygame.K_SPACE and ammo > 0:
                    bullet = pygame.Rect(
                        player.centerx - BULLET_WIDTH // 2,
                        player.top - BULLET_HEIGHT,
                        BULLET_WIDTH, BULLET_HEIGHT,
                    )
                    bullets.append(bullet)
                    ammo -= 1
                    PLAYER_SHOOT_SOUND.play()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Play button click sound if any UI button was clicked
                for btn in STATE_BUTTONS.get(state, []):
                    if btn.collidepoint(event.pos):
                        BUTTON_SOUND.play()
                        break
                if state == "menu":
                    if start_button.collidepoint(event.pos):
                        reset_game()
                        countdown_timer = 180
                        state = "countdown"
                    elif settings_button.collidepoint(event.pos):
                        state = "settings"
                    elif quit_button.collidepoint(event.pos):
                        running = False
                elif state == "settings":
                    if reset_score_button.collidepoint(event.pos):
                        best_score = 0
                        save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                    elif reset_time_button.collidepoint(event.pos):
                        best_time = 0
                        save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                    elif bg_toggle_button.collidepoint(event.pos):
                        bg_index = (bg_index + 1) % 3
                        save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                    elif difficulty_button.collidepoint(event.pos):
                        state = "difficulty"
                    elif mute_button.collidepoint(event.pos):
                        muted = not muted
                        for snd in ALL_SOUNDS:
                            snd.set_volume(0 if muted else 1)
                        if muted:
                            ship_channel.stop()
                        save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                    elif settings_back_button.collidepoint(event.pos):
                        state = "menu"
                elif state == "difficulty":
                    if enemy_bullets_toggle.collidepoint(event.pos):
                        enemy_bullets_enabled = not enemy_bullets_enabled
                        save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                    elif player_shield_toggle.collidepoint(event.pos):
                        player_shield_enabled = not player_shield_enabled
                        save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                    elif meteoroid_toggle.collidepoint(event.pos):
                        meteoroid_enabled = not meteoroid_enabled
                        save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                    elif diff_back_button.collidepoint(event.pos):
                        state = "settings"
                elif state == "game_over":
                    if go_menu_button.collidepoint(event.pos):
                        state = "menu"
                    elif go_quit_button.collidepoint(event.pos):
                        running = False
                elif state == "paused":
                    if pause_continue_button.collidepoint(event.pos):
                        countdown_timer = 180
                        state = "resuming"
                    elif pause_restart_button.collidepoint(event.pos):
                        reset_game()
                        countdown_timer = 180
                        state = "countdown"
                    elif pause_menu_button.collidepoint(event.pos):
                        state = "menu"

        # --- Step 2: Update state ---

        # Stop ship engine sound when not actively playing
        if state != "playing":
            ship_channel.stop()

        if state == "countdown":
            countdown_timer -= 1
            if countdown_timer <= 0:
                state = "playing"

        elif state == "resuming":
            countdown_timer -= 1
            if countdown_timer <= 0:
                state = "playing"

        elif state == "playing":
            # Increase difficulty over time
            game_frame += 1
            survive_frames += 1
            difficulty = game_frame * DIFFICULTY_RAMP

            # Player movement (speed scales with difficulty)
            current_player_speed = min(PLAYER_SPEED_MAX, PLAYER_SPEED_START + difficulty * 0.5)
            keys = pygame.key.get_pressed()
            player_moving = keys[pygame.K_UP] or keys[pygame.K_DOWN] or keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]
            if player_moving:
                if not ship_channel.get_busy():
                    ship_channel.play(SHIP_SOUND, loops=-1)
            else:
                ship_channel.stop()
            if keys[pygame.K_UP]:
                player.y -= current_player_speed
            if keys[pygame.K_DOWN]:
                player.y += current_player_speed
            if keys[pygame.K_LEFT]:
                player.x -= current_player_speed
            if keys[pygame.K_RIGHT]:
                player.x += current_player_speed
            player.clamp_ip(screen.get_rect())

            # Move player bullets upward and remove those that leave the screen
            for bullet in bullets:
                bullet.y -= BULLET_SPEED
            bullets = [b for b in bullets if b.bottom > 0]
            current_spawn_interval = max(SPAWN_INTERVAL_MIN, SPAWN_INTERVAL_START - difficulty)
            current_enemy_speed = min(ENEMY_SPEED_MAX, ENEMY_SPEED_START + difficulty)

            # Spawn enemies at random x positions from the top
            enemy_timer += 1
            if enemy_timer >= current_spawn_interval:
                enemy_timer = 0
                enemy_x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
                enemy_rect = pygame.Rect(enemy_x, -ENEMY_SIZE, ENEMY_SIZE, ENEMY_SIZE)
                # Determine burst count and whether to use pro image
                burst_count = 0
                if enemy_bullets_enabled:
                    burst_count = min(ENEMY_BURST_MAX, 1 + int(difficulty / 2))
                is_pro = burst_count >= ENEMY_BURST_MAX
                new_enemy = {"rect": enemy_rect, "pro": is_pro}
                enemies.append(new_enemy)
                # Each enemy fires a burst on spawn
                if enemy_bullets_enabled:
                    # Fire first bullet immediately from nose (bottom center)
                    eb = pygame.Rect(
                        enemy_rect.centerx - ENEMY_BULLET_W // 2,
                        enemy_rect.bottom,
                        ENEMY_BULLET_W,
                        ENEMY_BULLET_H,
                    )
                    enemy_bullets.append(eb)
                    ENEMY_SHOOT_SOUND.play()
                    # Queue remaining bullets (track enemy for live position)
                    if burst_count > 1:
                        enemy_burst_queues.append({
                            "enemy": new_enemy,
                            "remaining": burst_count - 1,
                            "delay": ENEMY_BURST_DELAY,
                        })

            # Move enemies downward and remove those that leave the screen
            for enemy in enemies:
                enemy["rect"].y += current_enemy_speed
            enemies = [e for e in enemies if e["rect"].top < SCREEN_HEIGHT]

            # Process enemy burst queues (fire from enemy's current nose position)
            for bq in enemy_burst_queues:
                if bq["enemy"] not in enemies:
                    bq["remaining"] = 0
                    continue
                bq["delay"] -= 1
                if bq["delay"] <= 0:
                    r = bq["enemy"]["rect"]
                    eb = pygame.Rect(
                        r.centerx - ENEMY_BULLET_W // 2,
                        r.bottom,
                        ENEMY_BULLET_W,
                        ENEMY_BULLET_H,
                    )
                    enemy_bullets.append(eb)
                    bq["remaining"] -= 1
                    bq["delay"] = ENEMY_BURST_DELAY
            enemy_burst_queues = [bq for bq in enemy_burst_queues if bq["remaining"] > 0]

            # Move enemy bullets downward and remove off-screen
            enemy_bullet_speed = current_enemy_speed * ENEMY_BULLET_SPEED_MULT
            for eb in enemy_bullets:
                eb.y += enemy_bullet_speed
            enemy_bullets = [eb for eb in enemy_bullets if eb.top < SCREEN_HEIGHT]

            # Enemy bullet hits player
            for eb in enemy_bullets[:]:
                if eb.colliderect(player):
                    enemy_bullets.remove(eb)
                    if shield > 0:
                        shield -= 1
                    else:
                        hp -= 1
                        if hp <= 0:
                            if score > best_score:
                                best_score = score
                            if survive_frames > best_time:
                                best_time = survive_frames
                            save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                            explosions.append({"x": player.centerx - EXPLOSION_SIZE // 2, "y": player.centery - EXPLOSION_SIZE // 2, "timer": EXPLOSION_DURATION})
                            EXPLOSION_SOUND.play()
                            state = "game_over"

            # Bullet-enemy collision: remove both, add score, maybe drop ammo or supply
            current_drop_chance = min(DROP_CHANCE_MAX, DROP_CHANCE_START + difficulty * 0.01)
            current_supply_chance = min(SUPPLY_CHANCE_MAX, SUPPLY_CHANCE_START + difficulty * 0.01)
            remaining_bullets = []
            for bullet in bullets:
                hit = False
                # Check player bullet vs enemy
                for enemy in enemies:
                    if bullet.colliderect(enemy["rect"]):
                        if random.random() < current_drop_chance:
                            drop_amount = random.randint(6, 10)
                            drop_rect = pygame.Rect(
                                enemy["rect"].centerx - DROP_RADIUS,
                                enemy["rect"].centery - DROP_RADIUS,
                                DROP_RADIUS * 2, DROP_RADIUS * 2,
                            )
                            ammo_drops.append({"rect": drop_rect, "amount": drop_amount})
                        if len(supply_packs) < SUPPLY_MAX_ON_SCREEN:
                            if random.random() < current_supply_chance:
                                sx = random.randint(SUPPLY_RADIUS, SCREEN_WIDTH - SUPPLY_RADIUS)
                                sy = random.randint(SUPPLY_RADIUS + 80, SCREEN_HEIGHT - SUPPLY_RADIUS)
                                supply_rect = pygame.Rect(
                                    sx - SUPPLY_RADIUS, sy - SUPPLY_RADIUS,
                                    SUPPLY_RADIUS * 2, SUPPLY_RADIUS * 2,
                                )
                                supply_packs.append({"rect": supply_rect, "timer": SUPPLY_LIFETIME})
                        explosions.append({"x": enemy["rect"].centerx - EXPLOSION_SIZE // 2, "y": enemy["rect"].centery - EXPLOSION_SIZE // 2, "timer": EXPLOSION_DURATION})
                        EXPLOSION_SOUND.play()
                        enemies.remove(enemy)
                        score += 10
                        hit = True
                        break
                # Check player bullet vs enemy bullet
                if not hit:
                    for eb in enemy_bullets:
                        if bullet.colliderect(eb):
                            enemy_bullets.remove(eb)
                            ammo = min(AMMO_MAX, ammo + 2)
                            hit = True
                            break
                if not hit:
                    remaining_bullets.append(bullet)
            bullets = remaining_bullets

            # Player picks up ammo drops
            for drop in ammo_drops[:]:
                if player.colliderect(drop["rect"]):
                    gained = min(drop["amount"], AMMO_MAX - ammo)
                    ammo += gained
                    pickup_notifications.append({
                        "text": f"+{gained}",
                        "timer": NOTIFICATION_DURATION,
                        "y_offset": 0.0,
                        "color": (255, 255, 0),
                    })
                    ammo_drops.remove(drop)
                    PICKUP_SOUND.play()

            # Update supply pack timers, remove expired ones
            for pack in supply_packs:
                pack["timer"] -= 1
            supply_packs = [p for p in supply_packs if p["timer"] > 0]

            # Player picks up supply packs
            for pack in supply_packs[:]:
                if player.colliderect(pack["rect"]):
                    supply_packs.remove(pack)
                    PICKUP_SOUND.play()
                    roll = random.random()
                    if player_shield_enabled:
                        # Shield ON: 1/3 HP, 1/3 shield, 1/3 ammo
                        if roll < 1 / 3:
                            if hp < HP_MAX:
                                hp += 1
                                pickup_notifications.append({
                                    "text": "+1 HP",
                                    "timer": NOTIFICATION_DURATION,
                                    "y_offset": 0.0,
                                    "color": (255, 0, 0),
                                })
                            else:
                                pickup_notifications.append({
                                    "text": "HP Full",
                                    "timer": NOTIFICATION_DURATION,
                                    "y_offset": 0.0,
                                    "color": (255, 0, 0),
                                })
                        elif roll < 2 / 3:
                            if shield < SHIELD_MAX:
                                shield += 1
                                pickup_notifications.append({
                                    "text": "+1 Shield",
                                    "timer": NOTIFICATION_DURATION,
                                    "y_offset": 0.0,
                                    "color": SHIELD_COLOR,
                                })
                            else:
                                pickup_notifications.append({
                                    "text": "Shield Full",
                                    "timer": NOTIFICATION_DURATION,
                                    "y_offset": 0.0,
                                    "color": SHIELD_COLOR,
                                })
                        else:
                            ammo = AMMO_MAX
                            pickup_notifications.append({
                                "text": "Ammo Full",
                                "timer": NOTIFICATION_DURATION,
                                "y_offset": 0.0,
                                "color": (255, 255, 0),
                            })
                    else:
                        # Shield OFF: 50% HP, 50% ammo
                        if roll < 0.5:
                            if hp < HP_MAX:
                                hp += 1
                                pickup_notifications.append({
                                    "text": "+1 HP",
                                    "timer": NOTIFICATION_DURATION,
                                    "y_offset": 0.0,
                                    "color": (255, 0, 0),
                                })
                            else:
                                pickup_notifications.append({
                                    "text": "HP Full",
                                    "timer": NOTIFICATION_DURATION,
                                    "y_offset": 0.0,
                                    "color": (255, 0, 0),
                                })
                        else:
                            ammo = AMMO_MAX
                            pickup_notifications.append({
                                "text": "Ammo Full",
                                "timer": NOTIFICATION_DURATION,
                                "y_offset": 0.0,
                                "color": (255, 255, 0),
                            })

            # Update pickup notifications (float upward and fade out)
            for notif in pickup_notifications:
                notif["timer"] -= 1
                notif["y_offset"] += 0.5
            pickup_notifications = [n for n in pickup_notifications if n["timer"] > 0]

            # Meteoroid spawning, movement, and collision
            if meteoroid_enabled:
                meteoroid_timer += 1
                current_meteoroid_interval = max(METEOROID_SPAWN_MIN, METEOROID_SPAWN_START - difficulty * (METEOROID_SPAWN_START - METEOROID_SPAWN_MIN) / (SPAWN_INTERVAL_START - SPAWN_INTERVAL_MIN))
                if meteoroid_timer >= current_meteoroid_interval:
                    meteoroid_timer = 0
                    mx = random.randint(0, SCREEN_WIDTH - METEOROID_SIZE)
                    meteoroids.append(pygame.Rect(mx, -METEOROID_SIZE, METEOROID_SIZE, METEOROID_SIZE))
            for m in meteoroids:
                m.y += current_enemy_speed
            meteoroids = [m for m in meteoroids if m.top < SCREEN_HEIGHT]

            # Player bullet vs meteoroid
            for m in meteoroids[:]:
                for bullet in bullets[:]:
                    if bullet.colliderect(m):
                        explosions.append({"x": m.centerx - EXPLOSION_SIZE // 2, "y": m.centery - EXPLOSION_SIZE // 2, "timer": EXPLOSION_DURATION})
                        EXPLOSION_SOUND.play()
                        meteoroids.remove(m)
                        bullets.remove(bullet)
                        score += 5
                        break

            # Meteoroid hits player
            for m in meteoroids[:]:
                if m.colliderect(player):
                    explosions.append({"x": m.centerx - EXPLOSION_SIZE // 2, "y": m.centery - EXPLOSION_SIZE // 2, "timer": EXPLOSION_DURATION})
                    EXPLOSION_SOUND.play()
                    meteoroids.remove(m)
                    if shield > 0:
                        shield -= 1
                    else:
                        hp -= 1
                        if hp <= 0:
                            if score > best_score:
                                best_score = score
                            if survive_frames > best_time:
                                best_time = survive_frames
                            save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                            explosions.append({"x": player.centerx - EXPLOSION_SIZE // 2, "y": player.centery - EXPLOSION_SIZE // 2, "timer": EXPLOSION_DURATION})
                            EXPLOSION_SOUND.play()
                            state = "game_over"

            # Enemy-player collision
            for enemy in enemies[:]:
                if enemy["rect"].colliderect(player):
                    explosions.append({"x": enemy["rect"].centerx - EXPLOSION_SIZE // 2, "y": enemy["rect"].centery - EXPLOSION_SIZE // 2, "timer": EXPLOSION_DURATION})
                    EXPLOSION_SOUND.play()
                    enemies.remove(enemy)
                    if ammo == 0:
                        score += 10
                        ammo += 10
                        pickup_notifications.append({
                            "text": "+10",
                            "timer": NOTIFICATION_DURATION,
                            "y_offset": 0.0,
                            "color": (255, 255, 0),
                        })
                    # Take damage (shield first, then hp)
                    if shield > 0:
                        shield -= 1
                    else:
                        hp -= 1
                        if hp <= 0:
                            if score > best_score:
                                best_score = score
                            if survive_frames > best_time:
                                best_time = survive_frames
                            save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index, meteoroid_enabled, muted)
                            explosions.append({"x": player.centerx - EXPLOSION_SIZE // 2, "y": player.centery - EXPLOSION_SIZE // 2, "timer": EXPLOSION_DURATION})
                            EXPLOSION_SOUND.play()
                            state = "game_over"

            # Update explosions
            for exp in explosions:
                exp["timer"] -= 1
            explosions = [e for e in explosions if e["timer"] > 0]

        # --- Step 3: Draw ---
        screen.blit(BG_IMAGES[bg_index], (0, 0))

        if state == "menu":
            # Title
            text_color = (255, 255, 255)
            secondary_color = (200, 200, 200)
            title_text = title_font.render("2D Shooting Game", True, text_color)
            title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60))
            screen.blit(title_text, title_rect)

            mouse_pos = pygame.mouse.get_pos()
            draw_button(screen, start_button, "START", BUTTON_COLOR, BUTTON_HOVER_COLOR, mouse_pos)
            draw_button(screen, settings_button, "SETTINGS", NEUTRAL_BUTTON_COLOR, NEUTRAL_BUTTON_HOVER_COLOR, mouse_pos)
            draw_button(screen, quit_button, "QUIT", QUIT_BUTTON_COLOR, QUIT_BUTTON_HOVER_COLOR, mouse_pos)

            # Best records below buttons
            best_y = quit_button.bottom + 30
            bs_text = small_font.render(f"Best Score: {best_score}", True, secondary_color)
            bs_rect = bs_text.get_rect(center=(SCREEN_WIDTH // 2, best_y))
            screen.blit(bs_text, bs_rect)
            bt_text = small_font.render(f"Best Time: {format_time(best_time)}", True, secondary_color)
            bt_rect = bt_text.get_rect(center=(SCREEN_WIDTH // 2, best_y + 30))
            screen.blit(bt_text, bt_rect)

        elif state == "settings":
            # Title
            text_color = (255, 255, 255)
            settings_title = title_font.render("Settings", True, text_color)
            settings_title_rect = settings_title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 150))
            screen.blit(settings_title, settings_title_rect)

            mouse_pos = pygame.mouse.get_pos()

            score_label = f"Reset Best Score ({best_score})"
            time_label = f"Reset Best Time ({format_time(best_time)})"
            draw_button(screen, reset_score_button, score_label, QUIT_BUTTON_COLOR, QUIT_BUTTON_HOVER_COLOR, mouse_pos, small_font)
            draw_button(screen, reset_time_button, time_label, QUIT_BUTTON_COLOR, QUIT_BUTTON_HOVER_COLOR, mouse_pos, small_font)
            # Background toggle
            bg_label = f"Background: {bg_index + 1} / 3"
            draw_button(screen, bg_toggle_button, bg_label, NEUTRAL_BUTTON_COLOR, NEUTRAL_BUTTON_HOVER_COLOR, mouse_pos, small_font)
            draw_button(screen, difficulty_button, "Difficulty", NEUTRAL_BUTTON_COLOR, NEUTRAL_BUTTON_HOVER_COLOR, mouse_pos)
            # Mute toggle
            mute_label = "Mute: ON" if muted else "Mute: OFF"
            mute_c = TOGGLE_ON_COLOR if muted else TOGGLE_OFF_COLOR
            mute_hc = TOGGLE_ON_HOVER if muted else TOGGLE_OFF_HOVER
            draw_button(screen, mute_button, mute_label, mute_c, mute_hc, mouse_pos)
            draw_button(screen, settings_back_button, "BACK", NEUTRAL_BUTTON_COLOR, NEUTRAL_BUTTON_HOVER_COLOR, mouse_pos)

        elif state == "difficulty":
            # Title
            text_color = (255, 255, 255)
            diff_title = title_font.render("Difficulty", True, text_color)
            diff_title_rect = diff_title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
            screen.blit(diff_title, diff_title_rect)

            mouse_pos = pygame.mouse.get_pos()

            # Enemy bullets toggle
            if enemy_bullets_enabled:
                label = "Enemy Bullets: ON"
                draw_button(screen, enemy_bullets_toggle, label, TOGGLE_ON_COLOR, TOGGLE_ON_HOVER, mouse_pos, small_font)
            else:
                label = "Enemy Bullets: OFF"
                draw_button(screen, enemy_bullets_toggle, label, TOGGLE_OFF_COLOR, TOGGLE_OFF_HOVER, mouse_pos, small_font)

            # Player shield toggle
            if player_shield_enabled:
                label = "Player Shield: ON"
                draw_button(screen, player_shield_toggle, label, TOGGLE_ON_COLOR, TOGGLE_ON_HOVER, mouse_pos, small_font)
            else:
                label = "Player Shield: OFF"
                draw_button(screen, player_shield_toggle, label, TOGGLE_OFF_COLOR, TOGGLE_OFF_HOVER, mouse_pos, small_font)

            # Meteoroid toggle
            if meteoroid_enabled:
                label = "Meteoroids: ON"
                draw_button(screen, meteoroid_toggle, label, TOGGLE_ON_COLOR, TOGGLE_ON_HOVER, mouse_pos, small_font)
            else:
                label = "Meteoroids: OFF"
                draw_button(screen, meteoroid_toggle, label, TOGGLE_OFF_COLOR, TOGGLE_OFF_HOVER, mouse_pos, small_font)

            draw_button(screen, diff_back_button, "BACK", NEUTRAL_BUTTON_COLOR, NEUTRAL_BUTTON_HOVER_COLOR, mouse_pos)

        elif state == "countdown":
            # Show player and countdown number
            screen.blit(PLAYER_IMG_STOP, player)
            if shield > 0:
                shield_rect = SHIELD_IMG.get_rect(center=player.center)
                screen.blit(SHIELD_IMG, shield_rect)
            seconds_left = countdown_timer // 60 + 1
            cd_text = countdown_font.render(str(seconds_left), True, (255, 255, 255))
            cd_rect = cd_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(cd_text, cd_rect)

        elif state == "playing":
            draw_game_scene()

        elif state == "paused":
            draw_game_scene()

            # Semi-transparent overlay
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(150)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))

            # "PAUSED" title
            pause_text = pause_title_font.render("PAUSED", True, (255, 255, 255))
            pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
            screen.blit(pause_text, pause_rect)

            mouse_pos = pygame.mouse.get_pos()
            draw_button(screen, pause_continue_button, "CONTINUE", BUTTON_COLOR, BUTTON_HOVER_COLOR, mouse_pos)
            draw_button(screen, pause_restart_button, "RESTART", NEUTRAL_BUTTON_COLOR, NEUTRAL_BUTTON_HOVER_COLOR, mouse_pos)
            draw_button(screen, pause_menu_button, "MENU", QUIT_BUTTON_COLOR, QUIT_BUTTON_HOVER_COLOR, mouse_pos)

        elif state == "resuming":
            draw_game_scene()
            seconds_left = countdown_timer // 60 + 1
            cd_text = countdown_font.render(str(seconds_left), True, (255, 255, 255))
            cd_rect = cd_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(cd_text, cd_rect)

        elif state == "game_over":
            # Draw and update lingering explosions
            for exp in explosions:
                screen.blit(EXPLOSION_IMG, (exp["x"], exp["y"]))
                exp["timer"] -= 1
            explosions = [e for e in explosions if e["timer"] > 0]

            text_color = (255, 255, 255)
            secondary_color = (200, 200, 200)

            text = game_over_font.render("GAME OVER", True, (255, 0, 0))
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(text, text_rect)

            score_text = font.render(f"Final Score: {score}", True, text_color)
            score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            screen.blit(score_text, score_rect)

            time_text = font.render(f"Survived: {format_time(survive_frames)}", True, text_color)
            time_rect = time_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 90))
            screen.blit(time_text, time_rect)

            bs_text = small_font.render(f"Best Score: {best_score}", True, secondary_color)
            bs_rect = bs_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 140))
            screen.blit(bs_text, bs_rect)
            bt_text = small_font.render(f"Best Time: {format_time(best_time)}", True, secondary_color)
            bt_rect = bt_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 170))
            screen.blit(bt_text, bt_rect)

            mouse_pos = pygame.mouse.get_pos()
            draw_button(screen, go_menu_button, "MENU", BUTTON_COLOR, BUTTON_HOVER_COLOR, mouse_pos)
            draw_button(screen, go_quit_button, "QUIT", QUIT_BUTTON_COLOR, QUIT_BUTTON_HOVER_COLOR, mouse_pos)

        pygame.display.flip()

        # Limit the loop to 60 frames per second
        clock.tick(60)

    # Quit Pygame and release resources
    pygame.quit()

