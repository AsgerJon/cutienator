"""
QQmlJS::AST::WithStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::WithStatement to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class WithStatement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::WithStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::WithStatement.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::WithStatement that has a ritual and
  that Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlJS::AST::WithStatement that Python can read are attributes, 3 in all:
  'withToken', 'lparenToken', 'rparenToken'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::WithStatement::WithStatement(ExpressionNode *e,
    Statement *stmt)': names 'QQmlJS::AST::ExpressionNode', which has no cute
    class yet.
  - Qt's 'void QQmlJS::AST::WithStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::WithStatement::expression': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'reads the data member Statement *
    QQmlJS::AST::WithStatement::statement': gives 'QQmlJS::AST::Statement',
    which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::WithStatement is created at the first use, not by
    'QQmlJS::AST::WithStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::WithStatement.
  - Each name of Qt's QQmlJS::AST::WithStatement that has no cute function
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
  __qt_class__ = 'QQmlJS::AST::WithStatement'

  #  A C++ QQmlJS::AST::WithStatement Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_WithStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::WithStatement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  withToken = Field()
  lparenToken = Field()
  rparenToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @withToken.GET
  def _getWithToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::WithStatement::withToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::WithStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::WithStatement::withToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13WithStatement9withToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::WithStatement::lparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::WithStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::WithStatement::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13WithStatement11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::WithStatement::rparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::WithStatement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::WithStatement::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13WithStatement11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::WithStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-withstatement.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::WithStatement::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13WithStatement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13WithStatement19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::WithStatement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-withstatement.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::WithStatement::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13WithStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13WithStatement18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @withToken.SET
  def _setWithToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::WithStatement::withToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('withToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::WithStatement::withToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13WithStatement9withToken',
        self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::WithStatement::lparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::WithStatement::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13WithStatement11lparenToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::WithStatement::rparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::WithStatement::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13WithStatement11rparenToken',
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
    Qt's 'QQmlJS::AST::WithStatement::WithStatement(ExpressionNode *e,
    Statement *stmt)': names 'QQmlJS::AST::ExpressionNode', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.WithStatement.__init__' has no cute function yet. Qt's "
        "'QQmlJS::AST::WithStatement::WithStatement(ExpressionNode *e, "
        "Statement *stmt)': names 'QQmlJS::AST::ExpressionNode', which has "
        "no cute class yet.")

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
    Qt's 'void QQmlJS::AST::WithStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.WithStatement.accept0' has no cute function yet. Qt's "
        "'void QQmlJS::AST::WithStatement::accept0(BaseVisitor *visitor)': "
        "names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.")
