"""
QMetaCallEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QMetaCallEvent to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QAbstractMetaCallEvent, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QLatch, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLatch = WAIT['QLatch']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaCallEvent(QAbstractMetaCallEvent):
  """
  The cute side of Qt's QMetaCallEvent: a plain Python object standing in
  front of one C++ QMetaCallEvent.

  It is built on the cute 'QAbstractMetaCallEvent', as Qt's QMetaCallEvent is
  built on Qt's QAbstractMetaCallEvent, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMetaCallEvent that has a ritual and that Python can
  call so far, 2 names in all: 'placeMetaCall', 'id'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaCallEvent::QMetaCallEvent(const QObject *sender, int signalId,
    Data &&data)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QMetaCallEvent is created at the first use, not by
    'QMetaCallEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMetaCallEvent.
  """

  #  The classes Qt writes inside QMetaCallEvent, each a class in here as in
  #  C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaCallEvent::Data: a plain Python object
    standing in front of one C++ QMetaCallEvent::Data.

    What exists
    -----------

    No function of Qt's QMetaCallEvent::Data yet. It can be made from Python,
    in 1 way; see '__init__'. The data members of Qt's QMetaCallEvent::Data
    that Python can read are attributes, 5 in all: 'args_', 'callFunction_',
    'nargs_', 'method_offset_', 'method_relative_'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'writes the data member void ** QMetaCallEvent::Data::args_': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member QObjectPrivate::StaticMetaCallFunction
      QMetaCallEvent::Data::callFunction_': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMetaCallEvent::Data is created at the first use, not by
      'QMetaCallEvent::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QMetaCallEvent::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaCallEvent::Data'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaCallEvent::Data, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    args_ = Field()
    callFunction_ = Field()
    nargs_ = Field()
    method_offset_ = Field()
    method_relative_ = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @args_.GET
    def _getArgs_(self) -> Optional[int]:
      """
      Reads Qt's data member 'void ** QMetaCallEvent::Data::args_'.
      """
      #  reads the data member void ** QMetaCallEvent::Data::args_
      return self.uglySide.call('ritual_get_14QMetaCallEvent4Data5args_')

    @callFunction_.GET
    def _getCallFunction_(self) -> Optional[int]:
      """
      Reads Qt's data member 'QObjectPrivate::StaticMetaCallFunction
      QMetaCallEvent::Data::callFunction_'.
      """
      #  reads the data member QObjectPrivate::StaticMetaCallFunction
      #      QMetaCallEvent::Data::callFunction_
      return self.uglySide.call(
          'ritual_get_14QMetaCallEvent4Data13callFunction_',
      )

    @nargs_.GET
    def _getNargs_(self) -> int:
      """
      Reads Qt's data member 'int QMetaCallEvent::Data::nargs_'.
      """
      #  reads the data member int QMetaCallEvent::Data::nargs_
      return self.uglySide.call('ritual_get_14QMetaCallEvent4Data6nargs_')

    @method_offset_.GET
    def _getMethod_offset_(self) -> int:
      """
      Reads Qt's data member 'ushort QMetaCallEvent::Data::method_offset_'.
      """
      #  reads the data member ushort QMetaCallEvent::Data::method_offset_
      return self.uglySide.call(
          'ritual_get_14QMetaCallEvent4Data14method_offset_',
      )

    @method_relative_.GET
    def _getMethod_relative_(self) -> int:
      """
      Reads Qt's data member 'ushort QMetaCallEvent::Data::method_relative_'.
      """
      #  reads the data member ushort QMetaCallEvent::Data::method_relative_
      return self.uglySide.call(
          'ritual_get_14QMetaCallEvent4Data16method_relative_',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nargs_.SET
    def _setNargs_(self, value: int) -> None:
      """
      Writes Qt's data member 'int QMetaCallEvent::Data::nargs_'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nargs_', value, int)
      #  writes the data member int QMetaCallEvent::Data::nargs_
      self.uglySide.call('ritual_set_14QMetaCallEvent4Data6nargs_', value)

    @method_offset_.SET
    def _setMethod_offset_(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort QMetaCallEvent::Data::method_offset_'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('method_offset_', value, int)
      #  writes the data member ushort QMetaCallEvent::Data::method_offset_
      self.uglySide.call(
          'ritual_set_14QMetaCallEvent4Data14method_offset_', value,
      )

    @method_relative_.SET
    def _setMethod_relative_(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QMetaCallEvent::Data::method_relative_'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('method_relative_', value, int)
      #  writes the data member ushort QMetaCallEvent::Data::method_relative_
      self.uglySide.call(
          'ritual_set_14QMetaCallEvent4Data16method_relative_', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMetaCallEvent::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetacallevent-data.html#Data
      """
      #  QMetaCallEvent::Data::Data()
      self._noteCreation(QMetaCallEvent.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QMetaCallEvent4DataC1Ev',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaCallEvent'

  #  A C++ QMetaCallEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMetaCallEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def id(self) -> int:
    """
    Calls Qt's 'int QMetaCallEvent::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacallevent.html#id
    """
    #  int QMetaCallEvent::id() const
    return self.uglySide.call('ritual_ZNK14QMetaCallEvent2idEv')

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

  @overload(int, int, int, QObject, int, object, QLatch)
  @overload(int, int, int, QObject, int, object, NoneType)
  @overload(int, int, int, NoneType, int, object, QLatch)
  @overload(int, int, int, NoneType, int, object, NoneType)
  @overload(int, int, NoneType, QObject, int, object, QLatch)
  @overload(int, int, NoneType, QObject, int, object, NoneType)
  @overload(int, int, NoneType, NoneType, int, object, QLatch)
  @overload(int, int, NoneType, NoneType, int, object, NoneType)
  def __init__(
      self,
      method_offset: int,
      method_relative: int,
      callFunction: Optional[int],
      sender: Optional[QObject],
      signalId: int,
      args: object,
      latch: Optional[QLatch],
  ) -> None:
    """
    Notes what was given, for Qt's 'QMetaCallEvent::QMetaCallEvent(ushort
    method_offset, ushort method_relative,
    QObjectPrivate::StaticMetaCallFunction callFunction, const QObject
    *sender, int signalId, void **args, QLatch *latch)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetacallevent.html#QMetaCallEvent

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

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    latch : Optional[QLatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QMetaCallEvent::QMetaCallEvent(ushort method_offset, ushort
    #      method_relative, QObjectPrivate::StaticMetaCallFunction
    #      callFunction, const QObject *sender, int signalId, void **args,
    #      QLatch *latch)
    args = self._memoryOf(args, ctypes.c_void_p, True)
    self._noteCreation(QMetaCallEvent, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QMetaCallEventC1EttPFvP7QObjectN11QMetaObject4CallEiPPv'
        'EPKS0_iS5_P6QLatch',
        method_offset, method_relative, callFunction, self._addressOf(sender,
        'QObject'), signalId, args[0], self._addressOf(latch),
    ))

  @overload(WAIT['QtPrivate.QSlotObjectBase'], QObject, int, object, QLatch)
  @overload(
      WAIT['QtPrivate.QSlotObjectBase'], QObject, int, object, NoneType,
  )
  @overload(WAIT['QtPrivate.QSlotObjectBase'], NoneType, int, object, QLatch)
  @overload(
      WAIT['QtPrivate.QSlotObjectBase'], NoneType, int, object, NoneType,
  )
  @overload(NoneType, QObject, int, object, QLatch)
  @overload(NoneType, QObject, int, object, NoneType)
  @overload(NoneType, NoneType, int, object, QLatch)
  @overload(NoneType, NoneType, int, object, NoneType)
  def __init__(
      self,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      sender: Optional[QObject],
      signalId: int,
      args: object,
      latch: Optional[QLatch],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QMetaCallEvent::QMetaCallEvent(QtPrivate::QSlotObjectBase *slotObj,
    const QObject *sender, int signalId, void **args, QLatch *latch)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetacallevent.html#QMetaCallEvent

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

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    latch : Optional[QLatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QMetaCallEvent::QMetaCallEvent(QtPrivate::QSlotObjectBase *slotObj,
    #      const QObject *sender, int signalId, void **args, QLatch *latch)
    args = self._memoryOf(args, ctypes.c_void_p, True)
    self._noteCreation(QMetaCallEvent, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QMetaCallEventC1EPN9QtPrivate15QSlotObjectBaseEPK7QObje'
        'ctiPPvP6QLatch',
        self._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
        self._addressOf(sender, 'QObject'), signalId, args[0],
        self._addressOf(latch),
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

  @overload(QObject)
  @overload(NoneType)
  def placeMetaCall(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QMetaCallEvent::placeMetaCall(QObject *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacallevent.html#placeMetaCall

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaCallEvent::placeMetaCall(QObject *object)
    ritual = 'ritual_ZN14QMetaCallEvent13placeMetaCallEP7QObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QMetaCallEvent13placeMetaCallEP7QObject'
    self.uglySide.call(ritual, self._addressOf(object, 'QObject'))
