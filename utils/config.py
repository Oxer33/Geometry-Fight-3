# ⚙️ Configurazioni - Geometry Fight 3
# Tutte le costanti e configurazioni del gioco

import pygame

# ============================================
# 📺 DISPLAY
# ============================================
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
FPS = 60
TITLE = "Geometry Fight 3"
FULLSCREEN = False

# ============================================
# 🎨 COLORI
# ============================================
# Colori principali
COLORS = {
    # Primari
    'cyan': (0, 212, 255),
    'pink': (255, 0, 110),
    'purple': (131, 56, 236),
    'gold': (255, 190, 11),
    
    # Base
    'black': (10, 10, 15),
    'white': (255, 255, 255),
    'dark_gray': (30, 30, 40),
    'gray': (100, 100, 120),
    'light_gray': (200, 200, 210),
    
    # Nemici
    'enemy_red': (255, 80, 80),
    'enemy_green': (80, 255, 120),
    'enemy_blue': (80, 150, 255),
    'enemy_yellow': (255, 220, 80),
    'enemy_purple': (200, 80, 255),
    
    # UI
    'health_bar': (255, 80, 80),
    'shield_bar': (80, 180, 255),
    'energy_bar': (255, 220, 80),
    'background': (10, 10, 15),
}

# ============================================
# 🎮 GIOCATORE
# ============================================
PLAYER = {
    'size': 30,
    'speed': 8,
    'acceleration': 0.5,
    'friction': 0.9,
    'max_health': 100,
    'max_shield': 50,
    'max_energy': 100,
    'energy_regen': 0.5,
    'shoot_cooldown': 150,  # millisecondi
    'dash_speed': 25,
    'dash_duration': 200,  # millisecondi
    'dash_cooldown': 1000,  # millisecondi
    'invincibility_duration': 1000,  # millisecondi
}

# ============================================
# 👾 NEMICI
# ============================================
ENEMIES = {
    'basic': {
        'size': 25,
        'speed': 3,
        'health': 30,
        'damage': 10,
        'score': 100,
        'color': 'enemy_red',
    },
    'fast': {
        'size': 20,
        'speed': 6,
        'health': 20,
        'damage': 5,
        'score': 150,
        'color': 'enemy_green',
    },
    'tank': {
        'size': 40,
        'speed': 1.5,
        'health': 100,
        'damage': 20,
        'score': 200,
        'color': 'enemy_blue',
    },
    'shooter': {
        'size': 25,
        'speed': 2,
        'health': 40,
        'damage': 15,
        'score': 250,
        'color': 'enemy_yellow',
        'shoot_cooldown': 2000,
    },
    'boss': {
        'size': 80,
        'speed': 1,
        'health': 500,
        'damage': 30,
        'score': 1000,
        'color': 'enemy_purple',
    },
}

# ============================================
# 💥 PROIETTILI
# ============================================
PROJECTILES = {
    'player': {
        'size': 8,
        'speed': 15,
        'damage': 15,
        'color': 'cyan',
    },
    'enemy': {
        'size': 6,
        'speed': 8,
        'damage': 10,
        'color': 'enemy_red',
    },
}

# ============================================
# ✨ PARTICELLE
# ============================================
PARTICLES = {
    'explosion': {
        'count': 30,
        'speed': 5,
        'lifetime': 500,  # millisecondi
        'size_range': (2, 8),
    },
    'trail': {
        'count': 3,
        'speed': 1,
        'lifetime': 300,
        'size_range': (2, 4),
    },
    'hit': {
        'count': 15,
        'speed': 8,
        'lifetime': 200,
        'size_range': (1, 5),
    },
}

# ============================================
# 🎁 POWER-UPS
# ============================================
POWERUPS = {
    'health': {
        'size': 20,
        'color': 'health_bar',
        'effect': 30,
        'duration': 0,
        'spawn_chance': 0.3,
    },
    'shield': {
        'size': 20,
        'color': 'shield_bar',
        'effect': 25,
        'duration': 0,
        'spawn_chance': 0.2,
    },
    'energy': {
        'size': 20,
        'color': 'energy_bar',
        'effect': 50,
        'duration': 0,
        'spawn_chance': 0.25,
    },
    'speed': {
        'size': 20,
        'color': 'gold',
        'effect': 1.5,
        'duration': 5000,
        'spawn_chance': 0.15,
    },
    'damage': {
        'size': 20,
        'color': 'pink',
        'effect': 2,
        'duration': 5000,
        'spawn_chance': 0.1,
    },
}

# ============================================
# 🌟 EFFETTI VISIVI
# ============================================
EFFECTS = {
    'glow': {
        'enabled': True,
        'intensity': 0.8,
        'blur_radius': 10,
    },
    'screen_shake': {
        'enabled': True,
        'intensity': 5,
        'duration': 200,
    },
    'slow_motion': {
        'enabled': True,
        'factor': 0.3,
        'duration': 500,
    },
    'chromatic_aberration': {
        'enabled': False,
        'intensity': 3,
    },
}

# ============================================
# 🔊 AUDIO
# ============================================
AUDIO = {
    'master_volume': 0.7,
    'music_volume': 0.5,
    'sfx_volume': 0.8,
    'sounds': {
        'shoot': 'shoot.wav',
        'hit': 'hit.wav',
        'explosion': 'explosion.wav',
        'powerup': 'powerup.wav',
        'dash': 'dash.wav',
        'death': 'death.wav',
        'menu_select': 'menu_select.wav',
        'menu_hover': 'menu_hover.wav',
    },
    'music': {
        'menu': 'menu_music.ogg',
        'gameplay': 'gameplay_music.ogg',
        'boss': 'boss_music.ogg',
    },
}

# ============================================
# 📊 SPAWN
# ============================================
SPAWN = {
    'initial_delay': 2000,  # millisecondi
    'min_delay': 500,
    'max_enemies': 20,
    'wave_interval': 30000,  # millisecondi
    'boss_wave': 5,  # ogni N wave
}

# ============================================
# 🏆 PUNTEGGIO
# ============================================
SCORE = {
    'combo_timeout': 2000,  # millisecondi
    'combo_multiplier': {
        1: 1.0,
        2: 1.5,
        3: 2.0,
        5: 3.0,
        10: 5.0,
    },
    'time_bonus': 10,  # punti per secondo
}

# ============================================
# 🎯 CONTROLLI
# ============================================
CONTROLS = {
    'keyboard': {
        'up': pygame.K_w,
        'down': pygame.K_s,
        'left': pygame.K_a,
        'right': pygame.K_d,
        'shoot': pygame.K_SPACE,
        'dash': pygame.K_LSHIFT,
        'ability': pygame.K_e,
        'pause': pygame.K_p,
        'menu': pygame.K_ESCAPE,
    },
    'controller': {
        'deadzone': 0.2,
        'shoot': 0,  # A button
        'dash': 1,   # B button
        'ability': 2, # X button
        'pause': 7,   # Start button
        'menu': 6,    # Select button
    },
}

# ============================================
# 📝 FONT
# ============================================
FONTS = {
    'title': 'Orbitron-Bold.ttf',
    'text': 'RobotoMono-Regular.ttf',
    'sizes': {
        'title': 72,
        'subtitle': 48,
        'heading': 36,
        'body': 24,
        'small': 18,
        'tiny': 14,
    },
}

# ============================================
# 🎬 GAME STATES
# ============================================
class GameState:
    MENU = 'menu'
    PLAYING = 'playing'
    PAUSED = 'paused'
    GAME_OVER = 'game_over'
    LOADING = 'loading'
    SETTINGS = 'settings'
