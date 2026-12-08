"""
QQmlJS::AST::UiPublicMember binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiPublicMember to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class UiPublicMember(QQmlJS.AST.UiObjectMember):
  """
  The cute side of Qt's QQmlJS::AST::UiPublicMember: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiPublicMember.

  It is built on the cute 'QQmlJS::AST::UiObjectMember', as Qt's
  QQmlJS::AST::UiPublicMember is built on Qt's QQmlJS::AST::UiObjectMember,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiPublicMember that has a ritual and
  that Python can call so far, 18 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'defaultToken',
  'isDefaultMember', 'requiredToken', 'isRequired', 'readonlyToken',
  'isReadonly', 'finalToken', 'isFinal', 'overrideToken', 'isOverride',
  'virtualToken', 'isVirtual', 'setAttributes', 'propertyToken',
  'setPropertyToken'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QQmlJS::AST::UiPublicMember that Python can read
  are attributes, 14 in all: 'hasAttributes', 'typeModifier', 'memberType',
  'name', 'statement', 'binding', 'parameters', 'typeModifierToken',
  'typeToken', 'identifierToken', 'colonToken', 'semicolonToken',
  'lparenToken', 'rparenToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiPublicMember is created at the first use, not by
    'QQmlJS::AST::UiPublicMember(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiPublicMember.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiPublicMember'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiPublicMember, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  hasAttributes = Field()
  typeModifier = Field()
  memberType = Field()
  name = Field()
  statement = Field()
  binding = Field()
  parameters = Field()
  typeModifierToken = Field()
  typeToken = Field()
  identifierToken = Field()
  colonToken = Field()
  semicolonToken = Field()
  lparenToken = Field()
  rparenToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasAttributes.GET
  def _getHasAttributes(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJS::AST::UiPublicMember::hasAttributes'.
    """
    #  reads the data member bool QQmlJS::AST::UiPublicMember::hasAttributes
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember13hasAttributes',
    )

  @typeModifier.GET
  def _getTypeModifier(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::UiPublicMember::typeModifier'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::UiPublicMember::typeModifier
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember12typeModifier',
    )

  @memberType.GET
  def _getMemberType(self) -> Optional[QQmlJS.AST.UiQualifiedId]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiPublicMember::memberType'.
    """
    #  reads the data member UiQualifiedId *
    #      QQmlJS::AST::UiPublicMember::memberType
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember10memberType',
    )
    return QQmlJS.AST.UiQualifiedId._cuteAt(address)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView QQmlJS::AST::UiPublicMember::name'.
    """
    #  reads the data member QStringView QQmlJS::AST::UiPublicMember::name
    return self.uglySide.call('ritual_get_6QQmlJS3AST14UiPublicMember4name')

  @statement.GET
  def _getStatement(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Reads Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::UiPublicMember::statement'.
    """
    #  reads the data member Statement *
    #      QQmlJS::AST::UiPublicMember::statement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember9statement',
    )
    return QQmlJS.AST.Statement._cuteAt(address)

  @binding.GET
  def _getBinding(self) -> Optional[QQmlJS.AST.UiObjectMember]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiObjectMember *
    QQmlJS::AST::UiPublicMember::binding'.
    """
    #  reads the data member UiObjectMember *
    #      QQmlJS::AST::UiPublicMember::binding
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember7binding',
    )
    return QQmlJS.AST.UiObjectMember._cuteAt(address)

  @parameters.GET
  def _getParameters(self) -> Optional[QQmlJS.AST.UiParameterList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiParameterList *
    QQmlJS::AST::UiPublicMember::parameters'.
    """
    #  reads the data member UiParameterList *
    #      QQmlJS::AST::UiPublicMember::parameters
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember10parameters',
    )
    return QQmlJS.AST.UiParameterList._cuteAt(address)

  @typeModifierToken.GET
  def _getTypeModifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::typeModifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPublicMember. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::typeModifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember17typeModifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @typeToken.GET
  def _getTypeToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::typeToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPublicMember. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::typeToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember9typeToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPublicMember. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::colonToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPublicMember. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @semicolonToken.GET
  def _getSemicolonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::semicolonToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPublicMember. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::semicolonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember14semicolonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::lparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPublicMember. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::lparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember11lparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::rparenToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPublicMember. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::rparenToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiPublicMember11rparenToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPublicMember::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST14UiPublicMember19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14UiPublicMember19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPublicMember::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST14UiPublicMember18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14UiPublicMember18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def defaultToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiPublicMember::defaultToken()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#defaultToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::defaultToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember12defaultTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isDefaultMember(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPublicMember::isDefaultMember() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#isDefaultMember
    """
    #  bool QQmlJS::AST::UiPublicMember::isDefaultMember() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember15isDefaultMemberEv',
    )

  def requiredToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiPublicMember::requiredToken()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#requiredToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::requiredToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember13requiredTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPublicMember::isRequired() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#isRequired
    """
    #  bool QQmlJS::AST::UiPublicMember::isRequired() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember10isRequiredEv',
    )

  def readonlyToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiPublicMember::readonlyToken()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#readonlyToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::readonlyToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember13readonlyTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isReadonly(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPublicMember::isReadonly() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#isReadonly
    """
    #  bool QQmlJS::AST::UiPublicMember::isReadonly() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember10isReadonlyEv',
    )

  def finalToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiPublicMember::finalToken()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#finalToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::finalToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember10finalTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isFinal(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPublicMember::isFinal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#isFinal
    """
    #  bool QQmlJS::AST::UiPublicMember::isFinal() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember7isFinalEv',
    )

  def overrideToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiPublicMember::overrideToken()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#overrideToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::overrideToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember13overrideTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isOverride(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPublicMember::isOverride() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#isOverride
    """
    #  bool QQmlJS::AST::UiPublicMember::isOverride() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember10isOverrideEv',
    )

  def virtualToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiPublicMember::virtualToken()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#virtualToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::virtualToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember12virtualTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isVirtual(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPublicMember::isVirtual() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#isVirtual
    """
    #  bool QQmlJS::AST::UiPublicMember::isVirtual() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember9isVirtualEv',
    )

  def propertyToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiPublicMember::propertyToken()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#propertyToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPublicMember::propertyToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiPublicMember13propertyTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasAttributes.SET
  def _setHasAttributes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::UiPublicMember::hasAttributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasAttributes', value, bool)
    #  writes the data member bool QQmlJS::AST::UiPublicMember::hasAttributes
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember13hasAttributes', value,
    )

  @typeModifier.SET
  def _setTypeModifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::UiPublicMember::typeModifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeModifier', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::UiPublicMember::typeModifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember12typeModifier', value,
    )

  @memberType.SET
  def _setMemberType(self, value: QQmlJS.AST.UiQualifiedId) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiPublicMember::memberType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiQualifiedId, NoneType)):
      raise TypeException(
          'memberType', value, QQmlJS.AST.UiQualifiedId, NoneType)
    #  writes the data member UiQualifiedId *
    #      QQmlJS::AST::UiPublicMember::memberType
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember10memberType',
        self._addressOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QQmlJS::AST::UiPublicMember::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView QQmlJS::AST::UiPublicMember::name
    self.uglySide.call('ritual_set_6QQmlJS3AST14UiPublicMember4name', value)

  @statement.SET
  def _setStatement(self, value: QQmlJS.AST.Statement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::UiPublicMember::statement'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Statement, NoneType)):
      raise TypeException('statement', value, QQmlJS.AST.Statement, NoneType)
    #  writes the data member Statement *
    #      QQmlJS::AST::UiPublicMember::statement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember9statement',
        self._addressOf(value),
    )

  @binding.SET
  def _setBinding(self, value: QQmlJS.AST.UiObjectMember) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiObjectMember *
    QQmlJS::AST::UiPublicMember::binding'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiObjectMember, NoneType)):
      raise TypeException(
          'binding', value, QQmlJS.AST.UiObjectMember, NoneType)
    #  writes the data member UiObjectMember *
    #      QQmlJS::AST::UiPublicMember::binding
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember7binding',
        self._addressOf(value),
    )

  @parameters.SET
  def _setParameters(self, value: QQmlJS.AST.UiParameterList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiParameterList *
    QQmlJS::AST::UiPublicMember::parameters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiParameterList, NoneType)):
      raise TypeException(
          'parameters', value, QQmlJS.AST.UiParameterList, NoneType)
    #  writes the data member UiParameterList *
    #      QQmlJS::AST::UiPublicMember::parameters
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember10parameters',
        self._addressOf(value),
    )

  @typeModifierToken.SET
  def _setTypeModifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::typeModifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('typeModifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::typeModifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember17typeModifierToken',
        self._valueOf(value),
    )

  @typeToken.SET
  def _setTypeToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::typeToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('typeToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::typeToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember9typeToken',
        self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember15identifierToken',
        self._valueOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::colonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember10colonToken',
        self._valueOf(value),
    )

  @semicolonToken.SET
  def _setSemicolonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::semicolonToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('semicolonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::semicolonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember14semicolonToken',
        self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::lparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember11lparenToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPublicMember::rparenToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPublicMember::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiPublicMember11rparenToken',
        self._valueOf(value),
    )

  @overload(WAIT['QQmlJS.AST.UiPropertyAttributes'])
  @overload(NoneType)
  def setAttributes(
      self,
      attributes: Optional[QQmlJS.AST.UiPropertyAttributes],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJS::AST::UiPublicMember::setAttributes(UiPropertyAttributes
    *attributes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#setAttributes

    Parameters
    ----------

    attributes : Optional[QQmlJS.AST.UiPropertyAttributes]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiPublicMember::setAttributes(UiPropertyAttributes
    #      *attributes)
    self.uglySide.call(
        'ritual_ZN6QQmlJS3AST14UiPublicMember13setAttributesEPNS0_20UiPrope'
        'rtyAttributesE',
        self._addressOf(attributes),
    )

  @overload(WAIT['QQmlJS.SourceLocation'])
  def setPropertyToken(self, token: QQmlJS.SourceLocation) -> None:
    """
    Calls Qt's 'void
    QQmlJS::AST::UiPublicMember::setPropertyToken(SourceLocation token)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#setPropertyToken

    Parameters
    ----------

    token : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJS::AST::UiPublicMember::setPropertyToken(SourceLocation
    #      token)
    self.uglySide.call(
        'ritual_ZN6QQmlJS3AST14UiPublicMember16setPropertyTokenENS_14Source'
        'LocationE',
        self._valueOf(token),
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], str)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str)
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], str)
  @overload(NoneType, NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      memberType: Optional[QQmlJS.AST.UiQualifiedId],
      name: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiPublicMember::UiPublicMember(UiQualifiedId *memberType,
    QStringView name)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#UiPublicMember

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    memberType : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::UiPublicMember::UiPublicMember(UiQualifiedId *memberType,
    #      QStringView name)
    self._noteCreation(UiPublicMember, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST14UiPublicMemberC1EPNS0_13UiQualifiedIdE11QStr'
        'ingView',
        self._addressOf(pool), self._addressOf(memberType), name,
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], str,
      WAIT['QQmlJS.AST.Statement'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], str,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, str, WAIT['QQmlJS.AST.Statement'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], str,
      WAIT['QQmlJS.AST.Statement'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], str, NoneType)
  @overload(NoneType, NoneType, str, WAIT['QQmlJS.AST.Statement'])
  @overload(NoneType, NoneType, str, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      memberType: Optional[QQmlJS.AST.UiQualifiedId],
      name: str,
      statement: Optional[QQmlJS.AST.Statement],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiPublicMember::UiPublicMember(UiQualifiedId *memberType,
    QStringView name, Statement *statement)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#UiPublicMember

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    memberType : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    statement : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiPublicMember::UiPublicMember(UiQualifiedId *memberType,
    #      QStringView name, Statement *statement)
    self._noteCreation(UiPublicMember, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST14UiPublicMemberC1EPNS0_13UiQualifiedIdE11QStr'
        'ingViewPNS0_9StatementE',
        self._addressOf(pool), self._addressOf(memberType), name,
        self._addressOf(statement),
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
    Calls Qt's 'void QQmlJS::AST::UiPublicMember::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipublicmember.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiPublicMember::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST14UiPublicMember7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST14UiPublicMember7accept0EPNS0_11BaseVisi'
          'torE')
    self.uglySide.call(ritual, self._addressOf(visitor))
