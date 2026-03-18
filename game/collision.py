# 💥 Collision - Geometry Fight 3
# Sistema di collisioni

import pygame
from typing import List, Tuple, Optional
from utils.helpers import circles_collide, distance
from game.player import Player
from game.enemies import Enemy
from game.projectiles import Projectile

# ============================================
# 💥 GESTORE COLLISIONI
# ============================================

class CollisionManager:
    """Gestore delle collisioni."""
    
    def __init__(self):
        """Inizializza il gestore delle collisioni."""
        self.collision_events: List[dict] = []
    
    def check_collisions(self, player: Player, enemies: List[Enemy],
                         player_projectiles: List[Projectile],
                         enemy_projectiles: List[Projectile]) -> List[dict]:
        """
        Controlla tutte le collisioni.
        
        Args:
            player: Giocatore
            enemies: Lista nemici
            player_projectiles: Proiettili del giocatore
            enemy_projectiles: Proiettili nemici
        
        Returns:
            Lista di eventi di collisione
        """
        self.collision_events.clear()
        
        # Controlla collisioni proiettili giocatore vs nemici
        self._check_player_projectiles_vs_enemies(player_projectiles, enemies)
        
        # Controlla collisioni proiettili nemici vs giocatore
        self._check_enemy_projectiles_vs_player(enemy_projectiles, player)
        
        # Controlla collisioni nemici vs giocatore
        self._check_enemies_vs_player(enemies, player)
        
        return self.collision_events
    
    def _check_player_projectiles_vs_enemies(self, projectiles: List[Projectile],
                                             enemies: List[Enemy]):
        """
        Controlla collisioni tra proiettili del giocatore e nemici.
        
        Args:
            projectiles: Proiettili del giocatore
            enemies: Lista nemici
        """
        for projectile in projectiles:
            if not projectile.alive:
                continue
            
            for enemy in enemies:
                if not enemy.alive:
                    continue
                
                # Collisione cerchio-cerchio
                if circles_collide(projectile.get_position(), projectile.size,
                                  enemy.get_position(), enemy.size):
                    
                    # Nemico subisce danno
                    killed = enemy.take_damage(projectile.damage)
                    
                    # Proiettile muore
                    projectile.alive = False
                    
                    # Registra evento
                    self.collision_events.append({
                        'type': 'player_bullet_hit',
                        'projectile': projectile,
                        'enemy': enemy,
                        'killed': killed,
                        'position': projectile.get_position(),
                    })
                    
                    break  # Un proiettile può colpire solo un nemico
    
    def _check_enemy_projectiles_vs_player(self, projectiles: List[Projectile],
                                           player: Player):
        """
        Controlla collisioni tra proiettili nemici e giocatore.
        
        Args:
            projectiles: Proiettili nemici
            player: Giocatore
        """
        if not player.alive:
            return
        
        for projectile in projectiles:
            if not projectile.alive:
                continue
            
            # Collisione cerchio-cerchio
            if circles_collide(projectile.get_position(), projectile.size,
                              player.get_position(), player.size):
                
                # Giocatore subisce danno
                died = player.take_damage(projectile.damage)
                
                # Proiettile muore
                projectile.alive = False
                
                # Registra evento
                self.collision_events.append({
                    'type': 'enemy_bullet_hit',
                    'projectile': projectile,
                    'player': player,
                    'died': died,
                    'position': projectile.get_position(),
                })
    
    def _check_enemies_vs_player(self, enemies: List[Enemy], player: Player):
        """
        Controlla collisioni tra nemici e giocatore.
        
        Args:
            enemies: Lista nemici
            player: Giocatore
        """
        if not player.alive:
            return
        
        for enemy in enemies:
            if not enemy.alive:
                continue
            
            # Collisione cerchio-cerchio
            if circles_collide(enemy.get_position(), enemy.size,
                              player.get_position(), player.size):
                
                # Giocatore subisce danno
                died = player.take_damage(enemy.damage)
                
                # Registra evento
                self.collision_events.append({
                    'type': 'enemy_contact',
                    'enemy': enemy,
                    'player': player,
                    'died': died,
                    'position': player.get_position(),
                })
    
    def get_collision_events(self) -> List[dict]:
        """Restituisce gli eventi di collisione."""
        return self.collision_events


