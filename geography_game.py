#!/usr/bin/env python3
"""Geography guessing game - guess the country from clues."""

import random

COUNTRIES = [
    {
        "name": "France",
        "capital": "Paris",
        "continent": "Europe",
        "population": "67 million",
        "language": "French",
        "clues": [
            "I am home to the Eiffel Tower.",
            "I am known for croissants and baguettes.",
            "My capital is a major fashion capital of the world.",
            "I border Spain, Italy, Germany, and Belgium.",
            "My national motto is 'Liberté, Égalité, Fraternité'.",
        ],
    },
    {
        "name": "Japan",
        "capital": "Tokyo",
        "continent": "Asia",
        "population": "125 million",
        "language": "Japanese",
        "clues": [
            "I am an island nation in the Pacific Ocean.",
            "I am famous for cherry blossoms and Mount Fuji.",
            "My cuisine includes sushi, ramen, and tempura.",
            "I am known for anime, manga, and cutting-edge technology.",
            "I have one of the world's largest metropolitan areas.",
        ],
    },
    {
        "name": "Brazil",
        "capital": "Brasília",
        "continent": "South America",
        "population": "215 million",
        "language": "Portuguese",
        "clues": [
            "I am the largest country in South America.",
            "I am home to the Amazon rainforest.",
            "I am famous for Carnival and samba dancing.",
            "My most iconic city has a famous Christ the Redeemer statue.",
            "I am a powerhouse in football (soccer).",
        ],
    },
    {
        "name": "Egypt",
        "capital": "Cairo",
        "continent": "Africa",
        "population": "104 million",
        "language": "Arabic",
        "clues": [
            "I am home to one of the Seven Wonders of the Ancient World.",
            "The Nile, the world's longest river, flows through me.",
            "I have ancient pyramids and the Sphinx.",
            "I bridge Africa and Asia via the Sinai Peninsula.",
            "My ancient civilization is over 5,000 years old.",
        ],
    },
    {
        "name": "Australia",
        "capital": "Canberra",
        "continent": "Oceania",
        "population": "26 million",
        "language": "English",
        "clues": [
            "I am both a country and a continent.",
            "I am home to kangaroos, koalas, and the platypus.",
            "I have the Great Barrier Reef, the world's largest coral reef.",
            "I have a famous opera house in my largest city.",
            "I am the world's sixth-largest country by area.",
        ],
    },
    {
        "name": "Canada",
        "capital": "Ottawa",
        "continent": "North America",
        "population": "38 million",
        "language": "English and French",
        "clues": [
            "I am the second-largest country in the world by area.",
            "I share the world's longest land border with the USA.",
            "I am famous for maple syrup and hockey.",
            "I have the Rocky Mountains and Niagara Falls.",
            "My flag features a red maple leaf.",
        ],
    },
    {
        "name": "India",
        "capital": "New Delhi",
        "continent": "Asia",
        "population": "1.4 billion",
        "language": "Hindi and English",
        "clues": [
            "I am the world's most populous country.",
            "I am home to the Taj Mahal.",
            "I have the Himalayas in my north.",
            "I am the birthplace of Buddhism and Hinduism.",
            "My film industry, 'Bollywood', is the world's largest.",
        ],
    },
    {
        "name": "Russia",
        "capital": "Moscow",
        "continent": "Europe/Asia",
        "population": "144 million",
        "language": "Russian",
        "clues": [
            "I am the largest country in the world by area.",
            "I span eleven time zones.",
            "I have Lake Baikal, the world's deepest lake.",
            "My iconic architecture includes onion-domed churches.",
            "I border both Europe and Asia.",
        ],
    },
    {
        "name": "Mexico",
        "capital": "Mexico City",
        "continent": "North America",
        "population": "130 million",
        "language": "Spanish",
        "clues": [
            "I am home to ancient Aztec and Maya civilizations.",
            "I have the Chichen Itza pyramid.",
            "I am famous for tacos, burritos, and mariachi music.",
            "I border the USA to the north.",
            "My currency is the Peso.",
        ],
    },
    {
        "name": "Italy",
        "capital": "Rome",
        "continent": "Europe",
        "population": "60 million",
        "language": "Italian",
        "clues": [
            "I am shaped like a boot.",
            "I am home to the Colosseum and ancient Roman ruins.",
            "I gave the world pizza, pasta, and gelato.",
            "I contain two independent city-states within my borders.",
            "I am famous for the Renaissance and artists like Leonardo da Vinci.",
        ],
    },
    {
        "name": "South Africa",
        "capital": "Pretoria",
        "continent": "Africa",
        "population": "60 million",
        "language": "11 official languages",
        "clues": [
            "I am at the southern tip of Africa.",
            "I am known as the 'Rainbow Nation'.",
            "I have three capital cities.",
            "Nelson Mandela was my president.",
            "I am famous for safari parks and the Big Five animals.",
        ],
    },
    {
        "name": "Argentina",
        "capital": "Buenos Aires",
        "continent": "South America",
        "population": "46 million",
        "language": "Spanish",
        "clues": [
            "I am famous for tango dancing.",
            "I have Patagonia and the Andes Mountains.",
            "I share Iguazu Falls with my neighbor Brazil.",
            "Lionel Messi is from here.",
            "My capital is known as the 'Paris of South America'.",
        ],
    },
    {
        "name": "China",
        "capital": "Beijing",
        "continent": "Asia",
        "population": "1.4 billion",
        "language": "Mandarin",
        "clues": [
            "I have the Great Wall, one of the greatest engineering feats in history.",
            "I am the world's most populous country (tied).",
            "Giant pandas are native to me.",
            "I invented paper, gunpowder, and the compass.",
            "My ancient civilization is over 4,000 years old.",
        ],
    },
    {
        "name": "Norway",
        "capital": "Oslo",
        "continent": "Europe",
        "population": "5 million",
        "language": "Norwegian",
        "clues": [
            "I am famous for my fjords.",
            "I consistently rank as one of the happiest countries in the world.",
            "I experience the midnight sun in summer.",
            "I am home to the Northern Lights (Aurora Borealis).",
            "I am a Scandinavian country in Northern Europe.",
        ],
    },
    {
        "name": "Kenya",
        "capital": "Nairobi",
        "continent": "Africa",
        "population": "55 million",
        "language": "Swahili and English",
        "clues": [
            "I am home to the Maasai Mara, one of Africa's greatest wildlife reserves.",
            "The Great Rift Valley runs through me.",
            "My runners dominate long-distance events at the Olympics.",
            "I am famous for safaris and the annual wildebeest migration.",
            "Mount Kenya, Africa's second-highest peak, is named after me.",
        ],
    },
]


