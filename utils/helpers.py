# 🛠️ Helpers - Geometry Fight 3
# Funzioni di utilità e helper

import math
import random
import pygame
from typing import Tuple, List, Optional

# ============================================
# 📐 MATEMATICA
# ============================================

def distance(pos1: Tuple[float, float], pos2: Tuple[float, float]) -> float:
    """
    Calcola la distanza euclidea tra due punti.
    
    Args:
        pos1: Prima posizione (x, y)
        pos2: Seconda posizione (x, y)
    
    Returns:
        Distanza tra i due punti
    """
    dx = pos2[0] - pos1[0]
    dy = pos2[1] - pos1[1]
    return math.sqrt(dx * dx + dy * dy)


def angle_between(pos1: Tuple[float, float], pos2: Tuple[float, float]) -> float:
    """
    Calcola l'angolo tra due punti in radianti.
    
    Args:
        pos1: Prima posizione (x, y)
        pos2: Seconda posizione (x, y)
    
    Returns:
        Angolo in radianti
    """
    dx = pos2[0] - pos1[0]
    dy = pos2[1] - pos1[1]
    return math.atan2(dy, dx)


def normalize_vector(vector: Tuple[float, float]) -> Tuple[float, float]:
    """
    Normalizza un vettore 2D.
    
    Args:
        vector: Vettore (x, y)
    
    Returns:
        Vettore normalizzato
    """
    length = math.sqrt(vector[0] ** 2 + vector[1] ** 2)
    if length == 0:
        return (0, 0)
    return (vector[0] / length, vector[1] / length)


def lerp(start: float, end: float, t: float) -> float:
    """
    Interpolazione lineare tra due valori.
    
    Args:
        start: Valore iniziale
        end: Valore finale
        t: Fattore di interpolazione (0-1)
    
    Returns:
        Valore interpolato
    """
    return start + (end - start) * t


def clamp(value: float, min_val: float, max_val: float) -> float:
    """
    Limita un valore tra un minimo e un massimo.
    
    Args:
        value: Valore da limitare
        min_val: Valore minimo
        max_val: Valore massimo
    
    Returns:
        Valore limitato
    """
    return max(min_val, min(max_val, value))


def random_range(min_val: float, max_val: float) -> float:
    """
    Genera un numero casuale in un range.
    
    Args:
        min_val: Valore minimo
        max_val: Valore massimo
    
    Returns:
        Numero casuale
    """
    return random.uniform(min_val, max_val)


def random_int(min_val: int, max_val: int) -> int:
    """
    Genera un intero casuale in un range.
    
    Args:
        min_val: Valore minimo
        max_val: Valore massimo
    
    Returns:
        Intero casuale
    """
    return random.randint(min_val, max_val)


# ============================================
# 🎨 COLORI
# ============================================

def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """
    Converte un colore hex in RGB.
    
    Args:
        hex_color: Colore in formato hex (es. "#FF0000")
    
    Returns:
        Tupla RGB (r, g, b)
    """
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    """
    Converte un colore RGB in hex.
    
    Args:
        rgb: Tupla RGB (r, g, b)
    
    Returns:
        Colore in formato hex
    """
    return '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])


def lerp_color(color1: Tuple[int, int, int], color2: Tuple[int, int, int], t: float) -> Tuple[int, int, int]:
    """
    Interpolazione lineare tra due colori.
    
    Args:
        color1: Primo colore RGB
        color2: Secondo colore RGB
        t: Fattore di interpolazione (0-1)
    
    Returns:
        Colore interpolato
    """
    return (
        int(lerp(color1[0], color2[0], t)),
        int(lerp(color1[1], color2[1], t)),
        int(lerp(color1[2], color2[2], t)),
    )


def random_color() -> Tuple[int, int, int]:
    """
    Genera un colore casuale.
    
    Returns:
        Colore RGB casuale
    """
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


# ============================================
# 📏 GEOMETRIA
# ============================================

def point_in_rect(point: Tuple[float, float], rect: pygame.Rect) -> bool:
    """
    Verifica se un punto è dentro un rettangolo.
    
    Args:
        point: Punto (x, y)
        rect: Rettangolo pygame
    
    Returns:
        True se il punto è dentro il rettangolo
    """
    return rect.collidepoint(point)


def circles_collide(pos1: Tuple[float, float], radius1: float,
                    pos2: Tuple[float, float], radius2: float) -> bool:
    """
    Verifica la collisione tra due cerchi.
    
    Args:
        pos1: Centro del primo cerchio
        radius1: Raggio del primo cerchio
        pos2: Centro del secondo cerchio
        radius2: Raggio del secondo cerchio
    
    Returns:
        True se i cerchi collidono
    """
    dist = distance(pos1, pos2)
    return dist < (radius1 + radius2)


