#!/usr/bin/env python3
"""
🎮 Geometry Fight 3 - Entry Point
Un gioco di combattimento arcade con forme geometriche e effetti visivi moderni.

Autore: Il Tuo Nome
Versione: 1.0.0
Licenza: MIT
"""

import sys
import os

# Aggiungi la directory corrente al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game.game_engine import main

if __name__ == "__main__":
    main()
