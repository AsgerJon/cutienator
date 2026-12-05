"""
QQmlJS::AST::TemplateLiteral binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::TemplateLiteral to be private: it declares the class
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
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TemplateLiteral(QQmlJS.AST.LeftHandSideExpression):
  """
  The cute side of Qt's QQmlJS::AST::TemplateLiteral: a plain Python object
  standing in front of one C++ QQmlJS::AST::TemplateLiteral.

  It is built on the cute 'QQmlJS::AST::LeftHandSideExpression', as Qt's
  QQmlJS::AST::TemplateLiteral is built on Qt's
  QQmlJS::AST::LeftHandSideExpression, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::TemplateLiteral that has a ritual and
  that Python can call so far, 3 names in all: 'firstSourceLocation',
  'lastSourceLocation', 'accept0'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlJS::AST::TemplateLiteral that
  Python can read are attributes, 6 in all: 'hasNoSubstitution', 'value',
  'rawValue', 'expression', 'next', 'literalToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::TemplateLiteral is created at the first use, not by
    'QQmlJS::AST::TemplateLiteral(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::TemplateLiteral.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::TemplateLiteral'

  #  A C++ QQmlJS::AST::TemplateLiteral Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_TemplateLiteral'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::TemplateLiteral, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  hasNoSubstitution = Field()
  value = Field()
  rawValue = Field()
  expression = Field()
  next = Field()
  literalToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasNoSubstitution.GET
  def _getHasNoSubstitution(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::TemplateLiteral::hasNoSubstitution'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::TemplateLiteral::hasNoSubstitution
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral17hasNoSubstitution',
    )

  @value.GET
  def _getValue(self) -> str:
    """
    Reads Qt's data member 'QStringView QQmlJS::AST::TemplateLiteral::value'.
    """
    #  reads the data member QStringView QQmlJS::AST::TemplateLiteral::value
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral5value',
    )

  @rawValue.GET
  def _getRawValue(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::TemplateLiteral::rawValue'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::TemplateLiteral::rawValue
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral8rawValue',
    )

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::TemplateLiteral::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::TemplateLiteral::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[TemplateLiteral]:
    """
    Reads Qt's data member 'QQmlJS::AST::TemplateLiteral *
    QQmlJS::AST::TemplateLiteral::next'.
    """
    #  reads the data member TemplateLiteral *
    #      QQmlJS::AST::TemplateLiteral::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral4next',
    )
    return TemplateLiteral._cuteAt(address)

  @literalToken.GET
  def _getLiteralToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::TemplateLiteral::literalToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::TemplateLiteral. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::TemplateLiteral::literalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral12literalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::TemplateLiteral::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-templateliteral.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::TemplateLiteral::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15TemplateLiteral19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15TemplateLiteral19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::TemplateLiteral::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-templateliteral.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::TemplateLiteral::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15TemplateLiteral18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15TemplateLiteral18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasNoSubstitution.SET
  def _setHasNoSubstitution(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::TemplateLiteral::hasNoSubstitution'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasNoSubstitution', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::TemplateLiteral::hasNoSubstitution
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral17hasNoSubstitution', value,
    )

  @value.SET
  def _setValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::TemplateLiteral::value'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('value', value, str)
    #  writes the data member QStringView QQmlJS::AST::TemplateLiteral::value
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral5value', value,
    )

  @rawValue.SET
  def _setRawValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::TemplateLiteral::rawValue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('rawValue', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::TemplateLiteral::rawValue
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral8rawValue', value,
    )

  @expression.SET
  def _setExpression(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::TemplateLiteral::expression'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::TemplateLiteral::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral10expression',
        self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: TemplateLiteral) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::TemplateLiteral *
    QQmlJS::AST::TemplateLiteral::next'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (TemplateLiteral, NoneType)):
      raise TypeException('next', value, TemplateLiteral, NoneType)
    #  writes the data member TemplateLiteral *
    #      QQmlJS::AST::TemplateLiteral::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral4next',
        self._addressOf(value),
    )

  @literalToken.SET
  def _setLiteralToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::TemplateLiteral::literalToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('literalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::TemplateLiteral::literalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral12literalToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], str, str, QQmlJS.AST.ExpressionNode)
  @overload(WAIT['QQmlJS.MemoryPool'], str, str, NoneType)
  @overload(NoneType, str, str, QQmlJS.AST.ExpressionNode)
  @overload(NoneType, str, str, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      str: str,
      raw: str,
      e: Optional[QQmlJS.AST.ExpressionNode],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::TemplateLiteral::TemplateLiteral(QStringView str,
    QStringView raw, ExpressionNode *e)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-templateliteral.html#TemplateLiteral

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    str : str
      Passed on as it is: a QString is made of it for the call.

    raw : str
      Passed on as it is: a QString is made of it for the call.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::TemplateLiteral::TemplateLiteral(QStringView str,
    #      QStringView raw, ExpressionNode *e)
    self._noteCreation(TemplateLiteral, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15TemplateLiteralC1E11QStringViewS2_PNS0_14Exp'
        'ressionNodeE',
        self._addressOf(pool), str, raw, self._addressOf(e),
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

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-templateliteral.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST15TemplateLiteral7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15TemplateLiteral7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
