"""
QQmlJS::AST::ForStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ForStatement to be private: it declares the class in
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


class ForStatement(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::ForStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::ForStatement.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::ForStatement is built on Qt's QQmlJS::AST::Statement, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ForStatement that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlJS::AST::ForStatement that Python
  can read are attributes, 10 in all: 'initialiser', 'declarations',
  'condition', 'expression', 'statement', 'forToken', 'lparenToken',
  'firstSemicolonToken', 'secondSemicolonToken', 'rparenToken'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ForStatement is created at the first use, not by
    'QQmlJS::AST::ForStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ForStatement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ForStatement'

  #  A C++ QQmlJS::AST::ForStatement Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ForStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ForStatement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  initialiser = Field()
  declarations = Field()
  condition = Field()
  expression = Field()
  statement = Field()
  forToken = Field()
  lparenToken = Field()
  firstSemicolonToken = Field()
  secondSemicolonToken = Field()
  rparenToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initialiser.GET
  def _getInitialiser(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForStatement::initialiser'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ForStatement::initialiser
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement11initialiser',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @declarations.GET
  def _getDeclarations(self) -> Optional[QQmlJS.AST.VariableDeclarationList]:
    """
    Reads Qt's data member 'QQmlJS::AST::VariableDeclarationList *
    QQmlJS::AST::ForStatement::declarations'.
    """
    #  reads the data member VariableDeclarationList *
    #      QQmlJS::AST::ForStatement::declarations
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement12declarations',
    )
    return QQmlJS.AST.VariableDeclarationList._cuteAt(address)

  @condition.GET
  def _getCondition(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForStatement::condition'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ForStatement::condition
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement9condition',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForStatement::expression'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ForStatement::expression
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement10expression',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @statement.GET
  def _getStatement(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Reads Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::ForStatement::statement'.
    """
    #  reads the data member Statement * QQmlJS::AST::ForStatement::statement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement9statement',
    )
    return QQmlJS.AST.Statement._cuteAt(address)

  @forToken.GET
  def _getForToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::forToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::ForStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForStatement::forToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement8forToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::lparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ForStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForStatement::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @firstSemicolonToken.GET
  def _getFirstSemicolonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::firstSemicolonToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ForStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForStatement::firstSemicolonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement19firstSemicolonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @secondSemicolonToken.GET
  def _getSecondSemicolonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::secondSemicolonToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ForStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForStatement::secondSemicolonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement20secondSemicolonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::rparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ForStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ForStatement::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ForStatement11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ForStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-forstatement.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ForStatement::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12ForStatement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12ForStatement19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ForStatement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-forstatement.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ForStatement::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12ForStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12ForStatement18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initialiser.SET
  def _setInitialiser(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForStatement::initialiser'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'initialiser', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ForStatement::initialiser
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement11initialiser',
        self._addressOf(value),
    )

  @declarations.SET
  def _setDeclarations(
      self,
      value: QQmlJS.AST.VariableDeclarationList,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::VariableDeclarationList *
    QQmlJS::AST::ForStatement::declarations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.VariableDeclarationList, NoneType)):
      raise TypeException(
          'declarations', value, QQmlJS.AST.VariableDeclarationList, NoneType)
    #  writes the data member VariableDeclarationList *
    #      QQmlJS::AST::ForStatement::declarations
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement12declarations',
        self._addressOf(value),
    )

  @condition.SET
  def _setCondition(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForStatement::condition'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'condition', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ForStatement::condition
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement9condition',
        self._addressOf(value),
    )

  @expression.SET
  def _setExpression(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ForStatement::expression'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'expression', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ForStatement::expression
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement10expression',
        self._addressOf(value),
    )

  @statement.SET
  def _setStatement(self, value: QQmlJS.AST.Statement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::ForStatement::statement'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Statement, NoneType)):
      raise TypeException('statement', value, QQmlJS.AST.Statement, NoneType)
    #  writes the data member Statement *
    #      QQmlJS::AST::ForStatement::statement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement9statement',
        self._addressOf(value),
    )

  @forToken.SET
  def _setForToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::forToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('forToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForStatement::forToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement8forToken',
        self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::lparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForStatement::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement11lparenToken',
        self._valueOf(value),
    )

  @firstSemicolonToken.SET
  def _setFirstSemicolonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::firstSemicolonToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'firstSemicolonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForStatement::firstSemicolonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement19firstSemicolonToken',
        self._valueOf(value),
    )

  @secondSemicolonToken.SET
  def _setSecondSemicolonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::secondSemicolonToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'secondSemicolonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForStatement::secondSemicolonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement20secondSemicolonToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ForStatement::rparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ForStatement::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ForStatement11rparenToken',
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
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      NoneType, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType,
      NoneType,
  )
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
      NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType,
  )
  @overload(NoneType, NoneType, NoneType, NoneType, QQmlJS.AST.Statement)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      i: Optional[QQmlJS.AST.ExpressionNode],
      c: Optional[QQmlJS.AST.ExpressionNode],
      e: Optional[QQmlJS.AST.ExpressionNode],
      stmt: Optional[QQmlJS.AST.Statement],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ForStatement::ForStatement(ExpressionNode *i,
    ExpressionNode *c, ExpressionNode *e, Statement *stmt)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-forstatement.html#ForStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    i : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ForStatement::ForStatement(ExpressionNode *i,
    #      ExpressionNode *c, ExpressionNode *e, Statement *stmt)
    self._noteCreation(ForStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12ForStatementC1EPNS0_14ExpressionNodeES3_S3_P'
        'NS0_9StatementE',
        self._addressOf(pool), self._addressOf(i), self._addressOf(c),
        self._addressOf(e), self._addressOf(stmt),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      NoneType, WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      NoneType, NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
      NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], WAIT['QQmlJS.AST.ExpressionNode'],
      NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'],
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType, NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'], NoneType,
      NoneType, QQmlJS.AST.Statement,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'], NoneType,
      NoneType, NoneType,
  )
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      vlist: Optional[QQmlJS.AST.VariableDeclarationList],
      c: Optional[QQmlJS.AST.ExpressionNode],
      e: Optional[QQmlJS.AST.ExpressionNode],
      stmt: Optional[QQmlJS.AST.Statement],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ForStatement::ForStatement(VariableDeclarationList *vlist,
    ExpressionNode *c, ExpressionNode *e, Statement *stmt)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-forstatement.html#ForStatement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    vlist : Optional[QQmlJS.AST.VariableDeclarationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ForStatement::ForStatement(VariableDeclarationList
    #      *vlist, ExpressionNode *c, ExpressionNode *e, Statement *stmt)
    self._noteCreation(ForStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12ForStatementC1EPNS0_23VariableDeclarationLis'
        'tEPNS0_14ExpressionNodeES5_PNS0_9StatementE',
        self._addressOf(pool), self._addressOf(vlist), self._addressOf(c),
        self._addressOf(e), self._addressOf(stmt),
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
    Calls Qt's 'void QQmlJS::AST::ForStatement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-forstatement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ForStatement::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST12ForStatement7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST12ForStatement7accept0EPNS0_11BaseVisito'
          'rE')
    self.uglySide.call(ritual, self._addressOf(visitor))
