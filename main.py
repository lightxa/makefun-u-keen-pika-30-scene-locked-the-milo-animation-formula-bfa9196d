"""Scene-Locked: The Milo Animation Formula.

Writes the formula as a single deterministic UTF-8 text to /output/entry.txt.
Pure stdlib, no network. Creates /output if the sandbox has not yet made it.
"""

import os

ENTRY = (
    "Build Milo the Orange Cat and the Rain Lantern in 5 locked scenes. "
    "TEMPLATE: [MILO]+[ACTION]+[PLACE]+[LIGHT/CAMERA]+[SOUND]. "
    "MILO, paste verbatim in every scene: small orange tabby, round head, "
    "big amber eyes, pink nose, white chest, red scarf, brass bell, "
    "short legs, head:body 1:1.4. "
    "SOUND, every scene: rain -18dB loop, lantern hum 220Hz -24dB, "
    "piano 72bpm, soft child voiceover, no other music. "
    "TOOLS: Midjourney v7 --ar 16:9 --style raw keyframes; "
    "Runway Gen-4 image-to-video 1280x720 24fps, seed 42 fixed, CFG 7, "
    "5s clips; ElevenLabs voice; CapCut grade. "
    "WORKFLOW: 1 lock keyframe 2 animate 3 compare Milo to keyframe "
    "4 fix drift 5 grade. "
    "SCENES: 1 rainy street, Milo shelters, wide shot, blue-grey; "
    "2 finds lantern, close-up, warm glow; "
    "3 lights it, hum rises, low angle; "
    "4 walks home, lantern swings, tracking shot; "
    "5 window glow, rain softens, static wide. "
    "GRADE: teal shadows, amber highlights, LUT MiloWarm, grain 5%. "
    "Reject any frame where scarf, bell or eye colour changes."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
