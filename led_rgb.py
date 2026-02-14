# /// script
# requires-python = ">=3.9"
# dependencies = ["adafruit-blinka"]
# ///
"""
Effet chenillard sur 3 LEDs via digitalio.

A COMPLETER (BONUS) : Creez un effet chenillard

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

LEDS = [led_rouge, led_verte, led_jaune]


def chenillard(delai=0.3):
    """
    Effet chenillard : les LEDs s'allument successivement.

    Args:
        delai (float): Delai entre chaque LED en secondes
    """
    # TODO : Implementer l'effet chenillard
    # led.value = True pour allumer, led.value = False pour eteindre
    # Allumer LED 1, attendre, eteindre LED 1
    # Allumer LED 2, attendre, eteindre LED 2
    # Allumer LED 3, attendre, eteindre LED 3
    # Repeter
    pass


def chenillard_allume(delai=0.3):
    """
    Effet chenillard ou les LEDs restent allumees.

    Args:
        delai (float): Delai entre chaque LED en secondes
    """
    # TODO : Implementer l'effet chenillard "qui reste allume"
    # Utiliser led.value = True pour allumer chaque LED successivement
    pass


def main():
    """Fonction principale."""
    # Eteindre toutes les LEDs au depart
    for led in LEDS:
        led.value = False

    print("Effet chenillard sur 3 LEDs")
    print("Appuyez sur Ctrl+C pour quitter")

    try:
        while True:
            # TODO : Appeler votre fonction chenillard
            pass

    except KeyboardInterrupt:
        print("\nAu revoir!")
    finally:
        # Liberer les ressources GPIO
        for led in LEDS:
            led.deinit()


if __name__ == "__main__":
    main()
