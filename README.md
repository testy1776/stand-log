# Stand Log

A phone web app for logging night coyote calling stands.

- **Start a stand** grabs GPS, then you can drag the pin or tap the map to correct it.
- Weather fills in automatically from [Open-Meteo](https://open-meteo.com) (temperature, wind and direction, gusts, pressure and its 3 h / 12 h trend, cloud, snow on ground and new snow). If there's no signal, it fills in the next time the app is online.
- Moon phase, illumination, moon up or down, and time since sunset are calculated on the phone.
- Tap in calls used, setup, coyotes (direction they came from, behavior, result), and other-hunter sign on public land.
- Flags how often you've hunted within half a mile in the last 30 days.
- Map view shows every stand, colored by result. Satellite tiles you've viewed are cached for use without signal.
- Data stays on the phone (IndexedDB). Back up as JSON or export CSV from the Data tab.

Add it to your home screen (Safari: Share > Add to Home Screen; Chrome: menu > Install app) so it runs full screen and the phone keeps its storage.
