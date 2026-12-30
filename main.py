import os

TEXT = """Job: the opening half of a notice telling a bike repair shop's regulars it is moving two doors down.

First half: "After eleven years under the green awning, we are moving — but only two doors down, to the old bakery with the blue tiles. Same benches, same kettle, same promise: if we fixed it, we stand by it. Bring your bike in as usual until Friday the 12th; nothing you have left with us will be lost in the move."

Note to whoever finishes: The owner chose not to mention the rent rise — say "more room", never "cheaper". The pensioners' Saturday discount stays at $35, not the $40 on the old poster. Do not promise Sunday opening: the new landlord forbids it, and that was the one condition of the lease. End with the new door number, 14, and an invitation to tea — regulars will look for the kettle before they look for the sign.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
