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

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ForStatement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::ForStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::ForStatement.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ForStatement that has a ritual and that
  Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlJS::AST::ForStatement that Python can read are attributes, 6 in all:
  'declarations', 'forToken', 'lparenToken', 'firstSemicolonToken',
  'secondSemicolonToken', 'rparenToken'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::ForStatement::ForStatement(ExpressionNode *i,
    ExpressionNode *c, ExpressionNode *e, Statement *stmt)': names
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'QQmlJS::AST::ForStatement::ForStatement(VariableDeclarationList
    *vlist, ExpressionNode *c, ExpressionNode *e, Statement *stmt)': names
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'void QQmlJS::AST::ForStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::ForStatement::initialiser': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::ForStatement::condition': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::ForStatement::expression': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'reads the data member Statement *
    QQmlJS::AST::ForStatement::statement': gives 'QQmlJS::AST::Statement',
    which has no cute class yet.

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
  - Each name of Qt's QQmlJS::AST::ForStatement that has no cute function
    yet, '__init__', 'accept0', holds a function that raises
    'NotImplementedError', and its docstring says why.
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

  #  A C++ QQmlJS::AST::ForStatement Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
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
  declarations = Field()
  forToken = Field()
  lparenToken = Field()
  firstSemicolonToken = Field()
  secondSemicolonToken = Field()
  rparenToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QQmlJS::AST::ForStatement::ForStatement(ExpressionNode *i,
      ExpressionNode *c, ExpressionNode *e, Statement *stmt)': names
      'QQmlJS::AST::ExpressionNode', which has no cute class yet.
    - Qt's 'QQmlJS::AST::ForStatement::ForStatement(VariableDeclarationList
      *vlist, ExpressionNode *c, ExpressionNode *e, Statement *stmt)': names
      'QQmlJS::AST::ExpressionNode', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.ForStatement.__init__' has no cute function yet. Qt's "
        "'QQmlJS::AST::ForStatement::ForStatement(ExpressionNode *i, "
        "ExpressionNode *c, ExpressionNode *e, Statement *stmt)': names "
        "'QQmlJS::AST::ExpressionNode', which has no cute class yet. Qt's "
        "'QQmlJS::AST::ForStatement::ForStatement(VariableDeclarationList "
        "*vlist, ExpressionNode *c, ExpressionNode *e, Statement *stmt)': "
        "names 'QQmlJS::AST::ExpressionNode', which has no cute class yet.")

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

  @staticmethod
  def accept0(*__, **_) -> Never:
    """
    Qt's 'void QQmlJS::AST::ForStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.ForStatement.accept0' has no cute function yet. Qt's "
        "'void QQmlJS::AST::ForStatement::accept0(BaseVisitor *visitor)': "
        "names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.")
