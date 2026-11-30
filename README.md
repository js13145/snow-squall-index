# snow-squall-index


Our Snow Squall Index is designed for drivers, trucking and freight companies, state Departments of Transportation (DOTs), emergency managers, and forecasters issuing Snow Squall Warnings. Snow squalls are brief, localized bursts of intense snowfall that often last less than an hour. Because they develop and move quickly, they can be difficult to capture in standard snowfall forecasts. They are especially dangerous along high-speed roadways, such as I-80 and I-99 near State College, Pennsylvania, where sudden drops to near-zero visibility can lead to dangerous driving conditions and multi-vehicle accidents.

The primary hazards associated with snow squalls include whiteout visibility, rapid temperature drops, strong wind gusts, and flash freezing of wet road surfaces. These conditions can develop within minutes, leaving drivers with little time to react. Even relatively light snow accumulations can create dangerous situations because of how quickly visibility and road conditions deteriorate. Although snow squalls may contribute small amounts of additional snowpack and moisture, their primary significance is the short-term threat they pose to public safety and transportation.

The purpose of our index is to identify atmospheric conditions that favor the development of intense snow squalls and communicate the potential severity of these events through a numerical score. A high score indicates that several important ingredients for a snow squall are coming together, including atmospheric instability, sufficient moisture and precipitation, strong winds, and potentially a passing cold front. These conditions suggest an increased potential for sudden and significant visibility reductions. A low score indicates that fewer of these ingredients are present, suggesting a lower potential for intense snow squall conditions. However, a low score does not guarantee safe travel, as ordinary snowfall, ice, and other winter weather hazards may still create dangerous road conditions.

Transportation agencies and emergency managers can use the index to identify periods of elevated snow squall risk, prepare road treatment strategies, and communicate potential hazards to the public. Forecasters can also use it as an additional tool when evaluating atmospheric conditions and determining whether a Snow Squall Warning may be necessary. The index is intended to supplement existing forecasting tools and observations rather than replace official warnings or forecaster judgment.

Our index uses the High-Resolution Rapid Refresh (HRRR) model to obtain the meteorological variables needed for the calculation. We selected the HRRR because it runs hourly at approximately 3-kilometer horizontal resolution. This relatively high resolution makes it useful for representing narrow, fast-moving snow squall lines that may be smoothed out or poorly represented by coarser-resolution models.

Our case study focuses on the snow squall event that occurred on January 29, 2025, in State College, Pennsylvania. We selected an HRRR initialization from 00Z on January 28, the day before the event, to provide forecast lead time while limiting the amount of time available for model errors to grow. Shorter-lead HRRR forecasts can generally provide better representation of rapidly changing features, such as convective snow squalls.

The index incorporates the following meteorological variables:

Visibility: One of the most important indicators of snow squall impacts. Rapidly decreasing visibility can create whiteout conditions and significantly increase the risk of vehicle accidents. Lower visibility values correspond to greater potential hazards.
Precipitation Rate: Represents the intensity of falling precipitation. Higher precipitation rates can contribute to rapid visibility reductions, especially when combined with strong winds.
Temperature: Helps identify cold air and the potential for flash freezing on road surfaces. Rapid temperature decreases associated with passing cold fronts can create hazardous driving conditions.
Wind Gusts: Strong wind gusts can blow falling and accumulated snow, further reducing visibility and contributing to dangerous driving conditions.
U and V Wind Components: Represent the horizontal wind components and provide information about wind direction and movement. These components can also be used to calculate total wind speed.
CAPE (Convective Available Potential Energy): Represents atmospheric instability and helps identify whether the atmosphere has the potential to support stronger convective snow showers or squalls.
Total Cloud Cover: Provides additional information about cloud development and atmospheric conditions associated with precipitation.
Total Wind Speed: Represents the overall strength of the wind environment, which can influence snow movement, visibility, and the intensity of squall conditions.
Dew Point: Represents the amount of moisture in the atmosphere. It helps identify whether sufficient low-level moisture is available to support precipitation and snow squall development.

Our Snow Squall Index combines multiple meteorological variables into one numerical value. Each variable is assigned a percentage weight based on its expected importance in identifying snow squall conditions and their potential impacts.

Our weighting scheme is:

