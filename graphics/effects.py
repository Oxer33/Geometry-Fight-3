# ✨ Effects - Geometry Fight 3
# Effetti visivi avanzati

import math
import random
import pygame
from typing import Tuple, List, Optional
from utils.config import COLORS, EFFECTS, PARTICLES
from utils.helpers import lerp, clamp, random_range

# ============================================
# 💥 PARTICELLE
# ============================================

class Particle:
    """Singola particella."""
    
    def __init__(self, x: float, y: float, vx: float, vy: float,
                 color: Tuple[int, int, int], size: float,
                 lifetime: int, gravity: float = 0):
        """
        Inizializza una particella.
        
        Args:
            x: Posizione X iniziale
            y: Posizione Y iniziale
            vx: Velocità X
            vy: Velocità Y
            color: Colore della particella
            size: Dimensione iniziale
            lifetime: Durata in millisecondi
            gravity: Gravità applicata
        """
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.size = size
        self.original_size = size
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.gravity = gravity
        self.alive = True
    
    def update(self, dt: float):
        """Aggiorna la particella."""
        # Applica gravità
        self.vy += self.gravity * dt
        
        # Aggiorna posizione
        self.x += self.vx * dt
        self.y += self.vy * dt
        
        # Aggiorna lifetime
        self.lifetime -= dt * 1000
        
        # Riduci dimensione
        life_ratio = self.lifetime / self.max_lifetime
        self.size = self.original_size * life_ratio
        
        # Controlla se è ancora viva
        if self.lifetime <= 0 or self.size <= 0:
            self.alive = False
    
    def draw(self, surface: pygame.Surface):
        """Disegna la particella."""
        if not self.alive:
            return
        
        # Calcola alpha basato sulla vita rimanente
        alpha = int(255 * (self.lifetime / self.max_lifetime))
        
        # Crea surface con alpha
        particle_surf = pygame.Surface((int(self.size * 2), int(self.size * 2)), pygame.SRCALPHA)
        pygame.draw.circle(particle_surf, (*self.color, alpha), 
                          (int(self.size), int(self.size)), int(self.size))
        
        surface.blit(particle_surf, (int(self.x - self.size), int(self.y - self.size)))


class ParticleSystem:
    """Sistema di particelle."""
    
    def __init__(self):
        """Inizializza il sistema di particelle."""
        self.particles: List[Particle] = []
    
    def update(self, dt: float):
        """Aggiorna tutte le particelle."""
        for particle in self.particles:
            particle.update(dt)
        
        # Rimuovi particelle morte
        self.particles = [p for p in self.particles if p.alive]
    
    def draw(self, surface: pygame.Surface):
        """Disegna tutte le particelle."""
        for particle in self.particles:
            particle.draw(surface)
    
    def emit(self, x: float, y: float, count: int, color: Tuple[int, int, int],
             speed_range: Tuple[float, float] = (1, 5),
             size_range: Tuple[float, float] = (2, 8),
             lifetime_range: Tuple[int, int] = (200, 500),
             gravity: float = 0, spread: float = 360):
        """
        Emette particelle.
        
        Args:
            x: Posizione X
            y: Posizione Y
            count: Numero di particelle
            color: Colore delle particelle
            speed_range: Range di velocità (min, max)
            size_range: Range di dimensioni (min, max)
            lifetime_range: Range di durata (min, max) in ms
            gravity: Gravità
            spread: Angolo di spread in gradi
        """
        for _ in range(count):
            angle = random_range(0, math.radians(spread))
            speed = random_range(speed_range[0], speed_range[1])
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            
            size = random_range(size_range[0], size_range[1])
            lifetime = random.randint(lifetime_range[0], lifetime_range[1])
            
            particle = Particle(x, y, vx, vy, color, size, lifetime, gravity)
            self.particles.append(particle)
    
    def emit_explosion(self, x: float, y: float, color: Tuple[int, int, int]):
        """Emette un'esplosione di particelle."""
        config = PARTICLES['explosion']
        self.emit(x, y, config['count'], color,
                 speed_range=(2, config['speed']),
                 size_range=config['size_range'],
                 lifetime_range=(200, config['lifetime']),
                 gravity=0.1)
    
    def emit_trail(self, x: float, y: float, color: Tuple[int, int, int]):
        """Emette una scia di particelle."""
        config = PARTICLES['trail']
        self.emit(x, y, config['count'], color,
                 speed_range=(0.5, config['speed']),
                 size_range=config['size_range'],
                 lifetime_range=(100, config['lifetime']),
                 spread=360)
    
    def emit_hit(self, x: float, y: float, color: Tuple[int, int, int]):
        """Emette particelle di impatto."""
        config = PARTICLES['hit']
        self.emit(x, y, config['count'], color,
                 speed_range=(3, config['speed']),
                 size_range=config['size_range'],
                 lifetime_range=(100, config['lifetime']),
                 spread=180)
    
    def clear(self):
        """Rimuove tutte le particelle."""
        self.particles.clear()


