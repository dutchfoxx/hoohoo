#!/usr/bin/env python3
"""Attach artist fields to Art pieces cards for the double-answer mechanic."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = ROOT / "src" / "data" / "questions.json"

# Canonical title → (canonical artist, extra aliases)
ARTISTS: dict[str, tuple[str, list[str]]] = {
    "Mona Lisa": ("Leonardo da Vinci", ["Leonardo", "da Vinci"]),
    "The Starry Night": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "The Scream": ("Edvard Munch", ["Munch"]),
    "Girl with a Pearl Earring": ("Johannes Vermeer", ["Vermeer", "Jan Vermeer"]),
    "The Birth of Venus": ("Sandro Botticelli", ["Botticelli"]),
    "American Gothic": ("Grant Wood", ["Wood"]),
    "The Persistence of Memory": ("Salvador Dalí", ["Salvador Dali", "Dalí", "Dali"]),
    "The Night Watch": ("Rembrandt", ["Rembrandt van Rijn", "Rembrandt van Ryn"]),
    "The Great Wave off Kanagawa": ("Hokusai", ["Katsushika Hokusai"]),
    "Guernica": ("Pablo Picasso", ["Picasso"]),
    "The Kiss": ("Gustav Klimt", ["Klimt"]),
    "Water Lilies": ("Claude Monet", ["Monet"]),
    "Las Meninas": ("Diego Velázquez", ["Diego Velazquez", "Velázquez", "Velazquez"]),
    "The Creation of Adam": ("Michelangelo", ["Michelangelo Buonarroti"]),
    "Nighthawks": ("Edward Hopper", ["Hopper"]),
    "Impression, Sunrise": ("Claude Monet", ["Monet"]),
    "Arnolfini Portrait": ("Jan van Eyck", ["Van Eyck", "van Eyck", "Jan van Eyck"]),
    "The School of Athens": ("Raphael", ["Raffaello", "Raffaello Sanzio"]),
    "Liberty Leading the People": ("Eugène Delacroix", ["Eugene Delacroix", "Delacroix"]),
    "A Sunday Afternoon on the Island of La Grande Jatte": ("Georges Seurat", ["Seurat"]),
    "The Ambassadors": ("Hans Holbein the Younger", ["Hans Holbein", "Holbein"]),
    "The Raft of the Medusa": ("Théodore Géricault", ["Theodore Gericault", "Géricault", "Gericault"]),
    "Composition with Red, Blue and Yellow": ("Piet Mondrian", ["Mondrian"]),
    "The Son of Man": ("René Magritte", ["Rene Magritte", "Magritte"]),
    "The Garden of Earthly Delights": ("Hieronymus Bosch", ["Bosch"]),
    "Les Demoiselles d'Avignon": ("Pablo Picasso", ["Picasso"]),
    "Whistler's Mother": ("James McNeill Whistler", ["Whistler", "James Whistler"]),
    "The Death of Marat": ("Jacques-Louis David", ["Jacques Louis David"]),
    "Christina's World": ("Andrew Wyeth", ["Wyeth"]),
    "The Tower of Babel": ("Pieter Bruegel the Elder", ["Pieter Bruegel", "Bruegel", "Brueghel"]),
    "Olympia": ("Édouard Manet", ["Edouard Manet", "Manet"]),
    "The Fighting Temeraire": ("J. M. W. Turner", ["JMW Turner", "Turner", "Joseph Mallord William Turner"]),
    "Ghent Altarpiece": ("Jan van Eyck", ["Van Eyck", "van Eyck", "Hubert van Eyck"]),
    "Las Hilanderas": ("Diego Velázquez", ["Diego Velazquez", "Velázquez", "Velazquez"]),
    "Isenheim Altarpiece": ("Matthias Grünewald", ["Matthias Grunewald", "Grünewald", "Grunewald"]),
    "Black Square": ("Kazimir Malevich", ["Malevich"]),
    "The Hay Wain": ("John Constable", ["Constable"]),
    "Where Do We Come From? What Are We? Where Are We Going?": ("Paul Gauguin", ["Gauguin"]),
    "The Sleeping Gypsy": ("Henri Rousseau", ["Rousseau", "Le Douanier Rousseau"]),
    "Campbell's Soup Cans": ("Andy Warhol", ["Warhol"]),
    "The Last Supper": ("Leonardo da Vinci", ["Leonardo", "da Vinci"]),
    "Sunflowers": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "Café Terrace at Night": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "Napoleon Crossing the Alps": ("Jacques-Louis David", ["Jacques Louis David"]),
    "Wanderer above the Sea of Fog": ("Caspar David Friedrich", ["Friedrich", "Caspar Friedrich"]),
    "Bal du moulin de la Galette": ("Pierre-Auguste Renoir", ["Renoir", "Auguste Renoir"]),
    "Primavera": ("Sandro Botticelli", ["Botticelli"]),
    "Irises": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "Almond Blossom": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "The Night Café": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "Venus of Urbino": ("Titian", ["Tiziano", "Tiziano Vecellio"]),
    "The Bedroom": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "The Swing": ("Jean-Honoré Fragonard", ["Jean-Honore Fragonard", "Fragonard"]),
    "The Milkmaid": ("Johannes Vermeer", ["Vermeer", "Jan Vermeer"]),
    "The Gleaners": ("Jean-François Millet", ["Jean-Francois Millet", "Millet"]),
    "The Third of May 1808": ("Francisco Goya", ["Goya", "Francisco de Goya"]),
    "Saturn Devouring His Son": ("Francisco Goya", ["Goya", "Francisco de Goya"]),
    "Haystacks": ("Claude Monet", ["Monet"]),
    "Woman with a Parasol": ("Claude Monet", ["Monet"]),
    "The Card Players": ("Paul Cézanne", ["Paul Cezanne", "Cézanne", "Cezanne"]),
    "Dance": ("Henri Matisse", ["Matisse"]),
    "The Japanese Footbridge": ("Claude Monet", ["Monet"]),
    "Wheatfield with Crows": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "Starry Night Over the Rhône": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "The Two Fridas": ("Frida Kahlo", ["Kahlo"]),
    "Marilyn Diptych": ("Andy Warhol", ["Warhol"]),
    "The Treachery of Images": ("René Magritte", ["Rene Magritte", "Magritte"]),
    "Golconda": ("René Magritte", ["Rene Magritte", "Magritte"]),
    "The Death of Socrates": ("Jacques-Louis David", ["Jacques Louis David"]),
    "The Oath of the Horatii": ("Jacques-Louis David", ["Jacques Louis David"]),
    "The Coronation of Napoleon": ("Jacques-Louis David", ["Jacques Louis David"]),
    "Grande Odalisque": ("Jean-Auguste-Dominique Ingres", ["Ingres", "Jean Auguste Dominique Ingres"]),
    "The Lovers": ("René Magritte", ["Rene Magritte", "Magritte"]),
    "Automat": ("Edward Hopper", ["Hopper"]),
    "Early Sunday Morning": ("Edward Hopper", ["Hopper"]),
    "The Potato Eaters": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "The Hunters in the Snow": ("Pieter Bruegel the Elder", ["Pieter Bruegel", "Bruegel", "Brueghel"]),
    "Netherlandish Proverbs": ("Pieter Bruegel the Elder", ["Pieter Bruegel", "Bruegel", "Brueghel"]),
    "Portrait of Madame X": ("John Singer Sargent", ["Sargent", "John Sargent"]),
    "Rain, Steam and Speed": ("J. M. W. Turner", ["JMW Turner", "Turner", "Joseph Mallord William Turner"]),
    "The Slave Ship": ("J. M. W. Turner", ["JMW Turner", "Turner", "Joseph Mallord William Turner"]),
    "Salisbury Cathedral from the Meadows": ("John Constable", ["Constable"]),
    "Le Déjeuner sur l'herbe": ("Édouard Manet", ["Edouard Manet", "Manet"]),
    "A Bar at the Folies-Bergère": ("Édouard Manet", ["Edouard Manet", "Manet"]),
    "Bathers at Asnières": ("Georges Seurat", ["Seurat"]),
    "The Yellow Christ": ("Paul Gauguin", ["Gauguin"]),
    "The Cornfield": ("John Constable", ["Constable"]),
    "Ophelia": ("John Everett Millais", ["Millais", "John Millais"]),
    "The Burial of the Count of Orgaz": ("El Greco", ["Greco", "Domenikos Theotokopoulos"]),
    "View of Toledo": ("El Greco", ["Greco", "Domenikos Theotokopoulos"]),
    "The Surrender of Breda": ("Diego Velázquez", ["Diego Velazquez", "Velázquez", "Velazquez"]),
    "Portinari Altarpiece": ("Hugo van der Goes", ["van der Goes", "Van der Goes"]),
    "Wilton Diptych": ("Unknown", ["Anonymous", "Unknown artist"]),
    "Judith Slaying Holofernes": ("Artemisia Gentileschi", ["Gentileschi", "Artemisia"]),
    "The Calling of Saint Matthew": ("Caravaggio", ["Michelangelo Merisi", "Michelangelo Merisi da Caravaggio"]),
    "Supper at Emmaus": ("Caravaggio", ["Michelangelo Merisi", "Michelangelo Merisi da Caravaggio"]),
    "The Anatomy Lesson of Dr. Nicolaes Tulp": ("Rembrandt", ["Rembrandt van Rijn", "Rembrandt van Ryn"]),
    "The Jewish Bride": ("Rembrandt", ["Rembrandt van Rijn", "Rembrandt van Ryn"]),
    "Syndics of the Drapers' Guild": ("Rembrandt", ["Rembrandt van Rijn", "Rembrandt van Ryn"]),
    "Self-Portrait with Two Circles": ("Rembrandt", ["Rembrandt van Rijn", "Rembrandt van Ryn"]),
    "Washington Crossing the Delaware": ("Emanuel Leutze", ["Leutze", "Emanuel Gottlieb Leutze"]),
    "Self-Portrait with Bandaged Ear": ("Vincent van Gogh", ["Van Gogh", "Vincent Van Gogh"]),
    "Vitruvian Man": ("Leonardo da Vinci", ["Leonardo", "da Vinci"]),
    "The Lady of Shalott": ("John William Waterhouse", ["Waterhouse", "J. W. Waterhouse"]),
    "The Angelus": ("Jean-François Millet", ["Jean-Francois Millet", "Millet"]),
    "Flaming June": ("Frederic Leighton", ["Leighton", "Lord Leighton", "Frederic Lord Leighton"]),
    "The Blue Boy": ("Thomas Gainsborough", ["Gainsborough"]),
    "The Laughing Cavalier": ("Frans Hals", ["Hals"]),
    "Portrait of Adele Bloch-Bauer I": ("Gustav Klimt", ["Klimt"]),
    "Luncheon of the Boating Party": ("Pierre-Auguste Renoir", ["Renoir", "Auguste Renoir"]),
    "The Last Judgement": ("Michelangelo", ["Michelangelo Buonarroti"]),
    "The Weeping Woman": ("Pablo Picasso", ["Picasso"]),
    "Lady with an Ermine": ("Leonardo da Vinci", ["Leonardo", "da Vinci"]),
    "Rokeby Venus": ("Diego Velázquez", ["Diego Velazquez", "Velázquez", "Velazquez"]),
    "Tiger in a Tropical Storm": ("Henri Rousseau", ["Rousseau", "Le Douanier Rousseau"]),
    "Christ of Saint John of the Cross": ("Salvador Dalí", ["Salvador Dali", "Dalí", "Dali"]),
    "Whaam!": ("Roy Lichtenstein", ["Lichtenstein"]),
    "Sistine Madonna": ("Raphael", ["Raffaello", "Raffaello Sanzio"]),
    "View of Delft": ("Johannes Vermeer", ["Vermeer", "Jan Vermeer"]),
    "Landscape with the Fall of Icarus": ("Pieter Bruegel the Elder", ["Pieter Bruegel", "Bruegel", "Brueghel"]),
}


def _clean(values: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for value in values:
        text = " ".join(value.split())
        key = text.casefold()
        if not text or key in seen:
            continue
        seen.add(key)
        out.append(text)
    return out


def _foils(canonical: str, pool: list[str]) -> list[str]:
    rest = [name for name in pool if name.casefold() != canonical.casefold()]
    rest.sort(key=lambda name: hashlib.sha1(f"{canonical}:{name}".encode()).hexdigest())
    picked: list[str] = []
    seen = {canonical.casefold()}
    for name in rest:
        key = name.casefold()
        if key in seen:
            continue
        picked.append(name)
        seen.add(key)
        if len(picked) == 3:
            break
    if len(picked) != 3:
        raise SystemExit(f"not enough artist foils for {canonical}")
    return picked


def artist_pool() -> list[str]:
    names: list[str] = []
    seen: set[str] = set()
    for canonical, _aliases in ARTISTS.values():
        key = canonical.casefold()
        if key in seen:
            continue
        seen.add(key)
        names.append(canonical)
    return names


def artist_field(title: str) -> dict:
    row = ARTISTS.get(title)
    if not row:
        raise SystemExit(f"no artist mapped for art piece {title!r}")
    canonical, extras = row
    answers = _clean([canonical, *extras])
    kind = "text" if canonical.casefold() == "unknown" else "name"
    return {
        "key": "artist",
        "label": "Artist",
        "icon": "artist",
        "answers": answers,
        "choices": [answers[0], *_foils(answers[0], artist_pool())],
        "kind": kind,
        **({"surname": False} if kind != "name" else {}),
    }


def attach_art_fields(card: dict) -> dict:
    title = (card.get("answers") or [None])[0]
    if not title:
        raise SystemExit(f"art card missing title: {card.get('family')}")
    field = artist_field(str(title))
    card["fields"] = [field]
    return card


def patch_questions(path: Path = QUESTIONS) -> int:
    questions = json.loads(path.read_text(encoding="utf-8"))
    count = 0
    for card in questions:
        if card.get("topic") != "Art pieces":
            continue
        attach_art_fields(card)
        count += 1
    path.write_text(json.dumps(questions, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return count


if __name__ == "__main__":
    n = patch_questions()
    if n < 100:
        raise SystemExit(f"expected at least 100 art pieces, patched {n}")
    print(f"attached artist fields to {n} art pieces")
