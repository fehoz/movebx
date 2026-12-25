# movebx

Clock page CLK2612252000A, published 2026-12-25 20:00 UTC.

movebx is one small Python file that works out the moving boxes for a household. It needs Python 3 and nothing else.

## Import it

```python
>>> from movebx import calc
>>> calc(3, 3)
'57'
```

## Worked values

Every row below was printed by the script itself.

| rooms | people | result |
|---|---|---|
| 1 | 1 | 19 boxes |
| 1 | 2 | 27 boxes |
| 1 | 3 | 35 boxes |
| 1 | 4 | 43 boxes |
| 1 | 6 | 59 boxes |
| 2 | 1 | 30 boxes |
| 2 | 2 | 38 boxes |
| 2 | 3 | 46 boxes |
| 2 | 4 | 54 boxes |
| 2 | 6 | 70 boxes |
| 3 | 1 | 41 boxes |
| 3 | 2 | 49 boxes |
| 3 | 3 | 57 boxes |
| 3 | 4 | 65 boxes |
| 3 | 6 | 81 boxes |
| 4 | 1 | 52 boxes |
| 4 | 2 | 60 boxes |
| 4 | 3 | 68 boxes |
| 4 | 4 | 76 boxes |
| 4 | 6 | 92 boxes |
| 5 | 1 | 63 boxes |
| 5 | 2 | 71 boxes |
| 5 | 3 | 79 boxes |
| 5 | 4 | 87 boxes |
| 5 | 6 | 103 boxes |
| 7 | 1 | 85 boxes |
| 7 | 2 | 93 boxes |
| 7 | 3 | 101 boxes |
| 7 | 4 | 109 boxes |
| 7 | 6 | 125 boxes |

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 movebx.py 1 1
19 boxes
$ python3 movebx.py 1 2
27 boxes
$ python3 movebx.py 1 3
35 boxes
$ python3 movebx.py 1 4
43 boxes
$ python3 movebx.py 1 6
59 boxes
$ python3 movebx.py 2 1
30 boxes
$ python3 movebx.py 2 2
38 boxes
$ python3 movebx.py 2 3
46 boxes
$ python3 movebx.py 2 4
54 boxes
$ python3 movebx.py 2 6
70 boxes
$ python3 movebx.py 3 1
41 boxes
$ python3 movebx.py 3 2
49 boxes
$ python3 movebx.py 3 3
57 boxes
$ python3 movebx.py 3 4
65 boxes
$ python3 movebx.py 3 6
81 boxes
$ python3 movebx.py 4 1
52 boxes
$ python3 movebx.py 4 2
60 boxes
$ python3 movebx.py 4 3
68 boxes
$ python3 movebx.py 4 4
76 boxes
$ python3 movebx.py 4 6
92 boxes
$ python3 movebx.py 5 1
63 boxes
$ python3 movebx.py 5 2
71 boxes
$ python3 movebx.py 5 3
79 boxes
$ python3 movebx.py 5 4
87 boxes
$ python3 movebx.py 5 6
103 boxes
$ python3 movebx.py 7 1
85 boxes
$ python3 movebx.py 7 2
93 boxes
$ python3 movebx.py 7 3
101 boxes
$ python3 movebx.py 7 4
109 boxes
$ python3 movebx.py 7 6
125 boxes
```

## Assumptions

Books and kitchen goods need small strong boxes. Label each box with its room before it is sealed.

## Usage

```sh
python3 movebx.py 3 3
```

Output:

```
57 boxes
```

The arguments, in order, are rooms, people. All of them are plain numbers.

## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## The whole file

```python
#!/usr/bin/env python3
"""movebx: moving boxes for a household."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: rooms, people."""
    return round(a*11+b*8)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: movebx.py rooms people")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "boxes")
```
