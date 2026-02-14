# Formatif F2 — GPIO, Git et capteur DHT22

**Cours** : 243-413-SH — Introduction aux objets connectes
**Semaine** : 2
**Type** : Formative (non notee)
**Retries** : Illimites - poussez autant de fois que necessaire!

---

> **Pratique autonome** -- Ce formatif est une evaluation formative (non notee). Contrairement au laboratoire guide, vous devez completer les taches de maniere autonome. Les tests automatiques vous donnent une retroaction immediate a chaque push.

## Ce que vous avez appris en labo

Le laboratoire de la semaine 2 vous a guide a travers :

- Controle d'une LED via digitalio (allumer, eteindre, clignoter)
- Lecture du capteur DHT22 avec gestion d'erreurs (retry)
- Workflow Git de base (clone, add, commit, push)

Ce formatif vous demande d'appliquer ces competences de maniere autonome.

---

## Progressive Milestones

Ce formatif utilise des **jalons progressifs** avec retroaction detaillee:

| Jalon | Points | Verification |
|-------|--------|-------------|
| **Milestone 1** | 25 pts | Scripts LED avec digitalio |
| **Milestone 2** | 35 pts | DHT22 avec LOGIQUE DE RETRY (critique!) |
| **Milestone 3** | 40 pts | Git workflow de base (clone/add/commit/push) |

**Chaque test echoue vous dit**: ce qui etait attendu, ce qui a ete trouve, une suggestion pour corriger.

---

## IMPORTANT: Erreurs DHT22 sont NORMALES!

Le protocole one-wire du DHT22 echoue 10-20% du temps. **C'est normal!**
Votre code **DOIT** implementer une logique de retry:

```python
for attempt in range(5):
    try:
        temperature = dht.temperature
        humidity = dht.humidity
        break  # Succes!
    except RuntimeError as e:
        print(f"Retry {attempt + 1}/5: {e}")
        time.sleep(2)
```

---

## Objectif

Ce formatif vise a verifier que vous etes capable de :
1. Controler des actionneurs (LEDs) via les broches GPIO
2. Utiliser les commandes Git de base (clone, add, commit, push)
3. Lire un capteur DHT22 (temperature + humidite) avec gestion des erreurs

---

## Workflow de soumission

**IMPORTANT** : Vous devez **executer les tests localement sur le Raspberry Pi AVANT de pousser**.

```
1. Creer une branche feature/led
   - Completer led_simple.py et led_rgb.py
   - Tester sur le materiel
   - Commiter et fusionner dans main

2. Creer une branche feature/dht22
   - Completer dht22.py
   - Tester sur le materiel
   - Commiter et fusionner dans main

3. Executer les tests locaux
   - python3 run_tests.py
   - Corriger les erreurs

4. Pousser votre travail
   - git push origin main

5. GitHub Actions valide automatiquement
   - Verifie la syntaxe Python
   - Verifie les branches Git
```

---

## Tache 1 : Controle de LEDs via GPIO

### Cablage

| LED | GPIO | Resistance | Vers |
|-----|------|-----------|------|
| Rouge | GP17 | 330R | GND |
| Verte | GP27 | 330R | GND |
| Jaune | GP22 | 330R | GND

**Important** : Le circuit est : GPIO -> Resistance 330R -> Anode LED (patte longue) -> Cathode LED (patte courte) -> GND.

### Script a completer : `led_simple.py`

Completez le script pour :
1. Configurer chaque LED avec `digitalio.DigitalInOut(board.GPxx)`
2. Definir la direction en sortie : `led.direction = digitalio.Direction.OUTPUT`
3. Allumer et eteindre chaque LED successivement

```python
import board
import digitalio

# Configuration
led_rouge = digitalio.DigitalInOut(board.GP17)
led_rouge.direction = digitalio.Direction.OUTPUT

# Allumer la LED rouge
led_rouge.value = True
time.sleep(1)
led_rouge.value = False

# ... faire de meme pour verte et jaune

# Liberer les ressources
led_rouge.deinit()
```

### Bonus : `led_rgb.py`

Creez un effet chenillard ou les LEDs s'allument successivement.

---

## Tache 2 : Utilisation des branches Git

> **Note** : L'utilisation des branches (`feature/led`, `feature/dht22`) est une **bonne pratique recommandee** pour organiser votre travail. Cependant, les tests automatiques ne verifient pas la presence des branches -- seuls les fichiers et la syntaxe sont valides.

### Format des messages de commit

Utilisez le format : `<type>(<portee>): <description>`

| Type | Description |
|------|-------------|
| `feat` | Nouvelle fonctionnalite |
| `fix` | Correction de bug |
| `docs` | Documentation |
| `test` | Tests |

**Exemples** :
- `feat(led): ajout controle LED rouge`
- `feat(dht22): lecture temperature et humidite`
- `fix(gpio): correction numero de broche`
- `docs: mise a jour README`

### Workflow avec branches

```bash
# Creer la branche pour les LEDs
git checkout -b feature/led

# Completer et tester led_simple.py
git add led_simple.py
git commit -m "feat(led): ajout controle simple des LEDs"

# Completer et tester led_rgb.py (bonus)
git add led_rgb.py
git commit -m "feat(led): ajout effet chenillard"

# Fusionner dans main
git checkout main
git merge feature/led --no-ff -m "Merge feature/led - Controle LEDs complete"

# Creer la branche pour le DHT22
git checkout -b feature/dht22

# Completer et tester dht22.py
git add dht22.py
git commit -m "feat(dht22): lecture temperature et humidite"

# Fusionner dans main
git checkout main
git merge feature/dht22 --no-ff -m "Merge feature/dht22 - Capteur DHT22 complete"

# Pousser vers GitHub
git push origin main
```

