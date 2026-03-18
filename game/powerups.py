# 🎁 Power-ups - Geometry Fight 3
# Sistema dei power-up

import math
import random
import pygame
from typing import Tuple, List, Optional
from utils.config import POWERUPS, COLORS
from utils.helpers import distance, random_range
from graphics.shapes import draw_glow_circle, draw_star, draw_hexagon

# ============================================
# 🎁 CLASSE POWER-UP
# ============================================

class PowerUp:
    """Classe per un singolo power-up."""
    
    def __init__(self, x: float, y: float, powerup_type: str):
        """
        Inizializza il power-up.
        
        Args:
            x: Posizione X
            y: Posizione Y
            powerup_type: Tipo di power-up
        """
        self.x = x
        self.y = y
        self.powerup_type = powerup_type
        
        # Carica configurazione
        config = POWERUPS[powerup_type]
        self.size = config['size']
        self.color = COLORS[config['color']]
        self.effect = config['effect']
        self.duration = config['duration']
        
        # Animazione
        self.rotation = 0
        self.rotation_speed = random_range(-3, 3)
        self.pulse_time = random_range(0, math.pi * 2)
        self.bob_offset = 0
        self.bob_speed = random_range(2, 4)
        self.spawn_animation = 1.0
        
        # Stato
        self.alive = True
        self.lifetime = 0
        self.max_lifetime = 15.0  # secondi prima di scomparire
        self.blink_timer = 0
    
    def update(self, dt: float):
        """
        Aggiorna il power-up.
        
        Args:
            dt: Delta time
        """
        if not self.alive:
            return
        
        # Animazione spawn
        if self.spawn_animation > 0:
            self.spawn_animation -= dt * 3
            if self.spawn_animation < 0:
                self.spawn_animation = 0
        
        # Rotazione
        self.rotation += self.rotation_speed * dt
        
        # Pulsazione
        self.pulse_time += dt * 3
        
        # Bobbing (movimento su e giù)
        self.bob_offset = math.sin(self.pulse_time * self.bob_speed) * 5
        
        # Lifetime
        self.lifetime += dt
        
        # Lampeggia quando sta per scomparire
        if self.lifetime > self.max_lifetime - 3:
            self.blink_timer += dt * 10
        
        # Scompare dopo il lifetime
        if self.lifetime >= self.max_lifetime:
            self.alive = False
    
    def draw(self, surface: pygame.Surface):
        """
        Disegna il power-up.
        
        Args:
            surface: Surface su cui disegnare
        """
        if not self.alive:
            return
        
        # Lampeggia
        if self.blink_timer > 0:
            if int(self.blink_timer) % 2 == 0:
                return
        
        # Posizione con bobbing
        draw_y = self.y + self.bob_offset
        
        # Dimensione con animazione spawn
        draw_size = self.size * (1 - self.spawn_animation * 0.5)
        
        # Disegna glow
        glow_intensity = 0.5 + math.sin(self.pulse_time) * 0.3
        draw_glow_circle(surface, self.color, (self.x, draw_y),
                        draw_size * 2, layers=3, intensity=glow_intensity)
        
        # Disegna forma in base al tipo
        if self.powerup_type == 'health':
            # Cuore (stella a 5 punte)
            draw_star(surface, self.color, (self.x, draw_y),
                     draw_size, draw_size * 0.5, 5, self.rotation, glow=True)
        elif self.powerup_type == 'shield':
            # Esagono
            draw_hexagon(surface, self.color, (self.x, draw_y),
                        draw_size, self.rotation, glow=True)
        elif self.powerup_type == 'energy':
            # Stella a 6 punte
            draw_star(surface, self.color, (self.x, draw_y),
                     draw_size, draw_size * 0.4, 6, self.rotation, glow=True)
        elif self.powerup_type == 'speed':
            # Freccia (triangolo)
            from graphics.shapes import draw_triangle
            draw_triangle(surface, self.color, (self.x, draw_y),
                         draw_size, self.rotation, glow=True)
        elif self.powerup_type == 'damage':
            # Stella a 4 punte
            draw_star(surface, self.color, (self.x, draw_y),
                     draw_size, draw_size * 0.3, 4, self.rotation, glow=True)
        else:
            # Cerchio default
            pygame.draw.circle(surface, self.color,
                             (int(self.x), int(draw_y)), int(draw_size))
    
    def get_rect(self) -> pygame.Rect:
        """Restituisce il rettangolo di collisione."""
        return pygame.Rect(self.x - self.size, self.y - self.size,
                          self.size * 2, self.size * 2)
    
    def get_position(self) -> Tuple[float, float]:
        """Restituisce la posizione."""
        return (self.x, self.y)


# ============================================
# 🎁 GESTORE POWER-UPS
# ============================================

