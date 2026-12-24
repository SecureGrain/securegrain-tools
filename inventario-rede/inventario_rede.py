import ipaddress
import subprocess
import sys

if len(sys.argv) < 2:
    print("Uso: python3 inventario_rede.py FAIXA_DA_REDE")
    print("Exemplo: python3 inventario_rede.py 192.168.2.0/24")
    sys.exit(2)

rede = ipaddress.ip_network(sys.argv[1], strict=False)
encontrados = []

print(f"Procurando aparelhos em {rede} ...")

for endereco in rede.hosts():
    resultado = subprocess.run(
        ["ping", "-c", "1", "-W", "1", str(endereco)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if resultado.returncode == 0:
        encontrados.append(str(endereco))
        print(f"  {endereco} respondeu")

print()
print(f"Total: {len(encontrados)} aparelho(s) encontrado(s) em {rede}.")
for endereco in encontrados:
    print(f"  - {endereco}")
