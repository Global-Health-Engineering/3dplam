# Material testing

Tests of how five printing filaments hold up to heat, light, outdoor
exposure and repeated disinfection: polylactic acid (PLA), polyethylene
terephthalate glycol (PETG), recycled PET (rPET), acrylonitrile butadiene
styrene (ABS) and acrylonitrile styrene acrylate (ASA).

| File | Test |
| ---- | ---- |
| `heat-resistance-testing.csv` | 2 h at 80 °C |
| `uv-resistance-testing.csv` | 48 h under 405 nm light |
| `overall-environmental-resistance-structural-testing.csv` | 14 days outdoors: inspection results |
| `overall-environmental-resistance-weather-data.csv` | 14 days outdoors: daily weather |
| `mechanical-fatigue-testing-funnel-syringe.csv` | 25 disinfection cycles of the funnel; 72 uses of the syringe |

All files are semicolon-delimited, UTF-8 with a byte order mark, and are
kept as recorded. The tidy versions are in [`../../derived/`](../../derived/).

## Heat resistance

The test simulates a full day in the sun. The base, funnel and filter
support of design version 4 (3DPLAM_V4) were printed in each filament,
together with test prints of three key features: the bottom brim of the
funnel, the top connection of the base and the water channel of the base.
The parts were held at 80 °C in an oven for 2 h. They were then inspected
for deformation, softening and changes in dimensions, and assembled with
unheated parts to check that they still fitted.

## UV resistance

The test checks how the filaments withstand several days of sunlight.
Only funnels were tested, because the light chamber was small. The funnels
were printed in white filament so that discolouration would be easy to
see, and each had a strip of tape as an unexposed reference. They were
exposed upside down to 405 nm light for 48 h in a Formlabs Form Cure unit
and then inspected for structural and visual changes. The colour under the
tape could not be told apart from the exposed surface, so the funnels were
compared with an unexposed base of the same filament instead.

## Overall environmental resistance

Assembled manifolds in all five filaments were fixed to a wooden board and
left fully exposed outdoors for 14 days, from 2 to 15 May 2026, at a raised
location chosen for maximum sun. They were then inspected for structural
damage and visual changes.

The weather file is a transposed table with one column per day.

- **Bergdietikon** (MeteoSwiss local data): weather condition, maximum and
  minimum temperature, sunshine duration, rainfall duration, daily
  rainfall and weather warnings. Sunshine was reported in minutes per hour
  and summed to hours per day.
- **MeteoSwiss station Affoltern (REH)**: daily mean global solar
  irradiance and relative humidity.
- Weather conditions use the labels of the
  [MeteoSwiss weather symbols](https://www.meteoswiss.admin.ch/weather/weather-and-climate-from-a-to-z/weather-symbols.html).

## Mechanical fatigue

The test checks whether printed funnels survive the disinfection needed to
reuse them. One funnel per filament was wiped with a 70 % alcohol wipe and
left to air-dry, for 25 cycles. Separately, one new 100 mL plastic syringe
was used for all 72 filtrations of the *E. coli* comparison and then
checked for damage to the barrel and tip and for leaks.
