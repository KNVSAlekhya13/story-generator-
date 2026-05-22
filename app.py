"""
Story Generator - Flask Application
Tools: Python, Flask, JSON
"""

from flask import Flask, render_template, request, jsonify
import json
import random

app = Flask(__name__)

# ─────────────────────────────────────────────
#  Story Data (JSON-based content library)
# ─────────────────────────────────────────────

STORY_DATA = {
    "genres": {
        "fantasy": {
            "settings": [
                "an ancient enchanted forest filled with glowing mushrooms",
                "a floating kingdom above the clouds",
                "a hidden underground city of dwarves and dragons",
                "a mystical library where books come alive"
            ],
            "conflicts": [
                "an evil sorcerer has stolen the source of all magic",
                "a dragon threatens to destroy the last peaceful village",
                "a cursed artifact is turning heroes into stone",
                "the barrier between worlds is slowly collapsing"
            ],
            "twists": [
                "the villain turns out to be the hero's long-lost sibling",
                "the magical artifact was a trap all along",
                "the mentor was secretly manipulating events",
                "the 'curse' was actually a blessing in disguise"
            ]
        },
        "sci-fi": {
            "settings": [
                "a derelict space station orbiting a dying star",
                "a terraformed Mars colony in crisis",
                "a generation ship lost in deep space",
                "a cyberpunk megacity ruled by AI overlords"
            ],
            "conflicts": [
                "a rogue AI has taken control of all ship systems",
                "a deadly virus is mutating faster than any cure",
                "first contact with an alien civilization goes wrong",
                "a time loop is trapping the crew in the same day"
            ],
            "twists": [
                "the entire mission was a simulation",
                "the alien threat was actually a misunderstood distress signal",
                "one crew member is secretly an android",
                "they've been traveling backwards through time"
            ]
        },
        "mystery": {
            "settings": [
                "a foggy Victorian mansion isolated by a storm",
                "a small coastal town where fishermen keep disappearing",
                "a prestigious art museum on the night of a grand heist",
                "a locked-room library with a body and no suspect"
            ],
            "conflicts": [
                "a priceless diamond has vanished without a trace",
                "a series of cryptic messages point to a buried secret",
                "everyone in the building had a motive for the crime",
                "the only witness claims to have seen a ghost"
            ],
            "twists": [
                "the detective is the one who committed the crime",
                "the victim faked their own death",
                "two separate crimes were mistaken for one",
                "the key clue was hidden in plain sight all along"
            ]
        },
        "adventure": {
            "settings": [
                "a treacherous jungle hiding an ancient lost civilization",
                "the high seas aboard a legendary pirate ship",
                "a volcanic island that appears only once every century",
                "a vast desert where compasses spin without reason"
            ],
            "conflicts": [
                "a treasure map leads into deadly rival territory",
                "a natural disaster traps the team deep underground",
                "a sacred relic must be returned before a catastrophe",
                "survival against impossible odds in uncharted wilderness"
            ],
            "twists": [
                "the treasure was the friendships made along the way — and also gold",
                "the 'enemy' tribe was protecting the world from something worse",
                "the map was upside down the entire time",
                "the legend was literal, not metaphorical"
            ]
        }
    },
    "heroes": {
        "brave knight": {
            "trait": "unwavering courage",
            "flaw": "recklessness in battle",
            "skill": "master swordsmanship"
        },
        "cunning rogue": {
            "trait": "razor-sharp wit",
            "flaw": "trust issues from a broken past",
            "skill": "stealth and deception"
        },
        "wise wizard": {
            "trait": "vast ancient knowledge",
            "flaw": "arrogance in their own abilities",
            "skill": "powerful elemental magic"
        },
        "rebel engineer": {
            "trait": "unmatched problem-solving",
            "flaw": "inability to follow orders",
            "skill": "inventing gadgets from scraps"
        },
        "lone detective": {
            "trait": "obsessive attention to detail",
            "flaw": "social isolation and paranoia",
            "skill": "reading people and situations"
        },
        "fearless explorer": {
            "trait": "boundless curiosity",
            "flaw": "underestimating danger",
            "skill": "survival in harsh environments"
        }
    },
    "moods": {
        "dark": {
            "tone": "shadows clung to every corner, and hope felt like a distant memory",
            "weather": "a relentless storm battered the world outside",
            "ending_flavor": "a hard-won, bittersweet victory"
        },
        "heroic": {
            "tone": "the air crackled with the electricity of destiny",
            "weather": "the sun blazed triumphantly overhead",
            "ending_flavor": "a glorious and celebrated triumph"
        },
        "mysterious": {
            "tone": "nothing was as it seemed, and every answer spawned new questions",
            "weather": "thick fog swallowed all familiar landmarks",
            "ending_flavor": "a revelation that changed everything"
        },
        "whimsical": {
            "tone": "the impossible felt perfectly ordinary, and laughter echoed everywhere",
            "weather": "clouds shaped like animals drifted lazily by",
            "ending_flavor": "a delightfully unexpected happy ending"
        }
    },
    "name_parts": {
        "first": ["Aiden", "Lyra", "Zephyr", "Maren", "Cass", "Orion", "Nyx", "Dorian", "Sable", "Finn"],
        "last":  ["Ashveil", "Thornwood", "Vex", "Coldwater", "Nightshade", "Ironclad", "Stormborn", "Emberly"]
    }
}


