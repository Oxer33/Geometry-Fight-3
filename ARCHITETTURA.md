# 🎮 Geometry Fight 3 - Architettura del Progetto

## 📋 Panoramica
Geometry Fight 3 è un gioco di combattimento arcade con forme geometriche, caratterizzato da effetti visivi moderni, particelle, animazioni fluide e gameplay coinvolgente.

## 🏗️ Struttura del Progetto

```
Geometry Fight 3/
├── main.py                 # Entry point del gioco
├── game/                   # Core del gioco
│   ├── __init__.py
│   ├── game_engine.py      # Motore principale del gioco
│   ├── player.py           # Gestione del giocatore
│   ├── enemies.py          # Sistema dei nemici
│   ├── projectiles.py      # Sistema dei proiettili
│   ├── particles.py        # Sistema di particelle
│   ├── powerups.py         # Power-up e bonus
│   └── collision.py        # Sistema di collisioni
├── graphics/               # Grafica e rendering
│   ├── __init__.py
│   ├── renderer.py         # Renderer principale
│   ├── shapes.py           # Disegno forme geometriche
│   ├── effects.py          # Effetti visivi
│   └── ui.py               # Interfaccia utente
├── audio/                  # Audio e suoni
│   ├── __init__.py
│   └── sound_manager.py    # Gestione audio
├── utils/                  # Utilità
│   ├── __init__.py
│   ├── config.py           # Configurazioni
│   └── helpers.py          # Funzioni helper
├── assets/                 # Risorse
│   ├── sounds/             # File audio
│   └── fonts/              # Font
├── tests/                  # Test
│   └── test_game.py
├── requirements.txt        # Dipendenze
├── README.md               # Documentazione
├── ARCHITETTURA.md         # Questo file
└── TODO.md                 # Lista dei task
```

## 🎯 Componenti Principali

### 1. Game Engine (`game_engine.py`)
- Loop principale del gioco
- Gestione degli stati (menu, gioco, pausa, game over)
- Timing e FPS
- Input handling

### 2. Player (`player.py`)
- Movimento fluido con accelerazione
- Sistema di vita e scudo
- Abilità speciali
- Animazioni

### 3. Enemies (`enemies.py`)
- Diversi tipi di nemici geometrici
- AI comportamentale
- Pattern di movimento
- Sistema di spawn

### 4. Particles (`particles.py`)
- Sistema di particelle avanzato
- Esplosioni
- Scie di movimento
- Effetti ambientali

### 5. Renderer (`renderer.py`)
- Rendering ottimizzato
- Layer system
- Post-processing effects
- UI rendering

## 🎨 Design System

### Colori
- Primario: `#00D4FF` (Cyan brillante)
- Secondario: `#FF006E` (Rosa acceso)
- Terziario: `#8338EC` (Viola)
- Background: `#0A0A0F` (Nero profondo)
- Accento: `#FFBE0B` (Giallo oro)

### Tipografia
- Titoli: Orbitron Bold
- Testo: Roboto Mono

### Effetti
- Glow effects
- Particle trails
- Screen shake
- Slow motion
- Chromatic aberration

## 🔄 Flusso di Gioco

1. **Menu Principale** → Selezione modalità
2. **Caricamento** → Inizializzazione risorse
3. **Gameplay** → Loop principale
4. **Pausa** → Menu pausa
5. **Game Over** → Statistiche e restart

## 📊 Sistema di Punteggio

- Nemici eliminati: +100 punti
- Combo multiplier
- Bonus tempo
- Achievement system

## 🚀 Tecnologie

- **Python 3.11+**
- **Pygame 2.5+** per grafica e input
- **NumPy** per calcoli matematici
- **Structlog** per logging

## 📝 Note di Sviluppo

- Target: 60 FPS costanti
- Risoluzione: 1920x1080 (scalabile)
- Supporto controller
- Salvataggio automatico
