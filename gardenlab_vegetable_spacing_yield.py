"""GardenLab Vegetable Spacing & Yield - how many plants, how much harvest."""
import math
from dataclasses import dataclass

@dataclass
class Vegetable:
    name: str
    spacing_cm: int          # in-row spacing
    row_spacing_cm: int
    yield_kg_per_plant: float
    seeds_per_plant: int = 1

VEGETABLES = {
    "tomato": Vegetable("Tomato", 60, 90, 4.5),
    "cabbage": Vegetable("Cabbage", 45, 60, 1.8),
    "carrot": Vegetable("Carrot", 5, 25, 0.08, seeds_per_plant=2),
    "lettuce": Vegetable("Lettuce", 25, 30, 0.35),
    "beans": Vegetable("Beans", 15, 45, 0.6),
    "onion": Vegetable("Onion", 10, 25, 0.15),
    "chilli": Vegetable("Chilli", 45, 60, 1.2),
    "spinach": Vegetable("Spinach", 15, 30, 0.25),
}

def plants_in_bed(veg: Vegetable, length_m: float, width_m: float) -> int:
    """Grid layout with half-spacing margin at bed edges."""
    cols = int((length_m * 100) // veg.spacing_cm)
    rows = int((width_m * 100) // veg.row_spacing_cm)
    return max(0, cols * rows)

def square_foot_density(veg: Vegetable) -> int:
    """Plants per 30x30 cm square (square-foot gardening)."""
    per_side = max(1, 30 // veg.spacing_cm)
    return per_side * per_side

def expected_yield_kg(veg: Vegetable, plants: int, success_rate: float = 0.85) -> float:
    return round(plants * veg.yield_kg_per_plant * success_rate, 2)

def seeds_to_buy(veg: Vegetable, plants: int, germination: float = 0.8) -> int:
    return math.ceil(plants * veg.seeds_per_plant / germination)

def bed_plan(crop: str, length_m: float, width_m: float) -> dict:
    veg = VEGETABLES[crop]
    plants = plants_in_bed(veg, length_m, width_m)
    return {
        "crop": veg.name, "plants": plants,
        "per_square_foot": square_foot_density(veg),
        "yield_kg": expected_yield_kg(veg, plants),
        "seeds": seeds_to_buy(veg, plants),
        "area_m2": round(length_m * width_m, 2),
    }

def compare_beds(crops: list[str], length_m: float, width_m: float) -> list[dict]:
    return sorted((bed_plan(c, length_m, width_m) for c in crops),
                  key=lambda d: d["yield_kg"], reverse=True)

def interplanting_pairs() -> list[tuple[str, str, str]]:
    """Classic companion pairs that share a bed efficiently."""
    return [
        ("carrot", "onion", "Onion scent deters carrot fly"),
        ("lettuce", "beans", "Lettuce shades soil under beans"),
        ("spinach", "cabbage", "Fast spinach harvests before cabbage spreads"),
        ("tomato", "lettuce", "Lettuce uses space while tomato is small"),
    ]

def yield_per_m2(crop: str) -> float:
    """Yield density, useful for ranking crops in small gardens."""
    veg = VEGETABLES[crop]
    plants_per_m2 = 10000 / (veg.spacing_cm * veg.row_spacing_cm)
    return round(plants_per_m2 * veg.yield_kg_per_plant * 0.85, 2)

def rank_by_density() -> list[tuple[str, float]]:
    return sorted(((c, yield_per_m2(c)) for c in VEGETABLES),
                  key=lambda x: x[1], reverse=True)

def main() -> None:
    length, width = 3.0, 1.2
    print(f"Bed {length} x {width} m ({length*width:.1f} m2) options:\n" + "-" * 66)
    print(f"{'Crop':10s} {'Plants':>6s} {'/sq ft':>6s} {'Yield kg':>9s} {'Seeds':>6s}")
    for row in compare_beds(list(VEGETABLES), length, width):
        print(f"{row['crop']:10s} {row['plants']:6d} {row['per_square_foot']:6d}"
              f" {row['yield_kg']:9.2f} {row['seeds']:6d}")
    print("\nNote: yield assumes 85% plant success and average variety performance.")
    print("Intensive spacing needs richer soil and reliable watering.")

if __name__ == "__main__":
    main()
