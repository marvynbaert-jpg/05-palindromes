# ...existing code...
"""
Module pour vérifier si une chaîne est un palindrome et démonstration via main().
"""
from typing import List


def is_palindrome(p: str) -> bool:
    """
    Retourne True si la chaîne `s` est un palindrome (égalité avec son inverse).
    """
    return p == p[::-1]


def main() -> None:
    """
    Affiche pour quelques exemples si chaque chaîne est un palindrome.
    """
    examples: List[str] = ["radar", "kayak", "level", "rotor", "civique", "deifie"]
    for s in examples:
        if is_palindrome(s):
            print(f"{s} est un palindrome")
        else:
            print(f"{s} n'est pas un palindrome")


if __name__ == "__main__":
    main()
# ...existing code...
