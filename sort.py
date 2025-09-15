from typing import Union

Number = Union[int, float]

BULKY_VOLUME_THRESHOLD = 1000000   # cm^3
BULKY_DIM_THRESHOLD = 150            # cm
HEAVY_MASS_THRESHOLD = 20            # kg

def sort(width: Number, height: Number, length: Number, mass: Number) -> str:
    """
    send a package to the correct stack based on dimensions (cm) and mass (kg).

    Rules:
      - Bulky if (W*H*L) >= 1,000,000 cm^3 OR any dimension >= 150 cm
      - Heavy if mass >= 20 kg
    Stacks:
      - "REJECTED" if both heavy and bulky
      - "SPECIAL"  if heavy XOR bulky (i.e., exactly one is true)
      - "STANDARD" otherwise

    Returns:
        One of: "STANDARD", "SPECIAL", "REJECTED"
    """
    # Basic validation (kept minimal for robustness; adjust per your needs)
    for name, v in (("width", width), ("height", height), ("length", length), ("mass", mass)):
        if not isinstance(v, (int, float)):
            raise TypeError(f"{name} must be a number, got {type(v).__name__}")
        if v < 0:
            raise ValueError(f"{name} must be non-negative, got {v}")

    volume = width * height * length
    bulky = (volume >= BULKY_VOLUME_THRESHOLD) or (
        width >= BULKY_DIM_THRESHOLD or height >= BULKY_DIM_THRESHOLD or length >= BULKY_DIM_THRESHOLD
    )
    heavy = mass >= HEAVY_MASS_THRESHOLD

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"