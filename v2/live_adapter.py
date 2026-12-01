"""Live adapter safety placeholder. No broker orders are sent from this module."""
class LiveAdapter:
    enabled = False

    async def submit_order(self, order):
        raise RuntimeError("Live execution disabled: no broker adapter implemented")
