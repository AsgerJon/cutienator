"""
QQmlJS::AST::BinaryExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::BinaryExpression to be private: it declares the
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
  from typing import Never, Optional


class BinaryExpression(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::BinaryExpression: a plain Python object
  standing in front of one C++ QQmlJS::AST::BinaryExpression.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::BinaryExpression that has a ritual and
  that Python can call so far, 3 names in all: 'binaryExpressionCast',
  'firstSourceLocation', 'lastSourceLocation'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QQmlJS::AST::BinaryExpression that Python can read are
  attributes, 2 in all: 'op', 'operatorToken'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::BinaryExpression::BinaryExpression(ExpressionNode *l,
    int o, ExpressionNode *r)': names 'QQmlJS::AST::ExpressionNode', which
    has no cute class yet.
  - Qt's 'void QQmlJS::AST::BinaryExpression::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::BinaryExpression::left': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::BinaryExpression::right': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::BinaryExpression is created at the first use, not by
    'QQmlJS::AST::BinaryExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::BinaryExpression.
  - Each name of Qt's QQmlJS::AST::BinaryExpression that has no cute function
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
  __qt_class__ = 'QQmlJS::AST::BinaryExpression'

  #  A C++ QQmlJS::AST::BinaryExpression Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_BinaryExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::BinaryExpression, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  op = Field()
  operatorToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @op.GET
  def _getOp(self) -> int:
    """
    Reads Qt's data member 'int QQmlJS::AST::BinaryExpression::op'.
    """
    #  reads the data member int QQmlJS::AST::BinaryExpression::op
    return self.uglySide.call('ritual_get_6QQmlJS3AST16BinaryExpression2op')

  @operatorToken.GET
  def _getOperatorToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::BinaryExpression::operatorToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::BinaryExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::BinaryExpression::operatorToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16BinaryExpression13operatorToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::BinaryExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::BinaryExpression::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16BinaryExpression19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16BinaryExpression19firstSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::BinaryExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::BinaryExpression::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16BinaryExpression18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16BinaryExpression18lastSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @op.SET
  def _setOp(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJS::AST::BinaryExpression::op'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('op', value, int)
    #  writes the data member int QQmlJS::AST::BinaryExpression::op
    self.uglySide.call('ritual_set_6QQmlJS3AST16BinaryExpression2op', value)

  @operatorToken.SET
  def _setOperatorToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::BinaryExpression::operatorToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('operatorToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::BinaryExpression::operatorToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16BinaryExpression13operatorToken',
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
    Qt's 'QQmlJS::AST::BinaryExpression::BinaryExpression(ExpressionNode *l,
    int o, ExpressionNode *r)': names 'QQmlJS::AST::ExpressionNode', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.BinaryExpression.__init__' has no cute function yet. "
        "Qt's "
        "'QQmlJS::AST::BinaryExpression::BinaryExpression(ExpressionNode "
        "*l, int o, ExpressionNode *r)': names "
        "'QQmlJS::AST::ExpressionNode', which has no cute class yet.")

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

  def binaryExpressionCast(self) -> Optional[BinaryExpression]:
    """
    Calls Qt's 'BinaryExpression
    *QQmlJS::AST::BinaryExpression::binaryExpressionCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-binaryexpression.html

    Returns
    -------

    Optional[BinaryExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  BinaryExpression
    #      *QQmlJS::AST::BinaryExpression::binaryExpressionCast()
    ritual = 'ritual_ZN6QQmlJS3AST16BinaryExpression20binaryExpressionCastEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST16BinaryExpression20binaryExpressionCast'
          'Ev')
    address = self.uglySide.call(ritual)
    return BinaryExpression._cuteAt(address)

  @staticmethod
  def accept0(*__, **_) -> Never:
    """
    Qt's 'void QQmlJS::AST::BinaryExpression::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.BinaryExpression.accept0' has no cute function yet. "
        "Qt's 'void QQmlJS::AST::BinaryExpression::accept0(BaseVisitor "
        "*visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute "
        "class yet.")
