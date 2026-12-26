#!/usr/bin/env python3
"""dewpnt: dew point from air temperature and relative humidity."""
import sys
from math import log


def calc(temp_c, humidity_percent):
    """dewpnt takes temp_c, humidity_percent."""
    return round(243.12*(log(humidity_percent/100)+17.62*temp_c/(243.12+temp_c))/(17.62-(log(humidity_percent/100)+17.62*temp_c/(243.12+temp_c))), 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: dewpnt.py temp_c humidity_percent")
    dewpnt_in = [float(x) for x in sys.argv[1:]]
    print(calc(*dewpnt_in), "degrees C dew point")
