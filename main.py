"""Scene-Locked: The Milo Animation Formula entry.

Writes one formula for AI animation video of Milo the Orange Cat and
the Rain Lantern to /output/entry.txt (falling back to ./entry.txt if
/output cannot be created).

The formula locks the character (one verbatim character block pasted
into every scene prompt), the sound (rain, lantern hum and music-box
theme carried scene to scene), and the look (teal rain against warm
lantern light, one camera language), then applies all of it scene by
scene from the first rainy street to the lantern's glow.

Pure Python standard library only.
"""

TEXT = "\n".join(
    [
        'CHARACTER LOCK (paste verbatim): "Milo, a small '
        "orange tabby cat, amber eyes, white chest patch, tiny brass bell "
        'collar, soft 3D Pixar-style fur, same proportions."',
        "PROMPT: [CHARACTER LOCK] + [scene action] + rainy cobblestone "
        "street at dusk, warm lantern glow, teal-blue rain, cinematic "
        "35mm, shallow depth of field, push-in.",
        "SOUND LOCK: rain -18dB constant, lantern hum 220Hz sine, "
        "music-box 72bpm, Milo's meow from one voice take, same pitch "
        "every scene.",
        "WORKFLOW: 1) lock character sheet + 3 refs; 2) 5s "
        "image-to-video clips, fixed seed per scene; 3) reject any clip "
        "where bell, eyes or fur drift; 4) cut on lantern glow; grade "
        "teal shadows, warm highlights; 5) mix sound locks last.",
        "TOOLS: Midjourney v7 --style raw stills, Runway Gen-4 "
        "image-to-video, 24fps 9:16, denoise 0.3, 11Labs SFX, "
        "Resolve grade.",
        "SCENES: 1) rainy street, Milo finds the lantern; 2) lantern "
        "lights, rain slows; 3) Milo carries it home, glow grows; 4) "
        "window light, hum resolves, final frame matches scene 1 for "
        "the loop.",
    ]
)


def validate(text: str) -> None:
    """Validate the entry text against the bounty rules."""
    if not text:
        raise ValueError("TEXT must not be empty")
    if len(text) > 1000:
        raise ValueError(f"TEXT is {len(text)} chars, over the 1000-char limit")
    if "\r" in text:
        raise ValueError("TEXT must not contain carriage returns")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("TEXT must not contain control characters")
    if text != text.strip():
        raise ValueError("TEXT must not have leading/trailing whitespace")
    for line in text.split("\n"):
        if not line:
            raise ValueError("TEXT must not contain an empty line")
        if line != line.rstrip():
            raise ValueError("TEXT lines must not have trailing whitespace")


def main() -> None:
    validate(TEXT)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back what was written and confirm it is exactly the validated
    # text: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError(f"{path} does not contain the validated text")
    print(f"Wrote {len(TEXT)} characters to {path}")
    print(TEXT)


if __name__ == "__main__":
    main()
