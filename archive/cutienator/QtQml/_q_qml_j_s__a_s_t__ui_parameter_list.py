"""
QQmlJS::AST::UiParameterList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiParameterList to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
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


class UiParameterList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiParameterList: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiParameterList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiParameterList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiParameterList that has a ritual and
  that Python can call so far, 5 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'lastOwnSourceLocation',
  'finish'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QQmlJS::AST::UiParameterList that Python can read are
  attributes, 7 in all: 'type', 'name', 'next', 'commaToken',
  'propertyTypeToken', 'identifierToken', 'colonToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiParameterList is created at the first use, not by
    'QQmlJS::AST::UiParameterList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiParameterList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiParameterList'

  #  A C++ QQmlJS::AST::UiParameterList Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiParameterList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiParameterList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  name = Field()
  next = Field()
  commaToken = Field()
  propertyTypeToken = Field()
  identifierToken = Field()
  colonToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> Optional[QQmlJS.AST.Type]:
    """
    Reads Qt's data member 'QQmlJS::AST::Type *
    QQmlJS::AST::UiParameterList::type'.
    """
    #  reads the data member Type * QQmlJS::AST::UiParameterList::type
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiParameterList4type',
    )
    return QQmlJS.AST.Type._cuteAt(address)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView QQmlJS::AST::UiParameterList::name'.
    """
    #  reads the data member QStringView QQmlJS::AST::UiParameterList::name
    return self.uglySide.call('ritual_get_6QQmlJS3AST15UiParameterList4name')

  @next.GET
  def _getNext(self) -> Optional[UiParameterList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiParameterList *
    QQmlJS::AST::UiParameterList::next'.
    """
    #  reads the data member UiParameterList *
    #      QQmlJS::AST::UiParameterList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiParameterList4next',
    )
    return UiParameterList._cuteAt(address)

  @commaToken.GET
  def _getCommaToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::commaToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiParameterList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::commaToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiParameterList10commaToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @propertyTypeToken.GET
  def _getPropertyTypeToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::propertyTypeToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiParameterList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::propertyTypeToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiParameterList17propertyTypeToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiParameterList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiParameterList15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::colonToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiParameterList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiParameterList10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiParameterList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiparameterlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiParameterList::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15UiParameterList19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15UiParameterList19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiParameterList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiparameterlist.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiParameterList::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15UiParameterList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15UiParameterList18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastOwnSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiParameterList::lastOwnSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiparameterlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiParameterList::lastOwnSourceLocation()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST15UiParameterList21lastOwnSourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QQmlJS.AST.Type) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Type *
    QQmlJS::AST::UiParameterList::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Type, NoneType)):
      raise TypeException('type', value, QQmlJS.AST.Type, NoneType)
    #  writes the data member Type * QQmlJS::AST::UiParameterList::type
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiParameterList4type',
        self._addressOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QQmlJS::AST::UiParameterList::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView QQmlJS::AST::UiParameterList::name
    self.uglySide.call('ritual_set_6QQmlJS3AST15UiParameterList4name', value)

  @next.SET
  def _setNext(self, value: UiParameterList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiParameterList *
    QQmlJS::AST::UiParameterList::next'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (UiParameterList, NoneType)):
      raise TypeException('next', value, UiParameterList, NoneType)
    #  writes the data member UiParameterList *
    #      QQmlJS::AST::UiParameterList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiParameterList4next',
        self._addressOf(value),
    )

  @commaToken.SET
  def _setCommaToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::commaToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('commaToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::commaToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiParameterList10commaToken',
        self._valueOf(value),
    )

  @propertyTypeToken.SET
  def _setPropertyTypeToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::propertyTypeToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('propertyTypeToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::propertyTypeToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiParameterList17propertyTypeToken',
        self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiParameterList15identifierToken',
        self._valueOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiParameterList::colonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiParameterList::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiParameterList10colonToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Type'], str)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str)
  @overload(NoneType, WAIT['QQmlJS.AST.Type'], str)
  @overload(NoneType, NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      t: Optional[QQmlJS.AST.Type],
      n: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiParameterList::UiParameterList(Type *t, QStringView n)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiparameterlist.html#UiParameterList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    t : Optional[QQmlJS.AST.Type]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::UiParameterList::UiParameterList(Type *t, QStringView n)
    self._noteCreation(UiParameterList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15UiParameterListC1EPNS0_4TypeE11QStringView',
        self._addressOf(pool), self._addressOf(t), n,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.Type'], str)
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType, str)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Type'], str,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, str)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.Type'], str)
  @overload(NoneType, THIS, NoneType, str)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.Type'], str)
  @overload(NoneType, NoneType, NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[UiParameterList],
      t: Optional[QQmlJS.AST.Type],
      n: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiParameterList::UiParameterList(UiParameterList *previous,
    Type *t, QStringView n)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiparameterlist.html#UiParameterList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[UiParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    t : Optional[QQmlJS.AST.Type]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::UiParameterList::UiParameterList(UiParameterList
    #      *previous, Type *t, QStringView n)
    self._noteCreation(UiParameterList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15UiParameterListC1EPS1_PNS0_4TypeE11QStringVi'
        'ew',
        self._addressOf(pool), self._addressOf(previous), self._addressOf(t),
        n,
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
    Calls Qt's 'void QQmlJS::AST::UiParameterList::accept0(BaseVisitor *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiparameterlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiParameterList::accept0(BaseVisitor *a0)
    ritual = (
        'ritual_ZN6QQmlJS3AST15UiParameterList7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15UiParameterList7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[UiParameterList]:
    """
    Calls Qt's 'UiParameterList *QQmlJS::AST::UiParameterList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiparameterlist.html#finish

    Returns
    -------

    Optional[UiParameterList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiParameterList *QQmlJS::AST::UiParameterList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST15UiParameterList6finishEv',
    )
    return UiParameterList._cuteAt(address)
