# 👾 Enemies - Geometry Fight 3
# Sistema dei nemici

import math
import random
import pygame
from typing import Tuple, List, Optional, Dict
from utils.config import ENEMIES, COLORS, SPAWN
from utils.helpers import distance, angle_between, normalize_vector, clamp, random_range, get_spawn_position
from graphics.shapes import draw_polygon, draw_triangle, draw_square, draw_pentagon, draw_hexagon, draw_star, draw_glow_circle

# ============================================
# 👾 CLASSE NEMICO BASE
# ============================================

class Enemy:
    """Classe base per i nemici."""
    
    def __init__(self, x: float, y: float, enemy_type: str = 'basic'):
        """
        Inizializza il nemico.
        
        Args:
            x: Posizione X
            y: Posizione Y
            enemy_type: Tipo di nemico
        """
        self.x = x
        self.y = y
        self.enemy_type = enemy_type
        
        # Carica configurazione
        config = ENEMIES.get(enemy_type, ENEMIES['basic'])
        self.size = config['size']
        self.speed = config['speed']
        self.max_health = config['health']
        self.health = self.max_health
        self.damage = config['damage']
        self.score_value = config['score']
        self.color_name = config['color']
        self.color = COLORS[self.color_name]
        
        # Movimento
        self.vx = 0
        self.vy = 0
        self.target_x = x
        self.target_y = y
        self.rotation = 0
        self.rotation_speed = random_range(-2, 2)
        
        # AI
        self.state = 'chase'  # chase, flee, circle, shoot
        self.state_timer = 0
        self.shoot_cooldown = config.get('shoot_cooldown', 0)
        self.last_shot = 0
        
        # Effetti
        self.hit_flash = 0
        self.pulse_time = random_range(0, math.pi * 2)
        self.spawn_animation = 1.0
        
        # Stato
        self.alive = True
    
    def update(self, dt: float, player_pos: Tuple[float, float],
               screen_width: int, screen_height: int):
        """
        Aggiorna il nemico.
        
        Args:
            dt: Delta time
            player_pos: Posizione del giocatore
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        if not self.alive:
            return
        
        # Aggiorna timers
        self.pulse_time += dt
        self.state_timer -= dt
        
        # Animazione spawn
        if self.spawn_animation > 0:
            self.spawn_animation -= dt * 2
            if self.spawn_animation < 0:
                self.spawn_animation = 0
        
        # Hit flash
        if self.hit_flash > 0:
            self.hit_flash -= dt * 5
        
        # Rotazione
        self.rotation += self.rotation_speed * dt
        
        # AI
        self._update_ai(dt, player_pos)
        
        # Movimento
        self.x += self.vx * dt * 60
        self.y += self.vy * dt * 60
        
        # Limita alla schermo (con margine)
        margin = self.size * 2
        self.x = clamp(self.x, -margin, screen_width + margin)
        self.y = clamp(self.y, -margin, screen_height + margin)
    
    def _update_ai(self, dt: float, player_pos: Tuple[float, float]):
        """
        Aggiorna l'AI del nemico.
        
        Args:
            dt: Delta time
            player_pos: Posizione del giocatore
        """
        dist = distance((self.x, self.y), player_pos)
        
        # Calcola direzione verso il giocatore
        dx = player_pos[0] - self.x
        dy = player_pos[1] - self.y
        
        if dist > 0:
            dx /= dist
            dy /= dist
        
        # Stato chase
        if self.state == 'chase':
            self.vx = dx * self.speed
            self.vy = dy * self.speed
            
            # Cambia stato se troppo vicino
            if dist < 150 and self.state_timer <= 0:
                self.state = random.choice(['circle', 'flee'])
                self.state_timer = random_range(1, 3)
        
        # Stato flee
        elif self.state == 'flee':
            self.vx = -dx * self.speed * 0.8
            self.vy = -dy * self.speed * 0.8
            
            if self.state_timer <= 0:
                self.state = 'chase'
                self.state_timer = random_range(2, 4)
        
        # Stato circle
        elif self.state == 'circle':
            # Muovi in cerchio attorno al giocatore
            angle = angle_between(player_pos, (self.x, self.y))
            angle += math.pi / 2  # Perpendicolare
            
            self.vx = math.cos(angle) * self.speed * 0.7
            self.vy = math.sin(angle) * self.speed * 0.7
            
            if self.state_timer <= 0:
                self.state = 'chase'
                self.state_timer = random_range(1, 2)
    
    def can_shoot(self) -> bool:
        """Verifica se il nemico può sparare."""
        if self.shoot_cooldown <= 0:
            return False
        
        current_time = pygame.time.get_ticks()
        return current_time - self.last_shot >= self.shoot_cooldown
    
    def shoot(self, target_pos: Tuple[float, float]) -> Optional[Tuple[float, float, float, float]]:
        """
        Esegue uno sparo.
        
        Args:
            target_pos: Posizione del bersaglio
        
        Returns:
            Tupla (x, y, vx, vy) del proiettile o None
        """
        if not self.can_shoot():
            return None
        
        self.last_shot = pygame.time.get_ticks()
        
        # Calcola direzione
        angle = angle_between((self.x, self.y), target_pos)
        bullet_speed = 8
        
        vx = math.cos(angle) * bullet_speed
        vy = math.sin(angle) * bullet_speed
        
        # Posizione di partenza
        offset = self.size + 5
        x = self.x + math.cos(angle) * offset
        y = self.y + math.sin(angle) * offset
        
        return (x, y, vx, vy)
    
    def take_damage(self, damage: float) -> bool:
        """
        Il nemico subisce danni.
        
        Args:
            damage: Quantità di danno
        
        Returns:
            True se il nemico è morto
        """
        if not self.alive:
            return False
        
        self.health -= damage
        self.hit_flash = 1.0
        
        if self.health <= 0:
            self.health = 0
            self.alive = False
            return True
        
        return False
    
    def draw(self, surface: pygame.Surface):
        """
        Disegna il nemico.
        
        Args:
            surface: Surface su cui disegnare
        """
        if not self.alive:
            return
        
        # Calcola dimensione con animazione spawn
        draw_size = self.size * (1 - self.spawn_animation * 0.5)
        
        # Colore con flash
        color = self.color
        if self.hit_flash > 0:
            flash_intensity = int(255 * self.hit_flash)
            color = (
                min(255, color[0] + flash_intensity),
                min(255, color[1] + flash_intensity),
                min(255, color[2] + flash_intensity),
            )
        
        # Disegna glow
        glow_intensity = 0.3 + math.sin(self.pulse_time * 2) * 0.1
        draw_glow_circle(surface, color, (self.x, self.y), 
                        draw_size * 1.5, layers=2, intensity=glow_intensity)
        
        # Disegna forma in base al tipo
        if self.enemy_type == 'basic':
            draw_square(surface, color, (self.x, self.y), draw_size, self.rotation, glow=True)
        elif self.enemy_type == 'fast':
            draw_triangle(surface, color, (self.x, self.y), draw_size, self.rotation, glow=True)
        elif self.enemy_type == 'tank':
            draw_hexagon(surface, color, (self.x, self.y), draw_size, self.rotation, glow=True)
        elif self.enemy_type == 'shooter':
            draw_pentagon(surface, color, (self.x, self.y), draw_size, self.rotation, glow=True)
        elif self.enemy_type == 'boss':
            draw_star(surface, color, (self.x, self.y), draw_size, draw_size * 0.5, 
                     6, self.rotation, glow=True)
        else:
            draw_polygon(surface, color, (self.x, self.y), draw_size, 4, self.rotation, glow=True)
        
        # Barra della salute (solo se danneggiato)
        if self.health < self.max_health:
            bar_width = self.size * 2
            bar_height = 4
            bar_x = self.x - bar_width / 2
            bar_y = self.y - self.size - 10
            
            # Sfondo
            pygame.draw.rect(surface, COLORS['dark_gray'],
                           (bar_x, bar_y, bar_width, bar_height))
            
            # Barra
            health_width = bar_width * (self.health / self.max_health)
            pygame.draw.rect(surface, COLORS['health_bar'],
                           (bar_x, bar_y, health_width, bar_height))
    
    def get_rect(self) -> pygame.Rect:
        """Restituisce il rettangolo di collisione."""
        return pygame.Rect(self.x - self.size, self.y - self.size,
                          self.size * 2, self.size * 2)
    
    def get_position(self) -> Tuple[float, float]:
        """Restituisce la posizione."""
        return (self.x, self.y)


# ============================================
# 👾 TIPI SPECIALI DI NEMICI
# ============================================

class BasicEnemy(Enemy):
    """Nemico base."""
    
    def __init__(self, x: float, y: float):
        super().__init__(x, y, 'basic')


class FastEnemy(Enemy):
    """Nemico veloce."""
    
    def __init__(self, x: float, y: float):
        super().__init__(x, y, 'fast')


class TankEnemy(Enemy):
    """Nemico tank."""
    
    def __init__(self, x: float, y: float):
        super().__init__(x, y, 'tank')


class ShooterEnemy(Enemy):
    """Nemico che spara."""
    
    def __init__(self, x: float, y: float):
        super().__init__(x, y, 'shooter')


class BossEnemy(Enemy):
    """Boss."""
    
    def __init__(self, x: float, y: float):
        super().__init__(x, y, 'boss')
        self.phase = 1
        self.phase_timer = 0
    
    def _update_ai(self, dt: float, player_pos: Tuple[float, float]):
        """AI speciale per il boss."""
        dist = distance((self.x, self.y), player_pos)
        
        # Cambia fase in base alla salute
        health_ratio = self.health / self.max_health
        
        if health_ratio < 0.3:
            self.phase = 3
            self.speed = ENEMIES['boss']['speed'] * 1.5
        elif health_ratio < 0.6:
            self.phase = 2
            self.speed = ENEMIES['boss']['speed'] * 1.2
        else:
            self.phase = 1
            self.speed = ENEMIES['boss']['speed']
        
        # Comportamento in base alla fase
        if self.phase == 1:
            # Insegue il giocatore
            dx = player_pos[0] - self.x
            dy = player_pos[1] - self.y
            if dist > 0:
                self.vx = (dx / dist) * self.speed
                self.vy = (dy / dist) * self.speed
        
        elif self.phase == 2:
            # Circonda e spara
            angle = angle_between(player_pos, (self.x, self.y))
            angle += math.pi / 4
            
            self.vx = math.cos(angle) * self.speed
            self.vy = math.sin(angle) * self.speed
        
        elif self.phase == 3:
            # Fase furiosa - movimento erratico
            self.state_timer -= dt
            if self.state_timer <= 0:
                self.state_timer = random_range(0.5, 1.5)
                angle = random_range(0, math.pi * 2)
                self.vx = math.cos(angle) * self.speed * 1.5
                self.vy = math.sin(angle) * self.speed * 1.5


# ============================================
# 🌊 GESTORE ENEMIES
# ============================================

class EnemyManager:
    """Gestore dei nemici."""
    
    def __init__(self, screen_width: int, screen_height: int):
        """
        Inizializza il gestore dei nemici.
        
        Args:
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        self.enemies: List[Enemy] = []
        self.enemy_bullets: List[Tuple[float, float, float, float]] = []
        
        # Spawn
        self.spawn_timer = SPAWN['initial_delay']
        self.spawn_delay = SPAWN['initial_delay']
        self.min_spawn_delay = SPAWN['min_delay']
        self.max_enemies = SPAWN['max_enemies']
        
        # Wave
        self.wave = 1
        self.wave_timer = 0
        self.wave_interval = SPAWN['wave_interval']
        self.boss_wave = SPAWN['boss_wave']
        self.boss_spawned = False
        
        # Statistiche
        self.total_killed = 0
    
    def update(self, dt: float, player_pos: Tuple[float, float]):
        """
        Aggiorna tutti i nemici.
        
        Args:
            dt: Delta time
            player_pos: Posizione del giocatore
        """
        # Aggiorna nemici
        for enemy in self.enemies:
            enemy.update(dt, player_pos, self.screen_width, self.screen_height)
            
            # Gestisci spari nemici
            bullet = enemy.shoot(player_pos)
            if bullet:
                self.enemy_bullets.append(bullet)
        
        # Rimuovi nemici morti
        dead_enemies = [e for e in self.enemies if not e.alive]
        self.total_killed += len(dead_enemies)
        self.enemies = [e for e in self.enemies if e.alive]
        
        # Aggiorna proiettili nemici
        self._update_bullets(dt)
        
        # Spawn nemici
        self._update_spawning(dt)
        
        # Aggiorna wave
        self._update_waves(dt)
    
    def _update_bullets(self, dt: float):
        """Aggiorna i proiettili nemici."""
        bullets_to_remove = []
        
        for i, (x, y, vx, vy) in enumerate(self.enemy_bullets):
            # Muovi proiettile
            x += vx * dt * 60
            y += vy * dt * 60
            
            # Controlla se fuori schermo
            if (x < -50 or x > self.screen_width + 50 or
                y < -50 or y > self.screen_height + 50):
                bullets_to_remove.append(i)
            else:
                self.enemy_bullets[i] = (x, y, vx, vy)
        
        # Rimuovi proiettili fuori schermo
        for i in reversed(bullets_to_remove):
            self.enemy_bullets.pop(i)
    
    def _update_spawning(self, dt: float):
        """Gestisce lo spawn dei nemici."""
        self.spawn_timer -= dt * 1000
        
        if self.spawn_timer <= 0 and len(self.enemies) < self.max_enemies:
            self._spawn_enemy()
            self.spawn_timer = self.spawn_delay
    
    def _update_waves(self, dt: float):
        """Gestisce le wave."""
        self.wave_timer += dt * 1000
        
        if self.wave_timer >= self.wave_interval:
            self.wave_timer = 0
            self.wave += 1
            
            # Riduci delay di spawn
            self.spawn_delay = max(self.min_spawn_delay, 
                                  self.spawn_delay * 0.9)
            
            # Aumenta max nemici
            self.max_enemies = min(30, self.max_enemies + 2)
            
            # Reset boss
            self.boss_spawned = False
            
            # Spawn boss ogni N wave
            if self.wave % self.boss_wave == 0:
                self._spawn_boss()
    
    def _spawn_enemy(self):
        """Spawna un nemico casuale."""
        # Posizione di spawn
        pos = get_spawn_position(self.screen_width, self.screen_height)
        
        # Tipo di nemico basato sulla wave
        enemy_types = ['basic']
        
        if self.wave >= 2:
            enemy_types.append('fast')
        if self.wave >= 3:
            enemy_types.append('shooter')
        if self.wave >= 4:
            enemy_types.append('tank')
        
        enemy_type = random.choice(enemy_types)
        
        # Crea nemico
        if enemy_type == 'basic':
            enemy = BasicEnemy(pos[0], pos[1])
        elif enemy_type == 'fast':
            enemy = FastEnemy(pos[0], pos[1])
        elif enemy_type == 'shooter':
            enemy = ShooterEnemy(pos[0], pos[1])
        elif enemy_type == 'tank':
            enemy = TankEnemy(pos[0], pos[1])
        else:
            enemy = Enemy(pos[0], pos[1], enemy_type)
        
        self.enemies.append(enemy)
    
    def _spawn_boss(self):
        """Spawna un boss."""
        if self.boss_spawned:
            return
        
        # Posizione al centro superiore
        x = self.screen_width / 2
        y = -100
        
        boss = BossEnemy(x, y)
        self.enemies.append(boss)
        self.boss_spawned = True
    
    def draw(self, surface: pygame.Surface):
        """Disegna tutti i nemici e i loro proiettili."""
        # Disegna nemici
        for enemy in self.enemies:
            enemy.draw(surface)
        
        # Disegna proiettili nemici
        for x, y, vx, vy in self.enemy_bullets:
            pygame.draw.circle(surface, COLORS['enemy_red'], 
                             (int(x), int(y)), 6)
    
    def get_enemies(self) -> List[Enemy]:
        """Restituisce la lista dei nemici."""
        return self.enemies
    
    def get_enemy_bullets(self) -> List[Tuple[float, float, float, float]]:
        """Restituisce la lista dei proiettili nemici."""
        return self.enemy_bullets
    
    def clear_bullets(self):
        """Cancella tutti i proiettili nemici."""
        self.enemy_bullets.clear()
    
    def get_wave(self) -> int:
        """Restituisce la wave corrente."""
        return self.wave
    
    def get_enemy_count(self) -> int:
        """Restituisce il numero di nemici vivi."""
        return len(self.enemies)
