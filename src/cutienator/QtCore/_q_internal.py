"""
QInternal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qnamespace.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QInternal(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QInternal: a plain Python object standing in front of
  one C++ QInternal.

  C++ hands a QInternal around as a copy, so every C++ QInternal behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QInternal yet. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QInternal::registerCallback(Callback a0, qInternalCallback
    a1)': takes a type Python has no way to hand over yet.
  - Qt's 'bool QInternal::unregisterCallback(Callback a0, qInternalCallback
    a1)': takes a type Python has no way to hand over yet.
  - Qt's 'bool QInternal::activateCallbacks(Callback a0, void **a1)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QInternal::~QInternal()': the destructor: Python removes its C++
    QInternal by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QInternal is created at the first use, not by 'QInternal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QInternal back gives a copy the ritual made for
    Python, in a new cute QInternal.
  - Each name of Qt's QInternal that has no cute function yet,
    'activateCallbacks', 'registerCallback', 'unregisterCallback', holds a
    function that raises 'NotImplementedError', and its docstring says why.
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
    self._noteCreation(QInternal, lambda: Rituals.call(
        'ritual_ZN9QInternalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QInternal) -> None:
    """
    Notes what was given, for Qt's 'QInternal::QInternal(const QInternal
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qinternal.html#QInternal

    Parameters
    ----------

    other : QInternal
      Passed on as a value: Qt reads the C++ QInternal, which stays Python's
      own.
    """
    #  QInternal::QInternal(const QInternal &other)
    self._noteCreation(QInternal, lambda: Rituals.call(
        'ritual_ZN9QInternalC1ERKS_', self._valueOf(other),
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
  def activateCallbacks(*__, **_) -> Never:
    """
    Qt's 'bool QInternal::activateCallbacks(Callback a0, void **a1)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QInternal.activateCallbacks' has no cute function yet. Qt's 'bool "
        "QInternal::activateCallbacks(Callback a0, void **a1)': takes a "
        "type Python has no way to hand over yet.")

  @staticmethod
  def registerCallback(*__, **_) -> Never:
    """
    Qt's 'bool QInternal::registerCallback(Callback a0, qInternalCallback
    a1)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QInternal.registerCallback' has no cute function yet. Qt's 'bool "
        "QInternal::registerCallback(Callback a0, qInternalCallback a1)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def unregisterCallback(*__, **_) -> Never:
    """
    Qt's 'bool QInternal::unregisterCallback(Callback a0, qInternalCallback
    a1)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QInternal.unregisterCallback' has no cute function yet. Qt's "
        "'bool QInternal::unregisterCallback(Callback a0, qInternalCallback "
        "a1)': takes a type Python has no way to hand over yet.")
