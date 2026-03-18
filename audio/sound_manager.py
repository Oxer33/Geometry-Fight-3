# 🔊 Sound Manager - Geometry Fight 3
# Gestione audio e suoni

import pygame
import os
from typing import Dict, Optional
from utils.config import AUDIO

# ============================================
# 🎵 SOUND MANAGER
# ============================================

class SoundManager:
    """Gestore degli effetti sonori e della musica."""
    
    def __init__(self):
        """Inizializza il sound manager."""
        # Inizializza mixer
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        
        # Volumi
        self.master_volume = AUDIO['master_volume']
        self.music_volume = AUDIO['music_volume']
        self.sfx_volume = AUDIO['sfx_volume']
        
        # Cache suoni
        self.sounds: Dict[str, pygame.mixer.Sound] = {}
        self.current_music: Optional[str] = None
        
        # Stato
        self.muted = False
        self.music_muted = False
        
        # Carica suoni
        self._load_sounds()
    
    def _load_sounds(self):
        """Carica tutti i suoni."""
        sounds_dir = os.path.join('assets', 'sounds')
        
        # Crea directory se non esiste
        if not os.path.exists(sounds_dir):
            os.makedirs(sounds_dir)
        
        # Carica suoni configurati
        for name, filename in AUDIO['sounds'].items():
            filepath = os.path.join(sounds_dir, filename)
            if os.path.exists(filepath):
                try:
                    self.sounds[name] = pygame.mixer.Sound(filepath)
                    self.sounds[name].set_volume(self.sfx_volume * self.master_volume)
                except:
                    print(f"Errore nel caricamento del suono: {filename}")
    
    def play_sound(self, name: str, volume: float = 1.0):
        """
        Riproduce un effetto sonoro.
        
        Args:
            name: Nome del suono
            volume: Volume relativo (0-1)
        """
        if self.muted or name not in self.sounds:
            return
        
        sound = self.sounds[name]
        sound.set_volume(volume * self.sfx_volume * self.master_volume)
        sound.play()
    
    def play_music(self, name: str, loops: int = -1):
        """
        Riproduce musica di sottofondo.
        
        Args:
            name: Nome della traccia
            loops: Numero di ripetizioni (-1 = infinito)
        """
        if self.music_muted:
            return
        
        music_dir = os.path.join('assets', 'sounds')
        filename = AUDIO['music'].get(name)
        
        if filename is None:
            return
        
        filepath = os.path.join(music_dir, filename)
        
        if not os.path.exists(filepath):
            return
        
        try:
            pygame.mixer.music.load(filepath)
            pygame.mixer.music.set_volume(self.music_volume * self.master_volume)
            pygame.mixer.music.play(loops)
            self.current_music = name
        except:
            print(f"Errore nel caricamento della musica: {filename}")
    
    def stop_music(self):
        """Ferma la musica."""
        pygame.mixer.music.stop()
        self.current_music = None
    
    def pause_music(self):
        """Mette in pausa la musica."""
        pygame.mixer.music.pause()
    
    def unpause_music(self):
        """Riprende la musica."""
        pygame.mixer.music.unpause()
    
    def set_master_volume(self, volume: float):
        """
        Imposta il volume master.
        
        Args:
            volume: Volume (0-1)
        """
        self.master_volume = max(0, min(1, volume))
        self._update_volumes()
    
    def set_music_volume(self, volume: float):
        """
        Imposta il volume della musica.
        
        Args:
            volume: Volume (0-1)
        """
        self.music_volume = max(0, min(1, volume))
        pygame.mixer.music.set_volume(self.music_volume * self.master_volume)
    
    def set_sfx_volume(self, volume: float):
        """
        Imposta il volume degli effetti sonori.
        
        Args:
            volume: Volume (0-1)
        """
        self.sfx_volume = max(0, min(1, volume))
        self._update_volumes()
    
    def _update_volumes(self):
        """Aggiorna i volumi di tutti i suoni."""
        for sound in self.sounds.values():
            sound.set_volume(self.sfx_volume * self.master_volume)
    
    def toggle_mute(self):
        """Attiva/disattiva l'audio."""
        self.muted = not self.muted
        if self.muted:
            pygame.mixer.music.set_volume(0)
        else:
            pygame.mixer.music.set_volume(self.music_volume * self.master_volume)
    
    def toggle_music_mute(self):
        """Attiva/disattiva la musica."""
        self.music_muted = not self.music_muted
        if self.music_muted:
            pygame.mixer.music.set_volume(0)
        else:
            pygame.mixer.music.set_volume(self.music_volume * self.master_volume)
    
    def cleanup(self):
        """Pulisce le risorse audio."""
        pygame.mixer.quit()


# ============================================
# 🎼 SOUND EFFECTS PRESETS
# ============================================

class SoundEffects:
    """Preset di effetti sonori per eventi di gioco."""
    
    def __init__(self, sound_manager: SoundManager):
        """
        Inizializza gli effetti sonori.
        
        Args:
            sound_manager: Sound manager
        """
        self.sound_manager = sound_manager
    
    def play_shoot(self):
        """Riproduce il suono di sparo."""
        self.sound_manager.play_sound('shoot', 0.8)
    
    def play_hit(self):
        """Riproduce il suono di impatto."""
        self.sound_manager.play_sound('hit', 0.7)
    
    def play_explosion(self):
        """Riproduce il suono di esplosione."""
        self.sound_manager.play_sound('explosion', 1.0)
    
    def play_powerup(self):
        """Riproduce il suono di power-up."""
        self.sound_manager.play_sound('powerup', 0.9)
    
    def play_dash(self):
        """Riproduce il suono di dash."""
        self.sound_manager.play_sound('dash', 0.6)
    
    def play_death(self):
        """Riproduce il suono di morte."""
        self.sound_manager.play_sound('death', 1.0)
    
    def play_menu_select(self):
        """Riproduce il suono di selezione menu."""
        self.sound_manager.play_sound('menu_select', 0.5)
    
    def play_menu_hover(self):
        """Riproduce il suono di hover menu."""
        self.sound_manager.play_sound('menu_hover', 0.3)


# ============================================
# 🎹 MUSIC MANAGER
# ============================================

class MusicManager:
    """Gestore della musica di sottofondo."""
    
    def __init__(self, sound_manager: SoundManager):
        """
        Inizializza il music manager.
        
        Args:
            sound_manager: Sound manager
        """
        self.sound_manager = sound_manager
        self.current_track = None
    
    def play_menu_music(self):
        """Riproduce la musica del menu."""
        if self.current_track != 'menu':
            self.sound_manager.play_music('menu')
            self.current_track = 'menu'
    
    def play_gameplay_music(self):
        """Riproduce la musica di gameplay."""
        if self.current_track != 'gameplay':
            self.sound_manager.play_music('gameplay')
            self.current_track = 'gameplay'
    
    def play_boss_music(self):
        """Riproduce la musica del boss."""
        if self.current_track != 'boss':
            self.sound_manager.play_music('boss')
            self.current_track = 'boss'
    
    def stop(self):
        """Ferma la musica."""
        self.sound_manager.stop_music()
        self.current_track = None
    
    def pause(self):
        """Mette in pausa la musica."""
        self.sound_manager.pause_music()
    
    def resume(self):
        """Riprende la musica."""
        self.sound_manager.unpause_music()
