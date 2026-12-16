"""The Fridge Texts at 3AM.

Winner study (fridge/appliance edition in playbooks/one-liner.md):
one concrete scene, appliance as witness that snitches or keeps the
secret, a specific number/time, twist in the last clause, ~100-180
bytes; do not reuse the ice-maker snitch, fourteen-times leftovers,
or hum-louder images.
Blind pairwise (8 candidates, kit criteria: fridge text at 3am,
funny, relatable, fresh, tight):
 A opened me 6 times since 2:41, cheese unchanged -- close to a
   past winner's leftovers image.
 B shredded cheese by my light, the scale has questions -- good
   twist, scale is a second appliance doing the joke.
 C nine-day soup asking to be let go -- relatable, soft punch.
 D empty milk carton put back -- grievance, no twist.
 E nothing new has spawned since 2:58 -- gamer angle, narrower.
 F 3am self ate 9am self's packed lunch, hum called ambience --
   strong second, two selves.
 G cake is for tomorrow, said at 11, 12:30 and now; not a vault,
   a witness -- triple time beat + witness twist.
 H whisper 'just water', cheese drawer -- tight, thinner scene.
Winner G: the repeated times stage the whole night in one text and
the last clause reframes the fridge from storage to witness.
Gate: 1-160 characters, one line.
"""

ENTRY = "the birthday cake is for tomorrow. you said that at 11, at 12:30, and now at 3. i kept it cold. i kept your secret. pick one."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character gate"
    assert "\n" not in ENTRY, "entry must be one line"
    print(ENTRY)


if __name__ == "__main__":
    main()
