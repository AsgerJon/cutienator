"""LineReader reads a line the user typed in RainWork, and makes the plot
its form asks for."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import re
from typing import TYPE_CHECKING

from ._area_plot import AreaPlot
from ._complex_plot import ComplexPlot
from ._curve_plot import CurvePlot
from ._formula import Formula
from ._formula_error import FormulaError
from ._fractal_plot import FractalPlot
from ._implicit_plot import ImplicitPlot
from ._region_plot import RegionPlot
from ._slope_plot import SlopePlot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  from ._plot import Plot


class LineReader:
  """
  Reads a line of RainWork, and tells by its form which plot it is.

  The forms
  ---------

  - 'y == f(x)', or just 'f(x)': a curve, 'CurvePlot'.
  - 'x == g(y)': a curve along 'y'.
  - 'F(x, y) == G(x, y)', any other equation in 'x' and 'y': the
    curve where both sides are equal, 'ImplicitPlot'.
  - 'F(x, y) < G(x, y)', and with '<=', '>', '>=': a region,
    'RegionPlot'.
  - '§f(x)dx|x in [a, b]': an area and its integral, 'AreaPlot'.
  - An equation in 'dy/dx', as 'dy/dx == x - y': a direction field,
    'SlopePlot'.
  - 'z == F(s)', or just 'F(s)': a complex map, 'ComplexPlot'.
  - 'z == F(z, s)', 'z' on both sides: an escape-time fractal, as the
    Mandelbrot set 'z == z**2 + s', 'FractalPlot'.

  The two syntaxes
  ----------------

  A line is read in the syntax of its sheet, one of 'SYNTAXES':

  - 'python', the default: Python's own. '^' is XOR, of whole numbers,
    and a power is written '**'.
  - 'mathematics': '^' is a power, as 'x^2', and is written '**' before
    Python reads the line.

  What is written for the user
  ----------------------------

  In both, before Python reads the line, 'prepare' writes what is
  RainWork's own as Python writes it: a single '=' becomes '==',
  'dy/dx' and "y'" become the name 'dydx', and signs of mathematics, as
  '∫', '·', '−', 'π', '≤' and '≥', become their Python spelling.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def prepare(text: str, syntax: str = 'python') -> str:
    """
    Gives a line as Python writes it, in a syntax, as the class tells.

    Raises
    ------

    ValueError
      The syntax is none of 'SYNTAXES'.
    """
    if syntax not in LineReader.SYNTAXES:
      infoSpec = """A syntax is one of %s, not %r."""
      raise ValueError(infoSpec % (', '.join(LineReader.SYNTAXES),
                                   syntax))
    for sign, spelled in (('∫', '§'), ('·', '*'),
                          ('×', '*'), ('−', '-'),
                          ('π', 'pi'), ('≤', '<='),
                          ('≥', '>='), ('≠', '!=')):
      text = text.replace(sign, spelled)
    if syntax == 'mathematics':
      text = text.replace('^', '**')
    text = re.sub(r'\bd\s*y\s*/\s*d\s*x\b', 'dydx', text)
    text = re.sub(r"\by\s*'", 'dydx', text)
    return re.sub(r'(?<![<>=!])=(?!=)', '==', text).strip()

  @staticmethod
  def _splitTop(text: str, mark: str) -> List[str]:
    """Gives the parts of a text between the marks outside brackets."""
    parts, depth, start = [], 0, 0
    for index, sign in enumerate(text):
      if sign in '([':
        depth += 1
      elif sign in ')]':
        depth -= 1
      elif sign == mark and depth == 0:
        parts.append(text[start:index])
        start = index + 1
    parts.append(text[start:])
    return parts

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The syntaxes a line is read in; see the class.
  SYNTAXES = ('python', 'mathematics')
  #  The comparisons of a region, by the node 'ast' reads.
  SIGNS = {ast.Lt: '<', ast.LtE: '<=', ast.Gt: '>', ast.GtE: '>='}
  #  How the interval of an area is written, after the bar.
  INTERVAL = re.compile(r'^\s*x\s+in\s+(?P<interval>.+)$')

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

  @classmethod
  def read(cls, text: str, syntax: str = 'python') -> Optional[Plot]:
    """
    Gives the plot of a line read in a syntax, or None for an empty
    line, or a comment, a line starting with '#'.

    Raises
    ------

    FormulaError
      The line cannot be read, or is no form of 'LineReader'.
    """
    prepared = cls.prepare(text, syntax)
    if not prepared or prepared.startswith('#'):
      return None
    if prepared.startswith('§'):
      return cls._readArea(prepared[1:])
    try:
      tree = ast.parse(prepared, mode='eval')
    except SyntaxError as error:
      raise FormulaError(Formula.explainSyntax(prepared, error)) from None
    node = tree.body
    if not isinstance(node, ast.Compare):
      return cls._readBare(Formula(node, prepared))
    if len(node.ops) != 1:
      raise FormulaError('Only one comparison is allowed in a line.')
    left = Formula(node.left, cls._sideText(prepared, node.left))
    right = Formula(node.comparators[0],
                    cls._sideText(prepared, node.comparators[0]))
    sign = type(node.ops[0])
    if sign is ast.Eq:
      return cls._readEquation(left, right)
    if sign in cls.SIGNS:
      return cls._readRegion(left, right, cls.SIGNS[sign])
    raise FormulaError("Use '==', '<', '<=', '>' or '>='.")

  @staticmethod
  def _sideText(text: str, node: ast.expr) -> str:
    """Gives the text of a side of a comparison, as it was typed."""
    found = ast.get_source_segment(text, node)
    return text if found is None else found

  @classmethod
  def _readBare(cls, formula: Formula) -> Plot:
    """
    Gives the plot of a line without a comparison: a curve 'y == f(x)'
    where it uses 'x', a complex map where it uses 's'.

    Raises
    ------

    FormulaError
      It uses other variables.
    """
    used = formula.getVariables()
    if used <= {'x'}:
      return CurvePlot(formula, 'x')
    if used == {'s'}:
      return ComplexPlot(formula)
    raise FormulaError(
        "Write an equation, as 'y == f(x)' or 'F(x, y) == 0'.")

  @classmethod
  def _readEquation(cls, left: Formula, right: Formula) -> Plot:
    """
    Gives the plot of an equation, by the variables it uses.

    Raises
    ------

    FormulaError
      It mixes variables of different forms.
    """
    used = left.getVariables() | right.getVariables()
    if used & {'s', 'z'}:
      return cls._readMap(left, right)
    if 'dydx' in used:
      return SlopePlot(left, right)
    for bare, other in ((left, right), (right, left)):
      if bare.isName('y') and 'y' not in other.getNames():
        return CurvePlot(other, 'x')
    for bare, other in ((left, right), (right, left)):
      if bare.isName('x') and 'x' not in other.getNames():
        return CurvePlot(other, 'y')
    return ImplicitPlot(left, right)

  @classmethod
  def _readMap(cls, left: Formula, right: Formula) -> Plot:
    """
    Gives the complex map of 'z == F(s)' or 'F(s) == z', or the
    fractal of 'z == F(z, s)'.

    Raises
    ------

    FormulaError
      The equation is of neither form.
    """
    for bare, other in ((left, right), (right, left)):
      if not bare.isName('z'):
        continue
      used = other.getVariables()
      if used <= {'s'}:
        return ComplexPlot(other)
      if 'z' in used and used <= {'s', 'z'}:
        return FractalPlot(other)
    raise FormulaError(
        "A complex map is written 'z == F(s)', a fractal 'z == F(z, s)', "
        "with 'z' alone on one side; 'x' and 'y' are not used in them.")

  @classmethod
  def _readRegion(cls, left: Formula, right: Formula,
                  sign: str) -> Plot:
    """
    Gives the region of an inequality in 'x' and 'y'.

    Raises
    ------

    FormulaError
      It uses other variables.
    """
    used = left.getVariables() | right.getVariables()
    if not used <= {'x', 'y'}:
      raise FormulaError("A region uses only 'x' and 'y'.")
    return RegionPlot(left, right, sign)

  @classmethod
  def _readArea(cls, text: str) -> Plot:
    """
    Gives the area of '§f(x)dx|x in [a, b]', the text after the '§'.

    Raises
    ------

    FormulaError
      The text is not of that form.
    """
    if '|' not in text:
      raise FormulaError(
          "Give the interval after a bar: '§ f(x) dx | x in [a, b]'.")
    body, interval = text.rsplit('|', 1)
    ending = re.search(r'\*?\s*d\s*x\s*$', body)
    if ending is None:
      raise FormulaError(
          "End the integrand with 'dx': '§ f(x) dx | x in [a, b]'.")
    integrand = Formula.parse(body[:ending.start()])
    if not integrand.getVariables() <= {'x'}:
      raise FormulaError("The integrand is a function of 'x' alone.")
    low, high = cls._readInterval(interval)
    return AreaPlot(integrand, low, high)

  @classmethod
  def _readInterval(cls, text: str) -> Tuple[Formula, Formula]:
    """
    Gives the bounds of 'x in [a, b]'; '(a, b)' is read the same.

    Raises
    ------

    FormulaError
      The text is not of that form, or a bound uses a variable.
    """
    found = cls.INTERVAL.match(text)
    if found is None:
      raise FormulaError("Write the interval as 'x in [a, b]'.")
    inner = found.group('interval').strip()
    if len(inner) < 2 or inner[0] not in '[(' or inner[-1] not in '])':
      raise FormulaError("Write the interval as 'x in [a, b]'.")
    parts = cls._splitTop(inner[1:-1], ',')
    if len(parts) != 2:
      raise FormulaError('An interval has two bounds, between a comma.')
    bounds = []
    for part in parts:
      bound = Formula.parse(part)
      if bound.getVariables():
        raise FormulaError('A bound uses numbers and parameters only.')
      bounds.append(bound)
    return bounds[0], bounds[1]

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
