# Gisteren gehoord

Een skill voor Claude die elke ochtend vertelt wat er gisteren in de Nederlandse talkshows en in
Nieuwsuur gezegd is, en er een podcast van een minuut of tien van maakt.

- **Briefing op jouw onderwerpen.** Je kiest wat je wilt volgen; de skill zet naast elkaar wat er aan
  welke tafel over gezegd is, met bij elke uitspraak een link naar het moment in de uitzending.
- **De momenten die je gezien moet hebben.** De botsing, de ontweken vraag, de zin die blijft hangen:
  waar het de volgende ochtend bij het koffiezetapparaat over gaat.
- **Een podcast in je eigen stem.** De hoogtepunten als geluidsfragment, aan elkaar gepraat door je
  eigen ElevenLabs-stem, met een muziekbedje eronder en bronvermelding per fragment.

Programma's: Eva, RENZE, Pauw & De Wit, Nieuwsuur, Sven op 1, Buitenhof en WNL op Zondag. Andere
programma's uit de bron kun je erbij zetten.

## Installeren

**Claude Code:** zet de map bij je skills.

```bash
git clone https://github.com/jeroenwollaars/gisteren-gehoord ~/.claude/skills/gisteren-gehoord
```

**Claude-app:** pak de map in als zip, noem het bestand `gisteren-gehoord.skill` en voeg het toe bij
je skills.

```bash
zip -r gisteren-gehoord.skill gisteren-gehoord -x '*/.git/*' '*/__pycache__/*'
```

Nodig: Python 3.9 of nieuwer. Voor de podcast ook `ffmpeg` (macOS: `brew install ffmpeg`) en een
sleutel van ElevenLabs of OpenAI.

## Gebruiken

Vraag het gewoon:

> Wat was er gisteren bij de talkshows?
>
> Maak mijn ochtendbriefing, met podcast.
>
> Wat zeiden ze bij Pauw & De Wit over ASML?

De eerste keer vraagt de skill welke onderwerpen je wilt volgen. Daarna onthoudt hij dat, in
`~/.config/gisteren-gehoord/voorkeuren.json`.

### De podcast instellen

De skill vraagt zelf om wat hij nodig heeft, maar dit is wat er gebeurt:

```bash
python3 scripts/maak_podcast.py sleutel     # vraagt om je ElevenLabs-sleutel en bewaart hem
python3 scripts/maak_podcast.py stemmen     # toont je stemmen; kies er een
python3 scripts/maak_podcast.py bedje       # laat één keer een muziekbedje maken
```

De sleutel typ je in je eigen terminal; hij komt niet in het gesprek met Claude terecht en staat
daarna alleen voor jou leesbaar in `~/.config/gisteren-gehoord/`. Zonder ElevenLabs kan het ook met
OpenAI (`--dienst openai`), dan zonder eigen stem.

## Goed om te weten

- **De transcripten zijn automatisch gemaakt.** Namen zijn soms verkeerd gespeld en de herkenning van
  wie er spreekt zit er geregeld naast. De briefing is bedoeld om te signaleren; luister een fragment
  na voordat je het aanhaalt.
- **De bron** is het openbare archief van [bubbel](https://bubbel.jeroenwollaars.nl). Het geluid van de
  fragmenten wordt opgehaald bij de omroepen zelf.
- **De fragmenten zijn van de omroepen.** De podcast is bedoeld om zelf te beluisteren. Wil je hem
  publiceren of doorsturen, dan moet je daar zelf de rechten voor regelen.
- **Je eigen stem.** Een stem klonen bij ElevenLabs mag alleen met je eigen stem of met toestemming van
  de eigenaar.
- **Kosten.** Een aflevering kost ruwweg 2.000 tekens ElevenLabs-tegoed. Het bedje maak je één keer.

## Wat erin zit

| Bestand | Wat het doet |
|---|---|
| `SKILL.md` | De werkwijze: lezen, kiezen, schrijven, monteren |
| `references/lezer.md` | De opdracht voor wie één uitzending leest en er een logboek van maakt |
| `scripts/gisteren.py` | Uitzendingen, transcripten, zoeken en de wrijvingszoeker |
| `scripts/maak_podcast.py` | Fragmenten knippen, stem, bedje, bronvermelding en montage |

Beide scripts gebruiken alleen de standaardbibliotheek van Python en kennen `--help`.

## Licentie

MIT, zie [LICENSE](LICENSE). Dat geldt voor de skill en de scripts, niet voor de fragmenten uit de
uitzendingen: die blijven van de omroepen.
