"""
QSpiAccessibleCacheItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiAccessibleCacheItem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QStringList


class QSpiAccessibleCacheItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpiAccessibleCacheItem: a plain Python object
  standing in front of one C++ QSpiAccessibleCacheItem.

  C++ hands a QSpiAccessibleCacheItem around as a copy, so every C++
  QSpiAccessibleCacheItem behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSpiAccessibleCacheItem yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSpiAccessibleCacheItem that Python can read are attributes, 9 in all:
  'path', 'application', 'parent', 'children', 'supportedInterfaces', 'name',
  'role', 'description', 'state'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpiAccessibleCacheItem::~QSpiAccessibleCacheItem()': the
    destructor: Python removes its C++ QSpiAccessibleCacheItem by it, and has
    no other use for it.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 leans on 'QSpiObjectReference.

  What to expect
  --------------

  - The C++ QSpiAccessibleCacheItem is created at the first use, not by
    'QSpiAccessibleCacheItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpiAccessibleCacheItem back gives a copy the ritual
    made for Python, in a new cute QSpiAccessibleCacheItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiAccessibleCacheItem'

  #  Qt's '~QSpiAccessibleCacheItem()'. Naming it makes this a value class:
  #  Python owns every C++ QSpiAccessibleCacheItem behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QSpiAccessibleCacheItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiAccessibleCacheItem, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  path = Field()
  application = Field()
  parent = Field()
  children = Field()
  supportedInterfaces = Field()
  name = Field()
  role = Field()
  description = Field()
  state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.GET
  def _getPath(self) -> QSpiObjectReference:
    """
    Reads Qt's data member 'QSpiObjectReference
    QSpiAccessibleCacheItem::path' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSpiAccessibleCacheItem. It keeps this object alive while it is held.
    """
    #  reads the data member QSpiObjectReference
    #      QSpiAccessibleCacheItem::path
    address = self.uglySide.call('ritual_get_23QSpiAccessibleCacheItem4path')
    from . import QSpiObjectReference
    return QSpiObjectReference._cuteInside(address, self)

  @application.GET
  def _getApplication(self) -> QSpiObjectReference:
    """
    Reads Qt's data member 'QSpiObjectReference
    QSpiAccessibleCacheItem::application' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSpiAccessibleCacheItem. It keeps this object alive while it is held.
    """
    #  reads the data member QSpiObjectReference
    #      QSpiAccessibleCacheItem::application
    address = self.uglySide.call(
        'ritual_get_23QSpiAccessibleCacheItem11application',
    )
    from . import QSpiObjectReference
    return QSpiObjectReference._cuteInside(address, self)

  @parent.GET
  def _getParent(self) -> QSpiObjectReference:
    """
    Reads Qt's data member 'QSpiObjectReference
    QSpiAccessibleCacheItem::parent' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSpiAccessibleCacheItem. It keeps this object alive while it is held.
    """
    #  reads the data member QSpiObjectReference
    #      QSpiAccessibleCacheItem::parent
    address = self.uglySide.call(
        'ritual_get_23QSpiAccessibleCacheItem6parent',
    )
    from . import QSpiObjectReference
    return QSpiObjectReference._cuteInside(address, self)

  @children.GET
  def _getChildren(self) -> QList[QSpiObjectReference]:
    """
    Reads Qt's data member 'QSpiObjectReferenceArray
    QSpiAccessibleCacheItem::children' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSpiAccessibleCacheItem. It keeps this object alive while it is held.
    """
    #  reads the data member QSpiObjectReferenceArray
    #      QSpiAccessibleCacheItem::children
    address = self.uglySide.call(
        'ritual_get_23QSpiAccessibleCacheItem8children',
    )
    from . import QSpiObjectReference
    return QList[QSpiObjectReference]._cuteInside(address, self)

  @supportedInterfaces.GET
  def _getSupportedInterfaces(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QSpiAccessibleCacheItem::supportedInterfaces' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSpiAccessibleCacheItem. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QSpiAccessibleCacheItem::supportedInterfaces
    address = self.uglySide.call(
        'ritual_get_23QSpiAccessibleCacheItem19supportedInterfaces',
    )
    return QStringList._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QSpiAccessibleCacheItem::name'.
    """
    #  reads the data member QString QSpiAccessibleCacheItem::name
    return self.uglySide.call('ritual_get_23QSpiAccessibleCacheItem4name')

  @role.GET
  def _getRole(self) -> int:
    """
    Reads Qt's data member 'uint QSpiAccessibleCacheItem::role'.
    """
    #  reads the data member uint QSpiAccessibleCacheItem::role
    return self.uglySide.call('ritual_get_23QSpiAccessibleCacheItem4role')

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QSpiAccessibleCacheItem::description'.
    """
    #  reads the data member QString QSpiAccessibleCacheItem::description
    return self.uglySide.call(
        'ritual_get_23QSpiAccessibleCacheItem11description',
    )

  @state.GET
  def _getState(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QSpiUIntList QSpiAccessibleCacheItem::state' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSpiAccessibleCacheItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSpiUIntList QSpiAccessibleCacheItem::state
    address = self.uglySide.call(
        'ritual_get_23QSpiAccessibleCacheItem5state',
    )
    return QList['quint32']._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.SET
  def _setPath(self, value: QSpiObjectReference) -> None:
    """
    Writes Qt's data member 'QSpiObjectReference
    QSpiAccessibleCacheItem::path'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSpiObjectReference
    if not isinstance(value, QSpiObjectReference):
      raise TypeException('path', value, QSpiObjectReference)
    #  writes the data member QSpiObjectReference
    #      QSpiAccessibleCacheItem::path
    self.uglySide.call(
        'ritual_set_23QSpiAccessibleCacheItem4path', self._valueOf(value),
    )

  @application.SET
  def _setApplication(self, value: QSpiObjectReference) -> None:
    """
    Writes Qt's data member 'QSpiObjectReference
    QSpiAccessibleCacheItem::application'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSpiObjectReference
    if not isinstance(value, QSpiObjectReference):
      raise TypeException('application', value, QSpiObjectReference)
    #  writes the data member QSpiObjectReference
    #      QSpiAccessibleCacheItem::application
    self.uglySide.call(
        'ritual_set_23QSpiAccessibleCacheItem11application',
        self._valueOf(value),
    )

  @parent.SET
  def _setParent(self, value: QSpiObjectReference) -> None:
    """
    Writes Qt's data member 'QSpiObjectReference
    QSpiAccessibleCacheItem::parent'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSpiObjectReference
    if not isinstance(value, QSpiObjectReference):
      raise TypeException('parent', value, QSpiObjectReference)
    #  writes the data member QSpiObjectReference
    #      QSpiAccessibleCacheItem::parent
    self.uglySide.call(
        'ritual_set_23QSpiAccessibleCacheItem6parent', self._valueOf(value),
    )

  @children.SET
  def _setChildren(self, value: QList[QSpiObjectReference]) -> None:
    """
    Writes Qt's data member 'QSpiObjectReferenceArray
    QSpiAccessibleCacheItem::children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSpiObjectReference
    if isinstance(value, (list, tuple)):
      value = QList[QSpiObjectReference](value)
    if not isinstance(value, QList[QSpiObjectReference]):
      raise TypeException('children', value, QList[QSpiObjectReference])
    #  writes the data member QSpiObjectReferenceArray
    #      QSpiAccessibleCacheItem::children
    self.uglySide.call(
        'ritual_set_23QSpiAccessibleCacheItem8children',
        self._valueOf(value),
    )

  @supportedInterfaces.SET
  def _setSupportedInterfaces(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QSpiAccessibleCacheItem::supportedInterfaces'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('supportedInterfaces', value, QStringList)
    #  writes the data member QStringList
    #      QSpiAccessibleCacheItem::supportedInterfaces
    self.uglySide.call(
        'ritual_set_23QSpiAccessibleCacheItem19supportedInterfaces',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiAccessibleCacheItem::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QSpiAccessibleCacheItem::name
    self.uglySide.call('ritual_set_23QSpiAccessibleCacheItem4name', value)

  @role.SET
  def _setRole(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSpiAccessibleCacheItem::role'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('role', value, int)
    #  writes the data member uint QSpiAccessibleCacheItem::role
    self.uglySide.call('ritual_set_23QSpiAccessibleCacheItem4role', value)

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiAccessibleCacheItem::description'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString QSpiAccessibleCacheItem::description
    self.uglySide.call(
        'ritual_set_23QSpiAccessibleCacheItem11description', value,
    )

  @state.SET
  def _setState(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QSpiUIntList QSpiAccessibleCacheItem::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('state', value, QList['quint32'])
    #  writes the data member QSpiUIntList QSpiAccessibleCacheItem::state
    self.uglySide.call(
        'ritual_set_23QSpiAccessibleCacheItem5state', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpiAccessibleCacheItem:
    """
    Gives a new QSpiAccessibleCacheItem made by Qt's copy constructor: a C++
    QSpiAccessibleCacheItem of its own, which Python owns, holding what this
    one holds.
    """
    return QSpiAccessibleCacheItem(self)

  def __deepcopy__(self, memo: dict) -> QSpiAccessibleCacheItem:
    """As '__copy__': C++ copies a QSpiAccessibleCacheItem whole."""
    return QSpiAccessibleCacheItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSpiAccessibleCacheItem) -> None:
    """
    Notes what was given, for Qt's
    'QSpiAccessibleCacheItem::QSpiAccessibleCacheItem(const
    QSpiAccessibleCacheItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblecacheitem.html

    Parameters
    ----------

    other : QSpiAccessibleCacheItem
      Passed on as a value: Qt reads the C++ QSpiAccessibleCacheItem, which
      stays Python's own.
    """
    #  QSpiAccessibleCacheItem::QSpiAccessibleCacheItem(const
    #      QSpiAccessibleCacheItem &other)
    self._noteCreation(QSpiAccessibleCacheItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QSpiAccessibleCacheItemC1ERKS_',
        self._valueOf(other),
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


#  Qt's 'QList<QSpiAccessibleCacheItem>': the list of
#  QSpiAccessibleCacheItem, which 'QList[QSpiAccessibleCacheItem]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QSpiAccessibleCacheItem. Qt has a name of its own for it.
QSpiAccessibleCacheArray = QList.createSpecialization(
    QSpiAccessibleCacheItem, 'value',
    name='QSpiAccessibleCacheArray',
    make='ritual_list_make_QSpiAccessibleCacheItem',
    add='ritual_list_add_QSpiAccessibleCacheItem',
    size='ritual_list_size_QSpiAccessibleCacheItem',
    at='ritual_list_at_QSpiAccessibleCacheItem',
    drop='ritual_list_drop_QSpiAccessibleCacheItem',
)
