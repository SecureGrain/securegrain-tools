import ipaddress
import platform
import subprocess
import sys

if len(sys.argv) < 2:
    print("Uso: python3 inventario_rede.py FAIXA_DA_REDE")
    print("Exemplo: python3 inventario_rede.py 192.168.2.0/24")
    sys.exit(2)

rede = ipaddress.ip_network(sys.argv[1], strict=False)
encontrados = []

if platform.system() == "Windows":
    comando_ping = ["ping", "-n", "1", "-w", "1000"]
else:
    comando_ping = ["ping", "-c", "1", "-W", "1"]

print(f"Procurando aparelhos em {rede} ...")

for endereco in rede.hosts():
    resultado = subprocess.run(
        comando_ping + [str(endereco)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if resultado.returncode == 0:
        encontrados.append(str(endereco))
        print(f"  {endereco} respondeu")

def pegar_mac(endereco):
    if platform.system() == "Windows":
        comando = ["arp", "-a", endereco]
    else:
        comando = ["ip", "neigh", "show", endereco]
    saida = subprocess.run(comando, capture_output=True, text=True).stdout.lower()
    for palavra in saida.split():
        if palavra.count(":") == 5 or palavra.count("-") == 5:
            return palavra.replace("-", ":")
    return "desconhecido"

FABRICANTES = {
    "78:90:a2": "ZTE (roteador)",
    "f0:a3:b2": "Hui Zhou Gaoshengda (modulo Wi-Fi)",
}

def fabricante(mac):
    return FABRICANTES.get(mac[:8], "fabricante desconhecido")

print()
print(f"Total: {len(encontrados)} aparelho(s) encontrado(s) em {rede}.")
for endereco in encontrados:
    mac = pegar_mac(endereco)
    print(f"  - {endereco}  MAC {mac}  {fabricante(mac)}")