def clear_line():
    print()


def display_header():
    print("=" * 60)
    print("        GEOGRAPHY GUESSING GAME")
    print("    Can you guess the country from clues?")
    print("=" * 60)


def play_round(country: dict, round_num: int, total: int) -> tuple[bool, int]:
    """Play one round. Returns (guessed_correctly, clues_used)."""
    print(f"\nRound {round_num}/{total}")
    print("-" * 40)

    clues = country["clues"].copy()
    random.shuffle(clues)

    max_clues = len(clues)
    points = max_clues  # Start with max points, lose one per clue

    for i, clue in enumerate(clues):
        print(f"\nClue {i + 1}/{max_clues}: {clue}")

        guess = input("Your guess (or press Enter for next clue): ").strip()

        if guess.lower() == country["name"].lower():
            print(f"\n  Correct! You got it in {i + 1} clue(s)!")
            print(f"  Points earned: {points}")
            return True, points

        if guess == "":
            if i < max_clues - 1:
                print("  Moving to next clue...")
                points -= 1
            continue
        else:
            print(f"  Not quite. Try again or press Enter for next clue.")
            # Allow retry on same clue without penalty
            while True:
                guess = input("  Guess again or press Enter to continue: ").strip()
                if guess == "":
                    points -= 1
                    break
                if guess.lower() == country["name"].lower():
                    print(f"\n  Correct! You got it in {i + 1} clue(s)!")
                    print(f"  Points earned: {points}")
                    return True, points
                print("  Still not right...")

    print(f"\n  Out of clues! The answer was: {country['name']}")
    print(f"  Capital: {country['capital']}")
    print(f"  Continent: {country['continent']}")
    return False, 0


def show_final_score(score: int, correct: int, total: int):
    print("\n" + "=" * 60)
    print("              GAME OVER!")
    print("=" * 60)
    print(f"  Countries guessed correctly: {correct}/{total}")
    print(f"  Total score: {score} points")

    max_possible = len(COUNTRIES[0]["clues"]) * total
    percentage = (score / max_possible * 100) if max_possible > 0 else 0

    if percentage >= 80:
        rating = "Geography Expert!"
    elif percentage >= 60:
        rating = "Well Traveled!"
    elif percentage >= 40:
        rating = "Getting There!"
    else:
        rating = "Keep Exploring!"

    print(f"  Rating: {rating}")
    print("=" * 60)


def main():
    display_header()

    print("\nHow many countries would you like to guess?")
    print(f"(1-{len(COUNTRIES)}, default: 5)")

    while True:
        try:
            num_input = input("Number of rounds: ").strip()
            if num_input == "":
                num_rounds = 5
            else:
                num_rounds = int(num_input)
            if 1 <= num_rounds <= len(COUNTRIES):
                break
            print(f"Please enter a number between 1 and {len(COUNTRIES)}.")
        except ValueError:
            print("Please enter a valid number.")

    print(f"\nGreat! You'll be guessing {num_rounds} countries.")
    print("For each clue, type your guess or press Enter to see the next clue.")
    print("Fewer clues used = more points!\n")
    input("Press Enter to start...")

    selected = random.sample(COUNTRIES, num_rounds)
    total_score = 0
    total_correct = 0

    for i, country in enumerate(selected, 1):
        correct, points = play_round(country, i, num_rounds)
        total_score += points
        if correct:
            total_correct += 1

        if i < num_rounds:
            input("\nPress Enter for next round...")

    show_final_score(total_score, total_correct, num_rounds)


if __name__ == "__main__":
    main()
