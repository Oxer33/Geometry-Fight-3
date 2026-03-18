# 🎮 Game Engine - Geometry Fight 3
# Motore principale del gioco

import pygame
import sys
from typing import Optional
from utils.config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE, GameState, COLORS
from game.player import Player
from game.enemies import EnemyManager
from game.projectiles import ProjectileManager
from game.collision import CollisionManager, CollisionResolver
from game.powerups import PowerUpManager
from graphics.renderer import Renderer, MenuRenderer, PauseRenderer
from audio.sound_manager import SoundManager, SoundEffects, MusicManager

# ============================================
# 🎮 GAME ENGINE
# ============================================

class GameEngine:
    """Motore principale del gioco."""
    
    def __init__(self):
        """Inizializza il game engine."""
        # Inizializza Pygame
        pygame.init()
        pygame.display.set_caption(TITLE)
        
        # Crea finestra
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        
        # Stato del gioco
        self.state = GameState.MENU
        self.running = True
        self.dt = 0
        
        # Renderer
        self.renderer = Renderer(self.screen)
        self.menu_renderer = MenuRenderer(self.screen)
        self.pause_renderer = PauseRenderer(self.screen)
        
        # Audio
        self.sound_manager = SoundManager()
        self.sound_effects = SoundEffects(self.sound_manager)
        self.music_manager = MusicManager(self.sound_manager)
        
        # Oggetti di gioco
        self.player: Optional[Player] = None
        self.enemy_manager: Optional[EnemyManager] = None
        self.projectile_manager: Optional[ProjectileManager] = None
        self.collision_manager: Optional[CollisionManager] = None
        self.powerup_manager: Optional[PowerUpManager] = None
        
        # Statistiche
        self.game_time = 0
        self.fps_counter = 0
        self.fps_timer = 0
        self.current_fps = 60
        
        # Setup callback menu
        self._setup_menu_callbacks()
        
        print("🎮 Game Engine inizializzato!")
    
    def _setup_menu_callbacks(self):
        """Configura i callback del menu."""
        menu = self.menu_renderer.get_menu()
        
        # Start Game
        menu.buttons[0].callback = self._start_game
        
        # Settings (placeholder)
        menu.buttons[1].callback = lambda: print("Settings - Non implementato")
        
        # Quit
        menu.buttons[2].callback = self._quit_game
    
    def _start_game(self):
        """Avvia una nuova partita."""
        print("🎮 Avvio nuova partita...")
        
        # Inizializza oggetti di gioco
        self.player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.enemy_manager = EnemyManager(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.projectile_manager = ProjectileManager(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.collision_manager = CollisionManager()
        self.powerup_manager = PowerUpManager(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Reset statistiche
        self.game_time = 0
        
        # Cambia stato
        self.state = GameState.PLAYING
        
        # Musica
        self.music_manager.play_gameplay_music()
        
        # Nascondi mouse
        pygame.mouse.set_visible(False)
        
        self.sound_effects.play_menu_select()
    
    def _quit_game(self):
        """Esce dal gioco."""
        print("👋 Arrivederci!")
        self.running = False
        self.sound_effects.play_menu_select()
    
    def _pause_game(self):
        """Mette in pausa il gioco."""
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED
            self.music_manager.pause()
            pygame.mouse.set_visible(True)
    
    def _resume_game(self):
        """Riprende il gioco."""
        if self.state == GameState.PAUSED:
            self.state = GameState.PLAYING
            self.music_manager.resume()
            pygame.mouse.set_visible(False)
    
    def _restart_game(self):
        """Riavvia il gioco."""
        self._start_game()
    
    def _return_to_menu(self):
        """Torna al menu principale."""
        self.state = GameState.MENU
        self.music_manager.play_menu_music()
        pygame.mouse.set_visible(True)
        
        # Pulisci oggetti
        self.player = None
        self.enemy_manager = None
        self.projectile_manager = None
        self.collision_manager = None
        self.powerup_manager = None
    
    def _game_over(self):
        """Gestisce il game over."""
        self.state = GameState.GAME_OVER
        self.music_manager.stop()
        pygame.mouse.set_visible(True)
        
        # Aggiorna schermata game over
        game_over_screen = self.renderer.get_game_over_screen()
        game_over_screen.set_score(self.player.score)
        game_over_screen.set_wave(self.enemy_manager.get_wave())
        
        # Setup callback
        game_over_screen.restart_button.callback = self._restart_game
        game_over_screen.menu_button.callback = self._return_to_menu
        
        self.sound_effects.play_death()
    
    def run(self):
        """Loop principale del gioco."""
        print("🚀 Avvio game loop...")
        
        # Musica menu
        self.music_manager.play_menu_music()
        
        while self.running:
            # Calcola delta time
            self.dt = self.clock.tick(FPS) / 1000.0
            
            # Limita dt per evitare salti
            if self.dt > 0.1:
                self.dt = 0.1
            
            # Gestisci eventi
            self._handle_events()
            
            # Aggiorna
            self._update()
            
            # Disegna
            self._draw()
        
        # Cleanup
        self._cleanup()
    
    def _handle_events(self):
        """Gestisce gli eventi."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state == GameState.PLAYING:
                        self._pause_game()
                    elif self.state == GameState.PAUSED:
                        self._resume_game()
                
                elif event.key == pygame.K_p:
                    if self.state == GameState.PLAYING:
                        self._pause_game()
                    elif self.state == GameState.PAUSED:
                        self._resume_game()
    
    def _update(self):
        """Aggiorna il gioco."""
        # Calcola FPS
        self.fps_timer += self.dt
        self.fps_counter += 1
        if self.fps_timer >= 1.0:
            self.current_fps = self.fps_counter
            self.fps_counter = 0
            self.fps_timer = 0
        
        # Aggiorna in base allo stato
        if self.state == GameState.MENU:
            self._update_menu()
        
        elif self.state == GameState.PLAYING:
            self._update_game()
        
        elif self.state == GameState.PAUSED:
            self._update_paused()
        
        elif self.state == GameState.GAME_OVER:
            self._update_game_over()
    
    def _update_menu(self):
        """Aggiorna il menu."""
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = pygame.mouse.get_pressed()[0]
        
        self.menu_renderer.update(self.dt, mouse_pos, mouse_clicked)
    
    def _update_game(self):
        """Aggiorna il gameplay."""
        # Aggiorna tempo di gioco
        self.game_time += self.dt
        
        # Input
        keys = pygame.key.get_pressed()
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        
        # Aggiorna giocatore
        self.player.handle_input(keys, mouse_pos, mouse_buttons)
        self.player.update(self.dt, SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Sparo del giocatore
        bullet_data = self.player.shoot()
        if bullet_data:
            x, y, vx, vy = bullet_data
            damage = self.player.damage * self.player.damage_multiplier
            self.projectile_manager.add_player_projectile(x, y, vx, vy, damage)
            self.sound_effects.play_shoot()
            
            # Particelle sparo
            self.renderer.get_particle_system().emit(
                x, y, 3, COLORS['cyan'],
                speed_range=(1, 3),
                size_range=(2, 4),
                lifetime_range=(50, 150)
            )
        
        # Aggiorna nemici
        self.enemy_manager.update(self.dt, self.player.get_position())
        
        # Aggiungi proiettili nemici
        for bullet_data in self.enemy_manager.get_enemy_bullets():
            x, y, vx, vy = bullet_data
            self.projectile_manager.add_enemy_projectile(x, y, vx, vy)
        self.enemy_manager.clear_bullets()
        
        # Aggiorna proiettili
        self.projectile_manager.update(self.dt)
        
        # Aggiorna power-up
        self.powerup_manager.update(self.dt)
        
        # Controlla raccolta power-up
        powerup = self.powerup_manager.check_collision(
            self.player.get_position(), self.player.size
        )
        if powerup:
            effect_info = self.powerup_manager.apply_effect(powerup, self.player)
            self.sound_effects.play_powerup()
            
            # Particelle raccolta
            self.renderer.get_particle_system().emit_explosion(
                powerup.x, powerup.y, powerup.color
            )
        
        # Controlla collisioni
        collision_events = self.collision_manager.check_collisions(
            self.player,
            self.enemy_manager.get_enemies(),
            self.projectile_manager.get_player_projectiles(),
            self.projectile_manager.get_enemy_projectiles()
        )
        
        # Gestisci eventi collisione
        for event in collision_events:
            if event['type'] == 'player_bullet_hit':
                CollisionResolver.resolve_enemy_killed(
                    event['enemy'], self.player,
                    self.renderer.get_particle_system(),
                    self.sound_effects
                )
                
                # Chance di drop power-up
                if event['killed'] and pygame.time.get_ticks() % 5 == 0:
                    self.powerup_manager.spawn_at_position(
                        event['enemy'].x, event['enemy'].y
                    )
            
            elif event['type'] == 'enemy_bullet_hit':
                CollisionResolver.resolve_player_hit(
                    self.player, event['position'],
                    self.renderer.get_particle_system(),
                    self.sound_effects,
                    self.renderer.get_screen_shake()
                )
                
                if event['died']:
                    self._game_over()
            
            elif event['type'] == 'enemy_contact':
                CollisionResolver.resolve_player_hit(
                    self.player, event['position'],
                    self.renderer.get_particle_system(),
                    self.sound_effects,
                    self.renderer.get_screen_shake()
                )
                
                if event['died']:
                    self._game_over()
        
        # Aggiorna renderer
        self.renderer.update(self.dt)
        
        # Aggiorna HUD
        hud = self.renderer.get_hud()
        hud.set_health(self.player.get_health_ratio())
        hud.set_shield(self.player.get_shield_ratio())
        hud.set_energy(self.player.get_energy_ratio())
        hud.set_wave(self.enemy_manager.get_wave())
        hud.set_enemies(self.enemy_manager.get_enemy_count())
        hud.add_score(0)  # Aggiorna display
        
        # Aggiorna mirino
        self.renderer.get_crosshair().update(mouse_pos[0], mouse_pos[1])
        
        # Particelle movimento giocatore
        if abs(self.player.vx) > 0.5 or abs(self.player.vy) > 0.5:
            if pygame.time.get_ticks() % 3 == 0:
                self.renderer.get_particle_system().emit_trail(
                    self.player.x, self.player.y, COLORS['cyan']
                )
    
    def _update_paused(self):
        """Aggiorna la pausa."""
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = pygame.mouse.get_pressed()[0]
        
        self.pause_renderer.update(self.dt, mouse_pos, mouse_clicked)
        
        # Callback pulsanti
        pause_menu = self.pause_renderer.get_menu()
        pause_menu.buttons[0].callback = self._resume_game
        pause_menu.buttons[1].callback = self._restart_game
        pause_menu.buttons[2].callback = self._return_to_menu
    
    def _update_game_over(self):
        """Aggiorna la schermata game over."""
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = pygame.mouse.get_pressed()[0]
        
        self.renderer.get_game_over_screen().update(mouse_pos, mouse_clicked)
    
    def _draw(self):
        """Disegna il gioco."""
        if self.state == GameState.MENU:
            self.menu_renderer.draw()
        
        elif self.state == GameState.PLAYING:
            self._draw_game()
        
        elif self.state == GameState.PAUSED:
            self._draw_game()
            self.pause_renderer.draw(self.renderer.game_surface)
        
        elif self.state == GameState.GAME_OVER:
            self._draw_game()
            self.renderer.draw_game_over()
        
        # Aggiorna display
        pygame.display.flip()
    
    def _draw_game(self):
        """Disegna il gameplay."""
        # Pulisci
        self.renderer.clear()
        
        # Sfondo
        self.renderer.draw_background()
        
        # Power-up
        self.powerup_manager.draw(self.renderer.game_surface)
        
        # Nemici
        self.enemy_manager.draw(self.renderer.game_surface)
        
        # Proiettili
        self.projectile_manager.draw(self.renderer.game_surface)
        
        # Giocatore
        self.player.draw(self.renderer.game_surface)
        
        # Particelle
        self.renderer.draw_particles()
        
        # UI
        self.renderer.draw_ui()
        
        # Render finale
        self.renderer.render()
    
    def _cleanup(self):
        """Pulisce le risorse."""
        print("🧹 Cleanup...")
        
        self.music_manager.stop()
        self.sound_manager.cleanup()
        pygame.quit()
        sys.exit()


# ============================================
# 🚀 ENTRY POINT
# ============================================

def main():
    """Funzione principale."""
    print("=" * 50)
    print("🎮 GEOMETRY FIGHT 3")
    print("=" * 50)
    
    engine = GameEngine()
    engine.run()


if __name__ == "__main__":
    main()