def rect_circle_collide(rect: pygame.Rect, circle_pos: Tuple[float, float], 
                        circle_radius: float) -> bool:
    """
    Verifica la collisione tra un rettangolo e un cerchio.
    
    Args:
        rect: Rettangolo pygame
        circle_pos: Centro del cerchio
        circle_radius: Raggio del cerchio
    
    Returns:
        True se c'è collisione
    """
    # Trova il punto più vicino sul rettangolo al centro del cerchio
    closest_x = clamp(circle_pos[0], rect.left, rect.right)
    closest_y = clamp(circle_pos[1], rect.top, rect.bottom)
    
    # Calcola la distanza
    dist = distance(circle_pos, (closest_x, closest_y))
    return dist < circle_radius


# ============================================
# 🎮 GIOCO
# ============================================

def get_spawn_position(screen_width: int, screen_height: int, 
                       margin: int = 50) -> Tuple[float, float]:
    """
    Genera una posizione di spawn casuale ai bordi dello schermo.
    
    Args:
        screen_width: Larghezza schermo
        screen_height: Altezza schermo
        margin: Margine dai bordi
    
    Returns:
        Posizione di spawn (x, y)
    """
    side = random.choice(['top', 'bottom', 'left', 'right'])
    
    if side == 'top':
        return (random_range(margin, screen_width - margin), -margin)
    elif side == 'bottom':
        return (random_range(margin, screen_width - margin), screen_height + margin)
    elif side == 'left':
        return (-margin, random_range(margin, screen_height - margin))
    else:  # right
        return (screen_width + margin, random_range(margin, screen_height - margin))


def format_score(score: int) -> str:
    """
    Formatta un punteggio con separatori delle migliaia.
    
    Args:
        score: Punteggio da formattare
    
    Returns:
        Punteggio formattato (es. "1,234,567")
    """
    return f"{score:,}"


def format_time(seconds: int) -> str:
    """
    Formatta un tempo in formato MM:SS.
    
    Args:
        secondi: Tempo in secondi
    
    Returns:
        Tempo formattato (es. "02:35")
    """
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"


# ============================================
# 🖼️ GRAFICA
# ============================================

def create_surface_with_alpha(size: Tuple[int, int]) -> pygame.Surface:
    """
    Crea una surface con supporto alpha.
    
    Args:
        size: Dimensioni (width, height)
    
    Returns:
        Surface pygame con alpha
    """
    surface = pygame.Surface(size, pygame.SRCALPHA)
    return surface


def draw_glow(surface: pygame.Surface, color: Tuple[int, int, int],
              pos: Tuple[float, float], radius: int, intensity: float = 0.5):
    """
    Disegna un effetto glow.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del glow
        pos: Posizione centrale
        radius: Raggio del glow
        intensity: Intensità (0-1)
    """
    for i in range(radius, 0, -2):
        alpha = int(255 * intensity * (1 - i / radius))
        glow_color = (*color, alpha)
        pygame.draw.circle(surface, glow_color, (int(pos[0]), int(pos[1])), i)


def draw_text_with_shadow(surface: pygame.Surface, font: pygame.font.Font,
                          text: str, color: Tuple[int, int, int],
                          pos: Tuple[float, float], shadow_offset: int = 2):
    """
    Disegna testo con ombra.
    
    Args:
        surface: Surface su cui disegnare
        font: Font pygame
        text: Testo da disegnare
        color: Colore del testo
        pos: Posizione (x, y)
        shadow_offset: Offset dell'ombra
    """
    # Ombra
    shadow_surface = font.render(text, True, (0, 0, 0))
    surface.blit(shadow_surface, (pos[0] + shadow_offset, pos[1] + shadow_offset))
    
    # Testo
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, pos)


# ============================================
# 🔄 ANIMAZIONI
# ============================================

class Tween:
    """Classe per animazioni tween."""
    
    @staticmethod
    def ease_in_out(t: float) -> float:
        """Ease in-out quadratic."""
        return t * t * (3 - 2 * t)
    
    @staticmethod
    def ease_in(t: float) -> float:
        """Ease in quadratic."""
        return t * t
    
    @staticmethod
    def ease_out(t: float) -> float:
        """Ease out quadratic."""
        return t * (2 - t)
    
    @staticmethod
    def bounce(t: float) -> float:
        """Bounce effect."""
        if t < 0.5:
            return 4 * t * t * t
        else:
            return (t - 1) * (2 * t - 2) * (2 * t - 2) + 1


# ============================================
# 📊 PERFORMANCE
# ============================================

class FPSCounter:
    """Contatore FPS."""
    
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.fps = 0
        self.frame_count = 0
        self.last_time = pygame.time.get_ticks()
    
    def update(self):
        """Aggiorna il contatore FPS."""
        self.frame_count += 1
        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_time >= 1000:
            self.fps = self.frame_count
            self.frame_count = 0
            self.last_time = current_time
    
    def get_fps(self) -> int:
        """Restituisce gli FPS correnti."""
        return self.fps
