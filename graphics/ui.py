# 🎨 UI - Geometry Fight 3
# Interfaccia utente e HUD

import math
import pygame
from typing import Tuple, List, Optional, Callable
from utils.config import COLORS, FONTS, SCREEN_WIDTH, SCREEN_HEIGHT
from utils.helpers import lerp, clamp, draw_text_with_shadow
from graphics.shapes import draw_glow_circle

# ============================================
# 📊 BARRA DI PROGRESSO
# ============================================

class ProgressBar:
    """Barra di progresso animata."""
    
    def __init__(self, x: float, y: float, width: float, height: float,
                 color: Tuple[int, int, int], bg_color: Tuple[int, int, int] = (30, 30, 40),
                 border_color: Tuple[int, int, int] = (60, 60, 80),
                 border_radius: int = 5, animated: bool = True):
        """
        Inizializza la barra di progresso.
        
        Args:
            x: Posizione X
            y: Posizione Y
            width: Larghezza
            height: Altezza
            color: Colore della barra
            bg_color: Colore di sfondo
            border_color: Colore del bordo
            border_radius: Raggio del bordo
            animated: Se animare i cambiamenti
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.bg_color = bg_color
        self.border_color = border_color
        self.border_radius = border_radius
        self.animated = animated
        
        self.value = 1.0
        self.display_value = 1.0
        self.target_value = 1.0
    
    def set_value(self, value: float):
        """Imposta il valore (0-1)."""
        self.target_value = clamp(value, 0, 1)
        if not self.animated:
            self.value = self.target_value
            self.display_value = self.target_value
    
    def update(self, dt: float, speed: float = 5):
        """Aggiorna l'animazione."""
        if self.animated:
            self.display_value = lerp(self.display_value, self.target_value, dt * speed)
    
    def draw(self, surface: pygame.Surface):
        """Disegna la barra."""
        # Sfondo
        bg_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(surface, self.bg_color, bg_rect, border_radius=self.border_radius)
        
        # Barra
        bar_width = self.width * self.display_value
        if bar_width > 0:
            bar_rect = pygame.Rect(self.x, self.y, bar_width, self.height)
            pygame.draw.rect(surface, self.color, bar_rect, border_radius=self.border_radius)
        
        # Bordo
        pygame.draw.rect(surface, self.border_color, bg_rect, 2, border_radius=self.border_radius)


class HealthBar(ProgressBar):
    """Barra della salute."""
    
    def __init__(self, x: float, y: float, width: float = 200, height: float = 20):
        super().__init__(x, y, width, height, COLORS['health_bar'])
        self.low_health_threshold = 0.3
        self.pulse_time = 0
    
    def update(self, dt: float, speed: float = 5):
        super().update(dt, speed)
        self.pulse_time += dt
    
    def draw(self, surface: pygame.Surface):
        # Effetto pulsante quando salute bassa
        if self.display_value < self.low_health_threshold:
            pulse = (math.sin(self.pulse_time * 5) + 1) / 2
            intensity = 0.5 + pulse * 0.5
            color = (
                int(self.color[0] * intensity),
                int(self.color[1] * intensity),
                int(self.color[2] * intensity),
            )
            original_color = self.color
            self.color = color
            super().draw(surface)
            self.color = original_color
        else:
            super().draw(surface)


class ShieldBar(ProgressBar):
    """Barra dello scudo."""
    
    def __init__(self, x: float, y: float, width: float = 200, height: float = 15):
        super().__init__(x, y, width, height, COLORS['shield_bar'])


class EnergyBar(ProgressBar):
    """Barra dell'energia."""
    
    def __init__(self, x: float, y: float, width: float = 150, height: float = 12):
        super().__init__(x, y, width, height, COLORS['energy_bar'])


# ============================================
# 🔢 TESTO
# ============================================

