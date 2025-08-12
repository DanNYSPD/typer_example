import typer
from rich import print
from rich.progress import track
import time
from rich.progress import Progress, SpinnerColumn, TextColumn
from typing_extensions import Annotated


def locate_planet(planet_name: str):
    print(f"Locating planet [bold]{planet_name}[/bold]")
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        progress.add_task(
            description=f"Locating planet [bold]{planet_name}[/bold]", total=None)
        time.sleep(3)
        print(f"planet {planet_name} located!")


def charge_energy():
    print("[bold red]Charging Death Star[/bold red]")
    total = 0
    for value in track(range(100), description="Charging Energy..."):
        time.sleep(0.01)
        total += 1
    print("Energy Charged!")


def shot():
    print("[bold red]Firing Death Star[/bold red]")
    time.sleep(2)
    print("[bold red]Planet Destroyed![/bold red]")


app = typer.Typer(help="Death Star Command Line Interface")


@app.command(help="Destroy a planet")
def destroy_planet(planet_name: Annotated[str, typer.Argument(
        help="Name of the planet to destroy")]):
    locate_planet(planet_name)
    charge_energy()
    shot()


@app.command(help="Activate self destruction sequence")
def self_destruct(seconds: Annotated[int, typer.Option(
        help="Seconds to wait before self destruction",
        min=0, max=60)] = 5):
    delete = typer.confirm(
        f"Are you sure you want to active self destruction in {seconds} seconds ?")
    if not delete:
        print("[green]Aborting.... Not exploting[/green]")
        raise typer.Abort()
    time.sleep(seconds)
    print("[bold red] Exploting it ! [/bold red]")


if __name__ == "__main__":
    app()
