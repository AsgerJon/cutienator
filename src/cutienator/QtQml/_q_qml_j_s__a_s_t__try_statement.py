"""
QQmlJS::AST::TryStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::TryStatement to be private: it declares the class in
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


class TryStatement(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::TryStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::TryStatement.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::TryStatement is built on Qt's QQmlJS::AST::Statement, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::TryStatement that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QQmlJS::AST::TryStatement that Python
  can read are attributes, 4 in all: 'statement', 'catchExpression',
  'finallyExpression', 'tryToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::TryStatement is created at the first use, not by
    'QQmlJS::AST::TryStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::TryStatement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::TryStatement'

  #  A C++ QQmlJS::AST::TryStatement Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_TryStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::TryStatement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  statement = Field()
  catchExpression = Field()
  finallyExpression = Field()
  tryToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @statement.GET
  def _getStatement(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Reads Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::TryStatement::statement'.
    """
    #  reads the data member Statement * QQmlJS::AST::TryStatement::statement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12TryStatement9statement',
    )
    return QQmlJS.AST.Statement._cuteAt(address)

  @catchExpression.GET
  def _getCatchExpression(self) -> Optional[QQmlJS.AST.Catch]:
    """
    Reads Qt's data member 'QQmlJS::AST::Catch *
    QQmlJS::AST::TryStatement::catchExpression'.
    """
    #  reads the data member Catch *
    #      QQmlJS::AST::TryStatement::catchExpression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12TryStatement15catchExpression',
    )
    return QQmlJS.AST.Catch._cuteAt(address)

  @finallyExpression.GET
  def _getFinallyExpression(self) -> Optional[QQmlJS.AST.Finally]:
    """
    Reads Qt's data member 'QQmlJS::AST::Finally *
    QQmlJS::AST::TryStatement::finallyExpression'.
    """
    #  reads the data member Finally *
    #      QQmlJS::AST::TryStatement::finallyExpression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12TryStatement17finallyExpression',
    )
    return QQmlJS.AST.Finally._cuteAt(address)

  @tryToken.GET
  def _getTryToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::TryStatement::tryToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::TryStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::TryStatement::tryToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12TryStatement8tryToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::TryStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-trystatement.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::TryStatement::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12TryStatement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12TryStatement19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::TryStatement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-trystatement.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::TryStatement::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12TryStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12TryStatement18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @statement.SET
  def _setStatement(self, value: QQmlJS.AST.Statement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::TryStatement::statement'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Statement, NoneType)):
      raise TypeException('statement', value, QQmlJS.AST.Statement, NoneType)
    #  writes the data member Statement *
    #      QQmlJS::AST::TryStatement::statement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12TryStatement9statement',
        self._addressOf(value),
    )

  @catchExpression.SET
  def _setCatchExpression(self, value: QQmlJS.AST.Catch) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Catch *
    QQmlJS::AST::TryStatement::catchExpression'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Catch, NoneType)):
      raise TypeException(
          'catchExpression', value, QQmlJS.AST.Catch, NoneType)
    #  writes the data member Catch *
    #      QQmlJS::AST::TryStatement::catchExpression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12TryStatement15catchExpression',
        self._addressOf(value),
    )

  @finallyExpression.SET
  def _setFinallyExpression(self, value: QQmlJS.AST.Finally) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Finally *
    QQmlJS::AST::TryStatement::finallyExpression'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Finally, NoneType)):
      raise TypeException(
          'finallyExpression', value, QQmlJS.AST.Finally, NoneType)
    #  writes the data member Finally *
    #      QQmlJS::AST::TryStatement::finallyExpression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12TryStatement17finallyExpression',
        self._addressOf(value),
    )

  @tryToken.SET
  def _setTryToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::TryStatement::tryToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('tryToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::TryStatement::tryToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12TryStatement8tryToken',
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
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Statement,
      WAIT['QQmlJS.AST.Catch'], WAIT['QQmlJS.AST.Finally'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Statement,
      WAIT['QQmlJS.AST.Catch'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Statement, NoneType,
      WAIT['QQmlJS.AST.Finally'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Statement, NoneType, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Catch'],
      WAIT['QQmlJS.AST.Finally'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Catch'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType,
      WAIT['QQmlJS.AST.Finally'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, QQmlJS.AST.Statement, WAIT['QQmlJS.AST.Catch'],
      WAIT['QQmlJS.AST.Finally'],
  )
  @overload(
      NoneType, QQmlJS.AST.Statement, WAIT['QQmlJS.AST.Catch'], NoneType,
  )
  @overload(
      NoneType, QQmlJS.AST.Statement, NoneType, WAIT['QQmlJS.AST.Finally'],
  )
  @overload(NoneType, QQmlJS.AST.Statement, NoneType, NoneType)
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.Catch'],
      WAIT['QQmlJS.AST.Finally'],
  )
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.Catch'], NoneType)
  @overload(NoneType, NoneType, NoneType, WAIT['QQmlJS.AST.Finally'])
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      stmt: Optional[QQmlJS.AST.Statement],
      c: Optional[QQmlJS.AST.Catch],
      f: Optional[QQmlJS.AST.Finally],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch *c,
    Finally *f)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-trystatement.html#TryStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : Optional[QQmlJS.AST.Catch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QQmlJS.AST.Finally]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch *c,
    #      Finally *f)
    self._noteCreation(TryStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12TryStatementC1EPNS0_9StatementEPNS0_5CatchEP'
        'NS0_7FinallyE',
        self._addressOf(pool), self._addressOf(stmt), self._addressOf(c),
        self._addressOf(f),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Statement,
      WAIT['QQmlJS.AST.Finally'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Statement, NoneType)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Finally'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, QQmlJS.AST.Statement, WAIT['QQmlJS.AST.Finally'])
  @overload(NoneType, QQmlJS.AST.Statement, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.Finally'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      stmt: Optional[QQmlJS.AST.Statement],
      f: Optional[QQmlJS.AST.Finally],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Finally *f)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-trystatement.html#TryStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QQmlJS.AST.Finally]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Finally *f)
    self._noteCreation(TryStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12TryStatementC1EPNS0_9StatementEPNS0_7Finally'
        'E',
        self._addressOf(pool), self._addressOf(stmt), self._addressOf(f),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Statement,
      WAIT['QQmlJS.AST.Catch'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Catch'])
  @overload(NoneType, QQmlJS.AST.Statement, WAIT['QQmlJS.AST.Catch'])
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.Catch'])
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      stmt: Optional[QQmlJS.AST.Statement],
      c: Optional[QQmlJS.AST.Catch],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch *c)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-trystatement.html#TryStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : Optional[QQmlJS.AST.Catch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch *c)
    self._noteCreation(TryStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12TryStatementC1EPNS0_9StatementEPNS0_5CatchE',
        self._addressOf(pool), self._addressOf(stmt), self._addressOf(c),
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
    Calls Qt's 'void QQmlJS::AST::TryStatement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-trystatement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::TryStatement::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST12TryStatement7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST12TryStatement7accept0EPNS0_11BaseVisito'
          'rE')
    self.uglySide.call(ritual, self._addressOf(visitor))
