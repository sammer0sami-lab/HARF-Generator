import re

# CODE: BA-MNS 1
CODE_PATTERN = re.compile(
    r"^\s*CODE\s*:\s*(.+)$",
    re.IGNORECASE
)

# GPS: 33°19'04.0"N 44°20'33.0"E
GPS_PATTERN = re.compile(
    r"^\s*GPS\s*:\s*(.+)$",
    re.IGNORECASE
)

# STATUS : Available
STATUS_PATTERN = re.compile(
    r"^\s*STATUS\s*:\s*(.+)$",
    re.IGNORECASE
)

# 13 x 5
# 13×5
# 13 X 5
# 13 × 5 m
SIZE_PATTERN = re.compile(
    r"(\d+(?:\.\d+)?)\s*[xX×]\s*(\d+(?:\.\d+)?)"
)