"""Write a rescue plan for an oversalted pot of vegetable soup."""


def plan() -> str:
    lines = [
        "1. Ladle one-third of the soup into a jug; keep it beside the stove.",
        "2. Replace it with the same volume of hot water; stir and taste.",
        "3. Add 2 small diced potatoes, 1 sliced carrot and 100 g frozen peas.",
        "4. Simmer 12 minutes, until the potato is just tender; taste again.",
        "5. Too bland? Stir the jug back in 100 ml at a time. Still salty?",
        "   add 200 ml hot water and simmer 3 more minutes.",
        "6. Finish with 1 teaspoon lemon juice; serve within 20 minutes.",
        "Swapping salty broth for water and unsalted vegetables cuts the salt in every spoonful, and nothing is wasted.",
    ]
    text = "\n".join(lines)
    assert len(text) <= 780
    assert len(text.split()) <= 120
    return text


if __name__ == "__main__":
    print(plan())
