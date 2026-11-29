"""
QQmlJS::AST::ArrayMemberExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ArrayMemberExpression to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class ArrayMemberExpression(QQmlJS.AST.LeftHandSideExpression):
  """
  The cute side of Qt's QQmlJS::AST::ArrayMemberExpression: a plain Python
  object standing in front of one C++ QQmlJS::AST::ArrayMemberExpression.

  It is built on the cute 'QQmlJS::AST::LeftHandSideExpression', as Qt's
  QQmlJS::AST::ArrayMemberExpression is built on Qt's
  QQmlJS::AST::LeftHandSideExpression, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ArrayMemberExpression that has a ritual
  and that Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlJS::AST::ArrayMemberExpression that Python can read are attributes, 4
  in all: 'optionalToken', 'lbracketToken', 'rbracketToken', 'isOptional';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlJS::AST::ArrayMemberExpression::ArrayMemberExpression(ExpressionNode
    *b, ExpressionNode *e)': names 'QQmlJS::AST::ExpressionNode', which has
    no cute class yet.
  - Qt's 'void QQmlJS::AST::ArrayMemberExpression::accept0(BaseVisitor
    *visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute class
    yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::ArrayMemberExpression::base': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::ArrayMemberExpression::expression': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ArrayMemberExpression is created at the first use,
    not by 'QQmlJS::AST::ArrayMemberExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ArrayMemberExpression.
  - Each name of Qt's QQmlJS::AST::ArrayMemberExpression that has no cute
    function yet, '__init__', 'accept0', holds a function that raises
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
  __qt_class__ = 'QQmlJS::AST::ArrayMemberExpression'

  #  A C++ QQmlJS::AST::ArrayMemberExpression Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ArrayMemberExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ArrayMemberExpression, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  optionalToken = Field()
  lbracketToken = Field()
  rbracketToken = Field()
  isOptional = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @optionalToken.GET
  def _getOptionalToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArrayMemberExpression::optionalToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::ArrayMemberExpression. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::optionalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ArrayMemberExpression13optionalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lbracketToken.GET
  def _getLbracketToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArrayMemberExpression::lbracketToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::ArrayMemberExpression. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::lbracketToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ArrayMemberExpression13lbracketToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rbracketToken.GET
  def _getRbracketToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArrayMemberExpression::rbracketToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::ArrayMemberExpression. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::rbracketToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ArrayMemberExpression13rbracketToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @isOptional.GET
  def _getIsOptional(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::ArrayMemberExpression::isOptional'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::ArrayMemberExpression::isOptional
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST21ArrayMemberExpression10isOptional',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ArrayMemberExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-arraymemberexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::firstSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21ArrayMemberExpression19firstSourceLocationE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21ArrayMemberExpression19firstSourceLoc'
          'ationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ArrayMemberExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-arraymemberexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::lastSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21ArrayMemberExpression18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21ArrayMemberExpression18lastSourceLoca'
          'tionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @optionalToken.SET
  def _setOptionalToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArrayMemberExpression::optionalToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('optionalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::optionalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ArrayMemberExpression13optionalToken',
        self._valueOf(value),
    )

  @lbracketToken.SET
  def _setLbracketToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArrayMemberExpression::lbracketToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbracketToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::lbracketToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ArrayMemberExpression13lbracketToken',
        self._valueOf(value),
    )

  @rbracketToken.SET
  def _setRbracketToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ArrayMemberExpression::rbracketToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbracketToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ArrayMemberExpression::rbracketToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ArrayMemberExpression13rbracketToken',
        self._valueOf(value),
    )

  @isOptional.SET
  def _setIsOptional(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::ArrayMemberExpression::isOptional'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isOptional', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::ArrayMemberExpression::isOptional
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21ArrayMemberExpression10isOptional', value,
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
    Qt's
    'QQmlJS::AST::ArrayMemberExpression::ArrayMemberExpression(ExpressionNode
    *b, ExpressionNode *e)': names 'QQmlJS::AST::ExpressionNode', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.ArrayMemberExpression.__init__' has no cute function "
        "yet. Qt's "
        "'QQmlJS::AST::ArrayMemberExpression::ArrayMemberExpression(Expressi"
        "onNode *b, ExpressionNode *e)': names "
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

  @staticmethod
  def accept0(*__, **_) -> Never:
    """
    Qt's 'void QQmlJS::AST::ArrayMemberExpression::accept0(BaseVisitor
    *visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.ArrayMemberExpression.accept0' has no cute function "
        "yet. Qt's 'void "
        "QQmlJS::AST::ArrayMemberExpression::accept0(BaseVisitor "
        "*visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute "
        "class yet.")
