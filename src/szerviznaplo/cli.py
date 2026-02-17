import click
from pathlib import Path
from .storage import JsonTarolo
from .models import Bejegyzes

tarolo = JsonTarolo(Path("data/naplo.json"))

@click.group()
def cli():
    pass

@cli.command()
@click.option("--rendszam", required=True)
@click.option("--datum", required=True)
@click.option("--km", required=True, type=int)
@click.option("--munka", required=True)
@click.option("--ar", required=True, type=int)
def add(rendszam: str, datum: str, km: int, munka: str, ar: int) -> None:
    bejegyzesek = tarolo.betolt()
    uj = Bejegyzes(rendszam, datum, km, munka, ar)
    bejegyzesek.append(uj)
    tarolo.ment(bejegyzesek)
    click.echo(f"Mentve ide: {tarolo.fajl.resolve()}")


@cli.command(name="list")
def listaz():
    bejegyzesek = tarolo.betolt()
    for bejegyzes in bejegyzesek:
        click.echo(f"{bejegyzes}")

@cli.command()
@click.option("--rendszam", required=True)
def search(rendszam: str):
    bejegyzesek = tarolo.betolt()
    for bejegyzes in bejegyzesek:
        if bejegyzes.rendszam == rendszam:
            click.echo(f"{bejegyzes}")
        else:
            click.echo(f"Nincs talalat!")

if __name__ == "__main__":
    cli()