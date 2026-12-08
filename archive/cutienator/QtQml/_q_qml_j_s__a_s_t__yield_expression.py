"""
QQmlJS::AST::YieldExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::YieldExpression to be private: it declares the class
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


class YieldExpression(QQmlJS.AST.ExpressionNode):
  """
  The cute side of Qt's QQmlJS::AST::YieldExpression: a plain Python object
  standing in front of one C++ QQmlJS::AST::YieldExpression.

  It is built on the cute 'QQmlJS::AST::ExpressionNode', as Qt's
  QQmlJS::AST::YieldExpression is built on Qt's QQmlJS::AST::ExpressionNode,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::YieldExpression that has a ritual and
  that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::YieldExpression that Python can read are attributes, 3 in all:
  'expression', 'isYieldStar', 'yieldToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::YieldExpression is created at the first use, not by
    'QQmlJS::AST::YieldExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::YieldExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::YieldExpression'

  #  What C++ makes a QQmlJS::AST::YieldExpression of, unasked, where a
  #  QQmlJS::AST::YieldExpression is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlJS::AST::YieldExpression is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::YieldExpression Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_YieldExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::YieldExpression, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  expression = Field()
  isYieldStar = Field()
  yieldToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::YieldExpression::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::YieldExpression::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15YieldExpression10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @isYieldStar.GET
  def _getIsYieldStar(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJS::AST::YieldExpression::isYieldStar'.
    """
    #  reads the data member bool QQmlJS::AST::YieldExpression::isYieldStar
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15YieldExpression11isYieldStar',
    )

  @yieldToken.GET
  def _getYieldToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::YieldExpression::yieldToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::YieldExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::YieldExpression::yieldToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15YieldExpression10yieldToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::YieldExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-yieldexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::YieldExpression::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15YieldExpression19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15YieldExpression19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::YieldExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-yieldexpression.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::YieldExpression::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15YieldExpression18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15YieldExpression18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.SET
  def _setExpression(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::YieldExpression::expression'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::YieldExpression::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15YieldExpression10expression',
        self._addressOf(value),
    )

  @isYieldStar.SET
  def _setIsYieldStar(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJS::AST::YieldExpression::isYieldStar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isYieldStar', value, bool)
    #  writes the data member bool QQmlJS::AST::YieldExpression::isYieldStar
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15YieldExpression11isYieldStar', value,
    )

  @yieldToken.SET
  def _setYieldToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::YieldExpression::yieldToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('yieldToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::YieldExpression::yieldToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15YieldExpression10yieldToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  @overload(WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, QQmlJS.AST.ExpressionNode)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      e: Optional[QQmlJS.AST.ExpressionNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::YieldExpression::YieldExpression(ExpressionNode *e)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-yieldexpression.html#YieldExpression

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlJS::AST::YieldExpression::YieldExpression(ExpressionNode *e)
    self._noteCreation(YieldExpression, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15YieldExpressionC1EPNS0_14ExpressionNodeE',
        self._addressOf(pool), self._addressOf(e),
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
    Calls Qt's 'void QQmlJS::AST::YieldExpression::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-yieldexpression.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::YieldExpression::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST15YieldExpression7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15YieldExpression7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
