"""
QInternal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qnamespace.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QInternal(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QInternal: a plain Python object standing in front of
  one C++ QInternal.

  C++ hands a QInternal around as a copy, so every C++ QInternal behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QInternal that has a ritual and that Python can call
  so far, 3 names in all: 'registerCallback', 'unregisterCallback',
  'activateCallbacks'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QInternal::~QInternal()': the destructor: Python removes its C++
    QInternal by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QInternal is created by 'QInternal(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QInternal back gives a copy the ritual made for
    Python, in a new cute QInternal.
  """

  #  The enums Qt writes inside QInternal, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class CallMode(CuteNum):
    """
    The enum 'QInternal::CallMode' of Qt, with the 2 names Qt gives in it.
    """

    Testing = Kee[int](0)
    Live = Kee[int](1)

  class Callback(CuteNum):
    """
    The enum 'QInternal::Callback' of Qt, with the 2 names Qt gives in it.
    """

    EventNotifyCallback = Kee[int](0)
    LastCallback = Kee[int](1)

  class DockPosition(CuteNum):
    """
    The enum 'QInternal::DockPosition' of Qt, with the 5 names Qt gives in
    it.
    """

    LeftDock = Kee[int](0)
    RightDock = Kee[int](1)
    TopDock = Kee[int](2)
    BottomDock = Kee[int](3)
    DockCount = Kee[int](4)

  class PaintDeviceFlags(CuteNum):
    """
    The enum 'QInternal::PaintDeviceFlags' of Qt, with the 11 names Qt gives
    in it.
    """

    UnknownDevice = Kee[int](0)
    Widget = Kee[int](1)
    Pixmap = Kee[int](2)
    Image = Kee[int](3)
    Printer = Kee[int](4)
    Picture = Kee[int](5)
    Pbuffer = Kee[int](6)
    FramebufferObject = Kee[int](7)
    CustomRaster = Kee[int](8)
    PaintBuffer = Kee[int](10)
    OpenGL = Kee[int](11)

  class RelayoutType(CuteNum):
    """
    The enum 'QInternal::RelayoutType' of Qt, with the 3 names Qt gives in
    it.
    """

    RelayoutNormal = Kee[int](0)
    RelayoutDragging = Kee[int](1)
    RelayoutDropped = Kee[int](2)

  class SaveStateRule(CuteNum):
    """
    The enum 'QInternal::SaveStateRule' of Qt, with the 2 names Qt gives in
    it.
    """

    KeepSavedState = Kee[int](0)
    ClearSavedState = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(Callback, int)
  @overload(Callback, NoneType)
  def registerCallback(cb: Callback, callback: Optional[int]) -> bool:
    """
    Calls Qt's 'bool QInternal::registerCallback(Callback a0,
    qInternalCallback a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qinternal.html#registerCallback

    Parameters
    ----------

    cb : Callback
      Passed on as its number.

    callback : Optional[int]
      The address of a 'bool (*)(void **)', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  bool QInternal::registerCallback(Callback a0, qInternalCallback a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QInternal16registerCallbackENS_8CallbackEPFbPPvE',
        cb.value, CuteMixin._anAddress(callback),
    )

  @staticmethod
  @overload(Callback, int)
  @overload(Callback, NoneType)
  def unregisterCallback(cb: Callback, callback: Optional[int]) -> bool:
    """
    Calls Qt's 'bool QInternal::unregisterCallback(Callback a0,
    qInternalCallback a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qinternal.html#unregisterCallback

    Parameters
    ----------

    cb : Callback
      Passed on as its number.

    callback : Optional[int]
      The address of a 'bool (*)(void **)', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  bool QInternal::unregisterCallback(Callback a0, qInternalCallback a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QInternal18unregisterCallbackENS_8CallbackEPFbPPvE',
        cb.value, CuteMixin._anAddress(callback),
    )

  @staticmethod
  @overload(Callback, object)
  def activateCallbacks(cb: Callback, parameters: object) -> bool:
    """
    Calls Qt's 'bool QInternal::activateCallbacks(Callback a0, void **a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qinternal.html#activateCallbacks

    Parameters
    ----------

    cb : Callback
      Passed on as its number.

    parameters : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QInternal::activateCallbacks(Callback a0, void **a1)
    parameters = CuteMixin._memoryOf(parameters, ctypes.c_void_p, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QInternal17activateCallbacksENS_8CallbackEPPv',
        cb.value, parameters[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QInternal'

  #  Qt's '~QInternal()'. Naming it makes this a value class: Python owns
  #  every C++ QInternal behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QInternalD1Ev'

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

  def __copy__(self) -> QInternal:
    """
    Gives a new QInternal made by Qt's copy constructor: a C++ QInternal of
    its own, which Python owns, holding what this one holds.
    """
    return QInternal(self)

  def __deepcopy__(self, memo: dict) -> QInternal:
    """As '__copy__': C++ copies a QInternal whole."""
    return QInternal(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QInternal::QInternal()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qinternal.html#QInternal
    """
    #  QInternal::QInternal()
    self._noteCreation(QInternal, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QInternalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QInternal) -> None:
    """
    Calls Qt's 'QInternal::QInternal(const QInternal &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qinternal.html#QInternal

    Parameters
    ----------

    other : QInternal
      Passed on as a value: Qt reads the C++ QInternal, which stays Python's
      own.
    """
    #  QInternal::QInternal(const QInternal &other)
    self._noteCreation(QInternal, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QInternalC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
