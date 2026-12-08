"""
QQmlJS::AST::FunctionExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::FunctionExpression to be private: it declares the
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


class FunctionExpression(QQmlJS.AST.ExpressionNode):
  """
  The cute side of Qt's QQmlJS::AST::FunctionExpression: a plain Python
  object standing in front of one C++ QQmlJS::AST::FunctionExpression.

  It is built on the cute 'QQmlJS::AST::ExpressionNode', as Qt's
  QQmlJS::AST::FunctionExpression is built on Qt's
  QQmlJS::AST::ExpressionNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::FunctionExpression that has a ritual
  and that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'asFunctionDefinition'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::FunctionExpression that Python can read are attributes, 13 in
  all: 'name', 'isArrowFunction', 'isGenerator', 'formals', 'body',
  'typeAnnotation', 'functionToken', 'starToken', 'identifierToken',
  'lparenToken', 'rparenToken', 'lbraceToken', 'rbraceToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::FunctionExpression is created at the first use, not
    by 'QQmlJS::AST::FunctionExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::FunctionExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::FunctionExpression'

  #  A C++ QQmlJS::AST::FunctionExpression Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_FunctionExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::FunctionExpression, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  isArrowFunction = Field()
  isGenerator = Field()
  formals = Field()
  body = Field()
  typeAnnotation = Field()
  functionToken = Field()
  starToken = Field()
  identifierToken = Field()
  lparenToken = Field()
  rparenToken = Field()
  lbraceToken = Field()
  rbraceToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::FunctionExpression::name'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::FunctionExpression::name
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression4name',
    )

  @isArrowFunction.GET
  def _getIsArrowFunction(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::FunctionExpression::isArrowFunction'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::FunctionExpression::isArrowFunction
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression15isArrowFunction',
    )

  @isGenerator.GET
  def _getIsGenerator(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::FunctionExpression::isGenerator'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::FunctionExpression::isGenerator
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression11isGenerator',
    )

  @formals.GET
  def _getFormals(self) -> Optional[QQmlJS.AST.FormalParameterList]:
    """
    Reads Qt's data member 'QQmlJS::AST::FormalParameterList *
    QQmlJS::AST::FunctionExpression::formals'.
    """
    #  reads the data member FormalParameterList *
    #      QQmlJS::AST::FunctionExpression::formals
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression7formals',
    )
    return QQmlJS.AST.FormalParameterList._cuteAt(address)

  @body.GET
  def _getBody(self) -> Optional[QQmlJS.AST.StatementList]:
    """
    Reads Qt's data member 'QQmlJS::AST::StatementList *
    QQmlJS::AST::FunctionExpression::body'.
    """
    #  reads the data member StatementList *
    #      QQmlJS::AST::FunctionExpression::body
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression4body',
    )
    return QQmlJS.AST.StatementList._cuteAt(address)

  @typeAnnotation.GET
  def _getTypeAnnotation(self) -> Optional[QQmlJS.AST.TypeAnnotation]:
    """
    Reads Qt's data member 'QQmlJS::AST::TypeAnnotation *
    QQmlJS::AST::FunctionExpression::typeAnnotation'.
    """
    #  reads the data member TypeAnnotation *
    #      QQmlJS::AST::FunctionExpression::typeAnnotation
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression14typeAnnotation',
    )
    return QQmlJS.AST.TypeAnnotation._cuteAt(address)

  @functionToken.GET
  def _getFunctionToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::functionToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FunctionExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::functionToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression13functionToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @starToken.GET
  def _getStarToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::starToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FunctionExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::starToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression9starToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FunctionExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::lparenToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FunctionExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::rparenToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FunctionExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lbraceToken.GET
  def _getLbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::lbraceToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FunctionExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::lbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression11lbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rbraceToken.GET
  def _getRbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::rbraceToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FunctionExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::rbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18FunctionExpression11rbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::FunctionExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-functionexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::FunctionExpression::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18FunctionExpression19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18FunctionExpression19firstSourceLocati'
          'onEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::FunctionExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-functionexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::FunctionExpression::lastSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18FunctionExpression18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18FunctionExpression18lastSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::FunctionExpression::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::FunctionExpression::name
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression4name', value,
    )

  @isArrowFunction.SET
  def _setIsArrowFunction(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::FunctionExpression::isArrowFunction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isArrowFunction', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::FunctionExpression::isArrowFunction
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression15isArrowFunction', value,
    )

  @isGenerator.SET
  def _setIsGenerator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::FunctionExpression::isGenerator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isGenerator', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::FunctionExpression::isGenerator
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression11isGenerator', value,
    )

  @formals.SET
  def _setFormals(self, value: QQmlJS.AST.FormalParameterList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::FormalParameterList *
    QQmlJS::AST::FunctionExpression::formals'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.FormalParameterList, NoneType)):
      raise TypeException(
          'formals', value, QQmlJS.AST.FormalParameterList, NoneType)
    #  writes the data member FormalParameterList *
    #      QQmlJS::AST::FunctionExpression::formals
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression7formals',
        self._addressOf(value),
    )

  @body.SET
  def _setBody(self, value: QQmlJS.AST.StatementList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::StatementList *
    QQmlJS::AST::FunctionExpression::body'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.StatementList, NoneType)):
      raise TypeException('body', value, QQmlJS.AST.StatementList, NoneType)
    #  writes the data member StatementList *
    #      QQmlJS::AST::FunctionExpression::body
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression4body',
        self._addressOf(value),
    )

  @typeAnnotation.SET
  def _setTypeAnnotation(self, value: QQmlJS.AST.TypeAnnotation) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::TypeAnnotation *
    QQmlJS::AST::FunctionExpression::typeAnnotation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.TypeAnnotation, NoneType)):
      raise TypeException(
          'typeAnnotation', value, QQmlJS.AST.TypeAnnotation, NoneType)
    #  writes the data member TypeAnnotation *
    #      QQmlJS::AST::FunctionExpression::typeAnnotation
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression14typeAnnotation',
        self._addressOf(value),
    )

  @functionToken.SET
  def _setFunctionToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::functionToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('functionToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::functionToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression13functionToken',
        self._valueOf(value),
    )

  @starToken.SET
  def _setStarToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::starToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('starToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::starToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression9starToken',
        self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression15identifierToken',
        self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::lparenToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression11lparenToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::rparenToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression11rparenToken',
        self._valueOf(value),
    )

  @lbraceToken.SET
  def _setLbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::lbraceToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::lbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression11lbraceToken',
        self._valueOf(value),
    )

  @rbraceToken.SET
  def _setRbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FunctionExpression::rbraceToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FunctionExpression::rbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18FunctionExpression11rbraceToken',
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
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.FormalParameterList'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType,
      WAIT['QQmlJS.AST.StatementList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType, NoneType)
  @overload(
      NoneType, str, WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'],
  )
  @overload(NoneType, str, WAIT['QQmlJS.AST.FormalParameterList'], NoneType)
  @overload(NoneType, str, NoneType, WAIT['QQmlJS.AST.StatementList'])
  @overload(NoneType, str, NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'], WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.FormalParameterList'],
      NoneType, WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.FormalParameterList'],
      NoneType, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType,
      WAIT['QQmlJS.AST.StatementList'], WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType,
      WAIT['QQmlJS.AST.StatementList'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType, NoneType,
      WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType, NoneType, NoneType)
  @overload(
      NoneType, str, WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'], WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(
      NoneType, str, WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'], NoneType,
  )
  @overload(
      NoneType, str, WAIT['QQmlJS.AST.FormalParameterList'], NoneType,
      WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(
      NoneType, str, WAIT['QQmlJS.AST.FormalParameterList'], NoneType,
      NoneType,
  )
  @overload(
      NoneType, str, NoneType, WAIT['QQmlJS.AST.StatementList'],
      WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(
      NoneType, str, NoneType, WAIT['QQmlJS.AST.StatementList'], NoneType,
  )
  @overload(
      NoneType, str, NoneType, NoneType, WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(NoneType, str, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      n: str,
      f: Optional[QQmlJS.AST.FormalParameterList],
      b: Optional[QQmlJS.AST.StatementList],
      typeAnnotation: Optional[QQmlJS.AST.TypeAnnotation] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::FunctionExpression::FunctionExpression(QStringView n,
    FormalParameterList *f, StatementList *b, TypeAnnotation
    *typeAnnotation)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-functionexpression.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.

    f : Optional[QQmlJS.AST.FormalParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    b : Optional[QQmlJS.AST.StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeAnnotation : Optional[QQmlJS.AST.TypeAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlJS::AST::FunctionExpression::FunctionExpression(QStringView n,
    #      FormalParameterList *f, StatementList *b, TypeAnnotation
    #      *typeAnnotation)
    self._noteCreation(FunctionExpression, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST18FunctionExpressionC1E11QStringViewPNS0_19For'
        'malParameterListEPNS0_13StatementListEPNS0_14TypeAnnotationE',
        self._addressOf(pool), n, self._addressOf(f), self._addressOf(b),
        self._addressOf(typeAnnotation),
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
    Calls Qt's 'void QQmlJS::AST::FunctionExpression::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-functionexpression.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::FunctionExpression::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST18FunctionExpression7accept0EPNS0_11BaseVisito'
        'rE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST18FunctionExpression7accept0EPNS0_11Base'
          'VisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def asFunctionDefinition(self) -> Optional[FunctionExpression]:
    """
    Calls Qt's 'FunctionExpression
    *QQmlJS::AST::FunctionExpression::asFunctionDefinition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-functionexpression.html

    Returns
    -------

    Optional[FunctionExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FunctionExpression
    #      *QQmlJS::AST::FunctionExpression::asFunctionDefinition()
    ritual = (
        'ritual_ZN6QQmlJS3AST18FunctionExpression20asFunctionDefinitionEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST18FunctionExpression20asFunctionDefiniti'
          'onEv')
    address = self.uglySide.call(ritual)
    return FunctionExpression._cuteAt(address)
