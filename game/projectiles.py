# 💥 Projectiles - Geometry Fight 3
# Sistema dei proiettili

import math
import pygame
from typing import Tuple, List, Optional
from utils.config import PROJECTILES, COLORS
from utils.helpers import distance
from graphics.shapes import draw_glow_circle

# ============================================
# 💥 CLASSE PROIETTILE
# ============================================

class Projectile:
    """Classe per un singolo proiettile."""
    
    def __init__(self, x: float, y: float, vx: float, vy: float,
                 projectile_type: str = 'player', damage: Optional[float] = None):
        """
        Inizializza il proiettile.
        
        Args:
            x: Posizione X iniziale
            y: Posizione Y iniziale
            vx: Velocità X
            vy: Velocità Y
            projectile_type: Tipo di proiettile ('player' o 'enemy')
            damage: Danno personalizzato (opzionale)
        """
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.projectile_type = projectile_type
        
        # Carica configurazione
        config = PROJECTILES[projectile_type]
        self.size = config['size']
        self.speed = config['speed']
        self.damage = damage if damage is not None else config['damage']
        self.color_name = config['color']
        self.color = COLORS[self.color_name]
        
        # Calcola angolo per la rotazione
        self.angle = math.atan2(vy, vx)
        
        # Effetti
        self.trail_positions: List[Tuple[float, float]] = []
        self.max_trail_length = 5
        self.pulse_time = 0
        
        # Stato
        self.alive = True
        self.lifetime = 0
        self.max_lifetime = 3.0  # secondi
    
    def update(self, dt: float, screen_width: int, screen_height: int):
        """
        Aggiorna il proiettile.
        
        Args:
            dt: Delta time
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        if not self.alive:
            return
        
        # Salva posizione per il trail
        self.trail_positions.insert(0, (self.x, self.y))
        if len(self.trail_positions) > self.max_trail_length:
            self.trail_positions.pop()
        
        # Muovi proiettile
        self.x += self.vx * dt * 60
        self.y += self.vy * dt * 60
        
        # Aggiorna lifetime
        self.lifetime += dt
        if self.lifetime >= self.max_lifetime:
            self.alive = False
        
        # Controlla se fuori schermo
        margin = self.size * 2
        if (self.x < -margin or self.x > screen_width + margin or
            self.y < -margin or self.y > screen_height + margin):
            self.alive = False
        
        # Aggiorna pulse
        self.pulse_time += dt
    
    def draw(self, surface: pygame.Surface):
        """
        Disegna il proiettile.
        
        Args:
            surface: Surface su cui disegnare
        """
        if not self.alive:
            return
        
        # Disegna trail
        for i, (tx, ty) in enumerate(self.trail_positions):
            alpha = int(255 * (1 - i / len(self.trail_positions)) * 0.5)
            trail_size = self.size * (1 - i / len(self.trail_positions))
            
            trail_surf = pygame.Surface((int(trail_size * 2), int(trail_size * 2)), pygame.SRCALPHA)
            pygame.draw.circle(trail_surf, (*self.color, alpha),
                             (int(trail_size), int(trail_size)), int(trail_size))
            surface.blit(trail_surf, (int(tx - trail_size), int(ty - trail_size)))
        
        # Disegna glow
        glow_intensity = 0.6 + math.sin(self.pulse_time * 10) * 0.2
        draw_glow_circle(surface, self.color, (self.x, self.y),
                        self.size * 1.5, layers=2, intensity=glow_intensity)
        
        # Disegna proiettile
        pygame.draw.circle(surface, self.color,
                          (int(self.x), int(self.y)), int(self.size))
        
        # Centro brillante
        pygame.draw.circle(surface, COLORS['white'],
                          (int(self.x), int(self.y)), int(self.size * 0.4))
    
    def get_rect(self) -> pygame.Rect:
        """Restituisce il rettangolo di collisione."""
        return pygame.Rect(self.x - self.size, self.y - self.size,
                          self.size * 2, self.size * 2)
    
    def get_position(self) -> Tuple[float, float]:
        """Restituisce la posizione."""
        return (self.x, self.y)


# ============================================
# 🎯 GESTORE PROIETTILI
# ============================================

class ProjectileManager:
    """Gestore dei proiettili."""
    
    def __init__(self, screen_width: int, screen_height: int):
        """
        Inizializza il gestore dei proiettili.
        
        Args:
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        self.player_projectiles: List[Projectile] = []
        self.enemy_projectiles: List[Projectile] = []
    
    def update(self, dt: float):
        """
        Aggiorna tutti i proiettili.
        
        Args:
            dt: Delta time
        """
        # Aggiorna proiettili del giocatore
        for projectile in self.player_projectiles:
            projectile.update(dt, self.screen_width, self.screen_height)
        
        # Aggiorna proiettili nemici
        for projectile in self.enemy_projectiles:
            projectile.update(dt, self.screen_width, self.screen_height)
        
        # Rimuovi proiettili morti
        self.player_projectiles = [p for p in self.player_projectiles if p.alive]
        self.enemy_projectiles = [p for p in self.enemy_projectiles if p.alive]
    
    def add_player_projectile(self, x: float, y: float, vx: float, vy: float,
                              damage: Optional[float] = None):
        """
        Aggiunge un proiettile del giocatore.
        
        Args:
            x: Posizione X
            y: Posizione Y
            vx: Velocità X
            vy: Velocità Y
            damage: Danno personalizzato
        """
        projectile = Projectile(x, y, vx, vy, 'player', damage)
        self.player_projectiles.append(projectile)
    
    def add_enemy_projectile(self, x: float, y: float, vx: float, vy: float,
                             damage: Optional[float] = None):
        """
        Aggiunge un proiettile nemico.
        
        Args:
            x: Posizione X
            y: Posizione Y
            vx: Velocità X
            vy: Velocità Y
            damage: Danno personalizzato
        """
        projectile = Projectile(x, y, vx, vy, 'enemy', damage)
        self.enemy_projectiles.append(projectile)
    
    def draw(self, surface: pygame.Surface):
        """Disegna tutti i proiettili."""
        # Disegna proiettili del giocatore
        for projectile in self.player_projectiles:
            projectile.draw(surface)
        
        # Disegna proiettili nemici
        for projectile in self.enemy_projectiles:
            projectile.draw(surface)
    
    def get_player_projectiles(self) -> List[Projectile]:
        """Restituisce i proiettili del giocatore."""
        return self.player_projectiles
    
    def get_enemy_projectiles(self) -> List[Projectile]:
        """Restituisce i proiettili nemici."""
        return self.enemy_projectiles
    
    def clear_all(self):
        """Cancella tutti i proiettili."""
        self.player_projectiles.clear()
        self.enemy_projectiles.clear()
    
    def clear_player_projectiles(self):
        """Cancella i proiettili del giocatore."""
        self.player_projectiles.clear()
    
    def clear_enemy_projectiles(self):
        """Cancella i proiettili nemici."""
        self.enemy_projectiles.clear()
    
    def get_projectile_count(self) -> Tuple[int, int]:
        """
        Restituisce il numero di proiettili.
        
        Returns:
            Tupla (proiettili_giocatore, proiettili_nemici)
        """
        return (len(self.player_projectiles), len(self.enemy_projectiles))
