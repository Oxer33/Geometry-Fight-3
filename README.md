# 🎮 Geometry Fight 3

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11%2B-green)
![Pygame](https://img.shields.io/badge/pygame-2.5%2B-orange)
![License](https://img.shields.io/badge/license-MIT-yellow)

**Un gioco di combattimento arcade con forme geometriche e effetti visivi moderni**

[🎮 Gioca Ora](#-installazione) • [📖 Documentazione](#-documentazione) • [🐛 Segnala Bug](https://github.com/username/geometry-fight-3/issues)

</div>

---

## 🌟 Caratteristiche

### 🎯 Gameplay
- **Combattimento arcade** frenetico e coinvolgente
- **Diversi tipi di nemici** geometrici con AI unica
- **Sistema di power-up** per potenziare il tuo personaggio
- **Combo system** per punteggi elevati
- **Boss fight** epiche con meccaniche uniche

### 🎨 Grafica
- **Effetti visivi moderni** con particelle e glow
- **Animazioni fluide** a 60 FPS
- **Design minimalista** ma accattivante
- **Palette colori** coordinata e professionale
- **Screen shake** e effetti dinamici

### 🔊 Audio
- **Effetti sonori** soddisfacenti
- **Musica di sottofondo** coinvolgente
- **Feedback audio** per ogni azione

### 🛠️ Tecnico
- **Architettura modulare** e pulita
- **Codice documentato** e manutenibile
- **Performance ottimizzate**
- **Supporto controller**

---

## 📋 Requisiti

- **Python** 3.11 o superiore
- **Pygame** 2.5 o superiore
- **NumPy** 1.24 o superiore
- **Sistema Operativo**: macOS, Windows, Linux

---

## 🚀 Installazione

### 1. Clona il repository
```bash
git clone https://github.com/username/geometry-fight-3.git
cd geometry-fight-3
```

### 2. Crea un ambiente virtuale (consigliato)
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# oppure
venv\Scripts\activate  # Windows
```

### 3. Installa le dipendenze
```bash
pip install -r requirements.txt
```

### 4. Avvia il gioco
```bash
python main.py
```

---

## 🎮 Controlli

### Tastiera
| Tasto | Azione |
|-------|--------|
| `W/A/S/D` | Movimento |
| `SPAZIO` | Sparo |
| `SHIFT` | Dash |
| `E` | Abilità speciale |
| `P` | Pausa |
| `ESC` | Menu |

### Controller
| Pulsante | Azione |
|----------|--------|
| `Stick Sinistro` | Movimento |
| `A` | Sparo |
| `B` | Dash |
| `X` | Abilità speciale |
| `Start` | Pausa |
| `Select` | Menu |

---

## 📁 Struttura del Progetto

```
Geometry Fight 3/
├── main.py                 # Entry point
├── game/                   # Core del gioco
│   ├── game_engine.py      # Motore principale
│   ├── player.py           # Giocatore
│   ├── enemies.py          # Nemici
│   ├── projectiles.py      # Proiettili
│   ├── particles.py        # Particelle
│   ├── powerups.py         # Power-up
│   └── collision.py        # Collisioni
├── graphics/               # Grafica
│   ├── renderer.py         # Renderer
│   ├── shapes.py           # Forme
│   ├── effects.py          # Effetti
│   └── ui.py               # UI
├── audio/                  # Audio
│   └── sound_manager.py    # Gestione audio
├── utils/                  # Utilità
│   ├── config.py           # Configurazioni
│   └── helpers.py          # Helper
├── assets/                 # Risorse
│   ├── sounds/             # Suoni
│   └── fonts/              # Font
└── tests/                  # Test
```

---

## 🎨 Design System

### Colori
| Nome | Hex | Uso |
|------|-----|-----|
| Cyan | `#00D4FF` | Primario |
| Rosa | `#FF006E` | Secondario |
| Viola | `#8338EC` | Terziario |
| Nero | `#0A0A0F` | Background |
| Oro | `#FFBE0B` | Accento |

### Font
- **Titoli**: Orbitron Bold
- **Testo**: Roboto Mono

---

## 🏆 Sistema di Punteggio

| Azione | Punti |
|--------|-------|
| Nemico eliminato | +100 |
| Combo x2 | +50 |
| Combo x3 | +100 |
| Combo x5 | +250 |
| Boss eliminato | +1000 |
| Power-up raccolto | +50 |

---

## 🐛 Bug Report

Se trovi un bug, per favore segnalalo su [GitHub Issues](https://github.com/username/geometry-fight-3/issues) con:
1. Descrizione del problema
2. Passi per riprodurlo
3. Screenshot (se applicabile)
4. Sistema operativo e versione Python

---

## 🤝 Contribuisci

I contributi sono benvenuti! Per favore:
1. Fork il repository
2. Crea un branch per la tua feature
3. Commit i tuoi cambiamenti
4. Push al branch
5. Apri una Pull Request

---

## 📄 Licenza

Questo progetto è sotto licenza MIT. Vedi [LICENSE](LICENSE) per dettagli.

---

## 👨‍💻 Autore

Creato con ❤️ da [Il Tuo Nome](https://github.com/username)

---

## 🙏 Ringraziamenti

- [Pygame](https://www.pygame.org/) per il framework
- [NumPy](https://numpy.org/) per i calcoli matematici
- La community di sviluppatori per l'ispirazione

---

<div align="center">

**⭐ Se ti piace il progetto, lascia una stella su GitHub! ⭐**

</div>
