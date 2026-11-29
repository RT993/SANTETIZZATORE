# SANTETIZZATORE

A PyQt5 touchscreen app for daily Catholic devotion: the saint of the day, a voice prayer with a saint's reply, the daily Bible reading, Vatican news, and prayer reminders. It is designed for a Raspberry Pi kiosk, so it works offline except for the news feed and first-time model download.

The app lives in [`SANTETIZZATORE V2/`](./SANTETIZZATORE%20V2) and is the only maintained code in this repository.

## Screenshots

| Splash | Welcome |
|---|---|
| ![Splash](docs/screenshots/01-splash.png) | ![Welcome](docs/screenshots/02-welcome.png) |

| Main menu | Prega |
|---|---|
| ![Main menu](docs/screenshots/03-main-menu.png) | ![Prega](docs/screenshots/04-prega.png) |

| Santo del giorno | Letture bibliche |
|---|---|
| ![Santo del giorno](docs/screenshots/05-santo-del-giorno.png) | ![Letture bibliche](docs/screenshots/06-letture-bibliche.png) |

| Promemoria |
|---|
| ![Promemoria](docs/screenshots/07-promemoria.png) |

## Works on any screen

The layout adapts to the window: the menu and Prega reflow from three columns on wide screens to one column on a phone, text and titles scale with the window, and long screens scroll. The screenshots below show a phone-sized window next to the desktop layout.

| Phone (360×780) | |
|---|---|
| ![Phone menu](docs/screenshots/phone-menu.png) | ![Phone Prega](docs/screenshots/phone-prega.png) |

## Features

- **Santo del giorno**: the saint for today's date, with a portrait and short biography, from `saints.json`.
- **Prega**: tap *Prega* and speak your intention. The recording is transcribed on the device with [faster-whisper](https://github.com/SYSTRAN/faster-whisper), and the prayer is shown with your words. A saint's reply follows.
- **Letture bibliche**: the Bible reading of the day, from `bible_readings.json`.
- **Dal Vaticano**: the latest Vatican News headlines from the RSS feed.
- **Promemoria**: daily prayer reminders with an animated clock and on/off switches.

## Project structure

```
SANTETIZZATORE V2/
├── main.py                   # The app (PyQt5 GUI). Run this file.
├── saints.json               # Saints calendar: day -> name, feast, bio, portrait
├── bible_readings.json       # Daily Bible readings: day -> reference and text
├── scrape_saints.py          # Rebuilds saints.json and assets/saints/ from santiebeati.it
├── scrape_bible_readings.py  # Rebuilds bible_readings.json from chiesacattolica.it
├── generate_gifs.py          # Regenerates assets/loading_spinner.gif
├── requirements.txt
└── assets/
    ├── fonts/                # Bundled fonts (SIL Open Font License)
    ├── saints/               # Saint portraits used by saints.json
    ├── goback.jpg, santi.jpg # UI icon and fallback portrait
    └── loading_spinner.gif
```

## How to run

```sh
cd "SANTETIZZATORE V2"
python3 -m pip install -r requirements.txt
python3 main.py
```

The first time you use *Prega*, faster-whisper downloads its `base` speech model (about 150 MB) from the internet and caches it. After that, speech recognition works offline.

## Updating the data

```sh
cd "SANTETIZZATORE V2"
python3 scrape_saints.py            # refreshes saints.json and assets/saints/
python3 scrape_bible_readings.py    # refreshes bible_readings.json
```

Both scrapers need internet access. Commit the regenerated files when you are happy with them.

## Dependencies

See [`SANTETIZZATORE V2/requirements.txt`](./SANTETIZZATORE%20V2/requirements.txt): PyQt5 and PyQtWebEngine for the interface, feedparser and requests for the news and images, and faster-whisper for speech recognition.

## Fonts and images

The bundled fonts are used under the SIL Open Font License; their license texts are in the `assets/fonts/` folders.

## License

No license has been chosen yet.
