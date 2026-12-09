# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-adventure-plugin-cloak-of-darkness/main/icon.png' card_color='#5B1A3A' width='50' height='50' style='vertical-align:bottom'/> Cloak of Darkness

**The classic little adventure in an opera house – and the example to make your own from.** A voice
adventure for [ovos-skill-adventure](https://github.com/emkay-voice/ovos-skill-adventure). Made for
[Emkay](https://emkay.ai), works on any OpenVoiceOS.

[Cloak of Darkness](https://www.firthworks.com/roger/cloak/) by Roger Firth is the "hello world" of
interactive fiction: three rooms, a cloak, a hook and a message in the sawdust, written in nearly every
adventure system there is to show how it works. Here it is for the voice, with a picture of every room,
music from the jam band, hints, and in 14 languages.

## Play

Installing this adventure installs [ovos-skill-adventure](https://github.com/emkay-voice/ovos-skill-adventure) too, which plays it.

Install it next to `ovos-skill-adventure`, and say:

```
"play cloak of darkness"        "spil mørkets kappe"          (Danish)
```

*Look*, *go west*, *hang the cloak on the hook*, *read the message* … and *help* when you are stuck.

## Make your own from it

Every file is short enough to read in a few minutes – that is the point:

| File | What it is |
|---|---|
| `adventure.json` | the world: the rooms and their ways out, the things, the rules, the hints, the music |
| `locale/<lang>/adventure.json` | every word the player hears, and the names things are called by |
| `pictures/*.svg` | a picture per room (800 x 500) and per thing (100 x 100), drawn by `tools/draw.py` |
| `__init__.py` | `folder()`: where the files are |
| `pyproject.toml` | the entry point `ovos.adventure` that lets the adventure skill find it |
| `tests/` | checks that everything has its texts and pictures, and wins the game in every language |

Copy the repository, rename it (`ovos-adventure-plugin-<yours>`), and change the files. The format is in
the engine's [ADVENTURES.md](https://github.com/emkay-voice/ovos-skill-adventure/blob/main/ADVENTURES.md).
Things worth a look here: the cloak you carry from the start (`inventory`), and the bar that is dark
*while you wear the cloak* (`"dark": "has:cloak"`).

Rather snap it together? The same adventure is an example in [Emkay Blocks](https://blocks.emkay.ai)
(*Examples → Cloak of Darkness*).

## Languages

Catalan, Danish, Dutch, English, French, Galician, German, Italian, Norwegian (bokmål), Portuguese
(Brazil and Portugal), Spanish, Swedish and Basque. Everything except English and Danish is machine
translated and only loosely read through by a native Dane – corrections are very welcome. The tests win
the game in every language.

## Category

**Entertainment**

## Tags

#game #adventure #interactive-fiction #example #emkay

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.

After [Cloak of Darkness](https://www.firthworks.com/roger/cloak/) by Roger Firth, whose specification
is there for anyone to implement; the texts and pictures here are our own.
