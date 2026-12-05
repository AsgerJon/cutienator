"""
QQmlJS::AST::InitializerExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::InitializerExpression to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class InitializerExpression(QQmlJS.AST.ExpressionNode):
  """
  The cute side of Qt's QQmlJS::AST::InitializerExpression: a plain Python
  object standing in front of one C++ QQmlJS::AST::InitializerExpression.

  It is built on the cute 'QQmlJS::AST::ExpressionNode', as Qt's
  QQmlJS::AST::InitializerExpression is built on Qt's
  QQmlJS::AST::ExpressionNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::InitializerExpression that has a ritual
  and that Python can call so far, 5 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'asFunctionDefinition',
  'asClassDefinition'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::AST::InitializerExpression that Python can
  read are attributes, 2 in all: 'expression', 'equalToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::InitializerExpression is created at the first use,
    not by 'QQmlJS::AST::InitializerExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::InitializerExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::InitializerExpression'

  #  A C++ QQmlJS::AST::InitializerExpression Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_InitializerExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::InitializerExpression, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  expression = Field()
  equalToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::InitializerExpression::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::InitializerExpression::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21InitializerExpression10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @equalToken.GET
  def _getEqualToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::InitializerExpression::equalToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::InitializerExpression. It keeps this object alive while it
    is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::InitializerExpression::equalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21InitializerExpression10equalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::InitializerExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-initializerexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::InitializerExpression::firstSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21InitializerExpression19firstSourceLocationE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21InitializerExpression19firstSourceLoc'
          'ationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::InitializerExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-initializerexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::InitializerExpression::lastSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21InitializerExpression18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21InitializerExpression18lastSourceLoca'
          'tionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.SET
  def _setExpression(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::InitializerExpression::expression'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::InitializerExpression::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21InitializerExpression10expression',
        self._addressOf(value),
    )

  @equalToken.SET
  def _setEqualToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::InitializerExpression::equalToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('equalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::InitializerExpression::equalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21InitializerExpression10equalToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, QQmlJS.AST.ExpressionNode)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      e: Optional[QQmlJS.AST.ExpressionNode],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::InitializerExpression::InitializerExpression(ExpressionNode
    *e)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-initializerexpression.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::InitializerExpression::InitializerExpression(
    #      ExpressionNode *e)
    self._noteCreation(InitializerExpression, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST21InitializerExpressionC1EPNS0_14ExpressionNod'
        'eE',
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
    Calls Qt's 'void QQmlJS::AST::InitializerExpression::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-initializerexpression.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::InitializerExpression::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST21InitializerExpression7accept0EPNS0_11BaseVis'
        'itorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST21InitializerExpression7accept0EPNS0_11B'
          'aseVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def asFunctionDefinition(self) -> Optional[QQmlJS.AST.FunctionExpression]:
    """
    Calls Qt's 'FunctionExpression
    *QQmlJS::AST::InitializerExpression::asFunctionDefinition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-initializerexpression.html

    Returns
    -------

    Optional[QQmlJS.AST.FunctionExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FunctionExpression
    #      *QQmlJS::AST::InitializerExpression::asFunctionDefinition()
    ritual = (
        'ritual_ZN6QQmlJS3AST21InitializerExpression20asFunctionDefinitionE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST21InitializerExpression20asFunctionDefin'
          'itionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.FunctionExpression._cuteAt(address)

  def asClassDefinition(self) -> Optional[QQmlJS.AST.ClassExpression]:
    """
    Calls Qt's 'ClassExpression
    *QQmlJS::AST::InitializerExpression::asClassDefinition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-initializerexpression.html

    Returns
    -------

    Optional[QQmlJS.AST.ClassExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ClassExpression
    #      *QQmlJS::AST::InitializerExpression::asClassDefinition()
    ritual = (
        'ritual_ZN6QQmlJS3AST21InitializerExpression17asClassDefinitionEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST21InitializerExpression17asClassDefiniti'
          'onEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.ClassExpression._cuteAt(address)