class Text:
    """Elemento di testo."""
    
    def __init__(self, text: str, x: float, y: float,
                 font_size: int = 24, color: Tuple[int, int, int] = COLORS['white'],
                 font_name: str = 'text', align: str = 'left',
                 shadow: bool = True, shadow_offset: int = 2):
        """
        Inizializza il testo.
        
        Args:
            text: Testo da visualizzare
            x: Posizione X
            y: Posizione Y
            font_size: Dimensione font
            color: Colore del testo
            font_name: Nome del font ('title' o 'text')
            align: Allineamento ('left', 'center', 'right')
            shadow: Se aggiungere ombra
            shadow_offset: Offset dell'ombra
        """
        self.text = text
        self.x = x
        self.y = y
        self.font_size = font_size
        self.color = color
        self.font_name = font_name
        self.align = align
        self.shadow = shadow
        self.shadow_offset = shadow_offset
        
        self.font = None
        self._load_font()
    
    def _load_font(self):
        """Carica il font."""
        try:
            font_path = FONTS[self.font_name]
            self.font = pygame.font.Font(font_path, self.font_size)
        except:
            self.font = pygame.font.Font(None, self.font_size)
    
    def set_text(self, text: str):
        """Cambia il testo."""
        self.text = text
    
    def draw(self, surface: pygame.Surface):
        """Disegna il testo."""
        if self.shadow:
            draw_text_with_shadow(surface, self.font, self.text, self.color,
                                 (self.x, self.y), self.shadow_offset)
        else:
            text_surface = self.font.render(self.text, True, self.color)
            
            # Calcola posizione in base all'allineamento
            if self.align == 'center':
                x = self.x - text_surface.get_width() / 2
            elif self.align == 'right':
                x = self.x - text_surface.get_width()
            else:
                x = self.x
            
            surface.blit(text_surface, (x, self.y))


class ScoreDisplay:
    """Display del punteggio."""
    
    def __init__(self, x: float, y: float):
        """
        Inizializza il display del punteggio.
        
        Args:
            x: Posizione X
            y: Posizione Y
        """
        self.x = x
        self.y = y
        self.score = 0
        self.display_score = 0
        self.combo = 0
        self.combo_timer = 0
        
        self.score_text = Text("0", x, y, 48, COLORS['gold'], 'title', 'right')
        self.combo_text = Text("", x, y + 50, 24, COLORS['pink'], 'text', 'right')
    
    def add_score(self, points: int, combo: int = 1):
        """Aggiunge punti al punteggio."""
        self.score += points * combo
        self.combo = combo
        self.combo_timer = 2.0  # secondi
    
    def update(self, dt: float):
        """Aggiorna il display."""
        # Anima il punteggio
        if self.display_score < self.score:
            diff = self.score - self.display_score
            self.display_score += int(diff * dt * 10)
            if self.display_score > self.score:
                self.display_score = self.score
        
        # Aggiorna combo timer
        if self.combo_timer > 0:
            self.combo_timer -= dt
            if self.combo_timer <= 0:
                self.combo = 0
        
        # Aggiorna testi
        self.score_text.set_text(f"{self.display_score:,}")
        
        if self.combo > 1:
            self.combo_text.set_text(f"COMBO x{self.combo}!")
        else:
            self.combo_text.set_text("")
    
    def draw(self, surface: pygame.Surface):
        """Disegna il display."""
        self.score_text.draw(surface)
        self.combo_text.draw(surface)


# ============================================
# 🎯 CROSSHAIR
# ============================================

class Crosshair:
    """Mirino personalizzato."""
    
    def __init__(self, size: float = 20, color: Tuple[int, int, int] = COLORS['cyan'],
                 gap: float = 5, thickness: int = 2):
        """
        Inizializza il mirino.
        
        Args:
            size: Dimensione del mirino
            color: Colore del mirino
            gap: Gap centrale
            thickness: Spessore delle linee
        """
        self.size = size
        self.color = color
        self.gap = gap
        self.thickness = thickness
        self.x = 0
        self.y = 0
    
    def update(self, x: float, y: float):
        """Aggiorna la posizione."""
        self.x = x
        self.y = y
    
    def draw(self, surface: pygame.Surface):
        """Disegna il mirino."""
        # Linea superiore
        pygame.draw.line(surface, self.color,
                        (self.x, self.y - self.gap - self.size),
                        (self.x, self.y - self.gap), self.thickness)
        
        # Linea inferiore
        pygame.draw.line(surface, self.color,
                        (self.x, self.y + self.gap),
                        (self.x, self.y + self.gap + self.size), self.thickness)
        
        # Linea sinistra
        pygame.draw.line(surface, self.color,
                        (self.x - self.gap - self.size, self.y),
                        (self.x - self.gap, self.y), self.thickness)
        
        # Linea destra
        pygame.draw.line(surface, self.color,
                        (self.x + self.gap, self.y),
                        (self.x + self.gap + self.size, self.y), self.thickness)
        
        # Punto centrale
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), 2)