Meteorological Variable	Weight
Temperature	30%
Precipitation Rate	20%
Visibility	20%
Wind Gusts	10%
CAPE	5%
Total Cloud Cover	5%
Total Wind Speed	5%
Dew Point	5%
Total	100%

Each variable contributes to the final index according to its assigned weight. Temperature receives the largest weighting at 30%, while precipitation rate and visibility each contribute 20%. Wind gusts contribute 10%, and CAPE, total cloud cover, total wind speed, and dew point each contribute 5%.

Dew point is included because it provides information about the amount of moisture in the atmosphere. A higher dew point generally indicates greater atmospheric moisture, which can help support precipitation development when combined with favorable atmospheric conditions.

Before combining the variables, their values must be placed on a comparable scale so that differences in their original units do not distort the calculation. The direction of each variable must also be considered. For example, lower visibility indicates greater potential danger, while higher precipitation rates and stronger wind gusts generally indicate more hazardous conditions.

The weighted variables are then combined to produce the final Snow Squall Index score. A higher score represents a greater combination of atmospheric conditions favorable for intense snow squalls, while a lower score represents a weaker combination of those conditions

Together, these variables represent several important ingredients associated with snow squall development and impacts. Combining them allows the index to evaluate multiple atmospheric conditions rather than relying on a single variable.

To calculate and use the Snow Squall Index, the following steps are followed:

Select the event and forecast period: Identify the geographic area and time period being evaluated. For our case study, this is the January 29, 2025, snow squall event near State College, Pennsylvania.
Obtain HRRR model data: Retrieve the appropriate HRRR forecast initialized at the selected model run time. Identify the forecast hours that cover the period of interest.
Extract meteorological variables: Obtain the required model fields, including visibility, precipitation rate, temperature, wind gusts, U and V wind components, CAPE, total cloud cover, and total wind speed.
Prepare the variables: Ensure the variables have consistent units and are converted to a comparable scale using the selected normalization method. Account for whether higher or lower values represent more hazardous conditions.
Apply the variable weightings: Multiply each normalized variable by its assigned percentage contribution to the overall index.
Calculate the final index: Combine the weighted variables to generate one numerical Snow Squall Index score for each forecast time and location.
Interpret the score: Use the resulting score to identify periods of lower or higher potential snow squall risk based on the established index thresholds.
Verify the results: Compare the index output with radar imagery, surface observations, and National Weather Service Snow Squall Warnings to evaluate how well the index represented the actual event.
Following these steps allows the index to be applied to other forecast periods and locations, provided the required HRRR data are available and the same calculation method is used.

Although the HRRR provides relatively high-resolution forecasts, there are several limitations and uncertainties associated with our Snow Squall Index.

Even at approximately 3-kilometer resolution, the HRRR can misplace a snow squall by tens of miles, shift its timing by an hour or more, or misrepresent its intensity. Snow squalls are often narrow and fast-moving, meaning relatively small errors in the location or timing of a frontal boundary can result in a forecast accurately representing one location while missing another nearby location entirely.

Another limitation is that the index uses model-derived atmospheric variables as indicators of snow squall potential rather than directly measuring the impacts experienced at the surface. Although variables such as visibility, precipitation rate, temperature, and wind provide useful information, the index cannot fully account for local terrain, road surface conditions, traffic volume, or differences in how individual roadways respond to changing weather conditions.

The index also relies on assigned variable weightings. These percentages represent our estimates of the relative importance of each variable, but they may not perfectly represent every snow squall event. Different events can develop under different atmospheric conditions, and the importance of individual variables may change depending on the environment.

Additionally, our case study focuses on one snow squall event near State College, Pennsylvania, on January 29, 2025. The index may perform differently in other geographic regions or under different atmospheric conditions. Testing additional snow squall events would help determine whether the weighting scheme and overall calculation are appropriate across a wider range of situations.

Finally, using a single HRRR model run does not capture the full range of possible forecast outcomes. Comparing multiple forecast runs and verifying the index against radar imagery, surface observations, and official National Weather Service warnings is important when evaluating its accuracy and reliability.

Despite these limitations, the index provides a useful way to combine several important meteorological variables into one tool for identifying potentially dangerous snow squall conditions.

Team: Josh Cooper, Molly Godfried, Jake Soldani
