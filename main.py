import tcod


def main() -> None:
    tileset = tcod.tileset.load_tilesheet(
        "Taffer_20x20.png", 16, 16, tcod.tileset.CHARMAP_CP437
    )
    tcod.tileset.procedural_block_elements(tileset=tileset)
    console = tcod.console.Console(80, 50, order="F")

    with tcod.context.new(console=console, tileset=tileset, title="Unassuming") as context:
        while True:  # Main loop
            for event in tcod.event.wait():  # Event loop, blocks until pending events exist
                match event:
                    case tcod.event.Quit():
                        raise SystemExit
                    case tcod.event.KeyDown(sym=tcod.event.KeySym.ESCAPE):
                        raise SystemExit

            console.clear()
            console.print(
                0,
                0,
                width=80,
                height=1,
                text="Hello World",
                alignment=tcod.constants.CENTER
            )
            context.present(console)  # Render the console to the window and show it


if __name__ == "__main__":
    main()
