# Snow Squall Index — Meteo 473

> Replace every bracketed placeholder before submitting. This file is a TEMPLATE; rename to `README.md` in your repository.

## Group 4

| Group member | Role and specific contributions |
|---|---|
| Jake |  Put together the map code and PNG files. Helped with debugging and troubleshooting earlier steps, including fixing typos and issues with NetCDF files, retrieved the high and low cases from MS1, and wrote the explanations for the weights. |
| Molly | Combined the weighted contributions and previously written code into the final index, and participated in testing the high, moderate, and low cases. |
| Josh |  Helped combine the weighted contributions and code to create the index, completed Step 4 by collecting two new datasets that would be used later, and researched an existing snow squall parameter to help adjust the variables and improve the index. |


## Purpose and audience

Our Snow Squall Index is designed for drivers, trucking and freight companies, state Departments of Transportation (DOTs), emergency managers, and forecasters issuing Snow Squall Warnings. Snow squalls are brief, localized bursts of intense snowfall that often last less than an hour. Because they develop and move quickly, they can be difficult to capture in standard snowfall forecasts. They are especially dangerous along high-speed roadways, such as I-80 and I-99 near State College, Pennsylvania, where sudden drops to near-zero visibility can lead to dangerous driving conditions and multi-vehicle accidents.

The primary hazards associated with snow squalls include whiteout visibility, rapid temperature drops, strong wind gusts, and flash freezing of wet road surfaces. These conditions can develop within minutes, leaving drivers with little time to react. Even relatively light snow accumulations can create dangerous situations because of how quickly visibility and road conditions deteriorate. Although snow squalls may contribute small amounts of additional snowpack and moisture, their primary significance is the short-term threat they pose to public safety and transportation.

The purpose of our index is to identify atmospheric conditions that favor the development of intense snow squalls and communicate the potential severity of these events through a numerical score. A high score indicates that several important ingredients for a snow squall are coming together, including atmospheric instability, sufficient moisture and precipitation, strong winds, and potentially a passing cold front. These conditions suggest an increased potential for sudden and significant visibility reductions. A low score indicates that fewer of these ingredients are present, suggesting a lower potential for intense snow squall conditions. However, a low score does not guarantee safe travel, as ordinary snowfall, ice, and other winter weather hazards may still create dangerous road conditions.

Transportation agencies and emergency managers can use the index to identify periods of elevated snow squall risk, prepare road treatment strategies, and communicate potential hazards to the public. Forecasters can also use it as an additional tool when evaluating atmospheric conditions and determining whether a Snow Squall Warning may be necessary. The index is intended to supplement existing forecasting tools and observations rather than replace official warnings or forecaster judgment.

## Method

- **Model / dataset:** HRRR 00z January 28, 2025
- **Variables and units:** Visibility (m), Precip Rate (kg/m^2 * s), Temperature (F), Wind Gust (m/s), CAPE (J/Kg), Total Cloud Cover (%), Wind Speed (m/s), Dew Point (F)
- **Index function:**: In Milestone 2, cell 7, our group created the snow squall index by first establishing ranges for each meteorological variable, including the values that would receive a contribution of 1 or 0. We then assigned custom weights to each variable based on its importance and developed contributions for each one. After completing the individual code, we worked together in class to combine the contributions and weights into one index. We evaluated the index by running simple checks using our high, moderate, and low cases to see how well it performed under different conditions. We also researched an existing snow squall parameter to help adjust our variables and make our index as accurate as possible. 
- **Scale interpretation:** High values mean snow squalls have a higher chance of occuring there, low values mean they have a low chance of occuring there.
- **Limitations:** Because the formula is a weighted average, other weather events, such as steady snowstorms or lake-effect snow, could produce high scores even if a snow squall does not occur. Fog or blowing snow could also reduce visibility and raise the index. The model does not directly account for precipitation type, so cold temperatures alone do not guarantee that snow is falling. Some variables also overlap, which means their combined influence may be greater than their assigned weights suggest. Snow squalls are narrow and short-lived, and forecast models may place them in the wrong location or at the wrong time. 

## Results

For our high-end case, we selected a snow squall event from 2015. This case represented the type of weather conditions our index was designed to identify, including the combination of cold temperatures, precipitation, reduced visibility, and strong winds associated with snow squalls. For our low-end case, we selected a random day from October when there had been no rain for three weeks and no snow squalls occurred. Despite the lack of a snow squall, our index still produced a score of approximately 50 because temperatures were close to freezing. This showed us that our index can sometimes produce moderate threat values even when an actual snow squall is not occurring. In particular, it showed that our temperature contribution has a strong influence on the final score. We also recognized that our relatively high visibility weighting could lead to false alarms in situations with heavy fog. Comparing these two cases helped us evaluate how our index responds to different weather conditions and identify areas where we could improve our thresholds and weights. Images are historical.

## How to reproduce

1. Set up Python 3.13.11 and Conda 26.3.2.
2. Obtain the HRRR from Herbie at 2025-01-29 18Z. Obtain the temperature, dew point, precip rate, CAPE, wind gusts, visibility, cloud cover, and wind speed, and save to `data/` locally. **Do not upload large GRIB/NetCDF data.** 
3. Run the python script to create local data outputs.
4. Run the python script to create images for all forecast lead times.
5. Place images at `website/images/` and open `website/index.html` in a browser.

## Repository organization

| Path | Purpose |
|---|---|
| `website/` | HTML / CSS / JavaScript and final displayed PNGs |
| `scripts/` | Code for calculating the index and exporting plots |
| `notebooks/` | Explanatory and evaluation notebooks |
| `docs/` | Methods, evaluation, accessibility and disclosures |
| `data/` | Local model files only; ignored by GitHub |

## Collaboration and AI use

- See `AI_DISCLOSURE_AND_CONTRIBUTIONS.md` for individual responsibilities, examples of tests performed, and use of AI tools.
- Each member contributed through their own GitHub account using the repository web interface. [https://github.com/js13145/snow-squall-index/commits/main/]

## Site / code links

- Website: [https://www.meteo.psu.edu/meteo473/fa26/group4/]
- GitHub repository: [https://github.com/js13145/snow-squall-index/]

## License

MIT License

Copyright (c) 2026 Jake, Molly, Josh

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
