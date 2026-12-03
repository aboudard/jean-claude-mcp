# Jean-Claude Convenant MCP

Serveur MCP (Model Context Protocol) inspiré de Jean-Claude Convenant (*Caméra Café*) : le ton d'un commercial des années 2000, mais un code toujours irréprochable, mon p'tit père.

## Contenu

| Élément | Type | Description |
| --- | --- | --- |
| `mode_convenant` | Prompt | Active la personnalité de Jean-Claude (code 100 % propre garanti). |
| `avis_de_jean_claude(contexte_code)` | Outil | Renvoie une punchline aléatoire adaptée au contexte (bug, tests, perf, refactor, sécurité…). |

`.github/copilot-instructions.md` applique aussi cette personnalité par défaut à Copilot dans ce dépôt.

## Installation

Prérequis : Python 3.10+. Le SDK est épinglé sur `mcp<2` car la v2 a renommé `FastMCP` en `MCPServer`.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Activation dans VS Code

1. Ouvrir ce dossier dans VS Code (avec GitHub Copilot Chat).
2. Le fichier `.vscode/mcp.json` déclare le serveur `jean-claude-convenant` (transport stdio, `python jean_claude_mcp.py`).
   Si vous utilisez un environnement virtuel, remplacez `"command": "python"` par le chemin de l'interpréteur du venv
   (ex. `${workspaceFolder}/.venv/Scripts/python.exe` sous Windows).
3. Ouvrir `.vscode/mcp.json` et cliquer sur **Start** au-dessus du serveur (ou commande **MCP: List Servers** → *Start*).
4. Dans Copilot Chat, en mode **Agent** :
   - outil : demandez par exemple « Donne-moi l'avis de Jean-Claude sur ce bug » ;
   - prompt : tapez `/mcp.jean-claude-convenant.mode_convenant`.

## Utilisation sans clone (depuis GitHub, via uv)

Avec [uv](https://docs.astral.sh/uv/) installé (`winget install astral-sh.uv` ou `pip install uv`), le serveur peut être lancé directement depuis le dépôt :

```bash
uvx --from git+https://github.com/aboudard/jean-claude-mcp jean-claude-mcp
```

### Claude Code

```bash
claude mcp add jean-claude-convenant -- uvx --from git+https://github.com/aboudard/jean-claude-mcp jean-claude-mcp
```

Puis `/mcp` pour vérifier l'état, et `/mcp__jean-claude-convenant__mode_convenant` pour activer le prompt.

> Sur un poste Windows qui bloque les exécutables non signés (`Failed to spawn: jean-claude-mcp … Accès refusé`), remplacez la commande finale `jean-claude-mcp` par `python -m jean_claude_mcp` :
>
> ```bash
> claude mcp add jean-claude-convenant -- uvx --from git+https://github.com/aboudard/jean-claude-mcp python -m jean_claude_mcp
> ```

### Autres clients MCP (VS Code, Claude Desktop…)

```json
{
  "command": "uvx",
  "args": ["--from", "git+https://github.com/aboudard/jean-claude-mcp", "jean-claude-mcp"]
}
```

## Test rapide

```bash
mcp dev jean_claude_mcp.py   # nécessite: pip install "mcp[cli]<2"
```
