# dewpnt

Clock page CLK2612262230A, published 2026-12-26 22:30 UTC.

A cold drink sweats whenever the glass falls below this number.

Need the dew point from air temperature and relative humidity? `dewpnt.py` does that sum using nothing beyond a stock Python 3.

## Import it

Inside a program, `dewpnt.calc` hands back a value without the label:

```python
>>> from dewpnt import calc
>>> calc(21.0, 30.0)
2.7
```

## Source

The listing for `dewpnt.py` in full:

```python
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
```
## Worked values

Each cell of the last column was computed by `dewpnt`.

| temp_c | humidity_percent | dewpnt says |
|---|---|---|
| 0 | 30 | -15.5 degrees C dew point |
| 0 | 45 | -10.5 degrees C dew point |
| 0 | 60 | -6.8 degrees C dew point |
| 0 | 75 | -3.9 degrees C dew point |
| 0 | 90 | -1.4 degrees C dew point |
| 8 | 30 | -8.6 degrees C dew point |
| 8 | 45 | -3.2 degrees C dew point |
| 8 | 60 | 0.7 degrees C dew point |
| 8 | 75 | 3.8 degrees C dew point |
| 8 | 90 | 6.5 degrees C dew point |
| 15 | 30 | -2.5 degrees C dew point |
| 15 | 45 | 3.2 degrees C dew point |
| 15 | 60 | 7.3 degrees C dew point |
| 15 | 75 | 10.6 degrees C dew point |
| 15 | 90 | 13.4 degrees C dew point |
| 21 | 30 | 2.7 degrees C dew point |
| 21 | 45 | 8.6 degrees C dew point |
| 21 | 60 | 12.9 degrees C dew point |
| 21 | 75 | 16.4 degrees C dew point |
| 21 | 90 | 19.3 degrees C dew point |
| 28 | 30 | 8.8 degrees C dew point |
| 28 | 45 | 15.0 degrees C dew point |
| 28 | 60 | 19.5 degrees C dew point |
| 28 | 75 | 23.2 degrees C dew point |
| 28 | 90 | 26.2 degrees C dew point |
| 35 | 30 | 14.8 degrees C dew point |
| 35 | 45 | 21.3 degrees C dew point |
| 35 | 60 | 26.1 degrees C dew point |
| 35 | 75 | 29.9 degrees C dew point |
| 35 | 90 | 33.1 degrees C dew point |

## Terminal session

Calls to `dewpnt` with the replies underneath each.

```console
$ python3 dewpnt.py 0 30
-15.5 degrees C dew point
$ python3 dewpnt.py 0 45
-10.5 degrees C dew point
$ python3 dewpnt.py 0 60
-6.8 degrees C dew point
$ python3 dewpnt.py 0 75
-3.9 degrees C dew point
$ python3 dewpnt.py 0 90
-1.4 degrees C dew point
$ python3 dewpnt.py 8 30
-8.6 degrees C dew point
$ python3 dewpnt.py 8 45
-3.2 degrees C dew point
$ python3 dewpnt.py 8 60
0.7 degrees C dew point
$ python3 dewpnt.py 8 75
3.8 degrees C dew point
$ python3 dewpnt.py 8 90
6.5 degrees C dew point
$ python3 dewpnt.py 15 30
-2.5 degrees C dew point
$ python3 dewpnt.py 15 45
3.2 degrees C dew point
$ python3 dewpnt.py 15 60
7.3 degrees C dew point
$ python3 dewpnt.py 15 75
10.6 degrees C dew point
$ python3 dewpnt.py 15 90
13.4 degrees C dew point
$ python3 dewpnt.py 21 30
2.7 degrees C dew point
$ python3 dewpnt.py 21 45
8.6 degrees C dew point
$ python3 dewpnt.py 21 60
12.9 degrees C dew point
$ python3 dewpnt.py 21 75
16.4 degrees C dew point
$ python3 dewpnt.py 21 90
19.3 degrees C dew point
$ python3 dewpnt.py 28 30
8.8 degrees C dew point
$ python3 dewpnt.py 28 45
15.0 degrees C dew point
$ python3 dewpnt.py 28 60
19.5 degrees C dew point
$ python3 dewpnt.py 28 75
23.2 degrees C dew point
$ python3 dewpnt.py 28 90
26.2 degrees C dew point
$ python3 dewpnt.py 35 30
14.8 degrees C dew point
$ python3 dewpnt.py 35 45
21.3 degrees C dew point
$ python3 dewpnt.py 35 60
26.1 degrees C dew point
$ python3 dewpnt.py 35 75
29.9 degrees C dew point
$ python3 dewpnt.py 35 90
33.1 degrees C dew point
```

## Running

A first go with `dewpnt`:

```sh
python3 dewpnt.py 21 30
```

You should see this from `dewpnt`:

```
2.7 degrees C dew point
```

`dewpnt` expects temp_c, humidity_percent and nothing more.

## About the numbers

The Magnus approximation is applied with constants suited to everyday weather. Sensor error usually exceeds formula error.

## What it does not do

Range checking is left to you: `dewpnt` trusts the numbers it gets. It will print usage if the count is off, and Python raises an error for input that is not numeric or divides by zero.

