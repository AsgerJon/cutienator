"""
QQueuedMetaCallEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQueuedMetaCallEvent to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QMetaCallEvent, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaType, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQueuedMetaCallEvent(QMetaCallEvent):
  """
  The cute side of Qt's QQueuedMetaCallEvent: a plain Python object standing
  in front of one C++ QQueuedMetaCallEvent.

  It is built on the cute 'QMetaCallEvent', as Qt's QQueuedMetaCallEvent is
  built on Qt's QMetaCallEvent, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQueuedMetaCallEvent that has a ritual and that
  Python can call so far, 3 names in all: 'allocArgs', 'copyArgValues',
  'typeFitsInPlace'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQueuedMetaCallEvent::~QQueuedMetaCallEvent()': the destructor:
    Python never removes a C++ QQueuedMetaCallEvent.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QQueuedMetaCallEvent is created at the first use, not by
    'QQueuedMetaCallEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQueuedMetaCallEvent.
  """

  #  The classes Qt writes inside QQueuedMetaCallEvent, each a class in here
  #  as in C++.

  class ArgValueStorage(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQueuedMetaCallEvent::ArgValueStorage: a plain
    Python object standing in front of one C++
    QQueuedMetaCallEvent::ArgValueStorage.

    C++ hands a QQueuedMetaCallEvent::ArgValueStorage around as a copy, so
    every C++ QQueuedMetaCallEvent::ArgValueStorage behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQueuedMetaCallEvent::ArgValueStorage yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQueuedMetaCallEvent::ArgValueStorage::~ArgValueStorage()': the
      destructor: Python removes its C++
      QQueuedMetaCallEvent::ArgValueStorage by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQueuedMetaCallEvent::ArgValueStorage is created at the first
      use, not by 'QQueuedMetaCallEvent::ArgValueStorage(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQueuedMetaCallEvent::ArgValueStorage back gives a
      copy the ritual made for Python, in a new cute
      QQueuedMetaCallEvent::ArgValueStorage.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQueuedMetaCallEvent::ArgValueStorage'

    #  Qt's '~QQueuedMetaCallEvent::ArgValueStorage()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQueuedMetaCallEvent::ArgValueStorage behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QQueuedMetaCallEvent15ArgValueStorageD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ArgValueStorage:
      """
      Gives a new QQueuedMetaCallEvent::ArgValueStorage made by Qt's copy
      constructor: a C++ QQueuedMetaCallEvent::ArgValueStorage of its own,
      which Python owns, holding what this one holds.
      """
      return QQueuedMetaCallEvent.ArgValueStorage(self)

    def __deepcopy__(self, memo: dict) -> ArgValueStorage:
      """As '__copy__': C++ copies a QQueuedMetaCallEvent::ArgValueStorage whole."""
      return QQueuedMetaCallEvent.ArgValueStorage(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQueuedMetaCallEvent::ArgValueStorage::ArgValueStorage()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqueuedmetacallevent-argvaluestorage.html
      """
      #  QQueuedMetaCallEvent::ArgValueStorage::ArgValueStorage()
      self._noteCreation(
          QQueuedMetaCallEvent.ArgValueStorage, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN20QQueuedMetaCallEvent15ArgValueStorageC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQueuedMetaCallEvent.ArgValueStorage) -> None:
      """
      Notes what was given, for Qt's
      'QQueuedMetaCallEvent::ArgValueStorage::ArgValueStorage(const
      QQueuedMetaCallEvent::ArgValueStorage &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqueuedmetacallevent-argvaluestorage.html

      Parameters
      ----------

      other : QQueuedMetaCallEvent.ArgValueStorage
        Passed on as a value: Qt reads the C++
        QQueuedMetaCallEvent::ArgValueStorage, which stays Python's own.
      """
      #  QQueuedMetaCallEvent::ArgValueStorage::ArgValueStorage(const
      #      QQueuedMetaCallEvent::ArgValueStorage &other)
      self._noteCreation(
          QQueuedMetaCallEvent.ArgValueStorage, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN20QQueuedMetaCallEvent15ArgValueStorageC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMetaType)
  def typeFitsInPlace(type: QMetaType) -> bool:
    """
    Calls Qt's 'bool QQueuedMetaCallEvent::typeFitsInPlace(const QMetaType
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqueuedmetacallevent.html#typeFitsInPlace

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QQueuedMetaCallEvent::typeFitsInPlace(const QMetaType type)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QQueuedMetaCallEvent15typeFitsInPlaceE9QMetaType',
        CuteMixin._valueOf(type),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQueuedMetaCallEvent'

  #  A C++ QQueuedMetaCallEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQueuedMetaCallEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int, int, QObject, int, int, object, object)
  @overload(int, int, int, NoneType, int, int, object, object)
  @overload(int, int, NoneType, QObject, int, int, object, object)
  @overload(int, int, NoneType, NoneType, int, int, object, object)
  def __init__(
      self,
      method_offset: int,
      method_relative: int,
      callFunction: Optional[int],
      sender: Optional[QObject],
      signalId: int,
      argCount: int,
      argTypes: object,
      argValues: object,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQueuedMetaCallEvent::QQueuedMetaCallEvent(ushort method_offset, ushort
    method_relative, QObjectPrivate::StaticMetaCallFunction callFunction,
    const QObject *sender, int signalId, int argCount, const
    QtPrivate::QMetaTypeInterface *const *argTypes, const void *const
    *argValues)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqueuedmetacallevent.html#QQueuedMetaCallEvent

    Parameters
    ----------

    method_offset : int
      Passed on as it is.

    method_relative : int
      Passed on as it is.

    callFunction : Optional[int]
      The address of a 'void (*)(QObject *, QMetaObject::Call, int, void
      **)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signalId : int
      Passed on as it is.

    argCount : int
      Passed on as it is.

    argTypes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    argValues : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  QQueuedMetaCallEvent::QQueuedMetaCallEvent(ushort method_offset,
    #      ushort method_relative, QObjectPrivate::StaticMetaCallFunction
    #      callFunction, const QObject *sender, int signalId, int argCount,
    #      const QtPrivate::QMetaTypeInterface *const *argTypes, const void
    #      *const *argValues)
    argTypes = self._memoryOf(argTypes, ctypes.c_void_p, False)
    argValues = self._memoryOf(argValues, ctypes.c_void_p, False)
    self._noteCreation(QQueuedMetaCallEvent, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QQueuedMetaCallEventC1EttPFvP7QObjectN11QMetaObject4Cal'
        'lEiPPvEPKS0_iiPKPKN9QtPrivate18QMetaTypeInterfaceEPKPKv',
        method_offset, method_relative, callFunction, self._addressOf(sender,
        'QObject'), signalId, argCount, argTypes[0], argValues[0],
    ))

  @overload(
      WAIT['QtPrivate.QSlotObjectBase'], QObject, int, int, object, object,
  )
  @overload(
      WAIT['QtPrivate.QSlotObjectBase'], NoneType, int, int, object, object,
  )
  @overload(NoneType, QObject, int, int, object, object)
  @overload(NoneType, NoneType, int, int, object, object)
  def __init__(
      self,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      sender: Optional[QObject],
      signalId: int,
      argCount: int,
      argTypes: object,
      argValues: object,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQueuedMetaCallEvent::QQueuedMetaCallEvent(QtPrivate::QSlotObjectBase
    *slotObj, const QObject *sender, int signalId, int argCount, const
    QtPrivate::QMetaTypeInterface *const *argTypes, const void *const
    *argValues)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqueuedmetacallevent.html#QQueuedMetaCallEvent

    Parameters
    ----------

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signalId : int
      Passed on as it is.

    argCount : int
      Passed on as it is.

    argTypes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    argValues : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  QQueuedMetaCallEvent::QQueuedMetaCallEvent(QtPrivate::QSlotObjectBase
    #      *slotObj, const QObject *sender, int signalId, int argCount, const
    #      QtPrivate::QMetaTypeInterface *const *argTypes, const void *const
    #      *argValues)
    argTypes = self._memoryOf(argTypes, ctypes.c_void_p, False)
    argValues = self._memoryOf(argValues, ctypes.c_void_p, False)
    self._noteCreation(QQueuedMetaCallEvent, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QQueuedMetaCallEventC1EPN9QtPrivate15QSlotObjectBaseEPK'
        '7QObjectiiPKPKNS0_18QMetaTypeInterfaceEPKPKv',
        self._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
        self._addressOf(sender, 'QObject'), signalId, argCount, argTypes[0],
        argValues[0],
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

  def allocArgs(self) -> None:
    """
    Calls Qt's 'void QQueuedMetaCallEvent::allocArgs()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqueuedmetacallevent.html#allocArgs
    """
    #  void QQueuedMetaCallEvent::allocArgs()
    self.uglySide.call('ritual_ZN20QQueuedMetaCallEvent9allocArgsEv')

  @overload(int, object, object)
  def copyArgValues(
      self,
      argCount: int,
      argTypes: object,
      argValues: object,
  ) -> None:
    """
    Calls Qt's 'void QQueuedMetaCallEvent::copyArgValues(int argCount, const
    QtPrivate::QMetaTypeInterface *const *argTypes, const void *const
    *argValues)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqueuedmetacallevent.html#copyArgValues

    Parameters
    ----------

    argCount : int
      Passed on as it is.

    argTypes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    argValues : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QQueuedMetaCallEvent::copyArgValues(int argCount, const
    #      QtPrivate::QMetaTypeInterface *const *argTypes, const void *const
    #      *argValues)
    argTypes = self._memoryOf(argTypes, ctypes.c_void_p, False)
    argValues = self._memoryOf(argValues, ctypes.c_void_p, False)
    self.uglySide.call(
        'ritual_ZN20QQueuedMetaCallEvent13copyArgValuesEiPKPKN9QtPrivate18Q'
        'MetaTypeInterfaceEPKPKv',
        argCount, argTypes[0], argValues[0],
    )
