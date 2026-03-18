# 🔷 Shapes - Geometry Fight 3
# Disegno di forme geometriche avanzate

import math
import pygame
from typing import Tuple, List, Optional
from utils.config import COLORS

# ============================================
# 🔷 FORME BASE
# ============================================

def draw_polygon(surface: pygame.Surface, color: Tuple[int, int, int],
                 center: Tuple[float, float], radius: float,
                 sides: int, rotation: float = 0,
                 width: int = 0, glow: bool = False,
                 glow_color: Optional[Tuple[int, int, int]] = None,
                 glow_intensity: float = 0.5):
    """
    Disegna un poligono regolare.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del poligono
        center: Centro del poligono (x, y)
        radius: Raggio del poligono
        sides: Numero di lati
        rotation: Rotazione in radianti
        width: Spessore del bordo (0 = pieno)
        glow: Se abilitare l'effetto glow
        glow_color: Colore del glow (default: stesso colore)
        glow_intensity: Intensità del glow (0-1)
    """
    if glow_color is None:
        glow_color = color
    
    # Calcola i vertici
    points = []
    for i in range(sides):
        angle = rotation + (2 * math.pi * i / sides)
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        points.append((x, y))
    
    # Disegna glow se abilitato
    if glow:
        for i in range(3, 0, -1):
            glow_radius = radius + i * 5
            alpha = int(255 * glow_intensity * (1 - i / 4))
            glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
            
            glow_points = []
            for j in range(sides):
                angle = rotation + (2 * math.pi * j / sides)
                x = glow_radius + glow_radius * math.cos(angle)
                y = glow_radius + glow_radius * math.sin(angle)
                glow_points.append((x, y))
            
            pygame.draw.polygon(glow_surf, (*glow_color, alpha), glow_points)
            surface.blit(glow_surf, (center[0] - glow_radius, center[1] - glow_radius))
    
    # Disegna il poligono
    if width == 0:
        pygame.draw.polygon(surface, color, points)
    else:
        pygame.draw.polygon(surface, color, points, width)


def draw_triangle(surface: pygame.Surface, color: Tuple[int, int, int],
                  center: Tuple[float, float], size: float,
                  rotation: float = 0, width: int = 0,
                  glow: bool = False):
    """
    Disegna un triangolo.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del triangolo
        center: Centro del triangolo
        size: Dimensione del triangolo
        rotation: Rotazione in radianti
        width: Spessore del bordo
        glow: Se abilitare l'effetto glow
    """
    draw_polygon(surface, color, center, size, 3, rotation, width, glow)


def draw_square(surface: pygame.Surface, color: Tuple[int, int, int],
                center: Tuple[float, float], size: float,
                rotation: float = 0, width: int = 0,
                glow: bool = False):
    """
    Disegna un quadrato.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del quadrato
        center: Centro del quadrato
        size: Dimensione del quadrato
        rotation: Rotazione in radianti
        width: Spessore del bordo
        glow: Se abilitare l'effetto glow
    """
    draw_polygon(surface, color, center, size, 4, rotation, width, glow)


def draw_pentagon(surface: pygame.Surface, color: Tuple[int, int, int],
                  center: Tuple[float, float], size: float,
                  rotation: float = 0, width: int = 0,
                  glow: bool = False):
    """
    Disegna un pentagono.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del pentagono
        center: Centro del pentagono
        size: Dimensione del pentagono
        rotation: Rotazione in radianti
        width: Spessore del bordo
        glow: Se abilitare l'effetto glow
    """
    draw_polygon(surface, color, center, size, 5, rotation, width, glow)


def draw_hexagon(surface: pygame.Surface, color: Tuple[int, int, int],
                 center: Tuple[float, float], size: float,
                 rotation: float = 0, width: int = 0,
                 glow: bool = False):
    """
    Disegna un esagono.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore dell'esagono
        center: Centro dell'esagono
        size: Dimensione dell'esagono
        rotation: Rotazione in radianti
        width: Spessore del bordo
        glow: Se abilitare l'effetto glow
    """
    draw_polygon(surface, color, center, size, 6, rotation, width, glow)