# ============================================
# 🌟 GLOW EFFECT
# ============================================

class GlowEffect:
    """Effetto glow."""
    
    def __init__(self, intensity: float = 0.8, blur_radius: int = 10):
        """
        Inizializza l'effetto glow.
        
        Args:
            intensity: Intensità del glow (0-1)
            blur_radius: Raggio del blur
        """
        self.intensity = intensity
        self.blur_radius = blur_radius
        self.enabled = EFFECTS['glow']['enabled']
    
    def apply(self, surface: pygame.Surface, color: Tuple[int, int, int],
              pos: Tuple[float, float], radius: float):
        """
        Applica l'effetto glow.
        
        Args:
            surface: Surface su cui applicare il glow
            color: Colore del glow
            pos: Posizione centrale
            radius: Raggio base
        """
        if not self.enabled:
            return
        
        # Crea surface per il glow
        glow_size = int(radius * 2 + self.blur_radius * 2)
        glow_surf = pygame.Surface((glow_size, glow_size), pygame.SRCALPHA)
        
        # Disegna cerchi concentrici con alpha decrescente
        for i in range(self.blur_radius, 0, -1):
            alpha = int(255 * self.intensity * (1 - i / self.blur_radius))
            glow_radius = radius + i
            pygame.draw.circle(glow_surf, (*color, alpha),
                             (glow_size // 2, glow_size // 2), int(glow_radius))
        
        # Blitta il glow
        surface.blit(glow_surf, (int(pos[0] - glow_size // 2), 
                                 int(pos[1] - glow_size // 2)))


# ============================================
# 📳 SCREEN SHAKE
# ============================================

class ScreenShake:
    """Effetto screen shake."""
    
    def __init__(self, intensity: float = 5, duration: int = 200):
        """
        Inizializza l'effetto screen shake.
        
        Args:
            intensity: Intensità dello shake
            duration: Durata in millisecondi
        """
        self.intensity = intensity
        self.duration = duration
        self.enabled = EFFECTS['screen_shake']['enabled']
        self.shaking = False
        self.start_time = 0
        self.offset_x = 0
        self.offset_y = 0
    
    def trigger(self, intensity: Optional[float] = None, duration: Optional[int] = None):
        """
        Attiva lo screen shake.
        
        Args:
            intensity: Intensità personalizzata
            duration: Durata personalizzata
        """
        if not self.enabled:
            return
        
        self.shaking = True
        self.start_time = pygame.time.get_ticks()
        if intensity is not None:
            self.intensity = intensity
        if duration is not None:
            self.duration = duration
    
    def update(self):
        """Aggiorna lo screen shake."""
        if not self.shaking:
            self.offset_x = 0
            self.offset_y = 0
            return
        
        current_time = pygame.time.get_ticks()
        elapsed = current_time - self.start_time
        
        if elapsed >= self.duration:
            self.shaking = False
            self.offset_x = 0
            self.offset_y = 0
            return
        
        # Calcola intensità decrescente
        progress = elapsed / self.duration
        current_intensity = self.intensity * (1 - progress)
        
        # Genera offset casuale
        self.offset_x = random_range(-current_intensity, current_intensity)
        self.offset_y = random_range(-current_intensity, current_intensity)
    
    def get_offset(self) -> Tuple[float, float]:
        """Restituisce l'offset corrente."""
        return (self.offset_x, self.offset_y)


# ============================================
# ⏱️ SLOW MOTION
# ============================================

class SlowMotion:
    """Effetto slow motion."""
    
    def __init__(self, factor: float = 0.3, duration: int = 500):
        """
        Inizializza l'effetto slow motion.
        
        Args:
            factor: Fattore di rallentamento (0-1)
            duration: Durata in millisecondi
        """
        self.factor = factor
        self.duration = duration
        self.enabled = EFFECTS['slow_motion']['enabled']
        self.active = False
        self.start_time = 0
    
    def trigger(self, factor: Optional[float] = None, duration: Optional[int] = None):
        """
        Attiva lo slow motion.
        
        Args:
            factor: Fattore personalizzato
            duration: Durata personalizzata
        """
        if not self.enabled:
            return
        
        self.active = True
        self.start_time = pygame.time.get_ticks()
        if factor is not None:
            self.factor = factor
        if duration is not None:
            self.duration = duration
    
    def update(self):
        """Aggiorna lo slow motion."""
        if not self.active:
            return
        
        current_time = pygame.time.get_ticks()
        if current_time - self.start_time >= self.duration:
            self.active = False
    
    def get_time_scale(self) -> float:
        """Restituisce il fattore di scala temporale."""
        if self.active:
            return self.factor
        return 1.0


# ============================================
# 🌈 CHROMATIC ABERRATION
# ============================================

class ChromaticAberration:
    """Effetto chromatic aberration."""
    
    def __init__(self, intensity: float = 3):
        """
        Inizializza l'effetto chromatic aberration.
        
        Args:
            intensity: Intensità dell'effetto
        """
        self.intensity = intensity
        self.enabled = EFFECTS['chromatic_aberration']['enabled']
    
    def apply(self, surface: pygame.Surface) -> pygame.Surface:
        """
        Applica l'effetto chromatic aberration.
        
        Args:
            surface: Surface originale
        
        Returns:
            Surface con effetto applicato
        """
        if not self.enabled:
            return surface
        
        width, height = surface.get_size()
        result = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # Canale rosso (shift sinistra)
        red_surf = surface.copy()
        red_surf.fill((255, 0, 0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        result.blit(red_surf, (-self.intensity, 0))
        
        # Canale verde (centro)
        green_surf = surface.copy()
        green_surf.fill((0, 255, 0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        result.blit(green_surf, (0, 0))
        
        # Canale blu (shift destra)
        blue_surf = surface.copy()
        blue_surf.fill((0, 0, 255, 0), special_flags=pygame.BLEND_RGBA_MULT)
        result.blit(blue_surf, (self.intensity, 0))
        
        return result


# ============================================
# 🎬 TRAIL EFFECT
# ============================================

class TrailEffect:
    """Effetto scia."""
    
    def __init__(self, max_length: int = 10, fade_speed: float = 0.1):
        """
        Inizializza l'effetto scia.
        
        Args:
            max_length: Lunghezza massima della scia
            fade_speed: Velocità di dissolvenza
        """
        self.max_length = max_length
        self.fade_speed = fade_speed
        self.positions: List[Tuple[float, float]] = []
        self.alpha_values: List[float] = []
    
    def update(self, x: float, y: float):
        """Aggiorna la posizione della scia."""
        self.positions.insert(0, (x, y))
        self.alpha_values.insert(0, 1.0)
        
        # Limita lunghezza
        if len(self.positions) > self.max_length:
            self.positions.pop()
            self.alpha_values.pop()
        
        # Aggiorna alpha
        for i in range(len(self.alpha_values)):
            self.alpha_values[i] -= self.fade_speed
            if self.alpha_values[i] < 0:
                self.alpha_values[i] = 0
    
    def draw(self, surface: pygame.Surface, color: Tuple[int, int, int], size: float):
        """Disegna la scia."""
        for i, (pos, alpha) in enumerate(zip(self.positions, self.alpha_values)):
            if alpha <= 0:
                continue
            
            trail_size = size * (1 - i / len(self.positions))
            trail_surf = pygame.Surface((int(trail_size * 2), int(trail_size * 2)), pygame.SRCALPHA)
            pygame.draw.circle(trail_surf, (*color, int(255 * alpha)),
                             (int(trail_size), int(trail_size)), int(trail_size))
            surface.blit(trail_surf, (int(pos[0] - trail_size), int(pos[1] - trail_size)))
    
    def clear(self):
        """Pulisce la scia."""
        self.positions.clear()
        self.alpha_values.clear()


# ============================================
# 🎨 BACKGROUND EFFECTS
# ============================================

class BackgroundGrid:
    """Griglia di sfondo animata."""
    
    def __init__(self, screen_width: int, screen_height: int,
                 cell_size: int = 50, color: Tuple[int, int, int] = (30, 30, 40)):
        """
        Inizializza la griglia di sfondo.
        
        Args:
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
            cell_size: Dimensione celle
            color: Colore della griglia
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.cell_size = cell_size
        self.color = color
        self.offset_x = 0
        self.offset_y = 0
    
    def update(self, dt: float, speed: float = 20):
        """Aggiorna la griglia."""
        self.offset_x = (self.offset_x + speed * dt) % self.cell_size
        self.offset_y = (self.offset_y + speed * dt) % self.cell_size
    
    def draw(self, surface: pygame.Surface):
        """Disegna la griglia."""
        # Linee verticali
        x = -self.offset_x
        while x < self.screen_width:
            pygame.draw.line(surface, self.color, (x, 0), (x, self.screen_height), 1)
            x += self.cell_size
        
        # Linee orizzontali
        y = -self.offset_y
        while y < self.screen_height:
            pygame.draw.line(surface, self.color, (0, y), (self.screen_width, y), 1)
            y += self.cell_size


class StarField:
    """Campo di stelle di sfondo."""
    
    def __init__(self, screen_width: int, screen_height: int, count: int = 100):
        """
        Inizializza il campo di stelle.
        
        Args:
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
            count: Numero di stelle
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.stars = []
        
        for _ in range(count):
            star = {
                'x': random_range(0, screen_width),
                'y': random_range(0, screen_height),
                'size': random_range(1, 3),
                'speed': random_range(10, 50),
                'brightness': random_range(0.3, 1.0),
                'twinkle_speed': random_range(1, 3),
            }
            self.stars.append(star)
    
    def update(self, dt: float, time: float):
        """Aggiorna le stelle."""
        for star in self.stars:
            star['y'] += star['speed'] * dt
            
            # Reset se esce dallo schermo
            if star['y'] > self.screen_height:
                star['y'] = 0
                star['x'] = random_range(0, self.screen_width)
    
    def draw(self, surface: pygame.Surface, time: float):
        """Disegna le stelle."""
        for star in self.stars:
            # Calcola twinkling
            twinkle = (math.sin(time * star['twinkle_speed']) + 1) / 2
            brightness = star['brightness'] * (0.5 + twinkle * 0.5)
            
            color_value = int(255 * brightness)
            color = (color_value, color_value, color_value)
            
            pygame.draw.circle(surface, color,
                             (int(star['x']), int(star['y'])), int(star['size']))
