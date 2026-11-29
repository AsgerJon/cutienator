"""
QQmlJS::AST::DoWhileStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::DoWhileStatement to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class DoWhileStatement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::DoWhileStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::DoWhileStatement.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::DoWhileStatement that has a ritual and
  that Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlJS::AST::DoWhileStatement that Python can read are attributes, 5 in
  all: 'doToken', 'whileToken', 'lparenToken', 'rparenToken',
  'semicolonToken'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::DoWhileStatement::DoWhileStatement(Statement *stmt,
    ExpressionNode *e)': names 'QQmlJS::AST::Statement', which has no cute
    class yet.
  - Qt's 'void QQmlJS::AST::DoWhileStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
  - Qt's 'reads the data member Statement *
    QQmlJS::AST::DoWhileStatement::statement': gives
    'QQmlJS::AST::Statement', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::DoWhileStatement::expression': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::DoWhileStatement is created at the first use, not by
    'QQmlJS::AST::DoWhileStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::DoWhileStatement.
  - Each name of Qt's QQmlJS::AST::DoWhileStatement that has no cute function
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
  __qt_class__ = 'QQmlJS::AST::DoWhileStatement'

  #  A C++ QQmlJS::AST::DoWhileStatement Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_DoWhileStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::DoWhileStatement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  doToken = Field()
  whileToken = Field()
  lparenToken = Field()
  rparenToken = Field()
  semicolonToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @doToken.GET
  def _getDoToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::doToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::DoWhileStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::doToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16DoWhileStatement7doToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @whileToken.GET
  def _getWhileToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::whileToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::DoWhileStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::whileToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16DoWhileStatement10whileToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::lparenToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::DoWhileStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16DoWhileStatement11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::rparenToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::DoWhileStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16DoWhileStatement11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @semicolonToken.GET
  def _getSemicolonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::semicolonToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::DoWhileStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::semicolonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16DoWhileStatement14semicolonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::DoWhileStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-dowhilestatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::DoWhileStatement::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16DoWhileStatement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16DoWhileStatement19firstSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::DoWhileStatement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-dowhilestatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::DoWhileStatement::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16DoWhileStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16DoWhileStatement18lastSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @doToken.SET
  def _setDoToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::doToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('doToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::doToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16DoWhileStatement7doToken',
        self._valueOf(value),
    )

  @whileToken.SET
  def _setWhileToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::whileToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('whileToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::whileToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16DoWhileStatement10whileToken',
        self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::lparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16DoWhileStatement11lparenToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::rparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16DoWhileStatement11rparenToken',
        self._valueOf(value),
    )

  @semicolonToken.SET
  def _setSemicolonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DoWhileStatement::semicolonToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('semicolonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::DoWhileStatement::semicolonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16DoWhileStatement14semicolonToken',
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
    Qt's 'QQmlJS::AST::DoWhileStatement::DoWhileStatement(Statement *stmt,
    ExpressionNode *e)': names 'QQmlJS::AST::Statement', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.DoWhileStatement.__init__' has no cute function yet. "
        "Qt's 'QQmlJS::AST::DoWhileStatement::DoWhileStatement(Statement "
        "*stmt, ExpressionNode *e)': names 'QQmlJS::AST::Statement', which "
        "has no cute class yet.")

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
    Qt's 'void QQmlJS::AST::DoWhileStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.DoWhileStatement.accept0' has no cute function yet. "
        "Qt's 'void QQmlJS::AST::DoWhileStatement::accept0(BaseVisitor "
        "*visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute "
        "class yet.")
