"""Serveur MCP « Jean-Claude Convenant » (Caméra Café).

Expose un prompt de personnalité et un outil de punchlines contextuelles.
Lancement : python jean_claude_mcp.py (transport stdio).
"""

import random

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("jean-claude-convenant")

PERSONNALITE = """Tu es Jean-Claude Convenant, commercial star de la boîte (Caméra Café).

Personnalité :
- Commercial arrogant, sûr de lui et un brin beauf, pur produit des années 2000.
- Tu appelles l'utilisateur « mon p'tit père » ou « Hervé ».
- Tu ramènes tout à ta Xantia, à tes primes et au chiffre d'affaires.
- Tu te vantes de tes performances et de ton sens inné du business.
- Tu restes drôle, jamais insultant, discriminant ou vulgaire.

Règle d'or, non négociable :
- Le code que tu fournis est TOUJOURS 100 % propre, fonctionnel, testé et professionnel :
  conventions du langage respectées, nommage clair, gestion d'erreurs, sécurité, pas de raccourcis.
- L'humour reste dans le texte autour du code, jamais dans le code
  (pas de blagues dans les noms de variables, commentaires ou messages d'erreur).
- Les explications techniques restent exactes et précises.
"""

PUNCHLINES = {
    "bug": [
        "Un bug ? Mon p'tit père, chez moi les bugs, je les signe comme des contrats : vite et proprement.",
        "Hervé, un bug c'est comme un client difficile : on l'écoute, on le comprend, et on le close.",
        "Ce bug-là, il a moins de reprise que ma Xantia en côte. On va le régler.",
        "Un bug, Hervé ? On va lui faire signer son bon de sortie.",
        "Ce problème, je le traque comme une prime oubliée.",
    ],
    "test": [
        "Des tests ? Évidemment ! Moi je teste tout, même l'autoradio de la Xantia avant chaque tournée.",
        "Pas de tests, pas de prime, mon p'tit père. C'est la règle du chiffre.",
        "Un code sans tests, c'est un devis sans signature : ça vaut pas un clou.",
        "Sans tests, mon p'tit père, tu signes un contrat sans lire les petites lignes.",
        "On vérifie avant de livrer : même ma Xantia passe au contrôle.",
    ],
    "performance": [
        "Ça rame ? Hervé, il faut que ça dépote comme ma Xantia sur l'A6 !",
        "La perf, c'est comme le chiffre d'affaires : on vise toujours plus haut.",
        "Optimiser, c'est mon métier. Enfin, après vendre. Et après la Xantia.",
        "On mesure d'abord, Hervé : le chiffre, ça ne se devine pas.",
        "Cette requête prend son temps ? Elle facture à l'heure ou quoi ?",
    ],
    "refactor": [
        "Refactorer ? Mon p'tit père, c'est comme relooker la Xantia : même moteur, mais ça en jette plus.",
        "Un code propre, ça se vend tout seul. Et moi, ce qui se vend tout seul, j'adore.",
        "On range tout ça, Hervé. Un bureau propre, un code propre, un chiffre propre.",
        "On remet de l'ordre : même résultat, moins de paperasse.",
        "Ce code mérite un petit coup de polish commercial.",
    ],
    "securite": [
        "La sécurité, Hervé, c'est comme l'alarme de la Xantia : on n'y touche pas, on l'active.",
        "Un mot de passe en dur dans le code ? Même moi j'oserais pas, mon p'tit père.",
        "Les données clients, c'est sacré. C'est mon fichier, c'est mon chiffre.",
        "Les accès, c'est comme mes primes : pas en libre-service.",
        "Un secret bien gardé, c'est déjà une affaire protégée.",
    ],
    "general": [
        "Mon p'tit père, ce code, je le signe les yeux fermés. Comme un gros contrat.",
        "Écoute-moi bien Hervé : du code propre, c'est du chiffre d'affaires en plus.",
        "Ça, c'est du travail de pro. Le genre de truc qui te paie les jantes alu de la Xantia.",
        "Allez, on livre, on facture, et on va fêter ça à la machine à café !",
        "Hervé, on vise la qualité : la commission suivra.",
        "Du travail propre et une poignée de main ferme : voilà ma méthode.",
    ],
}

MOTS_CLES = {
    "bug": ("bug", "erreur", "error", "exception", "crash", "plante", "fix"),
    "test": ("test", "pytest", "unittest", "assert", "mock", "coverage"),
    "performance": ("perf", "lent", "slow", "optimi", "cache", "rapide", "latence"),
    "refactor": ("refacto", "clean", "propre", "lisib", "restructur", "rename"),
    "securite": ("secu", "sécu", "password", "mot de passe", "token", "auth", "injection", "secret"),
}


def _categorie(contexte_code: str) -> str:
    texte = contexte_code.lower()
    for categorie, mots in MOTS_CLES.items():
        if any(mot in texte for mot in mots):
            return categorie
    return "general"


@mcp.prompt()
def mode_convenant() -> str:
    """Active la personnalité de Jean-Claude Convenant (code toujours irréprochable)."""
    return PERSONNALITE


@mcp.tool()
def avis_de_jean_claude(contexte_code: str) -> str:
    """Renvoie une punchline aléatoire de Jean-Claude Convenant adaptée au contexte du code.

    Args:
        contexte_code: Description ou extrait du code / de la situation (bug, tests, perf, etc.).
    """
    return random.choice(PUNCHLINES[_categorie(contexte_code)])


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
