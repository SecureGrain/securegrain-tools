# Inventário de Rede

Ferramenta simples em Python que descobre quais aparelhos estão vivos numa rede e lista endereço, MAC e fabricante de cada um, em português claro. Roda em Linux e Windows.

## O que ela faz

Recebe a faixa da rede, testa cada endereço com um ping e, no final, lista quem respondeu com o MAC e o fabricante identificado pelos primeiros pares do MAC.

## Como usar

Linux:

```
python3 inventario_rede.py 192.168.2.0/24
```

Windows (com Python instalado pelo python.org, marcando "Add Python to PATH"):

```
python inventario_rede.py 192.168.2.0/24
```

Troque a faixa pela rede do local. Sem a faixa informada, a ferramenta mostra como usar e sai com código 2.

## Limites da versão 2

- A tabela de fabricantes ainda é pequena e cresce com o uso. Fabricante não identificado aparece como "fabricante desconhecido".
- O MAC é lido da tabela de vizinhos no final da varredura; como a varredura é lenta, alguns MACs podem já ter saído da tabela e aparecem como "desconhecido". Pegar o MAC na hora da resposta é a próxima melhoria.
- A varredura testa um endereço por vez, então uma rede /24 pode levar alguns minutos. Testar vários ao mesmo tempo fica para uma versão futura.
- Aparelhos que bloqueiam ping não aparecem na lista. Celulares modernos podem usar MAC aleatório por privacidade, o que impede identificar o fabricante.

## Roteiro

- v2.1 — pegar o MAC na hora em que o aparelho responde
- v3 — nome do aparelho, quando ele se apresentar
- v4 — escutar anúncios de serviços (TV, impressora, Chromecast)
- v5 — varredura rápida
- Pendrive de ferramentas — rodar no PC do cliente sem instalar nada

## Regra profissional

Só rode em rede própria ou com autorização do dono.

---

Parte do [SecureGrain Tools](../README.md) — ferramentas pequenas e práticas de segurança e backup para pequenas empresas.
