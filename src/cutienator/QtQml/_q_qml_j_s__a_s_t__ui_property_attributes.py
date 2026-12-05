"""
QQmlJS::AST::UiPropertyAttributes binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiPropertyAttributes to be private: it declares the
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
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class UiPropertyAttributes(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiPropertyAttributes: a plain Python
  object standing in front of one C++ QQmlJS::AST::UiPropertyAttributes.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiPropertyAttributes is built on Qt's QQmlJS::AST::Node, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiPropertyAttributes that has a ritual
  and that Python can call so far, 16 names in all: 'defaultToken',
  'isDefaultMember', 'requiredToken', 'isRequired', 'readonlyToken',
  'isReadonly', 'finalToken', 'isFinal', 'virtualToken', 'isVirtual',
  'overrideToken', 'isOverride', 'propertyToken', 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiPropertyAttributes that Python can read are attributes, 7 in
  all: 'm_defaultToken', 'm_readonlyToken', 'm_requiredToken',
  'm_finalToken', 'm_virtualToken', 'm_overrideToken', 'm_propertyToken'; see
  the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 18 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiPropertyAttributes is created at the first use,
    not by 'QQmlJS::AST::UiPropertyAttributes(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiPropertyAttributes.
  - Each name of Qt's QQmlJS::AST::UiPropertyAttributes that has no cute
    function yet, 'compareLocationsByBegin', holds a function that raises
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
  __qt_class__ = 'QQmlJS::AST::UiPropertyAttributes'

  #  What C++ makes a QQmlJS::AST::UiPropertyAttributes of, unasked, where a
  #  QQmlJS::AST::UiPropertyAttributes is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlJS::AST::UiPropertyAttributes is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiPropertyAttributes, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_defaultToken = Field()
  m_readonlyToken = Field()
  m_requiredToken = Field()
  m_finalToken = Field()
  m_virtualToken = Field()
  m_overrideToken = Field()
  m_propertyToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_defaultToken.GET
  def _getM_defaultToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_defaultToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::UiPropertyAttributes. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_defaultToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST20UiPropertyAttributes14m_defaultToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_readonlyToken.GET
  def _getM_readonlyToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_readonlyToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::UiPropertyAttributes. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_readonlyToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST20UiPropertyAttributes15m_readonlyToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_requiredToken.GET
  def _getM_requiredToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_requiredToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::UiPropertyAttributes. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_requiredToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST20UiPropertyAttributes15m_requiredToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_finalToken.GET
  def _getM_finalToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_finalToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPropertyAttributes. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_finalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST20UiPropertyAttributes12m_finalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_virtualToken.GET
  def _getM_virtualToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_virtualToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::UiPropertyAttributes. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_virtualToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST20UiPropertyAttributes14m_virtualToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_overrideToken.GET
  def _getM_overrideToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_overrideToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::UiPropertyAttributes. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_overrideToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST20UiPropertyAttributes15m_overrideToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_propertyToken.GET
  def _getM_propertyToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_propertyToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::UiPropertyAttributes. It keeps this object alive while
    it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_propertyToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST20UiPropertyAttributes15m_propertyToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def defaultToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::defaultToken() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#defaultToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::defaultToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes12defaultTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isDefaultMember(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPropertyAttributes::isDefaultMember()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html
    """
    #  bool QQmlJS::AST::UiPropertyAttributes::isDefaultMember() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes15isDefaultMemberEv',
    )

  def requiredToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::requiredToken() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#requiredToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::requiredToken()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes13requiredTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPropertyAttributes::isRequired() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#isRequired
    """
    #  bool QQmlJS::AST::UiPropertyAttributes::isRequired() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes10isRequiredEv',
    )

  def readonlyToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::readonlyToken() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#readonlyToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::readonlyToken()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes13readonlyTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isReadonly(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPropertyAttributes::isReadonly() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#isReadonly
    """
    #  bool QQmlJS::AST::UiPropertyAttributes::isReadonly() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes10isReadonlyEv',
    )

  def finalToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::finalToken() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#finalToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::finalToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes10finalTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isFinal(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPropertyAttributes::isFinal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#isFinal
    """
    #  bool QQmlJS::AST::UiPropertyAttributes::isFinal() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes7isFinalEv',
    )

  def virtualToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::virtualToken() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#virtualToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::virtualToken() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes12virtualTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isVirtual(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPropertyAttributes::isVirtual() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#isVirtual
    """
    #  bool QQmlJS::AST::UiPropertyAttributes::isVirtual() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes9isVirtualEv',
    )

  def overrideToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::overrideToken() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#overrideToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::overrideToken()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes13overrideTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isOverride(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::UiPropertyAttributes::isOverride() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#isOverride
    """
    #  bool QQmlJS::AST::UiPropertyAttributes::isOverride() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes10isOverrideEv',
    )

  def propertyToken(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::propertyToken() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#propertyToken

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::propertyToken()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes13propertyTokenEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::firstSourceLocation() const
    ritual = (
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST20UiPropertyAttributes19firstSourceLoca'
          'tionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPropertyAttributes::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPropertyAttributes::lastSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST20UiPropertyAttributes18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST20UiPropertyAttributes18lastSourceLocat'
          'ionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_defaultToken.SET
  def _setM_defaultToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_defaultToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_defaultToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_defaultToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST20UiPropertyAttributes14m_defaultToken',
        self._valueOf(value),
    )

  @m_readonlyToken.SET
  def _setM_readonlyToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_readonlyToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_readonlyToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_readonlyToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST20UiPropertyAttributes15m_readonlyToken',
        self._valueOf(value),
    )

  @m_requiredToken.SET
  def _setM_requiredToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_requiredToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_requiredToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_requiredToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST20UiPropertyAttributes15m_requiredToken',
        self._valueOf(value),
    )

  @m_finalToken.SET
  def _setM_finalToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_finalToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_finalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_finalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST20UiPropertyAttributes12m_finalToken',
        self._valueOf(value),
    )

  @m_virtualToken.SET
  def _setM_virtualToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_virtualToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_virtualToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_virtualToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST20UiPropertyAttributes14m_virtualToken',
        self._valueOf(value),
    )

  @m_overrideToken.SET
  def _setM_overrideToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_overrideToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_overrideToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_overrideToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST20UiPropertyAttributes15m_overrideToken',
        self._valueOf(value),
    )

  @m_propertyToken.SET
  def _setM_propertyToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPropertyAttributes::m_propertyToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_propertyToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPropertyAttributes::m_propertyToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST20UiPropertyAttributes15m_propertyToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiPropertyAttributes::UiPropertyAttributes()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiPropertyAttributes::UiPropertyAttributes()
    self._noteCreation(UiPropertyAttributes, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST20UiPropertyAttributesC1Ev',
        self._addressOf(pool),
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
    Calls Qt's 'void QQmlJS::AST::UiPropertyAttributes::accept0(BaseVisitor
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipropertyattributes.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiPropertyAttributes::accept0(BaseVisitor *a0)
    ritual = (
        'ritual_ZN6QQmlJS3AST20UiPropertyAttributes7accept0EPNS0_11BaseVisi'
        'torE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST20UiPropertyAttributes7accept0EPNS0_11Ba'
          'seVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  @staticmethod
  def compareLocationsByBegin(*__, **_) -> Never:
    """
    Qt's 'QQmlJS::AST::UiPropertyAttributes::compareLocationsByBegin': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.UiPropertyAttributes.compareLocationsByBegin' has no "
        "cute function yet. Qt's "
        "'QQmlJS::AST::UiPropertyAttributes::compareLocationsByBegin': a "
        "template: a pattern and no single function.")
