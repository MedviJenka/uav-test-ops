def main() -> None:
    # Imported lazily so `import uav.<anything>` doesn't configure Logfire as a side effect.
    from uav.ops.logger import log

    log.fire("Hello from uav!")
