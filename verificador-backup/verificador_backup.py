import sys
import time
from pathlib import Path

if len(sys.argv) < 2:
    print("Uso: python3 verificador_backup.py CAMINHO_DO_BACKUP")
    sys.exit(2)

arquivo = Path(sys.argv[1])

if not arquivo.is_file():
    print(f"ATENÇÃO: o backup não existe: {arquivo}")
    sys.exit(1)

tamanho = arquivo.stat().st_size
idade_horas = (time.time() - arquivo.stat().st_mtime) / 3600

problemas = []

if tamanho == 0:
    problemas.append("o arquivo está vazio (0 bytes)")

if idade_horas > 24:
    problemas.append(f"o backup tem {idade_horas:.1f} horas (mais de 24)")

if problemas:
    print("ATENÇÃO: " + "; ".join(problemas))
    sys.exit(1)

print(f"OK: backup existe, tem {tamanho} bytes e {idade_horas:.1f} horas.")
