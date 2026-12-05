"""
QQmlJS::AST::ArgumentList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ArgumentList to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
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


class ArgumentList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::ArgumentList: a plain Python object
  standing in front of one C++ QQmlJS::AST::ArgumentList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::ArgumentList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ArgumentList that has a ritual and that
  Python can call so far, 4 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation', 'finish'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlJS::AST::ArgumentList that Python
  can read are attributes, 4 in all: 'expression', 'next', 'commaToken',
  'spreadToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ArgumentList is created at the first use, not by
    'QQmlJS::AST::ArgumentList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ArgumentList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ArgumentList'

  #  A C++ QQmlJS::AST::ArgumentList Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ArgumentList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ArgumentList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  expression = Field()
  next = Field()
  commaToken = Field()
  spreadToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ArgumentList::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ArgumentList::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ArgumentList10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[ArgumentList]:
    """
    Reads Qt's data member 'QQmlJS::AST::ArgumentList *
    QQmlJS::AST::ArgumentList::next'.
    """
    #  reads the data member ArgumentList * QQmlJS::AST::ArgumentList::next
    address = self.uglySide.call('ritual_get_6QQmlJS3AST12ArgumentList4next')
    return ArgumentList._cuteAt(address)

  @commaToken.GET
  def _getCommaToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArgumentList::commaToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::ArgumentList. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ArgumentList::commaToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ArgumentList10commaToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @spreadToken.GET
  def _getSpreadToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArgumentList::spreadToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ArgumentList. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ArgumentList::spreadToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ArgumentList11spreadToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ArgumentList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-argumentlist.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ArgumentList::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12ArgumentList19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12ArgumentList19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ArgumentList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-argumentlist.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ArgumentList::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12ArgumentList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12ArgumentList18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.SET
  def _setExpression(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ArgumentList::expression'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ArgumentList::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ArgumentList10expression',
        self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: ArgumentList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ArgumentList *
    QQmlJS::AST::ArgumentList::next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (ArgumentList, NoneType)):
      raise TypeException('next', value, ArgumentList, NoneType)
    #  writes the data member ArgumentList * QQmlJS::AST::ArgumentList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ArgumentList4next', self._addressOf(value),
    )

  @commaToken.SET
  def _setCommaToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArgumentList::commaToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('commaToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ArgumentList::commaToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ArgumentList10commaToken',
        self._valueOf(value),
    )

  @spreadToken.SET
  def _setSpreadToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArgumentList::spreadToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('spreadToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ArgumentList::spreadToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ArgumentList11spreadToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      e: Optional[QQmlJS.AST.ExpressionNode],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ArgumentList::ArgumentList(ExpressionNode *e)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-argumentlist.html#ArgumentList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ArgumentList::ArgumentList(ExpressionNode *e)
    self._noteCreation(ArgumentList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12ArgumentListC1EPNS0_14ExpressionNodeE',
        self._addressOf(pool), self._addressOf(e),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[ArgumentList],
      e: Optional[QQmlJS.AST.ExpressionNode],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ArgumentList::ArgumentList(ArgumentList *previous,
    ExpressionNode *e)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-argumentlist.html#ArgumentList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[ArgumentList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ArgumentList::ArgumentList(ArgumentList *previous,
    #      ExpressionNode *e)
    self._noteCreation(ArgumentList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12ArgumentListC1EPS1_PNS0_14ExpressionNodeE',
        self._addressOf(pool), self._addressOf(previous), self._addressOf(e),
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
    Calls Qt's 'void QQmlJS::AST::ArgumentList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-argumentlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ArgumentList::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST12ArgumentList7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST12ArgumentList7accept0EPNS0_11BaseVisito'
          'rE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[ArgumentList]:
    """
    Calls Qt's 'ArgumentList *QQmlJS::AST::ArgumentList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-argumentlist.html#finish

    Returns
    -------

    Optional[ArgumentList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ArgumentList *QQmlJS::AST::ArgumentList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST12ArgumentList6finishEv',
    )
    return ArgumentList._cuteAt(address)