# ============================================
# 📋 MENU
# ============================================

class Button:
    """Pulsante del menu."""
    
    def __init__(self, text: str, x: float, y: float, width: float, height: float,
                 callback: Optional[Callable] = None,
                 color: Tuple[int, int, int] = COLORS['dark_gray'],
                 hover_color: Tuple[int, int, int] = COLORS['cyan'],
                 text_color: Tuple[int, int, int] = COLORS['white'],
                 border_radius: int = 10):
        """
        Inizializza il pulsante.
        
        Args:
            text: Testo del pulsante
            x: Posizione X
            y: Posizione Y
            width: Larghezza
            height: Altezza
            callback: Funzione da chiamare al click
            color: Colore normale
            hover_color: Colore hover
            text_color: Colore del testo
            border_radius: Raggio del bordo
        """
        self.text = text
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.callback = callback
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.border_radius = border_radius
        
        self.hovered = False
        self.clicked = False
        
        self.rect = pygame.Rect(x, y, width, height)
        self.text_obj = Text(text, x + width / 2, y + height / 2 - 12,
                            24, text_color, 'text', 'center')
    
    def update(self, mouse_pos: Tuple[float, float], mouse_clicked: bool):
        """Aggiorna lo stato del pulsante."""
        self.hovered = self.rect.collidepoint(mouse_pos)
        
        if self.hovered and mouse_clicked:
            self.clicked = True
            if self.callback:
                self.callback()
        else:
            self.clicked = False
    
    def draw(self, surface: pygame.Surface):
        """Disegna il pulsante."""
        color = self.hover_color if self.hovered else self.color
        
        # Sfondo
        pygame.draw.rect(surface, color, self.rect, border_radius=self.border_radius)
        
        # Bordo glow se hover
        if self.hovered:
            glow_rect = self.rect.inflate(4, 4)
            pygame.draw.rect(surface, self.hover_color, glow_rect, 2, 
                           border_radius=self.border_radius)
        
        # Testo
        self.text_obj.draw(surface)


