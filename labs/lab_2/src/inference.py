from src.catalog import PCS
from src.knowledge_base import RULES


def recommend_pc(usage: str, budget: int) -> list | None:
    rule = next(
        (rule for rule in RULES if rule["if"]["usage"] == usage),
        None,
    )
    if not rule:
        raise ValueError(f"Unkown scenario: {usage}")

    requirements = rule["then"]

    suitable_pcs = [
        pc
        for pc in PCS
        if pc["ram_gb"] >= requirements["min_ram_gb"]
        and pc["vram_gb"] >= requirements["min_vram_gb"]
        and pc["price_rub"] <= budget
    ]

    if not suitable_pcs:
        return None

    cheapest_pc = min(suitable_pcs, key=lambda pc: pc["price_rub"])
    return cheapest_pc, rule["reason"]
