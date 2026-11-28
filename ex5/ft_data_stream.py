#!python3
import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    names: list[str] = [
            "Thorin", "Balin", "Dwalin",
            "Fili", "Kili", "Oin", "Víli", "Thrainor",
            "Gloin", "Dori", "Nori", "Ori",  "Kazad",
            "Bifur", "Bofur", "Bombur", "Dain", "Rurik",
            "Thrain", "Thror", "Durin", "Fundin", "Thráin",
            "Nain", "Dís", "Gimli", "Telchar", "Azaghal",
            "Narvi", "Flói", "Frár", "Lóni", "Náli",
            "Yarvi", "Borin", "Darin", "Grorin", "Bromdar",
            "Bardin", "Gundar", "Khurin", "Durgin",
            "Fundar", "Gróin", "Nár", "Frerin", "Khardin",
            "Mundar", "Thrákur", "Tharkun",
        ]
    actions: list[str] = [
            "correr", "martelar", "minerar", "beber pinga",
            "rir alto", "forjar armas", "escavar túneis",
            "brandir o machado", "bater com o martelo", "polir ouro",
            "lapidar gemas", "fundir metal", "cantar canções antigas",
            "contar histórias", "desafiar um elfo", "comer carne assada",
            "devorar pão", "roubar uma cerveja", "arrotar na taverna",
            "dormir sobre ouro", "guardar tesouros", "proteger Erebor",
            "explorar cavernas",
            "enfrentar um troll",
            "lutar contra orcs",
            "afiar o machado",
            "reparar armaduras",
            "fabricar anéis",
            "carregar minério",
            "empurrar carrinhos",
            "dinamitar rochas",
            "procurar mithril",
            "negociar joias",
            "regatear preços",
            "apostar moedas",
            "jogar dados",
            "dançar na taverna",
            "tocar tambor",
            "cantar fora do tom",
            "roncar como um dragão",
            "reclamar dos elfos",
            "insultar um orc",
            "desafiar o rei",
            "esconder uma cerveja",
            "disputar queda de braço",
            "fazer flexões",
            "exibir a barba",
            "pentear a barba",
            "tropeçar numa bigorna",
            "dormir durante a reunião",
        ]
    while True:
        hero: tuple[str, str] = (random.choice(names), random.choice(actions))
        yield hero


def consume_event(events: list[tuple[str, str]]
                  ) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        indx = random.randrange(len(events))
        yield events.pop(indx)


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===\n")
    i = 0
    gen = gen_event()
    while i < 1000:
        name, action = next(gen)
        print(f"Event {i}: {name} did action {action}")
        i += 1
    i = 0
    coalision: list[tuple[str, str]] = []
    while i < 10:
        name, action = next(gen)
        coalision.append((name, action))
        i += 1
    print(f"\nBuilt list of 10 events: {coalision}\n")

    for dwarfs in consume_event(coalision):
        print(f"Got event from list: {dwarfs}")
        print(f"Remains in list: {coalision}")
