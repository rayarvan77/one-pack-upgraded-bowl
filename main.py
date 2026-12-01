"""One Pack, One Seriously Upgraded Bowl entry.

Writes one complete upgraded recipe for a single pack of instant
noodles to /output/entry.txt: exact amounts for the broth boost,
protein, vegetables, egg and toppings, timed cooking steps, two
variations and three tips for a rich, balanced, non-soggy bowl.
"""

import os

LINE = (
    "One pack chicken instant noodles. Broth boost: 500ml water, "
    "seasoning packet, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli "
    "crisp, squeeze of lime. Protein: 1 egg, 60g sliced chicken thigh. "
    "Veg: 40g shredded carrot, 30g spring onion. Toppings: 1 tsp toasted "
    "sesame seeds, chilli oil. Cook: boil water on high 2 min; add noodles, "
    "cook 2 min; stir in chicken, cook 2 min medium; crack egg in, lid on, "
    "low heat 2 min. Pour over spring onion and carrot in bowl; top with "
    "sesame and chilli oil. Variations: swap chicken for 80g firm tofu and "
    "add 1 tsp peanut butter; or swap lime for rice vinegar and add 30g "
    "sweetcorn. Tips: (1) keep noodles 30 sec underdone - they finish in "
    "the hot broth; (2) add egg last so the yolk stays runny; (3) season "
    "the broth before the noodles go in, never after."
)

MAX_CHARS = 1000


def validate(text):
    """Enforce every gate in the brief; raise ValueError on failure.

    Gates: non-empty text, 1-1000 chars, no leading or trailing
    whitespace, no control characters, no double spaces, and a closing
    sentence mark. The recipe is one complete text; the brief sets no
    one-line rule, so line breaks are not gated.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a sentence mark")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
