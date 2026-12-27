# Stand Log

A phone web app for logging night coyote calling stands.

- **Start a stand** grabs GPS, then you can drag the pin or tap the map to correct it.
- Weather fills in automatically from [Open-Meteo](https://open-meteo.com) (temperature, wind and direction, gusts, pressure and its 3 h / 12 h trend, cloud, snow on ground and new snow). If there's no signal, it fills in the next time the app is online.
- Saves the weather from 5 days before each stand to 24 hours after it: hourly temperature, pressure, wind and direction, gusts, cloud, humidity, rain and snow. Shows a 5-day summary (high/low, pressure change, precipitation, strongest gust) and a chart with the stand marked. The hours after a stand are re-fetched once they've actually happened, replacing the forecast.
- Moon phase, illumination, height and compass direction at the start and end of the stand, moonrise and moonset, time since sunset, and a 0 to 100 moonlight score (illumination x moon height x clear sky) are calculated on the phone.
- Tap in calls used, setup, coyotes (direction they came from, behavior, result), and other-hunter sign on public land.
- Flags how often you've hunted within half a mile in the last 30 days.
- Map view shows every stand, colored by result, plus your live location (blue dot) and Iowa DNR public hunting areas and IHAP walk-in areas (tap one for its name). Those boundaries are saved on the phone, refreshed monthly, and work without signal. Areas are colored by night rule, based on who manages the land: solid = state wildlife, forestry and IHAP areas (Iowa sets no hours for coyotes), dashed = county, Corps or parks-run land (check local hours), gray = state parks, preserves and federal refuges (closed at night). A "Night-friendly only" button on each map hides everything but the solid areas. When your stand pin lands inside one, the stand is marked public and the area name is saved.
- Satellite tiles you've viewed are cached for use without signal.
- **Plan tab:** make a plan for a night, drop stand, truck and note pins (press and hold a pin to move or delete it), and get:
  - a numbered route that automatically takes the shortest path from your truck through every stand (turns off if you reorder by hand), leg and total distances (straight line), and a Directions link to Apple or Google Maps for each pin;
  - for each stand: distance to the nearest planned stand and the nearest stand you've logged, whether it's on mapped public land, and an alert if you called within 1 mile in the last 14 days (both adjustable);
  - the local wind at each stand (forecast for the plan time, or right now), a shaded downwind zone on the map, and a wind filter: mark each stand's good winds and switch on "Wind-ready stands only" to drop bad-wind stands from the route;
  - a **Topo map** button (USGS topo maps with contour lines; also in the layer menu on every map);
  - a **Terrain wind** button: arrows for the estimated wind at ground level, worked out from the forecast and the shape of the land (see below);
  - the night's forecast, pressure trend, sunset, moon phase, moonrise and moonset;
  - "Start stand here" to begin logging at a planned stand.
- **How terrain wind is estimated:** one forecast wind for the area is run over elevation data ([Terrain Tiles on AWS](https://registry.opendata.aws/terrain-tiles/)) on the phone. The wind speeds up over ridges and bends around high ground so that air is conserved (the idea behind the Forest Service's WindNinja, much simplified), slows behind hills, and on clear, light-wind nights cold air drains downhill (a slope-flow formula after Mahrt 1982); on sunny days it drifts uphill. It does not know about trees, buildings, creek-bottom fog or swirling behind steep banks, and it has not been checked against measured wind. The strengths of the lee and low-ground slowdowns are judgment calls. Check with powder or a wind meter at the stand. The wind filter and downwind zones still use the plain forecast.
- Data lives on the phone (IndexedDB). Back up as JSON or export CSV from the Data tab.
- Optional sync: paste a fine-grained GitHub token (Contents: read and write, one private repository) in the Data tab and the app keeps `stand-log.json` in that repository up to date a few seconds after each change. Edits merge by stand (newest wins) and deletions carry over, so two phones can share one log. The token is stored only in the phone's browser storage and is only sent to api.github.com.

Add it to your home screen (Safari: Share > Add to Home Screen; Chrome: menu > Install app) so it runs full screen and the phone keeps its storage.
