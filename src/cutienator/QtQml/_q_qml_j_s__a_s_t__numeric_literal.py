"""
QQmlJS::AST::NumericLiteral binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::NumericLiteral to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class NumericLiteral(QQmlJS.AST.LeftHandSideExpression):
  """
  The cute side of Qt's QQmlJS::AST::NumericLiteral: a plain Python object
  standing in front of one C++ QQmlJS::AST::NumericLiteral.

  It is built on the cute 'QQmlJS::AST::LeftHandSideExpression', as Qt's
  QQmlJS::AST::NumericLiteral is built on Qt's
  QQmlJS::AST::LeftHandSideExpression, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::NumericLiteral that has a ritual and
  that Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::AST::NumericLiteral that Python can read
  are attributes, 2 in all: 'value', 'literalToken'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlJS::AST::NumericLiteral::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::NumericLiteral is created at the first use, not by
    'QQmlJS::AST::NumericLiteral(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::NumericLiteral.
  - Each name of Qt's QQmlJS::AST::NumericLiteral that has no cute function
    yet, 'accept0', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::NumericLiteral'

  #  A C++ QQmlJS::AST::NumericLiteral Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_NumericLiteral'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::NumericLiteral, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  value = Field()
  literalToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> float:
    """
    Reads Qt's data member 'double QQmlJS::AST::NumericLiteral::value'.
    """
    #  reads the data member double QQmlJS::AST::NumericLiteral::value
    return self.uglySide.call('ritual_get_6QQmlJS3AST14NumericLiteral5value')

  @literalToken.GET
  def _getLiteralToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::NumericLiteral::literalToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::NumericLiteral. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::NumericLiteral::literalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14NumericLiteral12literalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::NumericLiteral::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-numericliteral.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::NumericLiteral::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST14NumericLiteral19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14NumericLiteral19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::NumericLiteral::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-numericliteral.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::NumericLiteral::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST14NumericLiteral18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14NumericLiteral18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: float) -> None:
    """
    Writes Qt's data member 'double QQmlJS::AST::NumericLiteral::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('value', value, int, float)
    #  writes the data member double QQmlJS::AST::NumericLiteral::value
    self.uglySide.call('ritual_set_6QQmlJS3AST14NumericLiteral5value', value)

  @literalToken.SET
  def _setLiteralToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::NumericLiteral::literalToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('literalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::NumericLiteral::literalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14NumericLiteral12literalToken',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QQmlJS.MemoryPool'], float)
  @overload(NoneType, float)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool], v: float) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::NumericLiteral::NumericLiteral(double v)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-numericliteral.html#NumericLiteral

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    v : float
      Passed on as it is.
    """
    #  QQmlJS::AST::NumericLiteral::NumericLiteral(double v)
    self._noteCreation(NumericLiteral, lambda: Rituals.call(
        'ritual_ZN6QQmlJS3AST14NumericLiteralC1Ed', self._addressOf(pool), v,
    ))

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

  @staticmethod
  def accept0(*__, **_) -> Never:
    """
    Qt's 'void QQmlJS::AST::NumericLiteral::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.NumericLiteral.accept0' has no cute function yet. Qt's "
        "'void QQmlJS::AST::NumericLiteral::accept0(BaseVisitor *visitor)': "
        "names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.")
