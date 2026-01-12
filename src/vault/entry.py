from src.vault.handler import handle


def execute(actor, asset, cmd):
    """Entry point."""
    return handle(actor, asset, cmd)
