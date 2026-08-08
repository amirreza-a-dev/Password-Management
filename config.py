from pathlib import Path

KDF_ITERATIONS = 1_200_000

BASE_DIR = Path(__file__).parent

AUTH_PATH = BASE_DIR / "auth.json"
VAULT_PATH = BASE_DIR / "vault.enc"