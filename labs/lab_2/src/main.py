from typing import Annotated

import typer

from src.inference import recommend_pc

app = typer.Typer()


@app.command()
def main(
    usage: Annotated[
        str,
        typer.Argument(
            help="Сценарий использования: office, video_hd или video_4k.",
        ),
    ],
    budget: Annotated[
        int,
        typer.Argument(
            help="Максимальный бюджет в рублях.",
            min=1,
        ),
    ],
) -> None:
    """Подобрать компьютер по назначению и бюджету."""
    try:
        result = recommend_pc(usage, budget)
    except ValueError as exc:
        typer.echo(f"Ошибка: {exc}", err=True)
        raise typer.Exit(code=1) from exc

    if result is None:
        typer.echo("Подходящий компьютер не найден.")
        return

    pc, reason = result
    typer.echo(f"Рекомендуемый компьютер: {pc}")
    typer.echo(f"Обоснование: {reason}")


if __name__ == "__main__":
    app()
