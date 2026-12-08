import aoc
import aoc.parse
import aoc.math
from aoc.geometry import Cuboid
from aoc.std import *
from collections import deque, defaultdict
from copy import deepcopy, copy
import re
from functools import lru_cache, cmp_to_key, cache
from operator import add, mul
from math import log10, prod, lcm
from itertools import zip_longest, permutations, combinations, product as cart_prod
from heapq import heappop, heappush
from dataclasses import dataclass, field
from abc import ABC, abstractmethod
from typing import Optional, Dict, List, Self, ClassVar
import pandas as pd
import numpy as np
import math