class PowerUpManager:
    """Gestore dei power-up."""
    
    def __init__(self, screen_width: int, screen_height: int):
        """
        Inizializza il gestore dei power-up.
        
        Args:
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        self.powerups: List[PowerUp] = []
        
        # Spawn
        self.spawn_timer = 0
        self.spawn_interval = 10.0  # secondi
        self.max_powerups = 5
        
        # Power-up attivi sul giocatore
        self.active_effects: dict = {}
    
    def update(self, dt: float):
        """
        Aggiorna i power-up.
        
        Args:
            dt: Delta time
        """
        # Aggiorna power-up
        for powerup in self.powerups:
            powerup.update(dt)
        
        # Rimuovi power-up scaduti
        self.powerups = [p for p in self.powerups if p.alive]
        
        # Aggiorna timer spawn
        self.spawn_timer += dt
        
        # Spawna nuovi power-up
        if self.spawn_timer >= self.spawn_interval and len(self.powerups) < self.max_powerups:
            self.spawn_timer = 0
            self._spawn_powerup()
        
        # Aggiorna effetti attivi
        self._update_active_effects(dt)
    
    def _spawn_powerup(self):
        """Spawna un power-up casuale."""
        # Posizione casuale (non troppo vicina ai bordi)
        margin = 100
        x = random_range(margin, self.screen_width - margin)
        y = random_range(margin, self.screen_height - margin)
        
        # Tipo casuale basato sulle probabilità
        powerup_type = self._get_random_type()
        
        powerup = PowerUp(x, y, powerup_type)
        self.powerups.append(powerup)
    
    def _get_random_type(self) -> str:
        """
        Seleziona un tipo di power-up casuale.
        
        Returns:
            Tipo di power-up
        """
        # Calcola probabilità totali
        total_chance = sum(p['spawn_chance'] for p in POWERUPS.values())
        
        # Seleziona casualmente
        r = random.random() * total_chance
        cumulative = 0
        
        for powerup_type, config in POWERUPS.items():
            cumulative += config['spawn_chance']
            if r <= cumulative:
                return powerup_type
        
        return 'health'  # Default
    
    def _update_active_effects(self, dt: float):
        """Aggiorna gli effetti attivi."""
        effects_to_remove = []
        
        for effect_name, effect_data in self.active_effects.items():
            effect_data['remaining'] -= dt * 1000
            
            if effect_data['remaining'] <= 0:
                effects_to_remove.append(effect_name)
        
        for effect_name in effects_to_remove:
            del self.active_effects[effect_name]
    
    def check_collision(self, player_pos: Tuple[float, float],
                        player_size: float) -> Optional[PowerUp]:
        """
        Controlla collisioni con il giocatore.
        
        Args:
            player_pos: Posizione del giocatore
            player_size: Dimensione del giocatore
        
        Returns:
            Power-up raccolto o None
        """
        for powerup in self.powerups:
            if not powerup.alive:
                continue
            
            dist = distance(player_pos, powerup.get_position())
            if dist < player_size + powerup.size:
                powerup.alive = False
                return powerup
        
        return None
    
    def apply_effect(self, powerup: PowerUp, player) -> dict:
        """
        Applica l'effetto di un power-up al giocatore.
        
        Args:
            powerup: Power-up raccolto
            player: Giocatore
        
        Returns:
            Informazioni sull'effetto applicato
        """
        effect_info = {
            'type': powerup.powerup_type,
            'effect': powerup.effect,
            'duration': powerup.duration,
        }
        
        if powerup.powerup_type == 'health':
            player.heal(powerup.effect)
            effect_info['message'] = f"+{powerup.effect} Health"
        
        elif powerup.powerup_type == 'shield':
            player.restore_shield(powerup.effect)
            effect_info['message'] = f"+{powerup.effect} Shield"
        
        elif powerup.powerup_type == 'energy':
            player.restore_energy(powerup.effect)
            effect_info['message'] = f"+{powerup.effect} Energy"
        
        elif powerup.powerup_type == 'speed':
            player.speed *= powerup.effect
            self.active_effects['speed'] = {
                'remaining': powerup.duration,
                'original_value': player.speed / powerup.effect,
            }
            effect_info['message'] = "Speed Boost!"
        
        elif powerup.powerup_type == 'damage':
            player.damage_multiplier *= powerup.effect
            self.active_effects['damage'] = {
                'remaining': powerup.duration,
                'original_value': player.damage_multiplier / powerup.effect,
            }
            effect_info['message'] = "Damage Boost!"
        
        return effect_info
    
    def draw(self, surface: pygame.Surface):
        """Disegna tutti i power-up."""
        for powerup in self.powerups:
            powerup.draw(surface)
    
    def get_powerups(self) -> List[PowerUp]:
        """Restituisce la lista dei power-up."""
        return self.powerups
    
    def has_effect(self, effect_name: str) -> bool:
        """
        Verifica se un effetto è attivo.
        
        Args:
            effect_name: Nome dell'effetto
        
        Returns:
            True se l'effetto è attivo
        """
        return effect_name in self.active_effects
    
    def get_effect_remaining(self, effect_name: str) -> float:
        """
        Restituisce il tempo rimanente di un effetto.
        
        Args:
            effect_name: Nome dell'effetto
        
        Returns:
            Tempo rimanente in millisecondi
        """
        if effect_name in self.active_effects:
            return self.active_effects[effect_name]['remaining']
        return 0
    
    def clear_all(self):
        """Cancella tutti i power-up."""
        self.powerups.clear()
        self.active_effects.clear()
    
    def spawn_at_position(self, x: float, y: float, powerup_type: Optional[str] = None):
        """
        Spawna un power-up in una posizione specifica.
        
        Args:
            x: Posizione X
            y: Posizione Y
            powerup_type: Tipo specifico (opzionale)
        """
        if powerup_type is None:
            powerup_type = self._get_random_type()
        
        powerup = PowerUp(x, y, powerup_type)
        self.powerups.append(powerup)
