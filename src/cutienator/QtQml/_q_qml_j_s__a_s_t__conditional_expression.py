"""
QQmlJS::AST::ConditionalExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ConditionalExpression to be private: it declares the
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


class ConditionalExpression(QQmlJS.AST.ExpressionNode):
  """
  The cute side of Qt's QQmlJS::AST::ConditionalExpression: a plain Python
  object standing in front of one C++ QQmlJS::AST::ConditionalExpression.

  It is built on the cute 'QQmlJS::AST::ExpressionNode', as Qt's
  QQmlJS::AST::ConditionalExpression is built on Qt's
  QQmlJS::AST::ExpressionNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ConditionalExpression that has a ritual
  and that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::ConditionalExpression that Python can read are attributes, 5
  in all: 'expression', 'ok', 'ko', 'questionToken', 'colonToken'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ConditionalExpression is created at the first use,
    not by 'QQmlJS::AST::ConditionalExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ConditionalExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ConditionalExpression'

  #  A C++ QQmlJS::AST::ConditionalExpression Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ConditionalExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ConditionalExpression, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  expression = Field()
  ok = Field()
  ko = Field()
  questionToken = Field()
  colonToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ConditionalExpression::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ConditionalExpression::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ConditionalExpression10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @ok.GET
  def _getOk(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ConditionalExpression::ok'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ConditionalExpression::ok
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ConditionalExpression2ok',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @ko.GET
  def _getKo(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ConditionalExpression::ko'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ConditionalExpression::ko
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ConditionalExpression2ko',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @questionToken.GET
  def _getQuestionToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ConditionalExpression::questionToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::ConditionalExpression. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ConditionalExpression::questionToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ConditionalExpression13questionToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ConditionalExpression::colonToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ConditionalExpression. It keeps this object alive while it
    is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ConditionalExpression::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ConditionalExpression10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ConditionalExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-conditionalexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::ConditionalExpression::firstSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21ConditionalExpression19firstSourceLocationE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21ConditionalExpression19firstSourceLoc'
          'ationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ConditionalExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-conditionalexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::ConditionalExpression::lastSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21ConditionalExpression18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21ConditionalExpression18lastSourceLoca'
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
    QQmlJS::AST::ConditionalExpression::expression'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ConditionalExpression::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ConditionalExpression10expression',
        self._addressOf(value),
    )

  @ok.SET
  def _setOk(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ConditionalExpression::ok'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException('ok', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ConditionalExpression::ok
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ConditionalExpression2ok',
        self._addressOf(value),
    )

  @ko.SET
  def _setKo(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ConditionalExpression::ko'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException('ko', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ConditionalExpression::ko
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ConditionalExpression2ko',
        self._addressOf(value),
    )

  @questionToken.SET
  def _setQuestionToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ConditionalExpression::questionToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('questionToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ConditionalExpression::questionToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ConditionalExpression13questionToken',
        self._valueOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ConditionalExpression::colonToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ConditionalExpression::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ConditionalExpression10colonToken',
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
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode,
      QQmlJS.AST.ExpressionNode, QQmlJS.AST.ExpressionNode,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode,
      QQmlJS.AST.ExpressionNode, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode, NoneType,
      QQmlJS.AST.ExpressionNode,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode, NoneType,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, QQmlJS.AST.ExpressionNode,
      QQmlJS.AST.ExpressionNode,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, QQmlJS.AST.ExpressionNode,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType,
      QQmlJS.AST.ExpressionNode,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, QQmlJS.AST.ExpressionNode, QQmlJS.AST.ExpressionNode,
      QQmlJS.AST.ExpressionNode,
  )
  @overload(
      NoneType, QQmlJS.AST.ExpressionNode, QQmlJS.AST.ExpressionNode,
      NoneType,
  )
  @overload(
      NoneType, QQmlJS.AST.ExpressionNode, NoneType,
      QQmlJS.AST.ExpressionNode,
  )
  @overload(NoneType, QQmlJS.AST.ExpressionNode, NoneType, NoneType)
  @overload(
      NoneType, NoneType, QQmlJS.AST.ExpressionNode,
      QQmlJS.AST.ExpressionNode,
  )
  @overload(NoneType, NoneType, QQmlJS.AST.ExpressionNode, NoneType)
  @overload(NoneType, NoneType, NoneType, QQmlJS.AST.ExpressionNode)
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      e: Optional[QQmlJS.AST.ExpressionNode],
      t: Optional[QQmlJS.AST.ExpressionNode],
      f: Optional[QQmlJS.AST.ExpressionNode],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ConditionalExpression::ConditionalExpression(ExpressionNode
    *e, ExpressionNode *t, ExpressionNode *f)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-conditionalexpression.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    t : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ConditionalExpression::ConditionalExpression(
    #      ExpressionNode *e, ExpressionNode *t, ExpressionNode *f)
    self._noteCreation(ConditionalExpression, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST21ConditionalExpressionC1EPNS0_14ExpressionNod'
        'eES3_S3_',
        self._addressOf(pool), self._addressOf(e), self._addressOf(t),
        self._addressOf(f),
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
    Calls Qt's 'void QQmlJS::AST::ConditionalExpression::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-conditionalexpression.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ConditionalExpression::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST21ConditionalExpression7accept0EPNS0_11BaseVis'
        'itorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST21ConditionalExpression7accept0EPNS0_11B'
          'aseVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