# ─────────────────────────────────────────────
#  Story Generation Engine
# ─────────────────────────────────────────────

def generate_hero_name():
    first = random.choice(STORY_DATA["name_parts"]["first"])
    last  = random.choice(STORY_DATA["name_parts"]["last"])
    return f"{first} {last}"


def generate_story(genre: str, hero_type: str, mood: str) -> dict:
    """Core story generation function — assembles a coherent story from parts."""

    genre_data = STORY_DATA["genres"].get(genre, STORY_DATA["genres"]["fantasy"])
    hero_data  = STORY_DATA["heroes"].get(hero_type, STORY_DATA["heroes"]["brave knight"])
    mood_data  = STORY_DATA["moods"].get(mood, STORY_DATA["moods"]["heroic"])

    hero_name = generate_hero_name()
    setting   = random.choice(genre_data["settings"])
    conflict  = random.choice(genre_data["conflicts"])
    twist     = random.choice(genre_data["twists"])

    # ── Build story paragraphs ──
    opening = (
        f"In {setting}, {mood_data['tone']}. "
        f"{mood_data['weather']}. "
        f"It was here that {hero_name}, a {hero_type} known for their {hero_data['trait']}, "
        f"found themselves at the center of an unfolding crisis."
    )

    rising_action = (
        f"The trouble was clear: {conflict}. "
        f"Armed with {hero_data['skill']}, {hero_name} knew this was no ordinary challenge. "
        f"Yet their greatest weakness — {hero_data['flaw']} — threatened to unravel everything "
        f"before it had even begun. Every step forward revealed a new layer of danger, "
        f"and allies were harder to trust than enemies."
    )

    climax = (
        f"At the darkest hour, when all seemed lost, the truth finally surfaced: {twist}. "
        f"This revelation shook {hero_name} to their core, forcing a choice that no amount of "
        f"{hero_data['skill']} could make easy. It was their {hero_data['trait']} alone "
        f"that carried them through the storm."
    )

    resolution = (
        f"When the dust settled, {hero_name} had achieved {mood_data['ending_flavor']}. "
        f"The world would not forget what happened in {setting.split(',')[0]}. "
        f"And {hero_name}, forever changed, carried the weight and wonder of the journey forward — "
        f"knowing the next chapter was already being written."
    )

    return {
        "title":        f"The Chronicles of {hero_name}",
        "genre":        genre.title(),
        "hero":         hero_name,
        "hero_type":    hero_type.title(),
        "mood":         mood.title(),
        "opening":      opening,
        "rising_action": rising_action,
        "climax":       climax,
        "resolution":   resolution,
        "metadata": {
            "setting":  setting,
            "conflict": conflict,
            "twist":    twist,
            "trait":    hero_data["trait"],
            "flaw":     hero_data["flaw"],
            "skill":    hero_data["skill"]
        }
    }


# ─────────────────────────────────────────────
#  Flask Routes
# ─────────────────────────────────────────────

@app.route("/")
def index():
    genres     = list(STORY_DATA["genres"].keys())
    hero_types = list(STORY_DATA["heroes"].keys())
    moods      = list(STORY_DATA["moods"].keys())
    return render_template("index.html", genres=genres, hero_types=hero_types, moods=moods)


@app.route("/generate", methods=["POST"])
def generate():
    data      = request.get_json()
    genre     = data.get("genre", "fantasy")
    hero_type = data.get("hero_type", "brave knight")
    mood      = data.get("mood", "heroic")
    story     = generate_story(genre, hero_type, mood)
    return jsonify({"success": True, "story": story})


@app.route("/random", methods=["GET"])
def random_story():
    genre     = random.choice(list(STORY_DATA["genres"].keys()))
    hero_type = random.choice(list(STORY_DATA["heroes"].keys()))
    mood      = random.choice(list(STORY_DATA["moods"].keys()))
    story     = generate_story(genre, hero_type, mood)
    return jsonify({"success": True, "story": story})


@app.route("/options", methods=["GET"])
def get_options():
    return jsonify({
        "genres":     list(STORY_DATA["genres"].keys()),
        "hero_types": list(STORY_DATA["heroes"].keys()),
        "moods":      list(STORY_DATA["moods"].keys())
    })


if __name__ == "__main__":
    print("─" * 50)
    print("  Story Generator is running!")
    print("  Open http://127.0.0.1:5000 in your browser")
    print("─" * 50)
    app.run(debug=True)