class Menu:
    """Menu principale."""
    
    def __init__(self, title: str, screen_width: int, screen_height: int):
        """
        Inizializza il menu.
        
        Args:
            title: Titolo del menu
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        self.title = title
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.buttons: List[Button] = []
        
        self.title_text = Text(title, screen_width / 2, 100, 72,
                              COLORS['cyan'], 'title', 'center')
    
    def add_button(self, text: str, callback: Optional[Callable] = None,
                   y_offset: int = 0):
        """Aggiunge un pulsante al menu."""
        button_width = 300
        button_height = 60
        x = (self.screen_width - button_width) / 2
        y = 250 + len(self.buttons) * 80 + y_offset
        
        button = Button(text, x, y, button_width, button_height, callback)
        self.buttons.append(button)
    
    def update(self, mouse_pos: Tuple[float, float], mouse_clicked: bool):
        """Aggiorna il menu."""
        for button in self.buttons:
            button.update(mouse_pos, mouse_clicked)
    
    def draw(self, surface: pygame.Surface):
        """Disegna il menu."""
        self.title_text.draw(surface)
        
        for button in self.buttons:
            button.draw(surface)


# ============================================
# 📊 HUD
# ============================================

class HUD:
    """Heads-Up Display."""
    
    def __init__(self, screen_width: int, screen_height: int):
        """
        Inizializza l'HUD.
        
        Args:
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Barre
        self.health_bar = HealthBar(20, 20)
        self.shield_bar = ShieldBar(20, 50)
        self.energy_bar = EnergyBar(20, 75)
        
        # Punteggio
        self.score_display = ScoreDisplay(screen_width - 20, 20)
        
        # FPS
        self.fps_text = Text("FPS: 60", 20, screen_height - 30, 18,
                            COLORS['gray'], 'text', 'left', False)
        
        # Wave
        self.wave_text = Text("Wave 1", screen_width / 2, 20, 36,
                             COLORS['white'], 'title', 'center')
        
        # Nemici rimanenti
        self.enemies_text = Text("Enemies: 0", screen_width / 2, 60, 24,
                                COLORS['light_gray'], 'text', 'center')
    
    def update(self, dt: float, fps: int = 60):
        """Aggiorna l'HUD."""
        self.health_bar.update(dt)
        self.shield_bar.update(dt)
        self.energy_bar.update(dt)
        self.score_display.update(dt)
        self.fps_text.set_text(f"FPS: {fps}")
    
    def set_health(self, value: float):
        """Imposta la salute."""
        self.health_bar.set_value(value)
    
    def set_shield(self, value: float):
        """Imposta lo scudo."""
        self.shield_bar.set_value(value)
    
    def set_energy(self, value: float):
        """Imposta l'energia."""
        self.energy_bar.set_value(value)
    
    def set_wave(self, wave: int):
        """Imposta la wave corrente."""
        self.wave_text.set_text(f"Wave {wave}")
    
    def set_enemies(self, count: int):
        """Imposta il numero di nemici."""
        self.enemies_text.set_text(f"Enemies: {count}")
    
    def add_score(self, points: int, combo: int = 1):
        """Aggiunge punteggio."""
        self.score_display.add_score(points, combo)
    
    def draw(self, surface: pygame.Surface):
        """Disegna l'HUD."""
        self.health_bar.draw(surface)
        self.shield_bar.draw(surface)
        self.energy_bar.draw(surface)
        self.score_display.draw(surface)
        self.fps_text.draw(surface)
        self.wave_text.draw(surface)
        self.enemies_text.draw(surface)


# ============================================
# 💀 GAME OVER SCREEN
# ============================================

class GameOverScreen:
    """Schermata di game over."""
    
    def __init__(self, screen_width: int, screen_height: int):
        """
        Inizializza la schermata di game over.
        
        Args:
            screen_width: Larghezza schermo
            screen_height: Altezza schermo
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        self.title = Text("GAME OVER", screen_width / 2, 150, 72,
                         COLORS['pink'], 'title', 'center')
        self.score_label = Text("Score:", screen_width / 2 - 100, 280, 36,
                               COLORS['white'], 'text', 'right')
        self.score_value = Text("0", screen_width / 2 + 100, 280, 36,
                               COLORS['gold'], 'title', 'left')
        self.wave_label = Text("Wave Reached:", screen_width / 2 - 100, 340, 24,
                              COLORS['light_gray'], 'text', 'right')
        self.wave_value = Text("1", screen_width / 2 + 100, 340, 24,
                              COLORS['cyan'], 'text', 'left')
        
        self.restart_button = Button("Restart", screen_width / 2 - 150, 450,
                                    300, 60, None, COLORS['dark_gray'], COLORS['cyan'])
        self.menu_button = Button("Main Menu", screen_width / 2 - 150, 530,
                                 300, 60, None, COLORS['dark_gray'], COLORS['purple'])
    
    def set_score(self, score: int):
        """Imposta il punteggio finale."""
        self.score_value.set_text(f"{score:,}")
    
    def set_wave(self, wave: int):
        """Imposta la wave raggiunta."""
        self.wave_value.set_text(str(wave))
    
    def update(self, mouse_pos: Tuple[float, float], mouse_clicked: bool):
        """Aggiorna la schermata."""
        self.restart_button.update(mouse_pos, mouse_clicked)
        self.menu_button.update(mouse_pos, mouse_clicked)
    
    def draw(self, surface: pygame.Surface):
        """Disegna la schermata."""
        # Overlay scuro
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        surface.blit(overlay, (0, 0))
        
        # Elementi
        self.title.draw(surface)
        self.score_label.draw(surface)
        self.score_value.draw(surface)
        self.wave_label.draw(surface)
        self.wave_value.draw(surface)
        self.restart_button.draw(surface)
        self.menu_button.draw(surface)
