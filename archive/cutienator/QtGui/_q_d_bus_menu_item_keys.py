"""
QDBusMenuItemKeys binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbusmenutypes_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusMenuItemKeys to be private: it declares the class in a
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


class QDBusMenuItemKeys(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusMenuItemKeys: a plain Python object standing in
  front of one C++ QDBusMenuItemKeys.

  C++ hands a QDBusMenuItemKeys around as a copy, so every C++
  QDBusMenuItemKeys behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDBusMenuItemKeys yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDBusMenuItemKeys that
  Python can read are attributes, 2 in all: 'id', 'properties'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusMenuItemKeys::~QDBusMenuItemKeys()': the destructor: Python
    removes its C++ QDBusMenuItemKeys by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusMenuItemKeys is created at the first use, not by
    'QDBusMenuItemKeys(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusMenuItemKeys back gives a copy the ritual made
    for Python, in a new cute QDBusMenuItemKeys.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMenuItemKeys'

  #  Qt's '~QDBusMenuItemKeys()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusMenuItemKeys behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QDBusMenuItemKeysD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMenuItemKeys, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()
  properties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QDBusMenuItemKeys::id'.
    """
    #  reads the data member int QDBusMenuItemKeys::id
    return self.uglySide.call('ritual_get_17QDBusMenuItemKeys2id')

  @properties.GET
  def _getProperties(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QDBusMenuItemKeys::properties' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDBusMenuItemKeys. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QDBusMenuItemKeys::properties
    address = self.uglySide.call(
        'ritual_get_17QDBusMenuItemKeys10properties',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDBusMenuItemKeys::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QDBusMenuItemKeys::id
    self.uglySide.call('ritual_set_17QDBusMenuItemKeys2id', value)

  @properties.SET
  def _setProperties(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QDBusMenuItemKeys::properties'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('properties', value, QStringList)
    #  writes the data member QStringList QDBusMenuItemKeys::properties
    self.uglySide.call(
        'ritual_set_17QDBusMenuItemKeys10properties', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusMenuItemKeys:
    """
    Gives a new QDBusMenuItemKeys made by Qt's copy constructor: a C++
    QDBusMenuItemKeys of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusMenuItemKeys(self)

  def __deepcopy__(self, memo: dict) -> QDBusMenuItemKeys:
    """As '__copy__': C++ copies a QDBusMenuItemKeys whole."""
    return QDBusMenuItemKeys(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusMenuItemKeys::QDBusMenuItemKeys()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuitemkeys.html#QDBusMenuItemKeys
    """
    #  QDBusMenuItemKeys::QDBusMenuItemKeys()
    self._noteCreation(QDBusMenuItemKeys, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QDBusMenuItemKeysC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusMenuItemKeys) -> None:
    """
    Notes what was given, for Qt's
    'QDBusMenuItemKeys::QDBusMenuItemKeys(const QDBusMenuItemKeys &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuitemkeys.html#QDBusMenuItemKeys

    Parameters
    ----------

    other : QDBusMenuItemKeys
      Passed on as a value: Qt reads the C++ QDBusMenuItemKeys, which stays
      Python's own.
    """
    #  QDBusMenuItemKeys::QDBusMenuItemKeys(const QDBusMenuItemKeys &other)
    self._noteCreation(QDBusMenuItemKeys, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QDBusMenuItemKeysC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QDBusMenuItemKeys>': the list of QDBusMenuItemKeys, which
#  'QList[QDBusMenuItemKeys]' gives. It is made here, so that there is one as
#  soon as there can be a QDBusMenuItemKeys. Qt has a name of its own for it.
QDBusMenuItemKeysList = QList.createSpecialization(
    QDBusMenuItemKeys, 'value',
    name='QDBusMenuItemKeysList',
    make='ritual_list_make_QDBusMenuItemKeys',
    add='ritual_list_add_QDBusMenuItemKeys',
    size='ritual_list_size_QDBusMenuItemKeys',
    at='ritual_list_at_QDBusMenuItemKeys',
    drop='ritual_list_drop_QDBusMenuItemKeys',
)
