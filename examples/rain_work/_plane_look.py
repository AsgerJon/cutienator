"""PlaneLook is how the plane of RainWork looks: its paper, title, grid,
axes, numbers and legend, which the dialog 'Plane Options' sets."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from fractions import Fraction
from typing import TYPE_CHECKING

from cutienator.QtGui import QColor

from ._formula import Formula
from ._formula_error import FormulaError
from ._style_option import StyleOption

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional


class PlaneLook:
  """
  The options of the look of the plane, which a sheet keeps and a
  '.rain' file saves as 'look', and what the canvas needs to draw them.

  The options
  -----------

  - 'Paper': 'Dark', as the rest of RainWork, or 'Light', black on
    white, as a figure for print.
  - 'Title': a text over the plane; none where empty.
  - 'Grid': the grid and the fine grid between its lines, the grid
    alone, or none.
  - 'Grid step': the step between the lines of the grid, as a formula
    of numbers, as '0.5' or 'pi/2'; where empty, a round step is chosen
    so the lines are some 80 pixels apart.
  - 'Axes': through the point 0, as a frame at the edges of the plane,
    or none; with 'Arrow heads', each axis ends in an arrow.
  - 'Name of the x axis' and 'of the y axis': written at the ends of
    the axes; none where empty.
  - 'Numbers': of the lines of the grid, beside the axes: 'Plain', as
    '2.5'; 'Scientific', as '2.5×10⁻³'; 'Multiples of π', as '3π/4',
    where an automatic step is a part of π; or none.
  - 'Size of text': of the numbers, the names and the legend; the title
    is a third larger.
  - 'Legend': none, or a box in a corner, a line for each plot shown,
    its mark and its text, and the value of an integral.

  Defaults
  --------

  Each option has its default, which the sheet shows where it sets no
  value. Where the plane shows a picture of colors, a complex map or a
  fractal, 'PICTURE_DEFAULTS' change two of them: no grid, and the axes
  as a frame with the numbers along the edges of the picture, so
  nothing cuts across it. A value the sheet sets always wins.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readStep(text: str) -> Optional[float]:
    """
    Gives the step of the grid a text gives, as 'pi/2', or None where
    the text is empty.

    Raises
    ------

    FormulaError
      The text uses a name, or gives no positive finite number.
    """
    if not text.strip():
      return None
    formula = Formula.parse(text)
    if formula.getNames():
      raise FormulaError('A step of the grid uses no names.')
    value = float(formula.evaluateReal({}))
    if not (math.isfinite(value) and value > 0.0):
      raise FormulaError('A step of the grid is a positive number.')
    return value

  @staticmethod
  def findStep(least: float) -> float:
    """Gives the smallest round step, 1, 2 or 5 times a power of ten,
    not below a length."""
    power = 10.0 ** math.floor(math.log10(least))
    for factor in (1.0, 2.0, 5.0, 10.0):
      if factor * power >= least:
        return factor * power
    return 10.0 * power

  @staticmethod
  def findPiStep(least: float) -> float:
    """Gives the smallest step that is a round part or multiple of π,
    as π/4 or 2π, not below a length."""
    share = least / math.pi
    for part in (12, 6, 4, 3, 2, 1):
      if 1.0 / part >= share:
        return math.pi / part
    return math.pi * PlaneLook.findStep(share)

  @staticmethod
  def formatNumber(value: float, step: float, numbers: str) -> str:
    """Gives the number of a line of the grid as the option 'Numbers'
    writes it, with the digits its step needs."""
    if abs(value) < step * 1.0e-9:
      return '0'
    if numbers == 'Multiples of π':
      return PlaneLook._formatPi(value)
    if numbers == 'Scientific':
      return PlaneLook._formatScientific(value, step)
    if step < 1.0e6:
      digits = max(0, -int(math.floor(math.log10(step) + 1.0e-9)))
      return '%.*f' % (min(digits, 16), value)
    return '%.3g' % value

  @staticmethod
  def _formatPi(value: float) -> str:
    """Gives a number as a multiple of π, as '-3π/4', where it is one
    of twelfths, and as '0.37π' otherwise."""
    share = value / math.pi
    found = Fraction(share).limit_denominator(12)
    if abs(float(found) - share) > 1.0e-6 * max(1.0, abs(share)):
      return '%.3gπ' % share
    count, parts = abs(found.numerator), found.denominator
    sign = '-' if found < 0 else ''
    head = '' if count == 1 else str(count)
    tail = '' if parts == 1 else '/%d' % parts
    return '%s%sπ%s' % (sign, head, tail)

  @staticmethod
  def _formatScientific(value: float, step: float) -> str:
    """Gives a number as 'm×10ⁿ', with the digits its step needs."""
    power = int(math.floor(math.log10(abs(value))))
    mantissa = value / 10.0 ** power
    digits = max(0, power - int(math.floor(math.log10(step) + 1.0e-9)))
    text = ('%.*f' % (min(digits, 15), mantissa)).rstrip('0').rstrip('.')
    if power == 0:
      return text
    raised = str(power).translate(PlaneLook.RAISED)
    return '%s×10%s' % (text, raised)

  @classmethod
  def fill(cls, given: Dict[str, Any],
           pictured: bool = False) -> Dict[str, Any]:
    """
    Gives every option of the look: as given, or its default; where the
    plane shows a picture of colors, the defaults of
    'PICTURE_DEFAULTS' first.

    Raises
    ------

    FormulaError
      A value given is not allowed by its option.
    """
    found = {}
    for option in cls.OPTIONS:
      key = option.getKey()
      if key in given:
        found[key] = option.check(given[key])
      elif pictured and key in cls.PICTURE_DEFAULTS:
        found[key] = cls.PICTURE_DEFAULTS[key]
      else:
        found[key] = option.getDefault()
    return found

  @classmethod
  def findOption(cls, key: str) -> StyleOption:
    """
    Gives the option of a key.

    Raises
    ------

    KeyError
      There is no option of that key.
    """
    for option in cls.OPTIONS:
      if option.getKey() == key:
        return option
    infoSpec = """The plane has no option '%s'."""
    raise KeyError(infoSpec % key)

  @classmethod
  def getColor(cls, look: Dict[str, Any], role: str) -> QColor:
    """Gives the color of a role on the paper of a look: 'paper',
    'fine', 'grid', 'axis', 'text' or 'box'."""
    red, green, blue, alpha = cls.PAPERS[look['paper']][role]
    return QColor(red, green, blue, alpha)

  @classmethod
  def chooseStep(cls, look: Dict[str, Any], unit: float) -> float:
    """Gives the step of the grid of a look, for the pixels of a unit:
    the step set, or else a round one, of π where the numbers are
    multiples of π."""
    step = cls.readStep(look['step'])
    if step is not None:
      return step
    least = cls.GRID_GAP / unit
    if look['numbers'] == 'Multiples of π':
      return cls.findPiStep(least)
    return cls.findStep(least)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The fewest pixels between two lines of an automatic grid.
  GRID_GAP = 80.0
  #  The digits written raised, for the powers of ten.
  RAISED = str.maketrans('-0123456789',
                         '⁻⁰¹²³⁴⁵'
                         '⁶⁷⁸⁹')
  #  The colors of each paper, by role, as red, green, blue and alpha.
  PAPERS = {
      'Dark': {'paper': (31, 31, 34, 255), 'fine': (224, 224, 228, 14),
               'grid': (224, 224, 228, 34),
               'axis': (224, 224, 228, 120),
               'text': (170, 170, 178, 255), 'box': (38, 38, 42, 225)},
      'Light': {'paper': (255, 255, 255, 255), 'fine': (0, 0, 0, 14),
                'grid': (0, 0, 0, 38), 'axis': (30, 30, 30, 230),
                'text': (40, 40, 40, 255), 'box': (255, 255, 255, 230)},
  }
  #  The defaults where the plane shows a picture of colors, a complex
  #  map or a fractal: no grid across the picture, and the axes as a
  #  frame, the numbers along its edges.
  PICTURE_DEFAULTS = {'grid': 'None', 'axes': 'Frame at the edges'}
  #  The options; see the class.
  OPTIONS = (
      StyleOption('paper', 'Paper', 'Dark', choices=('Dark', 'Light')),
      StyleOption('title', 'Title', '', text=True),
      StyleOption('grid', 'Grid', 'Grid and fine grid', choices=(
          'Grid and fine grid', 'Grid', 'None')),
      StyleOption('step', 'Grid step (empty: automatic)', '', text=True,
                  reader=readStep.__func__),
      StyleOption('axes', 'Axes', 'Through 0', choices=(
          'Through 0', 'Frame at the edges', 'None')),
      StyleOption('arrows', 'Arrow heads', False, flag=True),
      StyleOption('xName', 'Name of the x axis', 'x', text=True),
      StyleOption('yName', 'Name of the y axis', 'y', text=True),
      StyleOption('numbers', 'Numbers', 'Plain', choices=(
          'Plain', 'Scientific', 'Multiples of π', 'None')),
      StyleOption('textSize', 'Size of text', 9.0, bounds=(6.0, 28.0),
                  digits=1),
      StyleOption('legend', 'Legend', 'None', choices=(
          'None', 'Top left', 'Top right', 'Bottom left',
          'Bottom right')),
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
