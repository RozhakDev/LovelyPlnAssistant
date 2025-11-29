import random
from typing import List

MESSAGES: List[str] = [
    "Rozhak Sayangkuhhhh 😘💕 ayo foto meteran dulu yaaa~ jangan bikin tagihan kita nangis bareng 😤 aku tuh sayang banget sama kamu, jangan lupa ya cintakuuu~",
    "Cintaku Rozhak~ udah jam 8 nih 😘 jangan lupa swacam PLN yaaa, nanti aku cubit halus kalau lupa 😤 tapi tetap peluk juga 🥺💕",
    "Rozhak Sayangkuhhh!!! 😤 jangan bikin aku kesel yaaa, swacam PLN-nya ayo kirim sekarang! Nanti aku nangis loh… tapi tetep sayang 😘",
]

def get_random_message() -> str:
    """
    Mengembalikan satu pesan random dari list MESSAGES.

    Returns:
        str: pesan random bucin untuk reminder PLN.
    """
    return random.choice(MESSAGES)