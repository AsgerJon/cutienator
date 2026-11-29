"""
QQmlJS::AST::FieldMemberExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::FieldMemberExpression to be private: it declares the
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


class FieldMemberExpression(QQmlJS.AST.LeftHandSideExpression):
  """
  The cute side of Qt's QQmlJS::AST::FieldMemberExpression: a plain Python
  object standing in front of one C++ QQmlJS::AST::FieldMemberExpression.

  It is built on the cute 'QQmlJS::AST::LeftHandSideExpression', as Qt's
  QQmlJS::AST::FieldMemberExpression is built on Qt's
  QQmlJS::AST::LeftHandSideExpression, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::FieldMemberExpression that has a ritual
  and that Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlJS::AST::FieldMemberExpression that Python can read are attributes, 4
  in all: 'name', 'dotToken', 'identifierToken', 'isOptional'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlJS::AST::FieldMemberExpression::FieldMemberExpression(ExpressionNode
    *b, QStringView n)': names 'QQmlJS::AST::ExpressionNode', which has no
    cute class yet.
  - Qt's 'void QQmlJS::AST::FieldMemberExpression::accept0(BaseVisitor
    *visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute class
    yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::FieldMemberExpression::base': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::FieldMemberExpression is created at the first use,
    not by 'QQmlJS::AST::FieldMemberExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::FieldMemberExpression.
  - Each name of Qt's QQmlJS::AST::FieldMemberExpression that has no cute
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
  __qt_class__ = 'QQmlJS::AST::FieldMemberExpression'

  #  A C++ QQmlJS::AST::FieldMemberExpression Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_FieldMemberExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::FieldMemberExpression, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  dotToken = Field()
  identifierToken = Field()
  isOptional = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::FieldMemberExpression::name'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::FieldMemberExpression::name
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST21FieldMemberExpression4name',
    )

  @dotToken.GET
  def _getDotToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FieldMemberExpression::dotToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FieldMemberExpression. It keeps this object alive while it
    is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FieldMemberExpression::dotToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21FieldMemberExpression8dotToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FieldMemberExpression::identifierToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::FieldMemberExpression. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FieldMemberExpression::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST21FieldMemberExpression15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @isOptional.GET
  def _getIsOptional(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::FieldMemberExpression::isOptional'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::FieldMemberExpression::isOptional
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST21FieldMemberExpression10isOptional',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::FieldMemberExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-fieldmemberexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::FieldMemberExpression::firstSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21FieldMemberExpression19firstSourceLocationE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21FieldMemberExpression19firstSourceLoc'
          'ationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::FieldMemberExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-fieldmemberexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::FieldMemberExpression::lastSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST21FieldMemberExpression18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST21FieldMemberExpression18lastSourceLoca'
          'tionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::FieldMemberExpression::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::FieldMemberExpression::name
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21FieldMemberExpression4name', value,
    )

  @dotToken.SET
  def _setDotToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FieldMemberExpression::dotToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('dotToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FieldMemberExpression::dotToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21FieldMemberExpression8dotToken',
        self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FieldMemberExpression::identifierToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FieldMemberExpression::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21FieldMemberExpression15identifierToken',
        self._valueOf(value),
    )

  @isOptional.SET
  def _setIsOptional(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::FieldMemberExpression::isOptional'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isOptional', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::FieldMemberExpression::isOptional
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST21FieldMemberExpression10isOptional', value,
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
    'QQmlJS::AST::FieldMemberExpression::FieldMemberExpression(ExpressionNode
    *b, QStringView n)': names 'QQmlJS::AST::ExpressionNode', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.FieldMemberExpression.__init__' has no cute function "
        "yet. Qt's "
        "'QQmlJS::AST::FieldMemberExpression::FieldMemberExpression(Expressi"
        "onNode *b, QStringView n)': names 'QQmlJS::AST::ExpressionNode', "
        "which has no cute class yet.")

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
    Qt's 'void QQmlJS::AST::FieldMemberExpression::accept0(BaseVisitor
    *visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.FieldMemberExpression.accept0' has no cute function "
        "yet. Qt's 'void "
        "QQmlJS::AST::FieldMemberExpression::accept0(BaseVisitor "
        "*visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute "
        "class yet.")
