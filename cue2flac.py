#!/usr/bin/env python3

"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
name:        cue2flac
description: a simple tool packing
             cuesheet inside a FLAC file
license:     GNU GPLv3
author:      Jazz
contacts:    avm4dev@yandex.ru
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""

from cue2flac import version
from cue2flac.main import parse_args, show_error, start_the_process

try:
    start_the_process(parse_args(version))
except Exception as e:
    show_error(e)
