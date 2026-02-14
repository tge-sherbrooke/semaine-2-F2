# /// script
# requires-python = ">=3.9"
# dependencies = ["adafruit-blinka"]
# ///
"""
Controle simple de 3 LEDs via digitalio.

A COMPLETER : Ajoutez le code pour controler 3 LEDs
- LED rouge sur GP17
- LED verte sur GP27
- LED jaune sur GP22

Cablage :
- LED rouge : GP17 -> resistance 330R -> GND
- LED verte : GP27 -> resistance 330R -> GND
- LED jaune : GP22 -> resistance 330R -> GND
"""

import time
import board
import digitalio

# Configuration des LEDs
led_rouge = digitalio.DigitalInOut(board.GP17)
led_rouge.direction = digitalio.Direction.OUTPUT

led_verte = digitalio.DigitalInOut(board.GP27)
led_verte.direction = digitalio.Direction.OUTPUT

led_jaune = digitalio.DigitalInOut(board.GP22)
led_jaune.direction = digitalio.Direction.OUTPUT

# TODO : Configurer la direction de chaque LED en sortie
# led.direction = digitalio.Direction.OUTPUT


def allumer_toutes():
    """Allume toutes les LEDs."""
    # TODO : Implementer avec led.value = True
    pass


def eteindre_toutes():
    """Eteint toutes les LEDs."""
    # TODO : Implementer avec led.value = False
    pass


def main():
    """Fonction principale."""
    print("Controle de 3 LEDs")
    print("Rouge = GP17, Verte = GP27, Jaune = GP22")
    print("Appuyez sur Ctrl+C pour quitter")

    try:
        while True:
            # TODO : Allumer chaque LED une par une
            # avec 1 seconde d'intervalle
            # Exemple : led_rouge.value = True
            pass

    except KeyboardInterrupt:
        print("\nAu revoir!")
    finally:
        # Liberer les ressources GPIO
        led_rouge.deinit()
        led_verte.deinit()
        led_jaune.deinit()


if __name__ == "__main__":
    main()