# ============================================
# 🎯 COLLISIONI SPECIFICHE
# ============================================

def check_circle_collision(pos1: Tuple[float, float], radius1: float,
                          pos2: Tuple[float, float], radius2: float) -> bool:
    """
    Controlla collisione tra due cerchi.
    
    Args:
        pos1: Centro primo cerchio
        radius1: Raggio primo cerchio
        pos2: Centro secondo cerchio
        radius2: Raggio secondo cerchio
    
    Returns:
        True se c'è collisione
    """
    return circles_collide(pos1, radius1, pos2, radius2)


def check_rect_collision(rect1: pygame.Rect, rect2: pygame.Rect) -> bool:
    """
    Controlla collisione tra due rettangoli.
    
    Args:
        rect1: Primo rettangolo
        rect2: Secondo rettangolo
    
    Returns:
        True se c'è collisione
    """
    return rect1.colliderect(rect2)


def check_point_in_circle(point: Tuple[float, float],
                         circle_pos: Tuple[float, float],
                         radius: float) -> bool:
    """
    Controlla se un punto è dentro un cerchio.
    
    Args:
        point: Punto da controllare
        circle_pos: Centro del cerchio
        radius: Raggio del cerchio
    
    Returns:
        True se il punto è dentro il cerchio
    """
    return distance(point, circle_pos) < radius


def check_point_in_rect(point: Tuple[float, float], rect: pygame.Rect) -> bool:
    """
    Controlla se un punto è dentro un rettangolo.
    
    Args:
        point: Punto da controllare
        rect: Rettangolo
    
    Returns:
        True se il punto è dentro il rettangolo
    """
    return rect.collidepoint(point)


# ============================================
# 📊 RISOLUZIONE COLLISIONI
# ============================================

class CollisionResolver:
    """Risolutore di collisioni."""
    
    @staticmethod
    def resolve_enemy_killed(enemy: Enemy, player: Player,
                             particle_system=None, sound_effects=None):
        """
        Risolve la collisione quando un nemico viene ucciso.
        
        Args:
            enemy: Nemico ucciso
            player: Giocatore
            particle_system: Sistema di particelle (opzionale)
            sound_effects: Effetti sonori (opzionale)
        """
        # Aggiungi punteggio
        player.add_score(enemy.score_value)
        
        # Emetti particelle
        if particle_system:
            particle_system.emit_explosion(enemy.x, enemy.y, enemy.color)
        
        # Suono
        if sound_effects:
            sound_effects.play_explosion()
    
    @staticmethod
    def resolve_player_hit(player: Player, position: Tuple[float, float],
                           particle_system=None, sound_effects=None,
                           screen_shake=None):
        """
        Risolve la collisione quando il giocatore viene colpito.
        
        Args:
            player: Giocatore
            position: Posizione dell'impatto
            particle_system: Sistema di particelle (opzionale)
            sound_effects: Effetti sonori (opzionale)
            screen_shake: Screen shake (opzionale)
        """
        # Emetti particelle
        if particle_system:
            particle_system.emit_hit(position[0], position[1], COLORS['pink'])
        
        # Suono
        if sound_effects:
            sound_effects.play_hit()
        
        # Screen shake
        if screen_shake:
            screen_shake.trigger(intensity=8, duration=150)
    
    @staticmethod
    def resolve_bullet_hit(position: Tuple[float, float], color: Tuple[int, int, int],
                           particle_system=None, sound_effects=None):
        """
        Risolve la collisione di un proiettile.
        
        Args:
            position: Posizione dell'impatto
            color: Colore dell'impatto
            particle_system: Sistema di particelle (opzionale)
            sound_effects: Effetti sonori (opzionale)
        """
        # Emetti particelle
        if particle_system:
            particle_system.emit_hit(position[0], position[1], color)
        
        # Suono
        if sound_effects:
            sound_effects.play_hit()


# Importa COLORS per i metodi
from utils.config import COLORS
