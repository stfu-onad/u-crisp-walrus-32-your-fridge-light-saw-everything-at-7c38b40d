# The fridge bulb witnessed the lasagna incident; here is its testimony.
import os

CONFESSION = (
    "3 a.m. I lit him eating your labelled lasagna, whispering "
    "'just levelling it'; at breakfast he'll blame the dog, who "
    "slept through his own framing."
)


def emit_confession():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION)


if __name__ == "__main__":
    emit_confession()
