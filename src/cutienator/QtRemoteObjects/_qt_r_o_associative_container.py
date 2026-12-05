"""
QtROAssociativeContainer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectcontainers_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtROAssociativeContainer to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QtMetaContainerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QtROAssociativeContainer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtROAssociativeContainer: a plain Python object
  standing in front of one C++ QtROAssociativeContainer.

  C++ hands a QtROAssociativeContainer around as a copy, so every C++
  QtROAssociativeContainer behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtROAssociativeContainer that has a ritual and that
  Python can call so far, 1 name in all: 'setTypes'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QtROAssociativeContainer that Python can read are attributes, 6 in all:
  'm_keyType', 'm_valueType', 'm_typeName', 'm_keyTypeName',
  'm_valueTypeName', 'm_keys'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtROAssociativeContainer::~QtROAssociativeContainer()': the
    destructor: Python removes its C++ QtROAssociativeContainer by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QtROAssociativeContainer is created at the first use, not by
    'QtROAssociativeContainer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtROAssociativeContainer back gives a copy the ritual
    made for Python, in a new cute QtROAssociativeContainer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROAssociativeContainer'

  #  What C++ makes a QtROAssociativeContainer of, unasked, where a
  #  QtROAssociativeContainer is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QtROAssociativeContainer is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtMetaContainerPrivate.Association',)

  #  Qt's '~QtROAssociativeContainer()'. Naming it makes this a value class:
  #  Python owns every C++ QtROAssociativeContainer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QtROAssociativeContainerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtROAssociativeContainer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_keyType = Field()
  m_valueType = Field()
  m_typeName = Field()
  m_keyTypeName = Field()
  m_valueTypeName = Field()
  m_keys = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keyType.GET
  def _getM_keyType(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QtROAssociativeContainer::m_keyType' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtROAssociativeContainer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaType QtROAssociativeContainer::m_keyType
    address = self.uglySide.call(
        'ritual_get_24QtROAssociativeContainer9m_keyType',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @m_valueType.GET
  def _getM_valueType(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QtROAssociativeContainer::m_valueType'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtROAssociativeContainer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaType QtROAssociativeContainer::m_valueType
    address = self.uglySide.call(
        'ritual_get_24QtROAssociativeContainer11m_valueType',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @m_typeName.GET
  def _getM_typeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QtROAssociativeContainer::m_typeName'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtROAssociativeContainer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QtROAssociativeContainer::m_typeName
    address = self.uglySide.call(
        'ritual_get_24QtROAssociativeContainer10m_typeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_keyTypeName.GET
  def _getM_keyTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QtROAssociativeContainer::m_keyTypeName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QtROAssociativeContainer. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QtROAssociativeContainer::m_keyTypeName
    address = self.uglySide.call(
        'ritual_get_24QtROAssociativeContainer13m_keyTypeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_valueTypeName.GET
  def _getM_valueTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QtROAssociativeContainer::m_valueTypeName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QtROAssociativeContainer. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QtROAssociativeContainer::m_valueTypeName
    address = self.uglySide.call(
        'ritual_get_24QtROAssociativeContainer15m_valueTypeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_keys.GET
  def _getM_keys(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QVariantList QtROAssociativeContainer::m_keys' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtROAssociativeContainer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariantList QtROAssociativeContainer::m_keys
    address = self.uglySide.call(
        'ritual_get_24QtROAssociativeContainer6m_keys',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keyType.SET
  def _setM_keyType(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QtROAssociativeContainer::m_keyType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('m_keyType', value, QMetaType)
    #  writes the data member QMetaType QtROAssociativeContainer::m_keyType
    self.uglySide.call(
        'ritual_set_24QtROAssociativeContainer9m_keyType',
        self._valueOf(value),
    )

  @m_valueType.SET
  def _setM_valueType(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QtROAssociativeContainer::m_valueType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('m_valueType', value, QMetaType)
    #  writes the data member QMetaType QtROAssociativeContainer::m_valueType
    self.uglySide.call(
        'ritual_set_24QtROAssociativeContainer11m_valueType',
        self._valueOf(value),
    )

  @m_typeName.SET
  def _setM_typeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QtROAssociativeContainer::m_typeName'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_typeName', value, QByteArray)
    #  writes the data member QByteArray QtROAssociativeContainer::m_typeName
    self.uglySide.call(
        'ritual_set_24QtROAssociativeContainer10m_typeName',
        self._valueOf(value),
    )

  @m_keyTypeName.SET
  def _setM_keyTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QtROAssociativeContainer::m_keyTypeName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_keyTypeName', value, QByteArray)
    #  writes the data member QByteArray
    #      QtROAssociativeContainer::m_keyTypeName
    self.uglySide.call(
        'ritual_set_24QtROAssociativeContainer13m_keyTypeName',
        self._valueOf(value),
    )

  @m_valueTypeName.SET
  def _setM_valueTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QtROAssociativeContainer::m_valueTypeName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_valueTypeName', value, QByteArray)
    #  writes the data member QByteArray
    #      QtROAssociativeContainer::m_valueTypeName
    self.uglySide.call(
        'ritual_set_24QtROAssociativeContainer15m_valueTypeName',
        self._valueOf(value),
    )

  @m_keys.SET
  def _setM_keys(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantList QtROAssociativeContainer::m_keys'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('m_keys', value, QList[QVariant])
    #  writes the data member QVariantList QtROAssociativeContainer::m_keys
    self.uglySide.call(
        'ritual_set_24QtROAssociativeContainer6m_keys', self._valueOf(value),
    )

  @overload(QByteArray, QByteArray)
  def setTypes(
      self,
      keyTypeName: QByteArray,
      valueTypeName: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QtROAssociativeContainer::setTypes(const QByteArray
    &keyTypeName, const QByteArray &valueTypeName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroassociativecontainer.html#setTypes

    Parameters
    ----------

    keyTypeName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    valueTypeName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QtROAssociativeContainer::setTypes(const QByteArray &keyTypeName,
    #      const QByteArray &valueTypeName)
    self.uglySide.call(
        'ritual_ZN24QtROAssociativeContainer8setTypesERK10QByteArrayS2_',
        self._valueOf(keyTypeName), self._valueOf(valueTypeName),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtROAssociativeContainer:
    """
    Gives a new QtROAssociativeContainer made by Qt's copy constructor: a C++
    QtROAssociativeContainer of its own, which Python owns, holding what this
    one holds.
    """
    return QtROAssociativeContainer(self)

  def __deepcopy__(self, memo: dict) -> QtROAssociativeContainer:
    """As '__copy__': C++ copies a QtROAssociativeContainer whole."""
    return QtROAssociativeContainer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtROAssociativeContainer::QtROAssociativeContainer()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroassociativecontainer.html
    """
    #  QtROAssociativeContainer::QtROAssociativeContainer()
    self._noteCreation(QtROAssociativeContainer, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN24QtROAssociativeContainerC1Ev',
    ))

  @overload(WAIT['QtMetaContainerPrivate.Association'])
  def __init__(self, map: QtMetaContainerPrivate.Association) -> None:
    """
    Notes what was given, for Qt's
    'QtROAssociativeContainer::QtROAssociativeContainer(const
    QMetaAssociation::Iterable &map)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroassociativecontainer.html

    Parameters
    ----------

    map : QtMetaContainerPrivate.Association
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::Association, which stays Python's own.
    """
    #  QtROAssociativeContainer::QtROAssociativeContainer(const
    #      QMetaAssociation::Iterable &map)
    self._noteCreation(QtROAssociativeContainer, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN24QtROAssociativeContainerC1ERKN22QtMetaContainerPrivate1'
        '1AssociationE',
        self._valueOf(map),
    ))

  @overload(THIS)
  def __init__(self, other: QtROAssociativeContainer) -> None:
    """
    Notes what was given, for Qt's
    'QtROAssociativeContainer::QtROAssociativeContainer(const
    QtROAssociativeContainer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroassociativecontainer.html

    Parameters
    ----------

    other : QtROAssociativeContainer
      Passed on as a value: Qt reads the C++ QtROAssociativeContainer, which
      stays Python's own.
    """
    #  QtROAssociativeContainer::QtROAssociativeContainer(const
    #      QtROAssociativeContainer &other)
    self._noteCreation(QtROAssociativeContainer, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN24QtROAssociativeContainerC1ERKS_',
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