def draw_star(surface: pygame.Surface, color: Tuple[int, int, int],
              center: Tuple[float, float], outer_radius: float,
              inner_radius: float, points: int = 5,
              rotation: float = 0, width: int = 0,
              glow: bool = False):
    """
    Disegna una stella.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore della stella
        center: Centro della stella
        outer_radius: Raggio esterno
        inner_radius: Raggio interno
        points: Numero di punte
        rotation: Rotazione in radianti
        width: Spessore del bordo
        glow: Se abilitare l'effetto glow
    """
    star_points = []
    for i in range(points * 2):
        angle = rotation + (math.pi * i / points)
        radius = outer_radius if i % 2 == 0 else inner_radius
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        star_points.append((x, y))
    
    # Disegna glow se abilitato
    if glow:
        for i in range(3, 0, -1):
            glow_radius = outer_radius + i * 5
            alpha = int(255 * 0.5 * (1 - i / 4))
            glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
            
            glow_points = []
            for j in range(points * 2):
                angle = rotation + (math.pi * j / points)
                r = glow_radius if j % 2 == 0 else inner_radius * (glow_radius / outer_radius)
                x = glow_radius + r * math.cos(angle)
                y = glow_radius + r * math.sin(angle)
                glow_points.append((x, y))
            
            pygame.draw.polygon(glow_surf, (*color, alpha), glow_points)
            surface.blit(glow_surf, (center[0] - glow_radius, center[1] - glow_radius))
    
    # Disegna la stella
    if width == 0:
        pygame.draw.polygon(surface, color, star_points)
    else:
        pygame.draw.polygon(surface, color, star_points, width)


def draw_circle(surface: pygame.Surface, color: Tuple[int, int, int],
                center: Tuple[float, float], radius: float,
                width: int = 0, glow: bool = False):
    """
    Disegna un cerchio.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del cerchio
        center: Centro del cerchio
        radius: Raggio del cerchio
        width: Spessore del bordo
        glow: Se abilitare l'effetto glow
    """
    # Disegna glow se abilitato
    if glow:
        for i in range(3, 0, -1):
            glow_radius = radius + i * 5
            alpha = int(255 * 0.5 * (1 - i / 4))
            glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*color, alpha), (glow_radius, glow_radius), glow_radius)
            surface.blit(glow_surf, (center[0] - glow_radius, center[1] - glow_radius))
    
    # Disegna il cerchio
    if width == 0:
        pygame.draw.circle(surface, color, (int(center[0]), int(center[1])), int(radius))
    else:
        pygame.draw.circle(surface, color, (int(center[0]), int(center[1])), int(radius), width)


# ============================================
# 🎨 FORME SPECIALI
# ============================================

def draw_diamond(surface: pygame.Surface, color: Tuple[int, int, int],
                 center: Tuple[float, float], width: float, height: float,
                 rotation: float = 0, glow: bool = False):
    """
    Disegna un diamante.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del diamante
        center: Centro del diamante
        width: Larghezza del diamante
        height: Altezza del diamante
        rotation: Rotazione in radianti
        glow: Se abilitare l'effetto glow
    """
    points = [
        (center[0], center[1] - height / 2),  # Top
        (center[0] + width / 2, center[1]),   # Right
        (center[0], center[1] + height / 2),  # Bottom
        (center[0] - width / 2, center[1]),   # Left
    ]
    
    # Applica rotazione
    if rotation != 0:
        cos_r = math.cos(rotation)
        sin_r = math.sin(rotation)
        rotated_points = []
        for x, y in points:
            dx = x - center[0]
            dy = y - center[1]
            new_x = center[0] + dx * cos_r - dy * sin_r
            new_y = center[1] + dx * sin_r + dy * cos_r
            rotated_points.append((new_x, new_y))
        points = rotated_points
    
    # Disegna glow se abilitato
    if glow:
        for i in range(3, 0, -1):
            alpha = int(255 * 0.5 * (1 - i / 4))
            glow_surf = pygame.Surface((int(width) + i * 10, int(height) + i * 10), pygame.SRCALPHA)
            glow_points = [
                (glow_surf.get_width() / 2, i * 5),
                (glow_surf.get_width() - i * 5, glow_surf.get_height() / 2),
                (glow_surf.get_width() / 2, glow_surf.get_height() - i * 5),
                (i * 5, glow_surf.get_height() / 2),
            ]
            pygame.draw.polygon(glow_surf, (*color, alpha), glow_points)
            surface.blit(glow_surf, (center[0] - glow_surf.get_width() / 2, 
                                     center[1] - glow_surf.get_height() / 2))
    
    pygame.draw.polygon(surface, color, points)


