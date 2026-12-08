"""
QQmlJS::AST::IfStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::IfStatement to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class IfStatement(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::IfStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::IfStatement.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::IfStatement is built on Qt's QQmlJS::AST::Statement, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::IfStatement that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::AST::IfStatement that Python can read are
  attributes, 7 in all: 'expression', 'ok', 'ko', 'ifToken', 'lparenToken',
  'rparenToken', 'elseToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::IfStatement is created at the first use, not by
    'QQmlJS::AST::IfStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::IfStatement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::IfStatement'

  #  A C++ QQmlJS::AST::IfStatement Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_IfStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::IfStatement, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  expression = Field()
  ok = Field()
  ko = Field()
  ifToken = Field()
  lparenToken = Field()
  rparenToken = Field()
  elseToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::IfStatement::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::IfStatement::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11IfStatement10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @ok.GET
  def _getOk(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Reads Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::IfStatement::ok'.
    """
    #  reads the data member Statement * QQmlJS::AST::IfStatement::ok
    address = self.uglySide.call('ritual_get_6QQmlJS3AST11IfStatement2ok')
    return QQmlJS.AST.Statement._cuteAt(address)

  @ko.GET
  def _getKo(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Reads Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::IfStatement::ko'.
    """
    #  reads the data member Statement * QQmlJS::AST::IfStatement::ko
    address = self.uglySide.call('ritual_get_6QQmlJS3AST11IfStatement2ko')
    return QQmlJS.AST.Statement._cuteAt(address)

  @ifToken.GET
  def _getIfToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::ifToken' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::AST::IfStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation QQmlJS::AST::IfStatement::ifToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11IfStatement7ifToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::lparenToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::IfStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::IfStatement::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11IfStatement11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::rparenToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::IfStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::IfStatement::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11IfStatement11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @elseToken.GET
  def _getElseToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::elseToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::IfStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::IfStatement::elseToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11IfStatement9elseToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::IfStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-ifstatement.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::IfStatement::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11IfStatement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST11IfStatement19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::IfStatement::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-ifstatement.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::IfStatement::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11IfStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST11IfStatement18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expression.SET
  def _setExpression(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::IfStatement::expression'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::IfStatement::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11IfStatement10expression',
        self._addressOf(value),
    )

  @ok.SET
  def _setOk(self, value: QQmlJS.AST.Statement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::IfStatement::ok'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Statement, NoneType)):
      raise TypeException('ok', value, QQmlJS.AST.Statement, NoneType)
    #  writes the data member Statement * QQmlJS::AST::IfStatement::ok
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11IfStatement2ok', self._addressOf(value),
    )

  @ko.SET
  def _setKo(self, value: QQmlJS.AST.Statement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::IfStatement::ko'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Statement, NoneType)):
      raise TypeException('ko', value, QQmlJS.AST.Statement, NoneType)
    #  writes the data member Statement * QQmlJS::AST::IfStatement::ko
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11IfStatement2ko', self._addressOf(value),
    )

  @ifToken.SET
  def _setIfToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::ifToken'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('ifToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::IfStatement::ifToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11IfStatement7ifToken', self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::lparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::IfStatement::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11IfStatement11lparenToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::rparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::IfStatement::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11IfStatement11rparenToken',
        self._valueOf(value),
    )

  @elseToken.SET
  def _setElseToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::IfStatement::elseToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('elseToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::IfStatement::elseToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11IfStatement9elseToken',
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
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, QQmlJS.AST.Statement)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType)
  @overload(NoneType, NoneType, QQmlJS.AST.Statement)
  @overload(NoneType, NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement, QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, QQmlJS.AST.Statement,
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, QQmlJS.AST.Statement, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, QQmlJS.AST.Statement,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
      QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
      NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType)
  @overload(NoneType, NoneType, QQmlJS.AST.Statement, QQmlJS.AST.Statement)
  @overload(NoneType, NoneType, QQmlJS.AST.Statement, NoneType)
  @overload(NoneType, NoneType, NoneType, QQmlJS.AST.Statement)
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      e: Optional[QQmlJS.AST.ExpressionNode],
      t: Optional[QQmlJS.AST.Statement],
      f: Optional[QQmlJS.AST.Statement] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::IfStatement::IfStatement(ExpressionNode *e, Statement *t,
    Statement *f)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-ifstatement.html#IfStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    t : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlJS::AST::IfStatement::IfStatement(ExpressionNode *e, Statement *t,
    #      Statement *f)
    self._noteCreation(IfStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST11IfStatementC1EPNS0_14ExpressionNodeEPNS0_9St'
        'atementES5_',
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
    Calls Qt's 'void QQmlJS::AST::IfStatement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-ifstatement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::IfStatement::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST11IfStatement7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST11IfStatement7accept0EPNS0_11BaseVisitor'
          'E')
    self.uglySide.call(ritual, self._addressOf(visitor))
