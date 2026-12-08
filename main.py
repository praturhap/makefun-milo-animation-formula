import os

TEXT = 'CHARACTER LOCK, copied verbatim into all 5 prompts: "Milo: plump orange tabby, round head, short legs, dark-orange stripes, white chin and paws, green eyes, red collar with brass bell, 2D storybook cel look, a third of frame height." Prompt = LOCK + ACTION + CAMERA + LIGHT + SOUND. Negative: second cat, fur colour, collar or proportion change, text. S1 rainy street: Milo alone, ears twitch; wide static; blue dusk, wet shine; rain only. S2 alley: follows glow; low tracking; teal shadow, amber trail; hum starts. S3 finds lantern: paw touch; slow push-in; amber rim; hum swells. S4 lit: glow spreads; orbit; gold bloom; hum full. S5 dawn home: curls by lantern; wide still; peach dawn, warm glow stays; rain softens. SOUND LOCK: soft rain 30% every scene; hum 220 Hz from S2; music 70 bpm celesta, felt piano, one motif; no voice. WORKFLOW: character sheet; Veo 3 image-to-video, 1920x1080, 24 fps, 6 s, seed 4242 fixed; compare to sheet; re-render drift; one LUT; mix -18 LUFS.'

def main():
    assert 1 <= len(TEXT) <= 1000 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(len(TEXT))

if __name__ == "__main__":
    main()
