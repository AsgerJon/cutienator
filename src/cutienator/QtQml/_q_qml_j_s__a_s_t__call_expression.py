"""
QQmlJS::AST::CallExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::CallExpression to be private: it declares the class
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


class CallExpression(QQmlJS.AST.LeftHandSideExpression):
  """
  The cute side of Qt's QQmlJS::AST::CallExpression: a plain Python object
  standing in front of one C++ QQmlJS::AST::CallExpression.

  It is built on the cute 'QQmlJS::AST::LeftHandSideExpression', as Qt's
  QQmlJS::AST::CallExpression is built on Qt's
  QQmlJS::AST::LeftHandSideExpression, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::CallExpression that has a ritual and
  that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QQmlJS::AST::CallExpression
  that Python can read are attributes, 6 in all: 'base', 'arguments',
  'optionalToken', 'lparenToken', 'rparenToken', 'isOptional'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::CallExpression is created at the first use, not by
    'QQmlJS::AST::CallExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::CallExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::CallExpression'

  #  A C++ QQmlJS::AST::CallExpression Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_CallExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::CallExpression, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  base = Field()
  arguments = Field()
  optionalToken = Field()
  lparenToken = Field()
  rparenToken = Field()
  isOptional = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.GET
  def _getBase(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::CallExpression::base'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::CallExpression::base
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14CallExpression4base',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @arguments.GET
  def _getArguments(self) -> Optional[QQmlJS.AST.ArgumentList]:
    """
    Reads Qt's data member 'QQmlJS::AST::ArgumentList *
    QQmlJS::AST::CallExpression::arguments'.
    """
    #  reads the data member ArgumentList *
    #      QQmlJS::AST::CallExpression::arguments
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14CallExpression9arguments',
    )
    return QQmlJS.AST.ArgumentList._cuteAt(address)

  @optionalToken.GET
  def _getOptionalToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CallExpression::optionalToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::CallExpression. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::CallExpression::optionalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14CallExpression13optionalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CallExpression::lparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::CallExpression. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::CallExpression::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14CallExpression11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CallExpression::rparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::CallExpression. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::CallExpression::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14CallExpression11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @isOptional.GET
  def _getIsOptional(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJS::AST::CallExpression::isOptional'.
    """
    #  reads the data member bool QQmlJS::AST::CallExpression::isOptional
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST14CallExpression10isOptional',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::CallExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-callexpression.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::CallExpression::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST14CallExpression19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14CallExpression19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::CallExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-callexpression.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::CallExpression::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST14CallExpression18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14CallExpression18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.SET
  def _setBase(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::CallExpression::base'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException('base', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::CallExpression::base
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14CallExpression4base',
        self._addressOf(value),
    )

  @arguments.SET
  def _setArguments(self, value: QQmlJS.AST.ArgumentList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ArgumentList *
    QQmlJS::AST::CallExpression::arguments'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ArgumentList, NoneType)):
      raise TypeException(
          'arguments', value, QQmlJS.AST.ArgumentList, NoneType)
    #  writes the data member ArgumentList *
    #      QQmlJS::AST::CallExpression::arguments
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14CallExpression9arguments',
        self._addressOf(value),
    )

  @optionalToken.SET
  def _setOptionalToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CallExpression::optionalToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('optionalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::CallExpression::optionalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14CallExpression13optionalToken',
        self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CallExpression::lparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::CallExpression::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14CallExpression11lparenToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CallExpression::rparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::CallExpression::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14CallExpression11rparenToken',
        self._valueOf(value),
    )

  @isOptional.SET
  def _setIsOptional(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJS::AST::CallExpression::isOptional'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isOptional', value, bool)
    #  writes the data member bool QQmlJS::AST::CallExpression::isOptional
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14CallExpression10isOptional', value,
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
      WAIT['QQmlJS.AST.ArgumentList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.ExpressionNode, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ArgumentList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, QQmlJS.AST.ExpressionNode, WAIT['QQmlJS.AST.ArgumentList'],
  )
  @overload(NoneType, QQmlJS.AST.ExpressionNode, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.ArgumentList'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      b: Optional[QQmlJS.AST.ExpressionNode],
      a: Optional[QQmlJS.AST.ArgumentList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::CallExpression::CallExpression(ExpressionNode *b,
    ArgumentList *a)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-callexpression.html#CallExpression

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    b : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a : Optional[QQmlJS.AST.ArgumentList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::CallExpression::CallExpression(ExpressionNode *b,
    #      ArgumentList *a)
    self._noteCreation(CallExpression, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST14CallExpressionC1EPNS0_14ExpressionNodeEPNS0_'
        '12ArgumentListE',
        self._addressOf(pool), self._addressOf(b), self._addressOf(a),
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
    Calls Qt's 'void QQmlJS::AST::CallExpression::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-callexpression.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::CallExpression::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST14CallExpression7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST14CallExpression7accept0EPNS0_11BaseVisi'
          'torE')
    self.uglySide.call(ritual, self._addressOf(visitor))
