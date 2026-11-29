"""
QQmlJS::AST::TemplateLiteral binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::TemplateLiteral to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TemplateLiteral(QQmlJS.AST.LeftHandSideExpression):
  """
  The cute side of Qt's QQmlJS::AST::TemplateLiteral: a plain Python object
  standing in front of one C++ QQmlJS::AST::TemplateLiteral.

  It is built on the cute 'QQmlJS::AST::LeftHandSideExpression', as Qt's
  QQmlJS::AST::TemplateLiteral is built on Qt's
  QQmlJS::AST::LeftHandSideExpression, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::TemplateLiteral that has a ritual and
  that Python can call so far, 2 names in all: 'firstSourceLocation',
  'lastSourceLocation'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlJS::AST::TemplateLiteral that Python can read are attributes, 5 in all:
  'hasNoSubstitution', 'value', 'rawValue', 'next', 'literalToken'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::TemplateLiteral::TemplateLiteral(QStringView str,
    QStringView raw, ExpressionNode *e)': names
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
  - Qt's 'void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
  - Qt's 'reads the data member ExpressionNode *
    QQmlJS::AST::TemplateLiteral::expression': gives
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::TemplateLiteral is created at the first use, not by
    'QQmlJS::AST::TemplateLiteral(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::TemplateLiteral.
  - Each name of Qt's QQmlJS::AST::TemplateLiteral that has no cute function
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
  __qt_class__ = 'QQmlJS::AST::TemplateLiteral'

  #  A C++ QQmlJS::AST::TemplateLiteral Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_TemplateLiteral'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::TemplateLiteral, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  hasNoSubstitution = Field()
  value = Field()
  rawValue = Field()
  next = Field()
  literalToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasNoSubstitution.GET
  def _getHasNoSubstitution(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::TemplateLiteral::hasNoSubstitution'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::TemplateLiteral::hasNoSubstitution
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral17hasNoSubstitution',
    )

  @value.GET
  def _getValue(self) -> str:
    """
    Reads Qt's data member 'QStringView QQmlJS::AST::TemplateLiteral::value'.
    """
    #  reads the data member QStringView QQmlJS::AST::TemplateLiteral::value
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral5value',
    )

  @rawValue.GET
  def _getRawValue(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::TemplateLiteral::rawValue'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::TemplateLiteral::rawValue
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral8rawValue',
    )

  @next.GET
  def _getNext(self) -> Optional[TemplateLiteral]:
    """
    Reads Qt's data member 'QQmlJS::AST::TemplateLiteral *
    QQmlJS::AST::TemplateLiteral::next'.
    """
    #  reads the data member TemplateLiteral *
    #      QQmlJS::AST::TemplateLiteral::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral4next',
    )
    return TemplateLiteral._cuteAt(address)

  @literalToken.GET
  def _getLiteralToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::TemplateLiteral::literalToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::TemplateLiteral. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::TemplateLiteral::literalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15TemplateLiteral12literalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::TemplateLiteral::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-templateliteral.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::TemplateLiteral::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15TemplateLiteral19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15TemplateLiteral19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::TemplateLiteral::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-templateliteral.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::TemplateLiteral::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15TemplateLiteral18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15TemplateLiteral18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasNoSubstitution.SET
  def _setHasNoSubstitution(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::TemplateLiteral::hasNoSubstitution'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasNoSubstitution', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::TemplateLiteral::hasNoSubstitution
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral17hasNoSubstitution', value,
    )

  @value.SET
  def _setValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::TemplateLiteral::value'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('value', value, str)
    #  writes the data member QStringView QQmlJS::AST::TemplateLiteral::value
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral5value', value,
    )

  @rawValue.SET
  def _setRawValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::TemplateLiteral::rawValue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('rawValue', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::TemplateLiteral::rawValue
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral8rawValue', value,
    )

  @next.SET
  def _setNext(self, value: TemplateLiteral) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::TemplateLiteral *
    QQmlJS::AST::TemplateLiteral::next'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (TemplateLiteral, NoneType)):
      raise TypeException('next', value, TemplateLiteral, NoneType)
    #  writes the data member TemplateLiteral *
    #      QQmlJS::AST::TemplateLiteral::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral4next',
        self._addressOf(value),
    )

  @literalToken.SET
  def _setLiteralToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::TemplateLiteral::literalToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('literalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::TemplateLiteral::literalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15TemplateLiteral12literalToken',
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
    Qt's 'QQmlJS::AST::TemplateLiteral::TemplateLiteral(QStringView str,
    QStringView raw, ExpressionNode *e)': names
    'QQmlJS::AST::ExpressionNode', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.TemplateLiteral.__init__' has no cute function yet. "
        "Qt's 'QQmlJS::AST::TemplateLiteral::TemplateLiteral(QStringView "
        "str, QStringView raw, ExpressionNode *e)': names "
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
    Qt's 'void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor *visitor)':
    names 'QQmlJS::AST::BaseVisitor', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.TemplateLiteral.accept0' has no cute function yet. "
        "Qt's 'void QQmlJS::AST::TemplateLiteral::accept0(BaseVisitor "
        "*visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute "
        "class yet.")
