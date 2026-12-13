"""Formula is one expression of RainWork, as 'sin(a*x) + 1', read by
Python's own 'ast' module and made into a function of numpy arrays."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import copy
import re
from typing import TYPE_CHECKING

import numpy as np

from ._formula_error import FormulaError
from ._gpu import Gpu
from ._zeta import Zeta

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet


class Formula:
  """
  One expression of a line: what stands on one side of '==', the
  integrand of an area, or a bound of an interval.

  What may be written
  -------------------

  Numbers, names, the operators of Python's arithmetic ('+', '-', '*',
  '/', '//', '%', '**') and of its bits ('^', '&', '|', '<<', '>>',
  '~'), and calls of the functions of 'FUNCTIONS'. Nothing else
  passes: no attributes, no indexing, no strings, no keywords. So a
  line typed in RainWork can only ever compute numbers; it never runs
  other code. The operators mean what they mean in Python: '^' is XOR,
  of whole numbers, and a power is written '**'; 'LineReader' writes
  '^' as '**' only where a sheet asks for the syntax of mathematics.

  Names
  -----

  'CONSTANTS' are fixed, as 'pi' and the imaginary unit 'i'. 'VARIABLES'
  are what the plot fills in: 'x' and 'y' of the plane, 's' and 'z' of
  a complex map, and 'dydx', which 'LineReader' writes for 'dy/dx'.
  Every other name is a parameter, set by a slider; 'getParameters'
  gives them.

  Numbers
  -------

  A whole number written out stays Python's, so '3 ^ 5' is 6 as in
  Python. A number with a point, or an imaginary one, becomes numpy's,
  so it computes as the arrays do: '1.0/0' gives infinity and
  'sqrt(-1.0)' gives not-a-number, instead of raising. Where Python
  raises all the same, as for '1/0' of whole numbers, the formula
  raises 'FormulaError' saying so.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _isNumber(node: ast.AST) -> bool:
    """Tells whether a node is a number written out, as '2.5' or '3j';
    a bool is no number here."""
    if type(node).__name__ not in ('Constant', 'Num'):
      return False
    value = getattr(node, 'value', getattr(node, 'n', None))
    if isinstance(value, bool):
      return False
    return isinstance(value, (int, float, complex))

  @staticmethod
  def _secant(value: Any) -> Any:
    """Gives the secant, 1 / cos."""
    return 1.0 / np.cos(value)

  @staticmethod
  def _cosecant(value: Any) -> Any:
    """Gives the cosecant, 1 / sin."""
    return 1.0 / np.sin(value)

  @staticmethod
  def _cotangent(value: Any) -> Any:
    """Gives the cotangent, cos / sin."""
    return np.cos(value) / np.sin(value)

  @staticmethod
  def _keepNumber(value: Any) -> Any:
    """Gives a number written out as it is, for torch; see 'Gpu'."""
    return value

  @staticmethod
  def _toNumber(value: Any) -> Any:
    """Gives a number written out as it computes: a whole number as
    Python's, any other as numpy's, so it computes as the arrays do."""
    if isinstance(value, int):
      return value
    if isinstance(value, complex):
      return np.complex128(value)
    return np.float64(value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The functions a line may call, by the name it calls them by.
  FUNCTIONS = {
      'sin': np.sin, 'cos': np.cos, 'tan': np.tan,
      'sec': _secant.__func__, 'csc': _cosecant.__func__,
      'cot': _cotangent.__func__,
      'asin': np.arcsin, 'acos': np.arccos, 'atan': np.arctan,
      'arcsin': np.arcsin, 'arccos': np.arccos, 'arctan': np.arctan,
      'atan2': np.arctan2,
      'sinh': np.sinh, 'cosh': np.cosh, 'tanh': np.tanh,
      'asinh': np.arcsinh, 'acosh': np.arccosh, 'atanh': np.arctanh,
      'exp': np.exp, 'log': np.log, 'ln': np.log, 'log2': np.log2,
      'log10': np.log10, 'sqrt': np.sqrt, 'cbrt': np.cbrt,
      'abs': np.abs, 'sign': np.sign, 'floor': np.floor,
      'ceil': np.ceil, 'round': np.round, 'hypot': np.hypot,
      'min': np.minimum, 'max': np.maximum,
      're': np.real, 'im': np.imag, 'conj': np.conj, 'arg': np.angle,
      'zeta': Zeta.compute,
  }
  #  The names of fixed values.
  CONSTANTS = {
      'pi': np.float64(np.pi), 'e': np.float64(np.e),
      'tau': np.float64(2.0 * np.pi), 'i': np.complex128(1j),
  }
  #  The names a plot fills in; every other free name is a parameter.
  VARIABLES = frozenset(('x', 'y', 's', 'z', 'dydx'))
  #  The operators that may join two values, and stand before one.
  BINARY = (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod,
            ast.Pow, ast.BitXor, ast.BitAnd, ast.BitOr, ast.LShift,
            ast.RShift)
  UNARY = (ast.UAdd, ast.USub, ast.Invert)
  #  The name numbers written out are handed to, see '_toNumber'.
  NUMBER_NAME = '__rain_number__'

  #  Fallback Variables

  #  Private Variables
  __formula_text__ = ''
  __formula_node__ = None
  __formula_code__ = None
  __formula_names__ = frozenset()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getText(self) -> str:
    """Gives the text the formula was read from."""
    return self.__formula_text__

  def getNode(self) -> ast.expr:
    """Gives the expression as 'ast' read it."""
    return self.__formula_node__

  def getNames(self) -> FrozenSet[str]:
    """Gives the free names: the variables and the parameters used."""
    return self.__formula_names__

  def getVariables(self) -> FrozenSet[str]:
    """Gives the variables used, as 'x' and 'y'."""
    return self.__formula_names__ & self.VARIABLES

  def getParameters(self) -> FrozenSet[str]:
    """Gives the parameters used: the names that are not variables."""
    return self.__formula_names__ - self.VARIABLES

  def isName(self, name: str) -> bool:
    """Tells whether the whole formula is just that name, as 'y'."""
    node = self.__formula_node__
    return isinstance(node, ast.Name) and node.id == name

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Gives the text of the formula."""
    return self.getText()

  def __repr__(self) -> str:
    """Gives the formula as code would make it."""
    return 'Formula.parse(%r)' % self.getText()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, node: ast.expr, text: str) -> None:
    """
    A formula of an expression 'ast' read, and of the text it was read
    from.

    Raises
    ------

    FormulaError
      The expression holds something a formula may not, as a call of a
      function RainWork has not, or a string.
    """
    names = set()
    self._check(node, names)
    self.__formula_text__ = text.strip()
    self.__formula_node__ = node
    self.__formula_names__ = frozenset(names)
    tree = ast.Expression(body=self._wrapNumbers(node))
    ast.fix_missing_locations(tree)
    self.__formula_code__ = compile(tree, '<RainWork>', 'eval')

  @classmethod
  def parse(cls, text: str) -> Formula:
    """
    Reads a formula from a text, as '2*pi'.

    Raises
    ------

    FormulaError
      The text is no expression a formula may hold.
    """
    try:
      tree = ast.parse(text.strip(), mode='eval')
    except SyntaxError as error:
      raise FormulaError(cls.explainSyntax(text, error)) from None
    return cls(tree.body, text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def explainSyntax(text: str, error: SyntaxError) -> str:
    """Gives what to tell the user about a text Python cannot read."""
    glued = re.search(r'(?<![A-Za-z_])\d+(\.\d*)?\s*[A-Za-z_(]', text)
    if glued is not None:
      found = glued.group(0)
      infoSpec = """Write a times sign: '%s*%s', not '%s'."""
      return infoSpec % (found[:-1].strip(), found[-1], found)
    if text.count('(') != text.count(')'):
      return 'The brackets do not pair up.'
    column = error.offset or 0
    infoSpec = """Cannot read this, near column %d: %s."""
    return infoSpec % (column, error.msg)

  def _check(self, node: ast.AST, names: set) -> None:
    """
    Walks the expression, collecting the free names, and refuses what a
    formula may not hold.

    Raises
    ------

    FormulaError
      The node, or a node below it, is not allowed.
    """
    if self._isNumber(node):
      return
    if isinstance(node, ast.Name):
      if node.id in self.FUNCTIONS:
        infoSpec = """'%s' is a function: write '%s(...)'."""
        raise FormulaError(infoSpec % (node.id, node.id))
      if node.id.startswith('__'):
        infoSpec = """The name '%s' is not allowed."""
        raise FormulaError(infoSpec % node.id)
      if node.id not in self.CONSTANTS:
        names.add(node.id)
      return
    if isinstance(node, ast.BinOp):
      if not isinstance(node.op, self.BINARY):
        infoSpec = """The operator '%s' is not allowed."""
        raise FormulaError(infoSpec % type(node.op).__name__)
      self._check(node.left, names)
      self._check(node.right, names)
      return
    if isinstance(node, ast.UnaryOp):
      if not isinstance(node.op, self.UNARY):
        infoSpec = """The operator '%s' is not allowed."""
        raise FormulaError(infoSpec % type(node.op).__name__)
      self._check(node.operand, names)
      return
    if isinstance(node, ast.Call):
      self._checkCall(node, names)
      return
    if isinstance(node, ast.Compare):
      raise FormulaError('Only one comparison is allowed in a line.')
    infoSpec = """A formula cannot hold %s."""
    raise FormulaError(infoSpec % self._describe(node))

  def _checkCall(self, node: ast.Call, names: set) -> None:
    """
    Checks a call: of a function of 'FUNCTIONS', by its name, with
    values only.

    Raises
    ------

    FormulaError
      Something else is called, or with names of arguments.
    """
    function = node.func
    if not isinstance(function, ast.Name):
      raise FormulaError('Only the functions of RainWork can be called.')
    if function.id not in self.FUNCTIONS:
      if function.id in self.CONSTANTS or len(node.args) != 1:
        infoSpec = """There is no function '%s'."""
        raise FormulaError(infoSpec % function.id)
      infoSpec = """There is no function '%s'; for a product write
      '%s*(...)'."""
      info = infoSpec % (function.id, function.id)
      raise FormulaError(' '.join(info.split()))
    if node.keywords:
      raise FormulaError('Arguments are given without names.')
    if not node.args:
      infoSpec = """'%s' needs an argument."""
      raise FormulaError(infoSpec % function.id)
    for argument in node.args:
      if isinstance(argument, ast.Starred):
        raise FormulaError('Arguments are given one by one.')
      self._check(argument, names)

  @staticmethod
  def _describe(node: ast.AST) -> str:
    """Names a kind of node in words, for an error."""
    words = {
        'Constant': 'text or a truth value',
        'Attribute': "a dot, as in 'a.b'",
        'Subscript': 'square brackets',
        'Tuple': 'commas outside a call',
        'List': 'square brackets',
        'BoolOp': "'and' or 'or'",
        'Lambda': 'a lambda',
        'IfExp': "'if'",
    }
    return words.get(type(node).__name__, type(node).__name__)

  def _explainError(self, error: Exception) -> str:
    """Gives what to tell the user of an error computing the formula:
    where the formula has '^' and the error is of the kind of the
    values, that '^' is XOR."""
    if isinstance(error, TypeError) and any(
        isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitXor)
        for node in ast.walk(self.__formula_node__)):
      return ("In Python, '^' is XOR, of whole numbers only; a power is "
              "written '**', or choose the syntax of mathematics in the "
              "menu Syntax.")
    return '%s: %s' % (type(error).__name__, error)

  def _wrapNumbers(self, node: ast.expr) -> ast.expr:
    """Gives the expression with each number written out handed to
    numpy, see '_toNumber'."""
    number = self.NUMBER_NAME

    class Wrapper(ast.NodeTransformer):
      """Hands each number to numpy."""

      def visit_Constant(self, found: ast.Constant) -> ast.AST:
        """A number becomes a call of numpy's number."""
        return ast.copy_location(ast.Call(
            func=ast.Name(id=number, ctx=ast.Load()), args=[found],
            keywords=[]), found)

      def visit_Num(self, found: ast.AST) -> ast.AST:
        """A number, as Python 3.7 reads it, becomes the same."""
        return self.visit_Constant(found)

    return Wrapper().visit(copy.deepcopy(node))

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

  def evaluate(self, values: Dict[str, Any], gpu: bool = False) -> Any:
    """
    Computes the formula, the names given their values: numbers or
    numpy arrays, which numpy broadcasts together. A formula of no
    variable gives a single number.

    Where 'gpu' is true, the values are tensors of torch on the
    graphics card, the parameters tensors of one element, and the
    functions and constants are torch's, as 'Gpu.getSpace' gives them;
    numbers written out stay plain numbers, see 'Gpu'.

    Raises
    ------

    FormulaError
      A name used has no value, or the formula cannot be computed of
      the values, as '^' of numbers that are not whole.
    """
    missing = self.__formula_names__ - set(values)
    if missing:
      infoSpec = """No value for %s."""
      raise FormulaError(infoSpec % ', '.join(sorted(missing)))
    if gpu:
      space = {'__builtins__': {}, self.NUMBER_NAME: self._keepNumber}
      space.update(Gpu.getSpace())
      failures = (TypeError, ValueError, ArithmeticError, RuntimeError)
    else:
      space = {'__builtins__': {}, self.NUMBER_NAME: self._toNumber}
      space.update(self.FUNCTIONS)
      space.update(self.CONSTANTS)
      failures = (TypeError, ValueError, ArithmeticError)
    used = {name: values[name] for name in self.__formula_names__}
    with np.errstate(all='ignore'):
      try:
        return eval(self.__formula_code__, space, used)
      except failures as error:
        explained = self._explainError(error)
        if gpu:
          explained += ' (on the graphics card)'
        raise FormulaError(explained) from None

  def evaluateReal(self, values: Dict[str, Any]) -> Any:
    """
    Computes the formula as real numbers: where it gives a complex
    number with an imaginary part, the result is not-a-number, so a
    plot of the plane leaves the place out.

    Raises
    ------

    FormulaError
      A name used has no value.
    """
    result = self.evaluate(values)
    if np.iscomplexobj(result):
      real, imag = np.real(result), np.imag(result)
      with np.errstate(all='ignore'):
        small = np.abs(imag) <= 1e-12 * (1.0 + np.abs(real))
      result = np.where(small, real, np.nan)
    return np.asarray(result, dtype=np.float64)
