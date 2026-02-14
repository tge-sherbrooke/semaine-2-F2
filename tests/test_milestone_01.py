"""
Milestone 1: LED Control (25 points)
=====================================

This milestone verifies that the student has:
1. Created LED control scripts
2. Used CircuitPython digitalio correctly
3. Run local tests on the Raspberry Pi

These tests run in GitHub Actions (no hardware access).
Hardware validation is done locally via validate_pi.py.
"""

import os
import ast
from pathlib import Path

import pytest


# ---------------------------------------------------------------------------
# Helper: Get repository root
# ---------------------------------------------------------------------------
def get_repo_root():
    """Find the repository root by looking for .github folder."""
    current = Path(__file__).parent.parent
    if (current / ".github").exists():
        return current
    return current


REPO_ROOT = get_repo_root()


# ---------------------------------------------------------------------------
# Test 1.1: LED Simple Script Exists (5 points)
# ---------------------------------------------------------------------------
def test_led_simple_script_exists():
    """
    Verify that led_simple.py exists in the repository.

    Expected: led_simple.py file present

    Suggestion: Create a file named led_simple.py at the repository root.
    This script should control a simple LED on/off.
    """
    script_path = REPO_ROOT / "led_simple.py"

    assert script_path.exists(), (
        f"\n\n"
        f"Expected: led_simple.py file in repository root\n"
        f"Actual: File not found at {script_path}\n\n"
        f"Suggestion: Create led_simple.py with your LED control code.\n"
        f"Example:\n"
        f"  import board\n"
        f"  import digitalio\n"
        f"  led = digitalio.DigitalInOut(board.GP17)\n"
        f"  led.direction = digitalio.Direction.OUTPUT\n"
    )


# ---------------------------------------------------------------------------
# Test 1.2: LED Simple Script Syntax (5 points)
# ---------------------------------------------------------------------------
def test_led_simple_script_syntax():
    """
    Verify that led_simple.py has valid Python syntax.

    Expected: Python code that compiles without SyntaxError

    Suggestion: Run 'python3 -m py_compile led_simple.py' locally.
    """
    script_path = REPO_ROOT / "led_simple.py"

    if not script_path.exists():
        pytest.skip("led_simple.py not found - skipping syntax check")

    content = script_path.read_text()

    try:
        ast.parse(content)
    except SyntaxError as e:
        pytest.fail(
            f"\n\n"
            f"Expected: Valid Python syntax\n"
            f"Actual: SyntaxError on line {e.lineno}: {e.msg}\n\n"
            f"Suggestion: Check line {e.lineno} for:\n"
            f"  - Missing colons after 'if', 'for', 'def', 'class'\n"
            f"  - Unbalanced parentheses, brackets, or quotes\n"
            f"  - Incorrect indentation\n"
        )


# ---------------------------------------------------------------------------
# Test 1.3: digitalio Import (5 points)
# ---------------------------------------------------------------------------
def test_digitalio_import():
    """
    Verify that led_simple.py imports digitalio and board.

    Expected: 'import digitalio' and 'import board'

    Suggestion: Add these imports at the top of your script:
        import board
        import digitalio
    """
    script_path = REPO_ROOT / "led_simple.py"

    if not script_path.exists():
        pytest.skip("led_simple.py not found - skipping import check")

    content = script_path.read_text()

    # Check for digitalio import
    has_digitalio = any([
        "import digitalio" in content,
        "from digitalio" in content,
    ])

    # Check for board import
    has_board = any([
        "import board" in content,
        "from board" in content,
    ])

    # Check for forbidden RPi.GPIO usage
    has_rpi_gpio = any([
        "RPi.GPIO" in content,
        "from RPi" in content,
    ])

    if has_rpi_gpio:
        pytest.fail(
            f"\n\n"
            f"Votre code utilise RPi.GPIO.\n"
            f"Utilisez digitalio comme montre dans la theorie semaine 2.\n\n"
            f"Remplacez:\n"
            f"  import RPi.GPIO as GPIO\n"
            f"Par:\n"
            f"  import board\n"
            f"  import digitalio\n"
        )

    if not has_digitalio or not has_board:
        missing = []
        if not has_digitalio:
            missing.append("digitalio")
        if not has_board:
            missing.append("board")

        pytest.fail(
            f"\n\n"
            f"Votre code n'importe pas {' et '.join(missing)}.\n"
            f"Ajoutez 'import board' et 'import digitalio' en haut de votre script.\n\n"
            f"Exemple:\n"
            f"  import board\n"
            f"  import digitalio\n"
            f"  led = digitalio.DigitalInOut(board.GP17)\n"
            f"  led.direction = digitalio.Direction.OUTPUT\n"
        )


