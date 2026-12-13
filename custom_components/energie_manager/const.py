# SHA256 (Inhalt ab Zeile 2, d.h. dieser Datei ohne diese erste Zeile): a1d020ff3a4830bf3c7d37a8220d2c233210921817e8435fd9124f0cff50a1ec
"""Konstanten des Energie Managers."""

from __future__ import annotations

DOMAIN = "energie_manager"
NAME = "Energie Manager"
VERSION = "0.0.3"

GITHUB_OWNER = "meine-smarte-welt"
GITHUB_REPO = "energie_manager"
GITHUB_URL = f"https://github.com/{GITHUB_OWNER}/{GITHUB_REPO}"
RELEASES_URL = f"{GITHUB_URL}/releases"
API_LATEST_URL = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/releases/latest"
API_TAGS_URL = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/tags"

CARD_FILE = "energie-manager-card.js"
CARD_URL = f"/{DOMAIN}_files/{CARD_FILE}"

# Optionen der Integration
CONF_UPDATE_CHECK = "update_check"
CONF_MAX_HISTORY_MONTHS = "max_history_months"
DEFAULT_UPDATE_CHECK = True
DEFAULT_MAX_HISTORY_MONTHS = 24
MIN_HISTORY_MONTHS = 6
MAX_HISTORY_MONTHS = 60

UPDATE_INTERVAL_HOURS = 12
FIRST_CHECK_DELAY_SECONDS = 30
HTTP_TIMEOUT_SECONDS = 10
CACHE_SECONDS = 60

# Experimentelle Funktionen (Registry, schlüsselgleich zur Karte)
# Seit 0.0.3 gibt es keine Schalter mehr: Experimentelles ist immer aktiv und nur gekennzeichnet (Regelwerk 12, 0.5).
# Alte gespeicherte Optionswerte werden ignoriert und beim nächsten Speichern verworfen.
LEGACY_EXPERIMENTAL_KEYS = ("experimental_enabled", "exp_autodetect")
EXPERIMENTAL_FEATURES: dict[str, dict[str, str]] = {
    "autodetect": {"since": "0.0.2", "icon": "mdi:auto-fix"},
}

# Kanal und Unterstützung (Regelwerk 12, 0.13)
YOUTUBE_URL = "https://www.youtube.com/@meinesmartewelt?sub_confirmation=1"
LINKTREE_URL = "https://meinesmartewelt.de/linktree"

# Quellen der automatischen Erkennung
KOSTAL_MANAGER_DOMAIN = "kostal_manager"
KOSTAL_DOMAIN = "kostal_plenticore"
KM_CONF_KOSTAL_ENTRY = "kostal_entry_id"
KM_CONF_STRINGS = "strings"
KM_DEFAULT_STRINGS = (1, 2)

# Kategorien, deren Daten die Karte erst beim Öffnen nachlädt
CATEGORIES = ("today", "pv", "history")
ACTIONS = ("check_update", "clear_cache")

# Sensoren, die für Auswertungen gelesen werden dürfen
ALLOWED_DOMAINS = ("sensor", "input_number", "number")
MAX_ENTITIES = 40
PV_MAX = 4

# Energie-Zähler: Schlüssel der Karte -> Kurzname in den Ergebnissen
ENERGY_SLOTS = {
    "energy_pv": "pv",
    "energy_import": "import",
    "energy_export": "export",
    "energy_home": "home",
    "energy_battery_charge": "charge",
    "energy_battery_discharge": "discharge",
}
