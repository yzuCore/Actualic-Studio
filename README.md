# Actualic Studio

Eight rooms of tools for running and understanding [Actualic](https://github.com/yzuCore/Actualic-Bot), in one terminal app: Laboratory, Atlas, Blueprint, Archive, Frequencies, Composer, Timeline and Museum. Studio only reads. It never changes your bot, its database or your server.

## Open it

1. Install Python 3.14, then run `python -m pip install -r requirements.txt`.
2. On Windows, double-click **Open Studio.bat**. On Linux or macOS, run `sh open-studio.sh`.

Studio shows live data only. Until it's connected to a bot, rooms are empty and say what they need. To look around on made-up data first, add `--sample`.

## Use your own bot

~~~sh
python actualic_studio.py --bot-folder /path/to/Actualic-Bot
~~~

Studio remembers the folder. An `Actualic-Bot` folder beside this one is found by itself. Press `s` in Studio to set your Last.fm username, your bot's `.env` file and where its database and music node are.

[The full guide](ecosystem/README.md) covers each room, its keys and where live data comes from. It's written for the copy inside the bot, so use `python actualic_studio.py` where it says `python -m ecosystem`.

## Changing Studio

Studio is developed in the main Actualic repository. `tools/update_from_actualic.py` copies its files here, along with the few bot files it runs. Check a change with `python -m unittest test_studio`.

The [Actualic licence](LICENSE.md) applies.
