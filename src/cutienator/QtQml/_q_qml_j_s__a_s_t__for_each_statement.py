"""
QQmlJS::AST::ForEachStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ForEachStatement to be private: it declares the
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


class ForEachStatement(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::ForEachStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::ForEachStatement.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::ForEachStatement is built on Qt's QQmlJS::AST::Statement, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ForEachStatement that has a ritual and
  that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'declaration'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::ForEachStatement that Python can read are attributes, 8 in
  all: 'lhs', 'expression', 'statement', 'forToken', 'lparenToken',
  'inOfToken', 'rparenToken', 'type'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ForEachStatement is created at the first use, not by
    'QQmlJS::AST::ForEachStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ForEachStatement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ForEachStatement'

  #  A C++ QQmlJS::AST::ForEachStatement Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ForEachStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ForEachStatement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lhs = Field()
  expression = Field()
  statement = Field()
  forToken = Field()
  lparenToken = Field()
  inOfToken = Field()
  rparenToken = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lhs.GET
  def _getLhs(self) -> Optional[QQmlJS.AST.Node]:
    """
    Reads Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::ForEachStatement::lhs'.
    """
    #  reads the data member Node * QQmlJS::AST::ForEachStatement::lhs
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement3lhs',
    )
    return QQmlJS.AST.Node._cuteAt(address)

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForEachStatement::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ForEachStatement::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @statement.GET
  def _getStatement(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Reads Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::ForEachStatement::statement'.
    """
    #  reads the data member Statement *
    #      QQmlJS::AST::ForEachStatement::statement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement9statement',
    )
    return QQmlJS.AST.Statement._cuteAt(address)

  @forToken.GET
  def _getForToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::forToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ForEachStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::forToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement8forToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::lparenToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ForEachStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @inOfToken.GET
  def _getInOfToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::inOfToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ForEachStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::inOfToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement9inOfToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::rparenToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ForEachStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @type.GET
  def _getType(self) -> QQmlJS.AST.ForEachType:
    """
    Reads Qt's data member 'QQmlJS::AST::ForEachType
    QQmlJS::AST::ForEachStatement::type'.
    """
    #  reads the data member ForEachType QQmlJS::AST::ForEachStatement::type
    return QQmlJS.AST.ForEachType(self.uglySide.call(
        'ritual_get_6QQmlJS3AST16ForEachStatement4type',
    ))

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ForEachStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-foreachstatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ForEachStatement::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16ForEachStatement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16ForEachStatement19firstSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ForEachStatement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-foreachstatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ForEachStatement::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16ForEachStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16ForEachStatement18lastSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def declaration(self) -> Optional[QQmlJS.AST.PatternElement]:
    """
    Calls Qt's 'PatternElement *QQmlJS::AST::ForEachStatement::declaration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-foreachstatement.html#declaration

    Returns
    -------

    Optional[QQmlJS.AST.PatternElement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PatternElement *QQmlJS::AST::ForEachStatement::declaration() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST16ForEachStatement11declarationEv',
    )
    return QQmlJS.AST.PatternElement._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lhs.SET
  def _setLhs(self, value: QQmlJS.AST.Node) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::ForEachStatement::lhs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Node, NoneType)):
      raise TypeException('lhs', value, QQmlJS.AST.Node, NoneType)
    #  writes the data member Node * QQmlJS::AST::ForEachStatement::lhs
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement3lhs',
        self._addressOf(value),
    )

  @expression.SET
  def _setExpression(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForEachStatement::expression'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ForEachStatement::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement10expression',
        self._addressOf(value),
    )

  @statement.SET
  def _setStatement(self, value: QQmlJS.AST.Statement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::ForEachStatement::statement'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Statement, NoneType)):
      raise TypeException('statement', value, QQmlJS.AST.Statement, NoneType)
    #  writes the data member Statement *
    #      QQmlJS::AST::ForEachStatement::statement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement9statement',
        self._addressOf(value),
    )

  @forToken.SET
  def _setForToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::forToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('forToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::forToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement8forToken',
        self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::lparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement11lparenToken',
        self._valueOf(value),
    )

  @inOfToken.SET
  def _setInOfToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::inOfToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('inOfToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::inOfToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement9inOfToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForEachStatement::rparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForEachStatement::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement11rparenToken',
        self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: QQmlJS.AST.ForEachType) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ForEachType
    QQmlJS::AST::ForEachStatement::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.AST.ForEachType):
      raise TypeException('type', value, QQmlJS.AST.ForEachType)
    #  writes the data member ForEachType QQmlJS::AST::ForEachStatement::type
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16ForEachStatement4type', value.value,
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
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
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
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, QQmlJS.AST.Statement,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType)
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType)
  @overload(NoneType, NoneType, NoneType, QQmlJS.AST.Statement)
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      i: Optional[QQmlJS.AST.ExpressionNode],
      e: Optional[QQmlJS.AST.ExpressionNode],
      stmt: Optional[QQmlJS.AST.Statement],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ForEachStatement::ForEachStatement(ExpressionNode *i,
    ExpressionNode *e, Statement *stmt)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-foreachstatement.html#ForEachStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    i : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ForEachStatement::ForEachStatement(ExpressionNode *i,
    #      ExpressionNode *e, Statement *stmt)
    self._noteCreation(ForEachStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16ForEachStatementC1EPNS0_14ExpressionNodeES3_'
        'PNS0_9StatementE',
        self._addressOf(pool), self._addressOf(i), self._addressOf(e),
        self._addressOf(stmt),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternElement'],
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternElement'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternElement'], NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternElement'], NoneType,
      NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.PatternElement'],
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.PatternElement'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.PatternElement'], NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(NoneType, WAIT['QQmlJS.AST.PatternElement'], NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      v: Optional[QQmlJS.AST.PatternElement],
      e: Optional[QQmlJS.AST.ExpressionNode],
      stmt: Optional[QQmlJS.AST.Statement],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ForEachStatement::ForEachStatement(PatternElement *v,
    ExpressionNode *e, Statement *stmt)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-foreachstatement.html#ForEachStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    v : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ForEachStatement::ForEachStatement(PatternElement *v,
    #      ExpressionNode *e, Statement *stmt)
    self._noteCreation(ForEachStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16ForEachStatementC1EPNS0_14PatternElementEPNS'
        '0_14ExpressionNodeEPNS0_9StatementE',
        self._addressOf(pool), self._addressOf(v), self._addressOf(e),
        self._addressOf(stmt),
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
    Calls Qt's 'void QQmlJS::AST::ForEachStatement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-foreachstatement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ForEachStatement::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST16ForEachStatement7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST16ForEachStatement7accept0EPNS0_11BaseVi'
          'sitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
