import time


def jalanin_lirik():
    lirik = [
        ("You're gonna say that you're sorry at the end of the night", 0.045),
        ("Wake up in the morning, everything's alright", 0.050),
        ("At the end of the story, you're holdin' me tight", 0.050),
        ("I don't need to worry, am I out of my mind?", 0.055),
        ("And, oh, it's hard to see you, but I wish you were right here (I'm losing my mind)", 0.040),
        ("Oh, it's hard to leave you when I get you everywhere", 0.050),
    ]

    delay_baris = [0.3, 0.3, 0.3, 0.4, 0.3, 0.5]

    time.sleep(1)

    for i, (baris, delay_karakter) in enumerate(lirik):
        for karakter in baris:
            print(karakter, end="", flush=True)
            time.sleep(delay_karakter)

        print()
        time.sleep(delay_baris[i])


jalanin_lirik()