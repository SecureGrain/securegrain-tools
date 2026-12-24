# Verificador de Backup

Ferramenta simples em Python que confere se o arquivo de backup está saudável e responde em português claro.

## O que ela verifica

1. O arquivo de backup existe?
2. Ele está vazio (0 bytes)?
3. Foi atualizado nas últimas 24 horas?

## Como usar

```
python3 verificador_backup.py CAMINHO_DO_BACKUP
```

## O que as mensagens significam

- `OK: backup existe, tem X bytes e Y horas.` — backup saudável. Código de saída 0.
- `ATENÇÃO: ...` — há um problema, descrito na mensagem. Código de saída 1.
- Sem caminho informado, a ferramenta mostra como usar e sai com código 2.

O código de saída permite que outro programa ou um agendamento reaja sozinho ao alerta.

## Limite da versão 1

A v1 detecta arquivo vazio, mas ainda não sabe se um backup interrompido no meio ficou menor que o esperado. O tamanho mínimo esperado fica para a v2.

---

Parte do [SecureGrain Tools](../README.md) — ferramentas pequenas e práticas de segurança e backup para pequenas empresas.
