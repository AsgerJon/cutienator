"""
QQmlJS::AST::BinaryExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::BinaryExpression to be private: it declares the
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


class BinaryExpression(QQmlJS.AST.ExpressionNode):
  """
  The cute side of Qt's QQmlJS::AST::BinaryExpression: a plain Python object
  standing in front of one C++ QQmlJS::AST::BinaryExpression.

  It is built on the cute 'QQmlJS::AST::ExpressionNode', as Qt's
  QQmlJS::AST::BinaryExpression is built on Qt's QQmlJS::AST::ExpressionNode,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::BinaryExpression that has a ritual and
  that Python can call so far, 4 names in all: 'binaryExpressionCast',
  'accept0', 'firstSourceLocation', 'lastSourceLocation'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::BinaryExpression that Python can read are attributes, 4 in
  all: 'left', 'op', 'right', 'operatorToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::BinaryExpression is created at the first use, not by
    'QQmlJS::AST::BinaryExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::BinaryExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::BinaryExpression'

  #  A C++ QQmlJS::AST::BinaryExpression Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_BinaryExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::BinaryExpression, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  left = Field()
  op = Field()
  right = Field()
  operatorToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.GET
  def _getLeft(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::BinaryExpression::left'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::BinaryExpression::left
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16BinaryExpression4left',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @op.GET
  def _getOp(self) -> int:
    """
    Reads Qt's data member 'int QQmlJS::AST::BinaryExpression::op'.
    """
    #  reads the data member int QQmlJS::AST::BinaryExpression::op
    return self.uglySide.call('ritual_get_6QQmlJS3AST16BinaryExpression2op')

  @right.GET
  def _getRight(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::BinaryExpression::right'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::BinaryExpression::right
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16BinaryExpression5right',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @operatorToken.GET
  def _getOperatorToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::BinaryExpression::operatorToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::BinaryExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::BinaryExpression::operatorToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16BinaryExpression13operatorToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::BinaryExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::BinaryExpression::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16BinaryExpression19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16BinaryExpression19firstSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::BinaryExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::BinaryExpression::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16BinaryExpression18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16BinaryExpression18lastSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.SET
  def _setLeft(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::BinaryExpression::left'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException('left', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::BinaryExpression::left
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16BinaryExpression4left',
        self._addressOf(value),
    )

  @op.SET
  def _setOp(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJS::AST::BinaryExpression::op'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('op', value, int)
    #  writes the data member int QQmlJS::AST::BinaryExpression::op
    self.uglySide.call('ritual_set_6QQmlJS3AST16BinaryExpression2op', value)

  @right.SET
  def _setRight(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::BinaryExpression::right'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'right', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::BinaryExpression::right
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16BinaryExpression5right',
        self._addressOf(value),
    )

  @operatorToken.SET
  def _setOperatorToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::BinaryExpression::operatorToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('operatorToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::BinaryExpression::operatorToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16BinaryExpression13operatorToken',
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

  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode, int,
      QQmlJS.AST.ExpressionNode,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode, int, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, int, QQmlJS.AST.ExpressionNode,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, int, NoneType)
  @overload(
      NoneType, QQmlJS.AST.ExpressionNode, int, QQmlJS.AST.ExpressionNode,
  )
  @overload(NoneType, QQmlJS.AST.ExpressionNode, int, NoneType)
  @overload(NoneType, NoneType, int, QQmlJS.AST.ExpressionNode)
  @overload(NoneType, NoneType, int, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      l: Optional[QQmlJS.AST.ExpressionNode],
      o: int,
      r: Optional[QQmlJS.AST.ExpressionNode],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::BinaryExpression::BinaryExpression(ExpressionNode *l, int
    o, ExpressionNode *r)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html#BinaryExpression

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    l : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    o : int
      Passed on as it is.

    r : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::BinaryExpression::BinaryExpression(ExpressionNode *l, int
    #      o, ExpressionNode *r)
    self._noteCreation(BinaryExpression, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16BinaryExpressionC1EPNS0_14ExpressionNodeEiS3'
        '_',
        self._addressOf(pool), self._addressOf(l), o, self._addressOf(r),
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

  def binaryExpressionCast(self) -> Optional[BinaryExpression]:
    """
    Calls Qt's 'BinaryExpression
    *QQmlJS::AST::BinaryExpression::binaryExpressionCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html

    Returns
    -------

    Optional[BinaryExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  BinaryExpression
    #      *QQmlJS::AST::BinaryExpression::binaryExpressionCast()
    ritual = 'ritual_ZN6QQmlJS3AST16BinaryExpression20binaryExpressionCastEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST16BinaryExpression20binaryExpressionCast'
          'Ev')
    address = self.uglySide.call(ritual)
    return BinaryExpression._cuteAt(address)

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::BinaryExpression::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::BinaryExpression::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST16BinaryExpression7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST16BinaryExpression7accept0EPNS0_11BaseVi'
          'sitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
