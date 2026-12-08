"""
Wizard de configuração de primeiro uso.
Cria o arquivo .env na mesma pasta do executável (ou do script).
"""
import os
import sys


def _env_path() -> str:
    # Quando empacotado com PyInstaller, usa a pasta do .exe
    base = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__))
    return os.path.join(base, ".env")


def needs_setup() -> bool:
    path = _env_path()
    if not os.path.exists(path):
        return True
    with open(path) as f:
        content = f.read()
    return "R2_ACCESS_KEY_ID=" not in content or "seu_account_id" in content


def run_wizard() -> None:
    print("=" * 60)
    print("  CONFIGURAÇÃO INICIAL — Sistema de Replay")
    print("=" * 60)
    print("\nVocê precisará das credenciais do Cloudflare R2.")
    print("Encontre-as em: https://dash.cloudflare.com → R2 → API Tokens\n")

    def ask(prompt: str, default: str = "") -> str:
        suffix = f" [{default}]" if default else ""
        value = input(f"{prompt}{suffix}: ").strip()
        return value or default

    endpoint   = ask("R2 Endpoint (ex: abc123.r2.cloudflarestorage.com)")
    access_key = ask("Access Key ID")
    secret_key = ask("Secret Access Key")
    bucket     = ask("Nome do Bucket", "soccer-replay")
    public_url = ask("URL Pública do bucket (opcional, Enter para pular)", "")
    fps        = ask("FPS de captura", "30")
    buf_secs   = ask("Segundos de buffer", "30")

    env_content = f"""\
# Cloudflare R2
R2_ENDPOINT={endpoint}
R2_ACCESS_KEY_ID={access_key}
R2_SECRET_ACCESS_KEY={secret_key}
R2_BUCKET_NAME={bucket}
R2_PUBLIC_URL={public_url}

# Captura
FPS={fps}
BUFFER_SECONDS={buf_secs}
# Deixe em branco para detectar a câmera automaticamente
CAMERA_INDEX=
"""

    path = _env_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(env_content)

    print(f"\nConfigurações salvas em: {path}")
    print("Você pode editar esse arquivo a qualquer momento.\n")
    print("=" * 60)
    print()
