"""
QDBusMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusmetaobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusMetaObject to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QDBusMetaObject(QMetaObject):
  """
  The cute side of Qt's QDBusMetaObject: a plain Python object standing in
  front of one C++ QDBusMetaObject.

  It is built on the cute 'QMetaObject', as Qt's QDBusMetaObject is built on
  Qt's QMetaObject, and has everything that class has.

  C++ hands a QDBusMetaObject around as a copy, so every C++ QDBusMetaObject
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusMetaObject that has a ritual and that Python
  can call so far, 3 names in all: 'inputTypesForMethod',
  'outputTypesForMethod', 'propertyMetaType'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QDBusMetaObject that
  Python can read are attributes, 1 in all: 'cached'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusMetaObject *QDBusMetaObject::createMetaObject(const QString
    &interface, const QString &xml, QHash<QString, QDBusMetaObject *> &map,
    QDBusError &error)': names a map of 'QHash<QString, QDBusMetaObject *>',
    whose class has no rituals of that map, so its cute class makes no kind
    of map of it.
  - Qt's 'QDBusMetaObject::~QDBusMetaObject()': the destructor: Python
    removes its C++ QDBusMetaObject by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusMetaObject is created at the first use, not by
    'QDBusMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusMetaObject back gives a copy the ritual made for
    Python, in a new cute QDBusMetaObject.
  - Each name of Qt's QDBusMetaObject that has no cute function yet,
    'createMetaObject', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMetaObject'

  #  Qt's '~QDBusMetaObject()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusMetaObject behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDBusMetaObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMetaObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cached = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cached.GET
  def _getCached(self) -> bool:
    """
    Reads Qt's data member 'bool QDBusMetaObject::cached'.
    """
    #  reads the data member bool QDBusMetaObject::cached
    return self.uglySide.call('ritual_get_15QDBusMetaObject6cached')

  @overload(int)
  def inputTypesForMethod(self, id: int) -> Optional[int]:
    """
    Calls Qt's 'const int *QDBusMetaObject::inputTypesForMethod(int id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetaobject.html#inputTypesForMethod

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const int *', as a number; None when Qt
      gave back no address.
    """
    #  const int *QDBusMetaObject::inputTypesForMethod(int id) const
    return self.uglySide.call(
        'ritual_ZNK15QDBusMetaObject19inputTypesForMethodEi', id,
    )

  @overload(int)
  def outputTypesForMethod(self, id: int) -> Optional[int]:
    """
    Calls Qt's 'const int *QDBusMetaObject::outputTypesForMethod(int id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetaobject.html#outputTypesForMethod

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const int *', as a number; None when Qt
      gave back no address.
    """
    #  const int *QDBusMetaObject::outputTypesForMethod(int id) const
    return self.uglySide.call(
        'ritual_ZNK15QDBusMetaObject20outputTypesForMethodEi', id,
    )

  @overload(int)
  def propertyMetaType(self, id: int) -> int:
    """
    Calls Qt's 'int QDBusMetaObject::propertyMetaType(int id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetaobject.html#propertyMetaType

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  int QDBusMetaObject::propertyMetaType(int id) const
    return self.uglySide.call(
        'ritual_ZNK15QDBusMetaObject16propertyMetaTypeEi', id,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cached.SET
  def _setCached(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDBusMetaObject::cached'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cached', value, bool)
    #  writes the data member bool QDBusMetaObject::cached
    self.uglySide.call('ritual_set_15QDBusMetaObject6cached', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusMetaObject:
    """
    Gives a new QDBusMetaObject made by Qt's copy constructor: a C++
    QDBusMetaObject of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusMetaObject(self)

  def __deepcopy__(self, memo: dict) -> QDBusMetaObject:
    """As '__copy__': C++ copies a QDBusMetaObject whole."""
    return QDBusMetaObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusMetaObject::QDBusMetaObject()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetaobject.html#QDBusMetaObject
    """
    #  QDBusMetaObject::QDBusMetaObject()
    self._noteCreation(QDBusMetaObject, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN15QDBusMetaObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusMetaObject) -> None:
    """
    Notes what was given, for Qt's 'QDBusMetaObject::QDBusMetaObject(const
    QDBusMetaObject &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetaobject.html#QDBusMetaObject

    Parameters
    ----------

    other : QDBusMetaObject
      Passed on as a value: Qt reads the C++ QDBusMetaObject, which stays
      Python's own.
    """
    #  QDBusMetaObject::QDBusMetaObject(const QDBusMetaObject &other)
    self._noteCreation(QDBusMetaObject, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN15QDBusMetaObjectC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def createMetaObject(*__, **_) -> Never:
    """
    Qt's 'QDBusMetaObject *QDBusMetaObject::createMetaObject(const QString
    &interface, const QString &xml, QHash<QString, QDBusMetaObject *> &map,
    QDBusError &error)': names a map of 'QHash<QString, QDBusMetaObject *>',
    whose class has no rituals of that map, so its cute class makes no kind
    of map of it.
    """
    raise NotImplementedError(
        "'QDBusMetaObject.createMetaObject' has no cute function yet. Qt's "
        "'QDBusMetaObject *QDBusMetaObject::createMetaObject(const QString "
        "&interface, const QString &xml, QHash<QString, QDBusMetaObject *> "
        "&map, QDBusError &error)': names a map of 'QHash<QString, "
        "QDBusMetaObject *>', whose class has no rituals of that map, so "
        "its cute class makes no kind of map of it.")