def draw_arrow(surface: pygame.Surface, color: Tuple[int, int, int],
               start: Tuple[float, float], end: Tuple[float, float],
               width: int = 3, head_size: float = 15):
    """
    Disegna una freccia.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore della freccia
        start: Punto di partenza
        end: Punto di arrivo
        width: Spessore della linea
        head_size: Dimensione della punta
    """
    # Disegna la linea
    pygame.draw.line(surface, color, start, end, width)
    
    # Calcola l'angolo
    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    
    # Calcola i punti della punta
    head_angle = math.pi / 6  # 30 gradi
    head_points = [
        end,
        (end[0] - head_size * math.cos(angle - head_angle),
         end[1] - head_size * math.sin(angle - head_angle)),
        (end[0] - head_size * math.cos(angle + head_angle),
         end[1] - head_size * math.sin(angle + head_angle)),
    ]
    
    pygame.draw.polygon(surface, color, head_points)


def draw_ring(surface: pygame.Surface, color: Tuple[int, int, int],
              center: Tuple[float, float], outer_radius: float,
              inner_radius: float, segments: int = 32):
    """
    Disegna un anello.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore dell'anello
        center: Centro dell'anello
        outer_radius: Raggio esterno
        inner_radius: Raggio interno
        segments: Numero di segmenti
    """
    points = []
    
    # Arco esterno
    for i in range(segments + 1):
        angle = 2 * math.pi * i / segments
        x = center[0] + outer_radius * math.cos(angle)
        y = center[1] + outer_radius * math.sin(angle)
        points.append((x, y))
    
    # Arco interno (al contrario)
    for i in range(segments, -1, -1):
        angle = 2 * math.pi * i / segments
        x = center[0] + inner_radius * math.cos(angle)
        y = center[1] + inner_radius * math.sin(angle)
        points.append((x, y))
    
    pygame.draw.polygon(surface, color, points)


# ============================================
# 🌟 EFFETTI SPECIALI
# ============================================

def draw_glow_circle(surface: pygame.Surface, color: Tuple[int, int, int],
                     center: Tuple[float, float], radius: float,
                     layers: int = 5, intensity: float = 0.5):
    """
    Disegna un cerchio con effetto glow multilivello.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del glow
        center: Centro del cerchio
        radius: Raggio base
        layers: Numero di livelli di glow
        intensity: Intensità del glow
    """
    for i in range(layers, 0, -1):
        glow_radius = radius + i * 8
        alpha = int(255 * intensity * (1 - i / (layers + 1)))
        glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (*color, alpha), (glow_radius, glow_radius), glow_radius)
        surface.blit(glow_surf, (center[0] - glow_radius, center[1] - glow_radius))
    
    # Cerchio centrale
    pygame.draw.circle(surface, color, (int(center[0]), int(center[1])), int(radius))


def draw_pulsing_circle(surface: pygame.Surface, color: Tuple[int, int, int],
                        center: Tuple[float, float], base_radius: float,
                        pulse_amount: float, time: float):
    """
    Disegna un cerchio pulsante.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore del cerchio
        center: Centro del cerchio
        base_radius: Raggio base
        pulse_amount: Quantità di pulsazione
        time: Tempo corrente per l'animazione
    """
    pulse = math.sin(time * 5) * pulse_amount
    radius = base_radius + pulse
    
    draw_glow_circle(surface, color, center, radius)


def draw_rotating_shape(surface: pygame.Surface, color: Tuple[int, int, int],
                        center: Tuple[float, float], radius: float,
                        sides: int, rotation_speed: float, time: float,
                        glow: bool = True):
    """
    Disegna una forma che ruota.
    
    Args:
        surface: Surface su cui disegnare
        color: Colore della forma
        center: Centro della forma
        radius: Raggio della forma
        sides: Numero di lati
        rotation_speed: Velocità di rotazione
        time: Tempo corrente
        glow: Se abilitare l'effetto glow
    """
    rotation = time * rotation_speed
    draw_polygon(surface, color, center, radius, sides, rotation, glow=glow)
