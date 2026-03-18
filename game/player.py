# 🎮 Player - Geometry Fight 3
# Gestione del giocatore

import math
import pygame
from typing import Tuple, List, Optional
from utils.config import PLAYER, COLORS, CONTROLS
from utils.helpers import normalize_vector, clamp, distance, angle_between
from graphics.shapes import draw_triangle, draw_glow_circle
from graphics.effects import TrailEffect

# ============================================
# 🎮 CLASSE GIOCATORE
# ============================================

class Player:
    """Classe del giocatore."""
    
    def __init__(self, x: float, y: float):
        """
        Inizializza il giocatore.
        
        Args:
            x: Posizione X iniziale
            y: Posizione Y iniziale
        """
        # Posizione e movimento
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.speed = PLAYER['speed']
        self.acceleration = PLAYER['acceleration']
        self.friction = PLAYER['friction']
        
        # Dimensioni
        self.size = PLAYER['size']
        self.rotation = 0
        
        # Stats
        self.max_health = PLAYER['max_health']
        self.health = self.max_health
        self.max_shield = PLAYER['max_shield']
        self.shield = self.max_shield
        self.max_energy = PLAYER['max_energy']
        self.energy = self.max_energy
        self.energy_regen = PLAYER['energy_regen']
        
        # Combattimento
        self.damage = PLAYER.get('damage', 15)
        self.damage_multiplier = 1.0
        self.shoot_cooldown = PLAYER['shoot_cooldown']
        self.last_shot = 0
        
        # Dash
        self.dash_speed = PLAYER['dash_speed']
        self.dash_duration = PLAYER['dash_duration']
        self.dash_cooldown = PLAYER['dash_cooldown']
        self.last_dash = 0
        self.is_dashing = False
        self.dash_direction = (0, 0)
        self.dash_timer = 0
        
        # Invincibilità
        self.invincible = False
        self.invincibility_duration = PLAYER['invincibility_duration']
        self.invincibility_timer = 0
        
        # Effetti visivi
        self.trail = TrailEffect(max_length=8, fade_speed=0.15)
        self.pulse_time = 0
        self.hit_flash = 0
        
        # Stato
        self.alive = True
        self.score = 0
        self.combo = 0
        self.combo_timer = 0
        
        # Input
        self.input_vector = (0, 0)
        self.shooting = False
        self.dash_requested = False
    
    def handle_input(self, keys: pygame.key.ScancodeWrapper, 
                     mouse_pos: Tuple[float, float],
                     mouse_buttons: Tuple[bool, bool, bool]):
        """
        Gestisce l'input del giocatore.
        
        Args:
            keys: Tasti premuti
            mouse_pos: Posizione del mouse
            mouse_buttons: Stato dei pulsanti del mouse
        """
        # Movimento
        dx, dy = 0, 0
        
        if keys[CONTROLS['keyboard']['up']]:
            dy -= 1
        if keys[CONTROLS['keyboard']['down']]:
            dy += 1
        if keys[CONTROLS['keyboard']['left']]:
            dx -= 1
        if keys[CONTROLS['keyboard']['right']]:
            dx += 1
        
        # Normalizza il vettore di movimento
        if dx != 0 or dy != 0:
            self.input_vector = normalize_vector((dx, dy))
        else:
            self.input_vector = (0, 0)
        
        # Sparo
        self.shooting = mouse_buttons[0]  # Click sinistro
        
        # Dash
        if keys[CONTROLS['keyboard']['dash']] and not self.dash_requested:
            self.dash_requested = True
            self.request_dash()
        elif not keys[CONTROLS['keyboard']['dash']]:
            self.dash_requested = False
        
        # Rotazione verso il mouse
        self.rotation = angle_between((self.x, self.y), mouse_pos)
    
    def request_dash(self):
        """Richiede un dash."""
        current_time = pygame.time.get_ticks()
        
        if (current_time - self.last_dash >= self.dash_cooldown and 
            self.energy >= 20 and not self.is_dashing):
            
            self.is_dashing = True
            self.dash_timer = self.dash_duration
            self.last_dash = current_time
            self.energy -= 20
            
            # Direzione del dash
            if self.input_vector != (0, 0):
                self.dash_direction = self.input_vector
            else:
                # Dash nella direzione in cui si guarda
                self.dash_direction = (math.cos(self.rotation), math.sin(self.rotation))
            
            return True
        return False
    
    def update(self, dt: float, screen_width: int, screen_height: int):
        """
        Aggiorna il giocatore.
        
        Args:
            dt: Delta time
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        if not self.alive:
            return
        
        # Aggiorna timers
        self.pulse_time += dt
        
        # Gestisci dash
        if self.is_dashing:
            self.dash_timer -= dt * 1000
            if self.dash_timer <= 0:
                self.is_dashing = False
            else:
                # Movimento durante il dash
                self.vx = self.dash_direction[0] * self.dash_speed
                self.vy = self.dash_direction[1] * self.dash_speed
        else:
            # Movimento normale
            target_vx = self.input_vector[0] * self.speed
            target_vy = self.input_vector[1] * self.speed
            
            # Accelerazione
            self.vx += (target_vx - self.vx) * self.acceleration
            self.vy += (target_vy - self.vy) * self.acceleration
            
            # Attrito
            self.vx *= self.friction
            self.vy *= self.friction
        
        # Aggiorna posizione
        self.x += self.vx
        self.y += self.vy
        
        # Limita alla schermo
        self.x = clamp(self.x, self.size, screen_width - self.size)
        self.y = clamp(self.y, self.size, screen_height - self.size)
        
        # Rigenera energia
        if self.energy < self.max_energy:
            self.energy = min(self.max_energy, self.energy + self.energy_regen * dt)
        
        # Aggiorna invincibilità
        if self.invincible:
            self.invincibility_timer -= dt * 1000
            if self.invincibility_timer <= 0:
                self.invincible = False
        
        # Aggiorna hit flash
        if self.hit_flash > 0:
            self.hit_flash -= dt * 5
        
        # Aggiorna combo timer
        if self.combo_timer > 0:
            self.combo_timer -= dt
            if self.combo_timer <= 0:
                self.combo = 0
        
        # Aggiorna trail
        self.trail.update(self.x, self.y)
    
    def can_shoot(self) -> bool:
        """Verifica se il giocatore può sparare."""
        current_time = pygame.time.get_ticks()
        return current_time - self.last_shot >= self.shoot_cooldown
    
    def shoot(self) -> Optional[Tuple[float, float, float, float]]:
        """
        Esegue uno sparo.
        
        Returns:
            Tupla (x, y, vx, vy) del proiettile o None
        """
        if not self.can_shoot() or not self.shooting:
            return None
        
        self.last_shot = pygame.time.get_ticks()
        
        # Calcola direzione del proiettile
        bullet_speed = 15
        vx = math.cos(self.rotation) * bullet_speed
        vy = math.sin(self.rotation) * bullet_speed
        
        # Posizione di partenza (davanti al giocatore)
        offset = self.size + 5
        x = self.x + math.cos(self.rotation) * offset
        y = self.y + math.sin(self.rotation) * offset
        
        return (x, y, vx, vy)
    
    def take_damage(self, damage: float) -> bool:
        """
        Il giocatore subisce danni.
        
        Args:
            damage: Quantità di danno
        
        Returns:
            True se il giocatore è morto
        """
        if self.invincible or not self.alive:
            return False
        
        # Prima assorbi con lo scudo
        if self.shield > 0:
            shield_damage = min(self.shield, damage)
            self.shield -= shield_damage
            damage -= shield_damage
        
        # Poi con la salute
        if damage > 0:
            self.health -= damage
        
        # Attiva invincibilità
        self.invincible = True
        self.invincibility_timer = self.invincibility_duration
        
        # Hit flash
        self.hit_flash = 1.0
        
        # Controlla morte
        if self.health <= 0:
            self.health = 0
            self.alive = False
            return True
        
        return False
    
    def heal(self, amount: float):
        """
        Cura il giocatore.
        
        Args:
            amount: Quantità di cura
        """
        self.health = min(self.max_health, self.health + amount)
    
    def restore_shield(self, amount: float):
        """
        Ripristina lo scudo.
        
        Args:
            amount: Quantità da ripristinare
        """
        self.shield = min(self.max_shield, self.shield + amount)
    
    def restore_energy(self, amount: float):
        """
        Ripristina l'energia.
        
        Args:
            amount: Quantità da ripristinare
        """
        self.energy = min(self.max_energy, self.energy + amount)
    
    def add_score(self, points: int):
        """
        Aggiunge punteggio.
        
        Args:
            points: Punti da aggiungere
        """
        self.combo += 1
        self.combo_timer = 2.0  # secondi
        
        # Moltiplicatore combo
        multiplier = 1.0
        if self.combo >= 10:
            multiplier = 5.0
        elif self.combo >= 5:
            multiplier = 3.0
        elif self.combo >= 3:
            multiplier = 2.0
        elif self.combo >= 2:
            multiplier = 1.5
        
        self.score += int(points * multiplier)
    
    def draw(self, surface: pygame.Surface):
        """
        Disegna il giocatore.
        
        Args:
            surface: Surface su cui disegnare
        """
        if not self.alive:
            return
        
        # Disegna trail
        color = COLORS['cyan']
        if self.is_dashing:
            color = COLORS['gold']
        self.trail.draw(surface, color, self.size * 0.6)
        
        # Colore del giocatore
        player_color = COLORS['cyan']
        
        # Flash quando colpito
        if self.hit_flash > 0:
            flash_intensity = int(255 * self.hit_flash)
            player_color = (
                min(255, player_color[0] + flash_intensity),
                min(255, player_color[1] + flash_intensity),
                min(255, player_color[2] + flash_intensity),
            )
        
        # Lampeggia quando invincibile
        if self.invincible:
            if int(pygame.time.get_ticks() / 100) % 2 == 0:
                player_color = COLORS['white']
        
        # Disegna glow
        glow_intensity = 0.5 + math.sin(self.pulse_time * 3) * 0.2
        draw_glow_circle(surface, player_color, (self.x, self.y), 
                        self.size * 1.5, layers=3, intensity=glow_intensity)
        
        # Disegna il giocatore (triangolo)
        draw_triangle(surface, player_color, (self.x, self.y), 
                     self.size, self.rotation, glow=True)
        
        # Disegna scudo se presente
        if self.shield > 0:
            shield_alpha = int(100 * (self.shield / self.max_shield))
            shield_surf = pygame.Surface((self.size * 3, self.size * 3), pygame.SRCALPHA)
            pygame.draw.circle(shield_surf, (*COLORS['shield_bar'], shield_alpha),
                             (self.size * 1.5, self.size * 1.5), int(self.size * 1.5), 2)
            surface.blit(shield_surf, (int(self.x - self.size * 1.5), 
                                      int(self.y - self.size * 1.5)))
    
    def get_rect(self) -> pygame.Rect:
        """Restituisce il rettangolo di collisione."""
        return pygame.Rect(self.x - self.size, self.y - self.size,
                          self.size * 2, self.size * 2)
    
    def get_position(self) -> Tuple[float, float]:
        """Restituisce la posizione."""
        return (self.x, self.y)
    
    def get_health_ratio(self) -> float:
        """Restituisce il rapporto salute/max_salute."""
        return self.health / self.max_health
    
    def get_shield_ratio(self) -> float:
        """Restituisce il rapporto scudo/max_scudo."""
        return self.shield / self.max_shield
    
    def get_energy_ratio(self) -> float:
        """Restituisce il rapporto energia/max_energia."""
        return self.energy / self.max_energy
