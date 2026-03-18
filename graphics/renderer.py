# 🎨 Renderer - Geometry Fight 3
# Renderer principale del gioco

import pygame
from typing import Tuple, List, Optional
from utils.config import SCREEN_WIDTH, SCREEN_HEIGHT, COLORS
from graphics.effects import ParticleSystem, GlowEffect, ScreenShake, BackgroundGrid, StarField
from graphics.ui import HUD, Crosshair, Menu, GameOverScreen

# ============================================
# 🎬 RENDERER PRINCIPALE
# ============================================

class Renderer:
    """Renderer principale del gioco."""
    
    def __init__(self, screen: pygame.Surface):
        """
        Inizializza il renderer.
        
        Args:
            screen: Surface principale dello schermo
        """
        self.screen = screen
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        
        # Surface per il rendering
        self.game_surface = pygame.Surface((self.screen_width, self.screen_height))
        self.ui_surface = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        
        # Effetti
        self.particle_system = ParticleSystem()
        self.glow_effect = GlowEffect()
        self.screen_shake = ScreenShake()
        
        # Sfondo
        self.background_grid = BackgroundGrid(self.screen_width, self.screen_height)
        self.star_field = StarField(self.screen_width, self.screen_height, 150)
        
        # UI
        self.hud = HUD(self.screen_width, self.screen_height)
        self.crosshair = Crosshair()
        self.game_over_screen = GameOverScreen(self.screen_width, self.screen_height)
        
        # Stato
        self.time = 0
        self.show_crosshair = True
    
    def update(self, dt: float):
        """Aggiorna il renderer."""
        self.time += dt
        
        # Aggiorna effetti
        self.particle_system.update(dt)
        self.screen_shake.update()
        
        # Aggiorna sfondo
        self.background_grid.update(dt)
        self.star_field.update(dt, self.time)
        
        # Aggiorna UI
        self.hud.update(dt)
    
    def clear(self):
        """Pulisce le surface."""
        self.game_surface.fill(COLORS['background'])
        self.ui_surface.fill((0, 0, 0, 0))
    
    def draw_background(self):
        """Disegna lo sfondo."""
        # Sfondo base
        self.game_surface.fill(COLORS['background'])
        
        # Griglia
        self.background_grid.draw(self.game_surface)
        
        # Stelle
        self.star_field.draw(self.game_surface, self.time)
    
    def draw_game_objects(self, objects: List):
        """Disegna gli oggetti di gioco."""
        for obj in objects:
            if hasattr(obj, 'draw'):
                obj.draw(self.game_surface)
    
    def draw_particles(self):
        """Disegna le particelle."""
        self.particle_system.draw(self.game_surface)
    
    def draw_ui(self):
        """Disegna l'interfaccia utente."""
        self.hud.draw(self.ui_surface)
        
        if self.show_crosshair:
            self.crosshair.draw(self.ui_surface)
    
    def draw_game_over(self):
        """Disegna la schermata di game over."""
        self.game_over_screen.draw(self.ui_surface)
    
    def render(self):
        """Esegue il rendering finale."""
        # Applica screen shake
        shake_offset = self.screen_shake.get_offset()
        
        # Combina le surface
        self.screen.blit(self.game_surface, shake_offset)
        self.screen.blit(self.ui_surface, (0, 0))
    
    def get_particle_system(self) -> ParticleSystem:
        """Restituisce il sistema di particelle."""
        return self.particle_system
    
    def get_screen_shake(self) -> ScreenShake:
        """Restituisce l'effetto screen shake."""
        return self.screen_shake
    
    def get_hud(self) -> HUD:
        """Restituisce l'HUD."""
        return self.hud
    
    def get_crosshair(self) -> Crosshair:
        """Restituisce il mirino."""
        return self.crosshair
    
    def get_game_over_screen(self) -> GameOverScreen:
        """Restituisce la schermata di game over."""
        return self.game_over_screen


# ============================================
# 🎨 RENDERER MENU
# ============================================

class MenuRenderer:
    """Renderer per il menu principale."""
    
    def __init__(self, screen: pygame.Surface):
        """
        Inizializza il renderer del menu.
        
        Args:
            screen: Surface principale dello schermo
        """
        self.screen = screen
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        
        # Menu
        self.menu = Menu("GEOMETRY FIGHT 3", self.screen_width, self.screen_height)
        self.menu.add_button("Start Game")
        self.menu.add_button("Settings")
        self.menu.add_button("Quit")
        
        # Effetti sfondo
        self.star_field = StarField(self.screen_width, self.screen_height, 200)
        self.time = 0
        
        # Particelle decorative
        self.particle_system = ParticleSystem()
    
    def update(self, dt: float, mouse_pos: Tuple[float, float], mouse_clicked: bool):
        """Aggiorna il renderer del menu."""
        self.time += dt
        
        # Aggiorna menu
        self.menu.update(mouse_pos, mouse_clicked)
        
        # Aggiorna effetti
        self.star_field.update(dt, self.time)
        self.particle_system.update(dt)
        
        # Emetti particelle decorative occasionalmente
        if pygame.time.get_ticks() % 100 < 20:
            import random
            x = random.randint(0, self.screen_width)
            y = random.randint(0, self.screen_height)
            self.particle_system.emit(x, y, 1, COLORS['cyan'],
                                     speed_range=(0.5, 2),
                                     size_range=(2, 4),
                                     lifetime_range=(1000, 2000))
    
    def draw(self):
        """Disegna il menu."""
        # Sfondo
        self.screen.fill(COLORS['background'])
        
        # Stelle
        self.star_field.draw(self.screen, self.time)
        
        # Particelle
        self.particle_system.draw(self.screen)
        
        # Menu
        self.menu.draw(self.screen)
    
    def get_menu(self) -> Menu:
        """Restituisce il menu."""
        return self.menu


# ============================================
# 🎬 RENDERER PAUSA
# ============================================

class PauseRenderer:
    """Renderer per il menu di pausa."""
    
    def __init__(self, screen: pygame.Surface):
        """
        Inizializza il renderer della pausa.
        
        Args:
            screen: Surface principale dello schermo
        """
        self.screen = screen
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        
        # Menu pausa
        self.menu = Menu("PAUSED", self.screen_width, self.screen_height)
        self.menu.add_button("Resume")
        self.menu.add_button("Restart")
        self.menu.add_button("Main Menu")
    
    def update(self, dt: float, mouse_pos: Tuple[float, float], mouse_clicked: bool):
        """Aggiorna il renderer della pausa."""
        self.menu.update(mouse_pos, mouse_clicked)
    
    def draw(self, game_surface: pygame.Surface):
        """Disegna il menu di pausa."""
        # Copia la surface di gioco
        self.screen.blit(game_surface, (0, 0))
        
        # Overlay scuro
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        # Menu
        self.menu.draw(self.screen)
    
    def get_menu(self) -> Menu:
        """Restituisce il menu."""
        return self.menu
