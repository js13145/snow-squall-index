# snow-squall-index


Our index is intended for drivers, trucking and freight companies, state DOTs, and emergency managers need a snow squall index, along with forecasters issuing Snow Squall Warnings. Squalls are brief (often under an hour) and localized, so they are easy to miss in a standard snowfall forecast. They matter most along high-speed corridors like I-80 and I-99 near State College, where a sudden drop to near-zero visibility can cause multi-vehicle pileups.

The main harms are whiteout visibility, rapid temperature drops, strong gusty winds, and flash freezing of wet roads, which together create very sudden, dangerous driving conditions. Even light accumulations can be hazardous because of how quickly conditions change. The benefits are minor: squalls usually clear fast and add small amounts of snowpack and moisture. The index is mainly a hazard tool.

A high score means the model sees the ingredients for an intense squall coming together: low-level instability, enough low-level moisture, strong winds, and typically a sharp cold front passing through. That means a greater chance of sudden, severe visibility drops. A low score means those ingredients are weak or missing, so squalls are unlikely, though it does not guarantee safe travel since ordinary snow or ice can still cause problems. Our event date is January 29, 2025, in State College, PA. We chose the HRRR because it runs hourly at roughly 3 km resolution, which is fine enough to resolve narrow squall lines that coarser models smooth out. We initialized the run a few hours before the squall (the day before at 0z) so the model had little time to drift from reality while still giving a useful lead time. Shorter-lead HRRR forecasts are generally more accurate for fast-moving convective features like this.

Uncertainties: Even at 3 km, the HRRR can misplace the squall by tens of miles, shift its timing by an hour or more, or misjudge its intensity. Squalls are narrow, so small errors in where the front sets up can mean a “hit” or “miss” for a specific town. The index is also a proxy built from model fields, not a direct measure of visibility, and it can’t account for local effects like terrain, road conditions, or traffic. Finally, a single model run doesn’t capture forecast spread, so verifying against radar, surface observations, and NWS warnings from the event is important.

Our variables: visibility, precip rate, temperature, wind gusts, u and v wind, CAPE, total cloud cover, total wind speed.

Formula: The index taking those aforementioned variables into account, and makes temperature contribute 30%, precipitation contribute 20%, CAPE contribute 5%, wind gusts contribute 10%, visibility contribute 20%, cloud cover contribute 5%, and wind speed contribute 5% to calculate the final index.

Team: Josh Cooper, Molly Godfried, Jake Soldani
