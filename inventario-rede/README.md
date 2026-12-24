# Inventário de Rede

Ferramenta simples em Python que descobre quais aparelhos estão vivos numa rede e lista os endereços que responderam, em português claro.

## O que ela faz

Recebe a faixa da rede, testa cada endereço com um ping e lista quem respondeu, com o total no final.

## Como usar

```
python3 inventario_rede.py FAIXA_DA_REDE
```

Exemplo, para uma rede doméstica comum:

```
python3 inventario_rede.py 192.168.2.0/24
```

Sem a faixa informada, a ferramenta mostra como usar e sai com código 2.

## Limites da versão 1

- Ela diz **quem está** na rede, mas ainda não diz **o que** é cada aparelho. Mostrar o MAC e o fabricante fica para a v2; o nome do aparelho, para a v3.
- A varredura testa um endereço por vez, então uma rede /24 pode levar alguns minutos. Testar vários ao mesmo tempo fica para uma versão futura.
- Aparelhos que bloqueiam ping não aparecem na lista.

## Roteiro

- v2 — MAC + fabricante de cada aparelho
- v3 — nome do aparelho, quando ele se apresentar
- v4 — escutar anúncios de serviços (TV, impressora, Chromecast)
- v5 — varredura rápida

---

Parte do [SecureGrain Tools](../README.md) — ferramentas pequenas e práticas de segurança e backup para pequenas empresas.