### Voir l'historique avec graph

```bash
git log --graph --oneline --all
```

---

## Tache 3 : Lecture du capteur DHT22

### Cablage DHT22

Le DHT22 a 4 broches (ou 3 broches sur certains modules) :

| Broche | Description | Connexion |
|--------|-------------|-----------|
| Pin 1 | VCC | 3.3V |
| Pin 2 | DATA | GPIO 4 (Broche 7) + resistance 10K vers VCC |
| Pin 3 | NC | Non connecte |
| Pin 4 | GND | GND |

**Important** : Le DHT22 utilise 3.3V uniquement.

**Important** : Une resistance de 10KR doit relier DATA a VCC (pull-up) (certains modules DHT22 incluent deja une resistance pull-up integree).

### Schema de connexion

```
DHT22
|
+- VCC (Pin 1) ------------ 3.3V
|
+- DATA (Pin 2) ---+------- GPIO 4 (Broche 7)
|                  |
|                  +------- resistance 10KR ---- VCC
|
+- NC (Pin 3) ------------- (non connecte)
|
+- GND (Pin 4) ------------ GND
```

### Script a completer : `dht22.py`

Completez le script pour lire la temperature et l'humidite :

```python
import board
import adafruit_dht
import time

# Configuration du capteur
DHT_PIN = board.D4
dht = adafruit_dht.DHT22(DHT_PIN)

while True:
    try:
        temperature = dht.temperature
        humidite = dht.humidity

        print(f"Temperature: {temperature:.1f} C")
        print(f"Humidite: {humidite:.1f} %RH")

        time.sleep(2)  # Minimum 2 secondes entre les lectures
    except RuntimeError as e:
        print(f"Erreur de lecture: {e}")
        time.sleep(2)
```

### Tester le script

```bash
# Executer le script (les dependances sont declarees dans le fichier via PEP 723)
uv run dht22.py
```

---

## Executer les tests locaux

**Ceci est l'etape obligatoire avant de pousser!**

```bash
python3 run_tests.py
```

Le script `run_tests.py` va :
1. Verifier la syntaxe Python de tous les scripts
2. Verifier que les imports sont corrects
3. Verifier que les branches Git ont ete creees
4. Verifier le format des messages de commit
5. Valider le script DHT22 (protocole one-wire, pas de detection I2C)
6. Creer des fichiers marqueurs dans `.test_markers/`

Si tous les tests passent, vous verrez :
```
TOUS LES TESTS SONT PASSES!
```

---

## Pousser votre travail

Une fois les tests passes :

```bash
git add .
git commit -m "feat: formatif F2 complete"
git push origin main
```

GitHub Actions validera automatiquement que vous avez execute les tests.

---

## Livrables

Dans ce depot, vous devez avoir :

- [ ] `led_simple.py` -- Script de controle des LEDs complete
- [ ] `led_rgb.py` -- Script chenillard (bonus)
- [ ] `dht22.py` -- Script de lecture du DHT22 complete
- [ ] Historique Git avec branches `feature/led` et `feature/dht22`
- [ ] Messages de commit au format conventionne
- [ ] `.test_markers/` -- Dossier cree par `run_tests.py`

---

## Comprendre la validation

### Pourquoi executer `run_tests.py` AVANT de pousser ?

Le formatif F2 utilise une validation en deux temps :

| Etape | Ou | Ce qui est valide |
|-------|----|-------------------|
| **run_tests.py** | Sur Raspberry Pi | Syntaxe Python, imports corrects, branches Git, format des commits, scripts DHT22 |
| **GitHub Actions** | Automatique apres push | Les marqueurs existent, syntaxe Python valide, structure des fichiers |

Cette approche garantit que vous avez **reellement** travaille sur le materiel tout en beneficiant de l'automatisation GitHub.

---

## Resume des commandes

```bash
# ===== BRANCHE ET COMPLETER LED =====
git checkout -b feature/led
# ... completer led_simple.py ...
uv run led_simple.py
git add led_simple.py
git commit -m "feat(led): ajout controle simple des LEDs"

# ===== FUSIONNER DANS MAIN =====
git checkout main
git merge feature/led --no-ff

# ===== BRANCHE ET COMPLETER DHT22 =====
git checkout -b feature/dht22
# ... completer dht22.py ...
uv run dht22.py
git add dht22.py
git commit -m "feat(dht22): lecture temperature et humidite"

# ===== FUSIONNER DANS MAIN =====
git checkout main
git merge feature/dht22 --no-ff

# ===== EXECUTER LES TESTS =====
python3 run_tests.py

# ===== POUSSER =====
git push origin main
```

---

## Ressources

- [Guide de l'etudiant](../../deliverables/activites/semaine-2/labo/guide-etudiant.md)
- [Guide de depannage](../../deliverables/activites/semaine-2/labo/guide-depannage.md)
- [Documentation CircuitPython digitalio](https://docs.circuitpython.org/en/latest/shared-bindings/digitalio/)
- [Documentation Adafruit DHT](https://learn.adafruit.com/dht)

---

Bonne chance!
