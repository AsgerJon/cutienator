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

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TryStatement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::TryStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::TryStatement.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::TryStatement that has a ritual and that
  Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlJS::AST::TryStatement that Python can read are attributes, 3 in all:
  'catchExpression', 'finallyExpression', 'tryToken'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch *c,
    Finally *f)': names 'QQmlJS::AST::Statement', which has no cute class
    yet.
  - Qt's 'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Finally
    *f)': names 'QQmlJS::AST::Statement', which has no cute class yet.
  - Qt's 'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch
    *c)': names 'QQmlJS::AST::Statement', which has no cute class yet.
  - Qt's 'void QQmlJS::AST::TryStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
  - Qt's 'reads the data member Statement *
    QQmlJS::AST::TryStatement::statement': gives 'QQmlJS::AST::Statement',
    which has no cute class yet.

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
  - Each name of Qt's QQmlJS::AST::TryStatement that has no cute function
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
  __qt_class__ = 'QQmlJS::AST::TryStatement'

  #  A C++ QQmlJS::AST::TryStatement Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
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
  catchExpression = Field()
  finallyExpression = Field()
  tryToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch
      *c, Finally *f)': names 'QQmlJS::AST::Statement', which has no cute
      class yet.
    - Qt's 'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Finally
      *f)': names 'QQmlJS::AST::Statement', which has no cute class yet.
    - Qt's 'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch
      *c)': names 'QQmlJS::AST::Statement', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.TryStatement.__init__' has no cute function yet. Qt's "
        "'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Catch "
        "*c, Finally *f)': names 'QQmlJS::AST::Statement', which has no "
        "cute class yet. Qt's "
        "'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, Finally "
        "*f)': names 'QQmlJS::AST::Statement', which has no cute class yet. "
        "Qt's 'QQmlJS::AST::TryStatement::TryStatement(Statement *stmt, "
        "Catch *c)': names 'QQmlJS::AST::Statement', which has no cute "
        "class yet.")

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
    Qt's 'void QQmlJS::AST::TryStatement::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.TryStatement.accept0' has no cute function yet. Qt's "
        "'void QQmlJS::AST::TryStatement::accept0(BaseVisitor *visitor)': "
        "names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.")