# ---------------------------------------------------------------------------
# Test 1.4: digitalio Configuration (5 points)
# ---------------------------------------------------------------------------
def test_digitalio_configuration():
    """
    Verify that the script configures LEDs with digitalio.

    Expected: DigitalInOut and Direction.OUTPUT usage

    Suggestion: Configure each LED with:
        led = digitalio.DigitalInOut(board.GP17)
        led.direction = digitalio.Direction.OUTPUT
    """
    script_path = REPO_ROOT / "led_simple.py"

    if not script_path.exists():
        pytest.skip("led_simple.py not found")

    content = script_path.read_text()

    has_digitalinout = any([
        "DigitalInOut" in content,
        "digitalio.DigitalInOut" in content,
    ])

    has_direction = any([
        "Direction.OUTPUT" in content,
        "digitalio.Direction.OUTPUT" in content,
    ])

    if not has_digitalinout or not has_direction:
        missing = []
        if not has_digitalinout:
            missing.append("DigitalInOut")
        if not has_direction:
            missing.append("Direction.OUTPUT")

        pytest.fail(
            f"\n\n"
            f"Votre code doit configurer les LEDs avec digitalio.\n"
            f"Element(s) manquant(s): {', '.join(missing)}\n\n"
            f"Votre code doit configurer les LEDs avec\n"
            f"digitalio.DigitalInOut(board.GPxx) et\n"
            f"led.direction = digitalio.Direction.OUTPUT\n\n"
            f"Exemple:\n"
            f"  led_rouge = digitalio.DigitalInOut(board.GP17)\n"
            f"  led_rouge.direction = digitalio.Direction.OUTPUT\n"
        )


# ---------------------------------------------------------------------------
# Test 1.5: LED Control Tests Executed (5 points)
# ---------------------------------------------------------------------------
def test_led_markers_exist():
    """
    Verify that local LED tests were executed on Raspberry Pi.

    Expected: .test_markers/led_scripts_verified.txt

    Suggestion: On your Raspberry Pi, run:
        python3 validate_pi.py
    Then commit and push the .test_markers/ folder.
    """
    markers_dir = REPO_ROOT / ".test_markers"

    if not markers_dir.exists():
        pytest.fail(
            f"\n\n"
            f"Expected: .test_markers/ directory with local test results\n"
            f"Actual: Directory not found\n\n"
            f"Suggestion: Run local hardware validation on your Raspberry Pi:\n"
            f"  python3 validate_pi.py\n"
            f"\n"
            f"Then add the markers to git:\n"
            f"  git add .test_markers/\n"
            f"  git commit -m \"feat: validation locale executee\"\n"
            f"  git push\n"
        )

    led_marker = markers_dir / "led_scripts_verified.txt"

    if not led_marker.exists():
        existing = [f.name for f in markers_dir.glob("*.txt")]
        pytest.fail(
            f"\n\n"
            f"Expected: led_scripts_verified.txt marker\n"
            f"Actual: Found markers: {existing}\n\n"
            f"Suggestion: Run validate_pi.py again to generate LED markers.\n"
        )
