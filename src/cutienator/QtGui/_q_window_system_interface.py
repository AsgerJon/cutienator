"""
QWindowSystemInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h, Qt 6.12.0. Changes made
#  here are lost, save 'handleApplicationStateChanged',
#  'handleApplicationTermination', 'handleCloseEvent',
#  'handleContextMenuEvent', 'handleEnterEvent', 'handleExposeEvent',
#  'handleFocusWindowChanged', 'handleGeometryChange', 'handleKeyEvent',
#  'handleLeaveEvent', 'handleMouseEvent', 'handlePaintEvent',
#  'handleSafeAreaMarginsChanged', 'handleThemeChange',
#  'handleTouchCancelEvent', 'handleTouchEvent',
#  'handleWindowDevicePixelRatioChanged', 'handleWindowScreenChanged',
#  'handleWindowStateChanged' (the 25 functions of the templates whose
#  delivery has a default), written by hand on 2026-12-06 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QEventLoop, QList
from . import QEventPoint

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QMimeData, QPoint, QPointF, QRect, QUrl
  from . import QInputDevice, QPlatformDragQtResponse
  from . import QPlatformDropQtResponse, QPlatformScreen, QPointingDevice
  from . import QRegion, QScreen, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QInputDevice = WAIT['QInputDevice']
  QMimeData = WAIT['QMimeData']
  QPlatformScreen = WAIT['QPlatformScreen']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QPointingDevice = WAIT['QPointingDevice']
  QRect = WAIT['QRect']
  QRegion = WAIT['QRegion']
  QScreen = WAIT['QScreen']
  QUrl = WAIT['QUrl']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowSystemInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWindowSystemInterface: a plain Python object
  standing in front of one C++ QWindowSystemInterface.

  C++ hands a QWindowSystemInterface around as a copy, so every C++
  QWindowSystemInterface behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWindowSystemInterface that has a ritual and that
  Python can call so far, 31 names in all: 'handleShortcutEvent',
  'handleExtendedKeyEvent', 'handleWheelEvent', 'registerInputDevice',
  'handleEnterLeaveEvent', 'handleDrag', 'handleDrop', 'handleNativeEvent',
  'handleScreenAdded', 'handleScreenRemoved', 'handlePrimaryScreenChanged',
  'handleScreenOrientationChange', 'handleScreenGeometryChange',
  'handleScreenLogicalDotsPerInchChange', 'handleScreenRefreshRateChange',
  'handleFileOpenEvent', 'handleTabletEvent',
  'handleTabletEnterLeaveProximityEvent', 'handleTabletEnterProximityEvent',
  'handleTabletLeaveProximityEvent', 'handleGestureEvent',
  'handleGestureEventWithRealValue', 'handleGestureEventWithValueAndDelta',
  'handlePlatformPanelEvent', 'handleEnterWhatsThisEvent',
  'sendWindowSystemEvents', 'setSynchronousWindowSystemEvents',
  'flushWindowSystemEvents', 'deferredFlushWindowSystemEvents',
  'windowSystemEventsQueued', 'nonUserInputEventsQueued'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWindowSystemInterface::~QWindowSystemInterface()': the destructor:
    Python removes its C++ QWindowSystemInterface by it, and has no other use
    for it.

  What has no ritual
  ------------------

  25 of the 70 functions Qt declares: 25 a template.

  What to expect
  --------------

  - The C++ QWindowSystemInterface is created at the first use, not by
    'QWindowSystemInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWindowSystemInterface back gives a copy the ritual
    made for Python, in a new cute QWindowSystemInterface.
  - The functions of Qt's templates whose one parameter, the delivery, has
    a default ('handleCloseEvent', 'handleMouseEvent', ... 19 names) are
    written by hand, each calling the instance with
    QWindowSystemInterface::DefaultDelivery, as C++ calls them.
  """

  #  The classes Qt writes inside QWindowSystemInterface, each a class in
  #  here as in C++.

  class AsynchronousDelivery(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterface::AsynchronousDelivery: a
    plain Python object standing in front of one C++
    QWindowSystemInterface::AsynchronousDelivery.

    C++ hands a QWindowSystemInterface::AsynchronousDelivery around as a
    copy, so every C++ QWindowSystemInterface::AsynchronousDelivery behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterface::AsynchronousDelivery yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterface::AsynchronousDelivery::~AsynchronousDelivery(
      )': the destructor: Python removes its C++
      QWindowSystemInterface::AsynchronousDelivery by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterface::AsynchronousDelivery is created at the
      first use, not by 'QWindowSystemInterface::AsynchronousDelivery(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterface::AsynchronousDelivery back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterface::AsynchronousDelivery.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterface::AsynchronousDelivery'

    #  Qt's '~QWindowSystemInterface::AsynchronousDelivery()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterface::AsynchronousDelivery behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QWindowSystemInterface20AsynchronousDeliveryD1Ev')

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

    def __copy__(self) -> AsynchronousDelivery:
      """
      Gives a new QWindowSystemInterface::AsynchronousDelivery made by Qt's
      copy constructor: a C++ QWindowSystemInterface::AsynchronousDelivery of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterface.AsynchronousDelivery(self)

    def __deepcopy__(self, memo: dict) -> AsynchronousDelivery:
      """As '__copy__': C++ copies a QWindowSystemInterface::AsynchronousDelivery whole."""
      return QWindowSystemInterface.AsynchronousDelivery(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::AsynchronousDelivery::AsynchronousDelivery()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-asynchronousdelivery.html
      """
      #  QWindowSystemInterface::AsynchronousDelivery::AsynchronousDelivery()
      self._noteCreation(
          QWindowSystemInterface.AsynchronousDelivery,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN22QWindowSystemInterface20AsynchronousDeliveryC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterface.AsynchronousDelivery,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::AsynchronousDelivery::AsynchronousDelivery(
      const QWindowSystemInterface::AsynchronousDelivery &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-asynchronousdelivery.html

      Parameters
      ----------

      other : QWindowSystemInterface.AsynchronousDelivery
        Passed on as a value: Qt reads the C++
        QWindowSystemInterface::AsynchronousDelivery, which stays Python's
        own.
      """
      #  QWindowSystemInterface::AsynchronousDelivery::
      #      AsynchronousDelivery(const
      #      QWindowSystemInterface::AsynchronousDelivery &other)
      self._noteCreation(
          QWindowSystemInterface.AsynchronousDelivery,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN22QWindowSystemInterface20AsynchronousDeliveryC1ERK'
              'S0_',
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

  class DefaultDelivery(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterface::DefaultDelivery: a plain
    Python object standing in front of one C++
    QWindowSystemInterface::DefaultDelivery.

    C++ hands a QWindowSystemInterface::DefaultDelivery around as a copy, so
    every C++ QWindowSystemInterface::DefaultDelivery behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterface::DefaultDelivery yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterface::DefaultDelivery::~DefaultDelivery()': the
      destructor: Python removes its C++
      QWindowSystemInterface::DefaultDelivery by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QWindowSystemInterface::DefaultDelivery is created at the first
      use, not by 'QWindowSystemInterface::DefaultDelivery(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterface::DefaultDelivery back gives
      a copy the ritual made for Python, in a new cute
      QWindowSystemInterface::DefaultDelivery.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterface::DefaultDelivery'

    #  Qt's '~QWindowSystemInterface::DefaultDelivery()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterface::DefaultDelivery behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QWindowSystemInterface15DefaultDeliveryD1Ev')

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

    def __copy__(self) -> DefaultDelivery:
      """
      Gives a new QWindowSystemInterface::DefaultDelivery made by Qt's copy
      constructor: a C++ QWindowSystemInterface::DefaultDelivery of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterface.DefaultDelivery(self)

    def __deepcopy__(self, memo: dict) -> DefaultDelivery:
      """As '__copy__': C++ copies a QWindowSystemInterface::DefaultDelivery whole."""
      return QWindowSystemInterface.DefaultDelivery(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::DefaultDelivery::DefaultDelivery()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-defaultdelivery.html
      """
      #  QWindowSystemInterface::DefaultDelivery::DefaultDelivery()
      self._noteCreation(
          QWindowSystemInterface.DefaultDelivery, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN22QWindowSystemInterface15DefaultDeliveryC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterface.DefaultDelivery,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::DefaultDelivery::DefaultDelivery(const
      QWindowSystemInterface::DefaultDelivery &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-defaultdelivery.html

      Parameters
      ----------

      other : QWindowSystemInterface.DefaultDelivery
        Passed on as a value: Qt reads the C++
        QWindowSystemInterface::DefaultDelivery, which stays Python's own.
      """
      #  QWindowSystemInterface::DefaultDelivery::DefaultDelivery(const
      #      QWindowSystemInterface::DefaultDelivery &other)
      self._noteCreation(
          QWindowSystemInterface.DefaultDelivery, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN22QWindowSystemInterface15DefaultDeliveryC1ERKS0_',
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

  class SynchronousDelivery(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterface::SynchronousDelivery: a
    plain Python object standing in front of one C++
    QWindowSystemInterface::SynchronousDelivery.

    C++ hands a QWindowSystemInterface::SynchronousDelivery around as a copy,
    so every C++ QWindowSystemInterface::SynchronousDelivery behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterface::SynchronousDelivery yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterface::SynchronousDelivery::~SynchronousDelivery()':
      the destructor: Python removes its C++
      QWindowSystemInterface::SynchronousDelivery by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterface::SynchronousDelivery is created at the
      first use, not by 'QWindowSystemInterface::SynchronousDelivery(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterface::SynchronousDelivery back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterface::SynchronousDelivery.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterface::SynchronousDelivery'

    #  Qt's '~QWindowSystemInterface::SynchronousDelivery()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterface::SynchronousDelivery behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QWindowSystemInterface19SynchronousDeliveryD1Ev')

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

    def __copy__(self) -> SynchronousDelivery:
      """
      Gives a new QWindowSystemInterface::SynchronousDelivery made by Qt's
      copy constructor: a C++ QWindowSystemInterface::SynchronousDelivery of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterface.SynchronousDelivery(self)

    def __deepcopy__(self, memo: dict) -> SynchronousDelivery:
      """As '__copy__': C++ copies a QWindowSystemInterface::SynchronousDelivery whole."""
      return QWindowSystemInterface.SynchronousDelivery(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::SynchronousDelivery::SynchronousDelivery()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-synchronousdelivery.html
      """
      #  QWindowSystemInterface::SynchronousDelivery::SynchronousDelivery()
      self._noteCreation(
          QWindowSystemInterface.SynchronousDelivery,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN22QWindowSystemInterface19SynchronousDeliveryC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterface.SynchronousDelivery,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::SynchronousDelivery::SynchronousDelivery(const
      QWindowSystemInterface::SynchronousDelivery &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-synchronousdelivery.html

      Parameters
      ----------

      other : QWindowSystemInterface.SynchronousDelivery
        Passed on as a value: Qt reads the C++
        QWindowSystemInterface::SynchronousDelivery, which stays Python's
        own.
      """
      #  QWindowSystemInterface::SynchronousDelivery::
      #      SynchronousDelivery(const
      #      QWindowSystemInterface::SynchronousDelivery &other)
      self._noteCreation(
          QWindowSystemInterface.SynchronousDelivery,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN22QWindowSystemInterface19SynchronousDeliveryC1ERKS'
              '0_',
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

  class TouchPoint(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterface::TouchPoint: a plain Python
    object standing in front of one C++ QWindowSystemInterface::TouchPoint.

    C++ hands a QWindowSystemInterface::TouchPoint around as a copy, so every
    C++ QWindowSystemInterface::TouchPoint behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterface::TouchPoint yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterface::TouchPoint that Python can read are attributes, 9
    in all: 'id', 'uniqueId', 'normalPosition', 'area', 'pressure',
    'rotation', 'state', 'velocity', 'rawPositions'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterface::TouchPoint::~TouchPoint()': the
      destructor: Python removes its C++ QWindowSystemInterface::TouchPoint
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterface::TouchPoint is created at the first use,
      not by 'QWindowSystemInterface::TouchPoint(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterface::TouchPoint back gives a
      copy the ritual made for Python, in a new cute
      QWindowSystemInterface::TouchPoint.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterface::TouchPoint'

    #  Qt's '~QWindowSystemInterface::TouchPoint()'. Naming it makes this a
    #  value class: Python owns every C++ QWindowSystemInterface::TouchPoint
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QWindowSystemInterface10TouchPointD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterface::TouchPoint, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    id = Field()
    uniqueId = Field()
    normalPosition = Field()
    area = Field()
    pressure = Field()
    rotation = Field()
    state = Field()
    velocity = Field()
    rawPositions = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.GET
    def _getId(self) -> int:
      """
      Reads Qt's data member 'int QWindowSystemInterface::TouchPoint::id'.
      """
      #  reads the data member int QWindowSystemInterface::TouchPoint::id
      return self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint2id',
      )

    @uniqueId.GET
    def _getUniqueId(self) -> int:
      """
      Reads Qt's data member 'qint64
      QWindowSystemInterface::TouchPoint::uniqueId'.
      """
      #  reads the data member qint64
      #      QWindowSystemInterface::TouchPoint::uniqueId
      return self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint8uniqueId',
      )

    @normalPosition.GET
    def _getNormalPosition(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterface::TouchPoint::normalPosition' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterface::TouchPoint. It keeps this object
      alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterface::TouchPoint::normalPosition
      address = self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint14normalPosition',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @area.GET
    def _getArea(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QWindowSystemInterface::TouchPoint::area' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QWindowSystemInterface::TouchPoint. It keeps this object alive while it
      is held.
      """
      #  reads the data member QRectF
      #      QWindowSystemInterface::TouchPoint::area
      address = self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint4area',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @pressure.GET
    def _getPressure(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterface::TouchPoint::pressure'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterface::TouchPoint::pressure
      return self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint8pressure',
      )

    @rotation.GET
    def _getRotation(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterface::TouchPoint::rotation'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterface::TouchPoint::rotation
      return self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint8rotation',
      )

    @state.GET
    def _getState(self) -> QEventPoint.State:
      """
      Reads Qt's data member 'QEventPoint::State
      QWindowSystemInterface::TouchPoint::state'.
      """
      #  reads the data member QEventPoint::State
      #      QWindowSystemInterface::TouchPoint::state
      return QEventPoint.State(self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint5state',
      ))

    @velocity.GET
    def _getVelocity(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D
      QWindowSystemInterface::TouchPoint::velocity' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QWindowSystemInterface::TouchPoint. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector2D
      #      QWindowSystemInterface::TouchPoint::velocity
      address = self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint8velocity',
      )
      from . import QVector2D
      return QVector2D._cuteInside(address, self)

    @rawPositions.GET
    def _getRawPositions(self) -> QList[QPointF]:
      """
      Reads Qt's data member 'QList<QPointF>
      QWindowSystemInterface::TouchPoint::rawPositions' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterface::TouchPoint. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<QPointF>
      #      QWindowSystemInterface::TouchPoint::rawPositions
      address = self.uglySide.call(
          'ritual_get_22QWindowSystemInterface10TouchPoint12rawPositions',
      )
      from ..QtCore import QPointF
      return QList[QPointF]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'int QWindowSystemInterface::TouchPoint::id'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member int QWindowSystemInterface::TouchPoint::id
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint2id', value,
      )

    @uniqueId.SET
    def _setUniqueId(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QWindowSystemInterface::TouchPoint::uniqueId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('uniqueId', value, int)
      #  writes the data member qint64
      #      QWindowSystemInterface::TouchPoint::uniqueId
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint8uniqueId', value,
      )

    @normalPosition.SET
    def _setNormalPosition(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterface::TouchPoint::normalPosition'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('normalPosition', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterface::TouchPoint::normalPosition
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint14normalPosition',
          self._valueOf(value, 'QPointF'),
      )

    @area.SET
    def _setArea(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QWindowSystemInterface::TouchPoint::area'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('area', value, QRectF)
      #  writes the data member QRectF
      #      QWindowSystemInterface::TouchPoint::area
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint4area',
          self._valueOf(value),
      )

    @pressure.SET
    def _setPressure(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterface::TouchPoint::pressure'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('pressure', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterface::TouchPoint::pressure
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint8pressure', value,
      )

    @rotation.SET
    def _setRotation(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterface::TouchPoint::rotation'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rotation', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterface::TouchPoint::rotation
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint8rotation', value,
      )

    @state.SET
    def _setState(self, value: QEventPoint.State) -> None:
      """
      Writes Qt's data member 'QEventPoint::State
      QWindowSystemInterface::TouchPoint::state'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QEventPoint.State):
        raise TypeException('state', value, QEventPoint.State)
      #  writes the data member QEventPoint::State
      #      QWindowSystemInterface::TouchPoint::state
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint5state',
          value.value,
      )

    @velocity.SET
    def _setVelocity(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D
      QWindowSystemInterface::TouchPoint::velocity'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('velocity', value, QVector2D)
      #  writes the data member QVector2D
      #      QWindowSystemInterface::TouchPoint::velocity
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint8velocity',
          self._valueOf(value),
      )

    @rawPositions.SET
    def _setRawPositions(self, value: QList[QPointF]) -> None:
      """
      Writes Qt's data member 'QList<QPointF>
      QWindowSystemInterface::TouchPoint::rawPositions'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if isinstance(value, (list, tuple)):
        value = QList[QPointF](value)
      if not isinstance(value, QList[QPointF]):
        raise TypeException('rawPositions', value, QList[QPointF])
      #  writes the data member QList<QPointF>
      #      QWindowSystemInterface::TouchPoint::rawPositions
      self.uglySide.call(
          'ritual_set_22QWindowSystemInterface10TouchPoint12rawPositions',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TouchPoint:
      """
      Gives a new QWindowSystemInterface::TouchPoint made by Qt's copy
      constructor: a C++ QWindowSystemInterface::TouchPoint of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterface.TouchPoint(self)

    def __deepcopy__(self, memo: dict) -> TouchPoint:
      """As '__copy__': C++ copies a QWindowSystemInterface::TouchPoint whole."""
      return QWindowSystemInterface.TouchPoint(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::TouchPoint::TouchPoint()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-touchpoint.html
      """
      #  QWindowSystemInterface::TouchPoint::TouchPoint()
      self._noteCreation(
          QWindowSystemInterface.TouchPoint, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN22QWindowSystemInterface10TouchPointC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QWindowSystemInterface.TouchPoint) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterface::TouchPoint::TouchPoint(const
      QWindowSystemInterface::TouchPoint &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterface-touchpoint.html

      Parameters
      ----------

      other : QWindowSystemInterface.TouchPoint
        Passed on as a value: Qt reads the C++
        QWindowSystemInterface::TouchPoint, which stays Python's own.
      """
      #  QWindowSystemInterface::TouchPoint::TouchPoint(const
      #      QWindowSystemInterface::TouchPoint &other)
      self._noteCreation(
          QWindowSystemInterface.TouchPoint, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN22QWindowSystemInterface10TouchPointC1ERKS0_',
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

  #  Qt's 'QList<QWindowSystemInterface::TouchPoint>': the list of
  #  QWindowSystemInterface::TouchPoint, which 'QList[TouchPoint]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QWindowSystemInterface::TouchPoint.
  QList.createSpecialization(
      TouchPoint, 'value',
      make='ritual_list_make_QWindowSystemInterface__TouchPoint',
      add='ritual_list_add_QWindowSystemInterface__TouchPoint',
      size='ritual_list_size_QWindowSystemInterface__TouchPoint',
      at='ritual_list_at_QWindowSystemInterface__TouchPoint',
      drop='ritual_list_drop_QWindowSystemInterface__TouchPoint',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWindow, int, int, Qt.KeyboardModifiers, int, int, int)
  @overload(NoneType, int, int, Qt.KeyboardModifiers, int, int, int)
  @overload(QWindow, int, int, Qt.KeyboardModifiers, int, int, int, str)
  @overload(NoneType, int, int, Qt.KeyboardModifiers, int, int, int, str)
  @overload(
      QWindow, int, int, Qt.KeyboardModifiers, int, int, int, str, bool,
  )
  @overload(
      NoneType, int, int, Qt.KeyboardModifiers, int, int, int, str, bool,
  )
  @overload(
      QWindow, int, int, Qt.KeyboardModifiers, int, int, int, str, bool, int,
  )
  @overload(
      NoneType, int, int, Qt.KeyboardModifiers, int, int, int, str, bool,
      int,
  )
  def handleShortcutEvent(
      window: Optional[QWindow],
      timestamp: int,
      k: int,
      mods: Qt.KeyboardModifiers,
      nativeScanCode: int,
      nativeVirtualKey: int,
      nativeModifiers: int,
      text: str = '',
      autorep: bool = False,
      count: int = 1,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleShortcutEvent(QWindow
    *window, ulong timestamp, int k, Qt::KeyboardModifiers mods, quint32
    nativeScanCode, quint32 nativeVirtualKey, quint32 nativeModifiers, const
    QString &text, bool autorep, ushort count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleShortcutEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    k : int
      Passed on as it is.

    mods : Qt.KeyboardModifiers
      Passed on as its number.

    nativeScanCode : int
      Passed on as it is.

    nativeVirtualKey : int
      Passed on as it is.

    nativeModifiers : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QWindowSystemInterface::handleShortcutEvent(QWindow *window,
    #      ulong timestamp, int k, Qt::KeyboardModifiers mods, quint32
    #      nativeScanCode, quint32 nativeVirtualKey, quint32 nativeModifiers,
    #      const QString &text, bool autorep, ushort count)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface19handleShortcutEventEP7QWindowmi'
        '6QFlagsIN2Qt16KeyboardModifierEEjjjRK7QStringbt',
        CuteMixin._addressOf(window), timestamp, k, mods.value,
        nativeScanCode, nativeVirtualKey, nativeModifiers, text, autorep,
        count,
    )

  @staticmethod
  @overload(QWindow, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int)
  @overload(NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int)
  @overload(
      QWindow, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str,
  )
  @overload(
      NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str,
  )
  @overload(
      QWindow, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str,
      bool,
  )
  @overload(
      NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str,
      bool,
  )
  @overload(
      QWindow, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str,
      bool, int,
  )
  @overload(
      NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int, str,
      bool, int,
  )
  def handleExtendedKeyEvent(
      window: Optional[QWindow],
      type: QEvent.Type,
      key: int,
      modifiers: Qt.KeyboardModifiers,
      nativeScanCode: int,
      nativeVirtualKey: int,
      nativeModifiers: int,
      text: str = '',
      autorep: bool = False,
      count: int = 1,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleExtendedKeyEvent(QWindow
    *window, QEvent::Type type, int key, Qt::KeyboardModifiers modifiers,
    quint32 nativeScanCode, quint32 nativeVirtualKey, quint32
    nativeModifiers, const QString &text, bool autorep, ushort count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleExtendedKeyEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QEvent.Type
      Passed on as its number.

    key : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    nativeScanCode : int
      Passed on as it is.

    nativeVirtualKey : int
      Passed on as it is.

    nativeModifiers : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QWindowSystemInterface::handleExtendedKeyEvent(QWindow *window,
    #      QEvent::Type type, int key, Qt::KeyboardModifiers modifiers,
    #      quint32 nativeScanCode, quint32 nativeVirtualKey, quint32
    #      nativeModifiers, const QString &text, bool autorep, ushort count)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface22handleExtendedKeyEventEP7QWindo'
        'wN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEEjjjRK7QStringbt',
        CuteMixin._addressOf(window), type.value, key, modifiers.value,
        nativeScanCode, nativeVirtualKey, nativeModifiers, text, autorep,
        count,
    )

  @staticmethod
  @overload(
      QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
  )
  @overload(
      NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
  )
  @overload(
      QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
      str,
  )
  @overload(
      NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
      str,
  )
  @overload(
      QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
      str, bool,
  )
  @overload(
      NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
      str, bool,
  )
  @overload(
      QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
      str, bool, int,
  )
  @overload(
      NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
      str, bool, int,
  )
  def handleExtendedKeyEvent(
      window: Optional[QWindow],
      timestamp: int,
      type: QEvent.Type,
      key: int,
      modifiers: Qt.KeyboardModifiers,
      nativeScanCode: int,
      nativeVirtualKey: int,
      nativeModifiers: int,
      text: str = '',
      autorep: bool = False,
      count: int = 1,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleExtendedKeyEvent(QWindow
    *window, ulong timestamp, QEvent::Type type, int key,
    Qt::KeyboardModifiers modifiers, quint32 nativeScanCode, quint32
    nativeVirtualKey, quint32 nativeModifiers, const QString &text, bool
    autorep, ushort count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleExtendedKeyEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    type : QEvent.Type
      Passed on as its number.

    key : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    nativeScanCode : int
      Passed on as it is.

    nativeVirtualKey : int
      Passed on as it is.

    nativeModifiers : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QWindowSystemInterface::handleExtendedKeyEvent(QWindow *window,
    #      ulong timestamp, QEvent::Type type, int key, Qt::KeyboardModifiers
    #      modifiers, quint32 nativeScanCode, quint32 nativeVirtualKey,
    #      quint32 nativeModifiers, const QString &text, bool autorep, ushort
    #      count)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface22handleExtendedKeyEventEP7QWindo'
        'wmN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEEjjjRK7QStringbt',
        CuteMixin._addressOf(window), timestamp, type.value, key,
        modifiers.value, nativeScanCode, nativeVirtualKey, nativeModifiers,
        text, autorep, count,
    )

  @staticmethod
  @overload(
      QWindow, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int,
  )
  @overload(
      QWindow, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int,
  )
  @overload(
      NoneType, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int,
  )
  @overload(
      NoneType, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int,
  )
  @overload(
      QWindow, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int, str,
  )
  @overload(
      QWindow, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int, str,
  )
  @overload(
      NoneType, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int, str,
  )
  @overload(
      NoneType, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int, str,
  )
  @overload(
      QWindow, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int, str, bool,
  )
  @overload(
      QWindow, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int, str, bool,
  )
  @overload(
      NoneType, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int, str, bool,
  )
  @overload(
      NoneType, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int, str, bool,
  )
  @overload(
      QWindow, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int, str, bool, int,
  )
  @overload(
      QWindow, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int, str, bool, int,
  )
  @overload(
      NoneType, int, QInputDevice, QEvent.Type, int, Qt.KeyboardModifiers,
      int, int, int, str, bool, int,
  )
  @overload(
      NoneType, int, NoneType, QEvent.Type, int, Qt.KeyboardModifiers, int,
      int, int, str, bool, int,
  )
  def handleExtendedKeyEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QInputDevice],
      type: QEvent.Type,
      key: int,
      modifiers: Qt.KeyboardModifiers,
      nativeScanCode: int,
      nativeVirtualKey: int,
      nativeModifiers: int,
      text: str = '',
      autorep: bool = False,
      count: int = 1,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleExtendedKeyEvent(QWindow
    *window, ulong timestamp, const QInputDevice *device, QEvent::Type type,
    int key, Qt::KeyboardModifiers modifiers, quint32 nativeScanCode, quint32
    nativeVirtualKey, quint32 nativeModifiers, const QString &text, bool
    autorep, ushort count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleExtendedKeyEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QInputDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QEvent.Type
      Passed on as its number.

    key : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    nativeScanCode : int
      Passed on as it is.

    nativeVirtualKey : int
      Passed on as it is.

    nativeModifiers : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QWindowSystemInterface::handleExtendedKeyEvent(QWindow *window,
    #      ulong timestamp, const QInputDevice *device, QEvent::Type type,
    #      int key, Qt::KeyboardModifiers modifiers, quint32 nativeScanCode,
    #      quint32 nativeVirtualKey, quint32 nativeModifiers, const QString
    #      &text, bool autorep, ushort count)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface22handleExtendedKeyEventEP7QWindo'
        'wmPK12QInputDeviceN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEEj'
        'jjRK7QStringbt',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), type.value, key, modifiers.value,
        nativeScanCode, nativeVirtualKey, nativeModifiers, text, autorep,
        count,
    )

  @staticmethod
  @overload(QWindow, QPointF, QPointF, QPoint, QPoint)
  @overload(NoneType, QPointF, QPointF, QPoint, QPoint)
  @overload(QWindow, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers)
  @overload(NoneType, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers)
  @overload(
      QWindow, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase,
  )
  @overload(
      NoneType, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase,
  )
  @overload(
      QWindow, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase, Qt.MouseEventSource,
  )
  @overload(
      NoneType, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase, Qt.MouseEventSource,
  )
  def handleWheelEvent(
      window: Optional[QWindow],
      local: QPointF,
      global_: QPointF,
      pixelDelta: QPoint,
      angleDelta: QPoint,
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      phase: Qt.ScrollPhase = Qt.ScrollPhase.NoScrollPhase,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleWheelEvent(QWindow
    *window, const QPointF &local, const QPointF &global, QPoint pixelDelta,
    QPoint angleDelta, Qt::KeyboardModifiers mods, Qt::ScrollPhase phase,
    Qt::MouseEventSource source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleWheelEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pixelDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    angleDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    phase : Qt.ScrollPhase
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ScrollPhase.NoScrollPhase.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.
    """
    #  bool QWindowSystemInterface::handleWheelEvent(QWindow *window, const
    #      QPointF &local, const QPointF &global, QPoint pixelDelta, QPoint
    #      angleDelta, Qt::KeyboardModifiers mods, Qt::ScrollPhase phase,
    #      Qt::MouseEventSource source)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleWheelEventEP7QWindowRK7QP'
        'ointFS4_6QPointS5_6QFlagsIN2Qt16KeyboardModifierEENS7_11ScrollPhas'
        'eENS7_16MouseEventSourceE',
        CuteMixin._addressOf(window), CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'),
        CuteMixin._valueOf(pixelDelta), CuteMixin._valueOf(angleDelta),
        mods.value, phase.value, source.value,
    )

  @staticmethod
  @overload(QWindow, int, QPointF, QPointF, QPoint, QPoint)
  @overload(NoneType, int, QPointF, QPointF, QPoint, QPoint)
  @overload(
      QWindow, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase,
  )
  @overload(
      NoneType, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase,
  )
  @overload(
      QWindow, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase, Qt.MouseEventSource,
  )
  @overload(
      NoneType, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase, Qt.MouseEventSource,
  )
  @overload(
      QWindow, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase, Qt.MouseEventSource, bool,
  )
  @overload(
      NoneType, int, QPointF, QPointF, QPoint, QPoint, Qt.KeyboardModifiers,
      Qt.ScrollPhase, Qt.MouseEventSource, bool,
  )
  def handleWheelEvent(
      window: Optional[QWindow],
      timestamp: int,
      local: QPointF,
      global_: QPointF,
      pixelDelta: QPoint,
      angleDelta: QPoint,
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      phase: Qt.ScrollPhase = Qt.ScrollPhase.NoScrollPhase,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
      inverted: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleWheelEvent(QWindow
    *window, ulong timestamp, const QPointF &local, const QPointF &global,
    QPoint pixelDelta, QPoint angleDelta, Qt::KeyboardModifiers mods,
    Qt::ScrollPhase phase, Qt::MouseEventSource source, bool inverted)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleWheelEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pixelDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    angleDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    phase : Qt.ScrollPhase
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ScrollPhase.NoScrollPhase.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.

    inverted : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QWindowSystemInterface::handleWheelEvent(QWindow *window, ulong
    #      timestamp, const QPointF &local, const QPointF &global, QPoint
    #      pixelDelta, QPoint angleDelta, Qt::KeyboardModifiers mods,
    #      Qt::ScrollPhase phase, Qt::MouseEventSource source, bool inverted)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleWheelEventEP7QWindowmRK7Q'
        'PointFS4_6QPointS5_6QFlagsIN2Qt16KeyboardModifierEENS7_11ScrollPha'
        'seENS7_16MouseEventSourceEb',
        CuteMixin._addressOf(window), timestamp, CuteMixin._valueOf(local,
        'QPointF'), CuteMixin._valueOf(global_, 'QPointF'),
        CuteMixin._valueOf(pixelDelta), CuteMixin._valueOf(angleDelta),
        mods.value, phase.value, source.value, inverted,
    )

  @staticmethod
  @overload(QWindow, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint)
  @overload(QWindow, int, NoneType, QPointF, QPointF, QPoint, QPoint)
  @overload(NoneType, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint)
  @overload(NoneType, int, NoneType, QPointF, QPointF, QPoint, QPoint)
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase,
  )
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource,
  )
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, QPoint, QPoint,
      Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
  )
  def handleWheelEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      local: QPointF,
      global_: QPointF,
      pixelDelta: QPoint,
      angleDelta: QPoint,
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      phase: Qt.ScrollPhase = Qt.ScrollPhase.NoScrollPhase,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
      inverted: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleWheelEvent(QWindow
    *window, ulong timestamp, const QPointingDevice *device, const QPointF
    &local, const QPointF &global, QPoint pixelDelta, QPoint angleDelta,
    Qt::KeyboardModifiers mods, Qt::ScrollPhase phase, Qt::MouseEventSource
    source, bool inverted)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleWheelEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pixelDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    angleDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    phase : Qt.ScrollPhase
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ScrollPhase.NoScrollPhase.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.

    inverted : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QWindowSystemInterface::handleWheelEvent(QWindow *window, ulong
    #      timestamp, const QPointingDevice *device, const QPointF &local,
    #      const QPointF &global, QPoint pixelDelta, QPoint angleDelta,
    #      Qt::KeyboardModifiers mods, Qt::ScrollPhase phase,
    #      Qt::MouseEventSource source, bool inverted)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleWheelEventEP7QWindowmPK15'
        'QPointingDeviceRK7QPointFS7_6QPointS8_6QFlagsIN2Qt16KeyboardModifi'
        'erEENSA_11ScrollPhaseENSA_16MouseEventSourceEb',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'),
        CuteMixin._valueOf(pixelDelta), CuteMixin._valueOf(angleDelta),
        mods.value, phase.value, source.value, inverted,
    )

  @staticmethod
  @overload(QInputDevice)
  @overload(NoneType)
  def registerInputDevice(device: Optional[QInputDevice]) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::registerInputDevice(const
    QInputDevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#registerInputDevice

    Parameters
    ----------

    device : Optional[QInputDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterface::registerInputDevice(const QInputDevice
    #      *device)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface19registerInputDeviceEPK12QInputD'
        'evice',
        CuteMixin._addressOf(device),
    )

  @staticmethod
  @overload(QWindow, QWindow)
  @overload(QWindow, NoneType)
  @overload(NoneType, QWindow)
  @overload(NoneType, NoneType)
  @overload(QWindow, QWindow, QPointF)
  @overload(QWindow, NoneType, QPointF)
  @overload(NoneType, QWindow, QPointF)
  @overload(NoneType, NoneType, QPointF)
  @overload(QWindow, QWindow, QPointF, QPointF)
  @overload(QWindow, NoneType, QPointF, QPointF)
  @overload(NoneType, QWindow, QPointF, QPointF)
  @overload(NoneType, NoneType, QPointF, QPointF)
  def handleEnterLeaveEvent(
      enter: Optional[QWindow],
      leave: Optional[QWindow],
      local: Optional[QPointF] = None,
      global_: Optional[QPointF] = None,
  ) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleEnterLeaveEvent(QWindow
    *enter, QWindow *leave, const QPointF &local, const QPointF &global)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleEnterLeaveEvent

    Parameters
    ----------

    enter : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    leave : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    global_ : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.
    """
    #  void QWindowSystemInterface::handleEnterLeaveEvent(QWindow *enter,
    #      QWindow *leave, const QPointF &local, const QPointF &global)
    if local is None:
      from ..QtCore import QPointF
      local = QPointF()
    if global_ is None:
      from ..QtCore import QPointF
      global_ = QPointF()
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface21handleEnterLeaveEventEP7QWindow'
        'S1_RK7QPointFS4_',
        CuteMixin._addressOf(enter), CuteMixin._addressOf(leave),
        CuteMixin._valueOf(local, 'QPointF'), CuteMixin._valueOf(global_,
        'QPointF'),
    )

  @staticmethod
  @overload(
      QWindow, QMimeData, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, NoneType, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, QMimeData, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, NoneType, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  def handleDrag(
      window: Optional[QWindow],
      dropData: Optional[QMimeData],
      p: QPoint,
      supportedActions: Qt.DropActions,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
  ) -> QPlatformDragQtResponse:
    """
    Calls Qt's 'QPlatformDragQtResponse
    QWindowSystemInterface::handleDrag(QWindow *window, const QMimeData
    *dropData, const QPoint &p, Qt::DropActions supportedActions,
    Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleDrag

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dropData : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    supportedActions : Qt.DropActions
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    Returns
    -------

    QPlatformDragQtResponse
      A new cute QPlatformDragQtResponse around the copy Qt gave back. Python
      owns it.
    """
    #  QPlatformDragQtResponse QWindowSystemInterface::handleDrag(QWindow
    #      *window, const QMimeData *dropData, const QPoint &p,
    #      Qt::DropActions supportedActions, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface10handleDragEP7QWindowPK9QMimeDat'
        'aRK6QPoint6QFlagsIN2Qt10DropActionEES8_INS9_11MouseButtonEES8_INS9'
        '_16KeyboardModifierEE',
        CuteMixin._addressOf(window), CuteMixin._addressOf(dropData),
        CuteMixin._valueOf(p), supportedActions.value, buttons.value,
        modifiers.value,
    )
    from . import QPlatformDragQtResponse
    return QPlatformDragQtResponse._cuteOwning(address)

  @staticmethod
  @overload(
      QWindow, QMimeData, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, NoneType, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, QMimeData, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, NoneType, QPoint, Qt.DropActions, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  def handleDrop(
      window: Optional[QWindow],
      dropData: Optional[QMimeData],
      p: QPoint,
      supportedActions: Qt.DropActions,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
  ) -> QPlatformDropQtResponse:
    """
    Calls Qt's 'QPlatformDropQtResponse
    QWindowSystemInterface::handleDrop(QWindow *window, const QMimeData
    *dropData, const QPoint &p, Qt::DropActions supportedActions,
    Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleDrop

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dropData : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    supportedActions : Qt.DropActions
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    Returns
    -------

    QPlatformDropQtResponse
      A new cute QPlatformDropQtResponse around the copy Qt gave back. Python
      owns it.
    """
    #  QPlatformDropQtResponse QWindowSystemInterface::handleDrop(QWindow
    #      *window, const QMimeData *dropData, const QPoint &p,
    #      Qt::DropActions supportedActions, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface10handleDropEP7QWindowPK9QMimeDat'
        'aRK6QPoint6QFlagsIN2Qt10DropActionEES8_INS9_11MouseButtonEES8_INS9'
        '_16KeyboardModifierEE',
        CuteMixin._addressOf(window), CuteMixin._addressOf(dropData),
        CuteMixin._valueOf(p), supportedActions.value, buttons.value,
        modifiers.value,
    )
    from . import QPlatformDropQtResponse
    return QPlatformDropQtResponse._cuteOwning(address)

  @staticmethod
  @overload(QWindow, QByteArray, object)
  @overload(NoneType, QByteArray, object)
  def handleNativeEvent(
      window: Optional[QWindow],
      eventType: QByteArray,
      message: object,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleNativeEvent(QWindow
    *window, const QByteArray &eventType, void *message, qintptr *result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleNativeEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    eventType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    message : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.
    """
    #  bool QWindowSystemInterface::handleNativeEvent(QWindow *window, const
    #      QByteArray &eventType, void *message, qintptr *result)
    message = CuteMixin._memoryOf(message, None, True)
    result = ctypes.c_longlong()
    given = Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleNativeEventEP7QWindowRK10'
        'QByteArrayPvPx',
        CuteMixin._addressOf(window), CuteMixin._valueOf(eventType),
        message[0], ctypes.addressof(result),
    )
    return given, result.value

  @staticmethod
  @overload(QPlatformScreen)
  @overload(NoneType)
  @overload(QPlatformScreen, bool)
  @overload(NoneType, bool)
  def handleScreenAdded(
      screen: Optional[QPlatformScreen],
      isPrimary: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleScreenAdded(QPlatformScreen *screen, bool
    isPrimary)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleScreenAdded

    Parameters
    ----------

    screen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isPrimary : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QWindowSystemInterface::handleScreenAdded(QPlatformScreen
    #      *screen, bool isPrimary)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleScreenAddedEP15QPlatformS'
        'creenb',
        CuteMixin._addressOf(screen), isPrimary,
    )

  @staticmethod
  @overload(QPlatformScreen)
  @overload(NoneType)
  def handleScreenRemoved(screen: Optional[QPlatformScreen]) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleScreenRemoved(QPlatformScreen *screen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleScreenRemoved

    Parameters
    ----------

    screen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterface::handleScreenRemoved(QPlatformScreen
    #      *screen)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface19handleScreenRemovedEP15QPlatfor'
        'mScreen',
        CuteMixin._addressOf(screen),
    )

  @staticmethod
  @overload(QPlatformScreen)
  @overload(NoneType)
  def handlePrimaryScreenChanged(
      newPrimary: Optional[QPlatformScreen],
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handlePrimaryScreenChanged(QPlatformScreen
    *newPrimary)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    newPrimary : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QWindowSystemInterface::handlePrimaryScreenChanged(QPlatformScreen
    #      *newPrimary)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface26handlePrimaryScreenChangedEP15Q'
        'PlatformScreen',
        CuteMixin._addressOf(newPrimary),
    )

  @staticmethod
  @overload(QScreen, Qt.ScreenOrientation)
  @overload(NoneType, Qt.ScreenOrientation)
  def handleScreenOrientationChange(
      screen: Optional[QScreen],
      newOrientation: Qt.ScreenOrientation,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleScreenOrientationChange(QScreen *screen,
    Qt::ScreenOrientation newOrientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newOrientation : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  void QWindowSystemInterface::handleScreenOrientationChange(QScreen
    #      *screen, Qt::ScreenOrientation newOrientation)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface29handleScreenOrientationChangeEP'
        '7QScreenN2Qt17ScreenOrientationE',
        CuteMixin._addressOf(screen), newOrientation.value,
    )

  @staticmethod
  @overload(QScreen, QRect, QRect)
  @overload(NoneType, QRect, QRect)
  def handleScreenGeometryChange(
      screen: Optional[QScreen],
      newGeometry: QRect,
      newAvailableGeometry: QRect,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleScreenGeometryChange(QScreen *screen, const
    QRect &newGeometry, const QRect &newAvailableGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newGeometry : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    newAvailableGeometry : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QWindowSystemInterface::handleScreenGeometryChange(QScreen
    #      *screen, const QRect &newGeometry, const QRect
    #      &newAvailableGeometry)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface26handleScreenGeometryChangeEP7QS'
        'creenRK5QRectS4_',
        CuteMixin._addressOf(screen), CuteMixin._valueOf(newGeometry),
        CuteMixin._valueOf(newAvailableGeometry),
    )

  @staticmethod
  @overload(QScreen, float, float)
  @overload(NoneType, float, float)
  def handleScreenLogicalDotsPerInchChange(
      screen: Optional[QScreen],
      newDpiX: float,
      newDpiY: float,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleScreenLogicalDotsPerInchChange(QScreen
    *screen, qreal newDpiX, qreal newDpiY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newDpiX : float
      Passed on as it is.

    newDpiY : float
      Passed on as it is.
    """
    #  void QWindowSystemInterface::handleScreenLogicalDotsPerInchChange(
    #      QScreen *screen, qreal newDpiX, qreal newDpiY)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface36handleScreenLogicalDotsPerInchC'
        'hangeEP7QScreendd',
        CuteMixin._addressOf(screen), newDpiX, newDpiY,
    )

  @staticmethod
  @overload(QScreen, float)
  @overload(NoneType, float)
  def handleScreenRefreshRateChange(
      screen: Optional[QScreen],
      newRefreshRate: float,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleScreenRefreshRateChange(QScreen *screen,
    qreal newRefreshRate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newRefreshRate : float
      Passed on as it is.
    """
    #  void QWindowSystemInterface::handleScreenRefreshRateChange(QScreen
    #      *screen, qreal newRefreshRate)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface29handleScreenRefreshRateChangeEP'
        '7QScreend',
        CuteMixin._addressOf(screen), newRefreshRate,
    )

  @staticmethod
  @overload(str)
  def handleFileOpenEvent(fileName: str) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleFileOpenEvent(const
    QString &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleFileOpenEvent

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWindowSystemInterface::handleFileOpenEvent(const QString
    #      &fileName)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface19handleFileOpenEventERK7QString',
        fileName,
    )

  @staticmethod
  @overload(QUrl)
  def handleFileOpenEvent(url: QUrl) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleFileOpenEvent(const QUrl
    &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleFileOpenEvent

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWindowSystemInterface::handleFileOpenEvent(const QUrl &url)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface19handleFileOpenEventERK4QUrl',
        CuteMixin._valueOf(url),
    )

  @staticmethod
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, float,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, float,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float,
  )
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  def handleTabletEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      local: QPointF,
      global_: QPointF,
      buttons: Qt.MouseButtons,
      pressure: float,
      xTilt: float,
      yTilt: float,
      tangentialPressure: float,
      rotation: float,
      z: float,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTabletEvent(QWindow
    *window, ulong timestamp, const QPointingDevice *device, const QPointF
    &local, const QPointF &global, Qt::MouseButtons buttons, qreal pressure,
    qreal xTilt, qreal yTilt, qreal tangentialPressure, qreal rotation, qreal
    z, Qt::KeyboardModifiers modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTabletEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    buttons : Qt.MouseButtons
      Passed on as its number.

    pressure : float
      Passed on as it is.

    xTilt : float
      Passed on as it is.

    yTilt : float
      Passed on as it is.

    tangentialPressure : float
      Passed on as it is.

    rotation : float
      Passed on as it is.

    z : float
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTabletEvent(QWindow *window, ulong
    #      timestamp, const QPointingDevice *device, const QPointF &local,
    #      const QPointF &global, Qt::MouseButtons buttons, qreal pressure,
    #      qreal xTilt, qreal yTilt, qreal tangentialPressure, qreal
    #      rotation, qreal z, Qt::KeyboardModifiers modifiers)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleTabletEventEP7QWindowmPK1'
        '5QPointingDeviceRK7QPointFS7_6QFlagsIN2Qt11MouseButtonEEddddddS8_I'
        'NS9_16KeyboardModifierEE',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'), buttons.value, pressure,
        xTilt, yTilt, tangentialPressure, rotation, z, modifiers.value,
    )

  @staticmethod
  @overload(
      QWindow, QPointingDevice, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float,
  )
  @overload(
      QWindow, NoneType, QPointF, QPointF, Qt.MouseButtons, float, float,
      float, float, float, float,
  )
  @overload(
      NoneType, QPointingDevice, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float,
  )
  @overload(
      NoneType, NoneType, QPointF, QPointF, Qt.MouseButtons, float, float,
      float, float, float, float,
  )
  @overload(
      QWindow, QPointingDevice, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, NoneType, QPointF, QPointF, Qt.MouseButtons, float, float,
      float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, QPointingDevice, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, NoneType, QPointF, QPointF, Qt.MouseButtons, float, float,
      float, float, float, float, Qt.KeyboardModifiers,
  )
  def handleTabletEvent(
      window: Optional[QWindow],
      device: Optional[QPointingDevice],
      local: QPointF,
      global_: QPointF,
      buttons: Qt.MouseButtons,
      pressure: float,
      xTilt: float,
      yTilt: float,
      tangentialPressure: float,
      rotation: float,
      z: float,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTabletEvent(QWindow
    *window, const QPointingDevice *device, const QPointF &local, const
    QPointF &global, Qt::MouseButtons buttons, qreal pressure, qreal xTilt,
    qreal yTilt, qreal tangentialPressure, qreal rotation, qreal z,
    Qt::KeyboardModifiers modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTabletEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    buttons : Qt.MouseButtons
      Passed on as its number.

    pressure : float
      Passed on as it is.

    xTilt : float
      Passed on as it is.

    yTilt : float
      Passed on as it is.

    tangentialPressure : float
      Passed on as it is.

    rotation : float
      Passed on as it is.

    z : float
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTabletEvent(QWindow *window, const
    #      QPointingDevice *device, const QPointF &local, const QPointF
    #      &global, Qt::MouseButtons buttons, qreal pressure, qreal xTilt,
    #      qreal yTilt, qreal tangentialPressure, qreal rotation, qreal z,
    #      Qt::KeyboardModifiers modifiers)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleTabletEventEP7QWindowPK15'
        'QPointingDeviceRK7QPointFS7_6QFlagsIN2Qt11MouseButtonEEddddddS8_IN'
        'S9_16KeyboardModifierEE',
        CuteMixin._addressOf(window), CuteMixin._addressOf(device),
        CuteMixin._valueOf(local, 'QPointF'), CuteMixin._valueOf(global_,
        'QPointF'), buttons.value, pressure, xTilt, yTilt,
        tangentialPressure, rotation, z, modifiers.value,
    )

  @staticmethod
  @overload(
      QWindow, int, QPointF, QPointF, int, int, Qt.MouseButtons, float,
      float, float, float, float, float, int,
  )
  @overload(
      NoneType, int, QPointF, QPointF, int, int, Qt.MouseButtons, float,
      float, float, float, float, float, int,
  )
  @overload(
      QWindow, int, QPointF, QPointF, int, int, Qt.MouseButtons, float,
      float, float, float, float, float, int, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, QPointF, QPointF, int, int, Qt.MouseButtons, float,
      float, float, float, float, float, int, Qt.KeyboardModifiers,
  )
  def handleTabletEvent(
      window: Optional[QWindow],
      timestamp: int,
      local: QPointF,
      global_: QPointF,
      device: int,
      pointerType: int,
      buttons: Qt.MouseButtons,
      pressure: float,
      xTilt: float,
      yTilt: float,
      tangentialPressure: float,
      rotation: float,
      z: float,
      uid: int,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTabletEvent(QWindow
    *window, ulong timestamp, const QPointF &local, const QPointF &global,
    int device, int pointerType, Qt::MouseButtons buttons, qreal pressure,
    qreal xTilt, qreal yTilt, qreal tangentialPressure, qreal rotation, qreal
    z, qint64 uid, Qt::KeyboardModifiers modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTabletEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    device : int
      Passed on as it is.

    pointerType : int
      Passed on as it is.

    buttons : Qt.MouseButtons
      Passed on as its number.

    pressure : float
      Passed on as it is.

    xTilt : float
      Passed on as it is.

    yTilt : float
      Passed on as it is.

    tangentialPressure : float
      Passed on as it is.

    rotation : float
      Passed on as it is.

    z : float
      Passed on as it is.

    uid : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTabletEvent(QWindow *window, ulong
    #      timestamp, const QPointF &local, const QPointF &global, int
    #      device, int pointerType, Qt::MouseButtons buttons, qreal pressure,
    #      qreal xTilt, qreal yTilt, qreal tangentialPressure, qreal
    #      rotation, qreal z, qint64 uid, Qt::KeyboardModifiers modifiers)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleTabletEventEP7QWindowmRK7'
        'QPointFS4_ii6QFlagsIN2Qt11MouseButtonEEddddddxS5_INS6_16KeyboardMo'
        'difierEE',
        CuteMixin._addressOf(window), timestamp, CuteMixin._valueOf(local,
        'QPointF'), CuteMixin._valueOf(global_, 'QPointF'), device,
        pointerType, buttons.value, pressure, xTilt, yTilt,
        tangentialPressure, rotation, z, uid, modifiers.value,
    )

  @staticmethod
  @overload(
      QWindow, QPointF, QPointF, int, int, Qt.MouseButtons, float, float,
      float, float, float, float, int,
  )
  @overload(
      NoneType, QPointF, QPointF, int, int, Qt.MouseButtons, float, float,
      float, float, float, float, int,
  )
  @overload(
      QWindow, QPointF, QPointF, int, int, Qt.MouseButtons, float, float,
      float, float, float, float, int, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, QPointF, QPointF, int, int, Qt.MouseButtons, float, float,
      float, float, float, float, int, Qt.KeyboardModifiers,
  )
  def handleTabletEvent(
      window: Optional[QWindow],
      local: QPointF,
      global_: QPointF,
      device: int,
      pointerType: int,
      buttons: Qt.MouseButtons,
      pressure: float,
      xTilt: float,
      yTilt: float,
      tangentialPressure: float,
      rotation: float,
      z: float,
      uid: int,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTabletEvent(QWindow
    *window, const QPointF &local, const QPointF &global, int device, int
    pointerType, Qt::MouseButtons buttons, qreal pressure, qreal xTilt, qreal
    yTilt, qreal tangentialPressure, qreal rotation, qreal z, qint64 uid,
    Qt::KeyboardModifiers modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTabletEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    device : int
      Passed on as it is.

    pointerType : int
      Passed on as it is.

    buttons : Qt.MouseButtons
      Passed on as its number.

    pressure : float
      Passed on as it is.

    xTilt : float
      Passed on as it is.

    yTilt : float
      Passed on as it is.

    tangentialPressure : float
      Passed on as it is.

    rotation : float
      Passed on as it is.

    z : float
      Passed on as it is.

    uid : int
      Passed on as it is.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTabletEvent(QWindow *window, const
    #      QPointF &local, const QPointF &global, int device, int
    #      pointerType, Qt::MouseButtons buttons, qreal pressure, qreal
    #      xTilt, qreal yTilt, qreal tangentialPressure, qreal rotation,
    #      qreal z, qint64 uid, Qt::KeyboardModifiers modifiers)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleTabletEventEP7QWindowRK7Q'
        'PointFS4_ii6QFlagsIN2Qt11MouseButtonEEddddddxS5_INS6_16KeyboardMod'
        'ifierEE',
        CuteMixin._addressOf(window), CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'), device, pointerType,
        buttons.value, pressure, xTilt, yTilt, tangentialPressure, rotation,
        z, uid, modifiers.value,
    )

  @staticmethod
  @overload(QWindow, int, QPointingDevice, bool)
  @overload(QWindow, int, NoneType, bool)
  @overload(NoneType, int, QPointingDevice, bool)
  @overload(NoneType, int, NoneType, bool)
  @overload(QWindow, int, QPointingDevice, bool, QPointF)
  @overload(QWindow, int, NoneType, bool, QPointF)
  @overload(NoneType, int, QPointingDevice, bool, QPointF)
  @overload(NoneType, int, NoneType, bool, QPointF)
  @overload(QWindow, int, QPointingDevice, bool, QPointF, QPointF)
  @overload(QWindow, int, NoneType, bool, QPointF, QPointF)
  @overload(NoneType, int, QPointingDevice, bool, QPointF, QPointF)
  @overload(NoneType, int, NoneType, bool, QPointF, QPointF)
  @overload(
      QWindow, int, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
  )
  @overload(QWindow, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons)
  @overload(
      NoneType, int, QPointingDevice, bool, QPointF, QPointF,
      Qt.MouseButtons,
  )
  @overload(NoneType, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons)
  @overload(
      QWindow, int, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float,
  )
  @overload(
      QWindow, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
  )
  @overload(
      NoneType, int, QPointingDevice, bool, QPointF, QPointF,
      Qt.MouseButtons, float,
  )
  @overload(
      NoneType, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons,
      float,
  )
  @overload(
      QWindow, int, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float,
  )
  @overload(
      QWindow, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float,
  )
  @overload(
      NoneType, int, QPointingDevice, bool, QPointF, QPointF,
      Qt.MouseButtons, float, float,
  )
  @overload(
      NoneType, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float,
  )
  @overload(
      QWindow, int, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float,
  )
  @overload(
      QWindow, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float,
  )
  @overload(
      NoneType, int, QPointingDevice, bool, QPointF, QPointF,
      Qt.MouseButtons, float, float, float,
  )
  @overload(
      NoneType, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float,
  )
  @overload(
      QWindow, int, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float,
  )
  @overload(
      QWindow, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float,
  )
  @overload(
      NoneType, int, QPointingDevice, bool, QPointF, QPointF,
      Qt.MouseButtons, float, float, float, float,
  )
  @overload(
      NoneType, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float,
  )
  @overload(
      QWindow, int, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float,
  )
  @overload(
      QWindow, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float,
  )
  @overload(
      NoneType, int, QPointingDevice, bool, QPointF, QPointF,
      Qt.MouseButtons, float, float, float, float, float,
  )
  @overload(
      NoneType, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float,
  )
  @overload(
      QWindow, int, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, QPointingDevice, bool, QPointF, QPointF,
      Qt.MouseButtons, float, float, float, float, float,
      Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, NoneType, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  def handleTabletEnterLeaveProximityEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      inProximity: bool,
      local: Optional[QPointF] = None,
      global_: Optional[QPointF] = None,
      buttons: Qt.MouseButtons = Qt.MouseButtons(),
      xTilt: float = 0.0,
      yTilt: float = 0.0,
      tangentialPressure: float = 0.0,
      rotation: float = 0.0,
      z: float = 0.0,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::handleTabletEnterLeaveProximityEvent(QWindow
    *window, ulong timestamp, const QPointingDevice *device, bool
    inProximity, const QPointF &local, const QPointF &global,
    Qt::MouseButtons buttons, qreal xTilt, qreal yTilt, qreal
    tangentialPressure, qreal rotation, qreal z, Qt::KeyboardModifiers
    modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inProximity : bool
      Passed on as it is.

    local : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    global_ : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    buttons : Qt.MouseButtons
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseButtons().

    xTilt : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    yTilt : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    tangentialPressure : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    rotation : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    z : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTabletEnterLeaveProximityEvent(
    #      QWindow *window, ulong timestamp, const QPointingDevice *device,
    #      bool inProximity, const QPointF &local, const QPointF &global,
    #      Qt::MouseButtons buttons, qreal xTilt, qreal yTilt, qreal
    #      tangentialPressure, qreal rotation, qreal z, Qt::KeyboardModifiers
    #      modifiers)
    if local is None:
      from ..QtCore import QPointF
      local = QPointF()
    if global_ is None:
      from ..QtCore import QPointF
      global_ = QPointF()
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface36handleTabletEnterLeaveProximity'
        'EventEP7QWindowmPK15QPointingDevicebRK7QPointFS7_6QFlagsIN2Qt11Mou'
        'seButtonEEdddddS8_INS9_16KeyboardModifierEE',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), inProximity, CuteMixin._valueOf(local,
        'QPointF'), CuteMixin._valueOf(global_, 'QPointF'), buttons.value,
        xTilt, yTilt, tangentialPressure, rotation, z, modifiers.value,
    )

  @staticmethod
  @overload(QWindow, QPointingDevice, bool)
  @overload(QWindow, NoneType, bool)
  @overload(NoneType, QPointingDevice, bool)
  @overload(NoneType, NoneType, bool)
  @overload(QWindow, QPointingDevice, bool, QPointF)
  @overload(QWindow, NoneType, bool, QPointF)
  @overload(NoneType, QPointingDevice, bool, QPointF)
  @overload(NoneType, NoneType, bool, QPointF)
  @overload(QWindow, QPointingDevice, bool, QPointF, QPointF)
  @overload(QWindow, NoneType, bool, QPointF, QPointF)
  @overload(NoneType, QPointingDevice, bool, QPointF, QPointF)
  @overload(NoneType, NoneType, bool, QPointF, QPointF)
  @overload(
      QWindow, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
  )
  @overload(QWindow, NoneType, bool, QPointF, QPointF, Qt.MouseButtons)
  @overload(
      NoneType, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
  )
  @overload(NoneType, NoneType, bool, QPointF, QPointF, Qt.MouseButtons)
  @overload(
      QWindow, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float,
  )
  @overload(
      QWindow, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
  )
  @overload(
      NoneType, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float,
  )
  @overload(
      NoneType, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
  )
  @overload(
      QWindow, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float,
  )
  @overload(
      QWindow, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float,
  )
  @overload(
      NoneType, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float,
  )
  @overload(
      NoneType, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float,
  )
  @overload(
      QWindow, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float,
  )
  @overload(
      QWindow, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float,
  )
  @overload(
      NoneType, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float,
  )
  @overload(
      NoneType, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float,
  )
  @overload(
      QWindow, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float,
  )
  @overload(
      QWindow, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float,
  )
  @overload(
      NoneType, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float,
  )
  @overload(
      NoneType, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float,
  )
  @overload(
      QWindow, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float,
  )
  @overload(
      QWindow, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float,
  )
  @overload(
      NoneType, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float,
  )
  @overload(
      NoneType, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float,
  )
  @overload(
      QWindow, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, QPointingDevice, bool, QPointF, QPointF, Qt.MouseButtons,
      float, float, float, float, float, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, NoneType, bool, QPointF, QPointF, Qt.MouseButtons, float,
      float, float, float, float, Qt.KeyboardModifiers,
  )
  def handleTabletEnterLeaveProximityEvent(
      window: Optional[QWindow],
      device: Optional[QPointingDevice],
      inProximity: bool,
      local: Optional[QPointF] = None,
      global_: Optional[QPointF] = None,
      buttons: Qt.MouseButtons = Qt.MouseButtons(),
      xTilt: float = 0.0,
      yTilt: float = 0.0,
      tangentialPressure: float = 0.0,
      rotation: float = 0.0,
      z: float = 0.0,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::handleTabletEnterLeaveProximityEvent(QWindow
    *window, const QPointingDevice *device, bool inProximity, const QPointF
    &local, const QPointF &global, Qt::MouseButtons buttons, qreal xTilt,
    qreal yTilt, qreal tangentialPressure, qreal rotation, qreal z,
    Qt::KeyboardModifiers modifiers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inProximity : bool
      Passed on as it is.

    local : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    global_ : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    buttons : Qt.MouseButtons
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseButtons().

    xTilt : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    yTilt : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    tangentialPressure : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    rotation : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    z : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTabletEnterLeaveProximityEvent(
    #      QWindow *window, const QPointingDevice *device, bool inProximity,
    #      const QPointF &local, const QPointF &global, Qt::MouseButtons
    #      buttons, qreal xTilt, qreal yTilt, qreal tangentialPressure, qreal
    #      rotation, qreal z, Qt::KeyboardModifiers modifiers)
    if local is None:
      from ..QtCore import QPointF
      local = QPointF()
    if global_ is None:
      from ..QtCore import QPointF
      global_ = QPointF()
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface36handleTabletEnterLeaveProximity'
        'EventEP7QWindowPK15QPointingDevicebRK7QPointFS7_6QFlagsIN2Qt11Mous'
        'eButtonEEdddddS8_INS9_16KeyboardModifierEE',
        CuteMixin._addressOf(window), CuteMixin._addressOf(device),
        inProximity, CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'), buttons.value, xTilt, yTilt,
        tangentialPressure, rotation, z, modifiers.value,
    )

  @staticmethod
  @overload(int, int, int, int)
  def handleTabletEnterProximityEvent(
      timestamp: int,
      deviceType: int,
      pointerType: int,
      uid: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::handleTabletEnterProximityEvent(ulong timestamp,
    int deviceType, int pointerType, qint64 uid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    timestamp : int
      Passed on as it is.

    deviceType : int
      Passed on as it is.

    pointerType : int
      Passed on as it is.

    uid : int
      Passed on as it is.
    """
    #  bool QWindowSystemInterface::handleTabletEnterProximityEvent(ulong
    #      timestamp, int deviceType, int pointerType, qint64 uid)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface31handleTabletEnterProximityEvent'
        'Emiix',
        timestamp, deviceType, pointerType, uid,
    )

  @staticmethod
  @overload(int, int, int)
  def handleTabletEnterProximityEvent(
      deviceType: int,
      pointerType: int,
      uid: int,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleTabletEnterProximityEvent(int deviceType,
    int pointerType, qint64 uid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    deviceType : int
      Passed on as it is.

    pointerType : int
      Passed on as it is.

    uid : int
      Passed on as it is.
    """
    #  void QWindowSystemInterface::handleTabletEnterProximityEvent(int
    #      deviceType, int pointerType, qint64 uid)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface31handleTabletEnterProximityEvent'
        'Eiix',
        deviceType, pointerType, uid,
    )

  @staticmethod
  @overload(int, int, int, int)
  def handleTabletLeaveProximityEvent(
      timestamp: int,
      deviceType: int,
      pointerType: int,
      uid: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::handleTabletLeaveProximityEvent(ulong timestamp,
    int deviceType, int pointerType, qint64 uid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    timestamp : int
      Passed on as it is.

    deviceType : int
      Passed on as it is.

    pointerType : int
      Passed on as it is.

    uid : int
      Passed on as it is.
    """
    #  bool QWindowSystemInterface::handleTabletLeaveProximityEvent(ulong
    #      timestamp, int deviceType, int pointerType, qint64 uid)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface31handleTabletLeaveProximityEvent'
        'Emiix',
        timestamp, deviceType, pointerType, uid,
    )

  @staticmethod
  @overload(int, int, int)
  def handleTabletLeaveProximityEvent(
      deviceType: int,
      pointerType: int,
      uid: int,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleTabletLeaveProximityEvent(int deviceType,
    int pointerType, qint64 uid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    deviceType : int
      Passed on as it is.

    pointerType : int
      Passed on as it is.

    uid : int
      Passed on as it is.
    """
    #  void QWindowSystemInterface::handleTabletLeaveProximityEvent(int
    #      deviceType, int pointerType, qint64 uid)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface31handleTabletLeaveProximityEvent'
        'Eiix',
        deviceType, pointerType, uid,
    )

  @staticmethod
  @overload(
      QWindow, int, QPointingDevice, Qt.NativeGestureType, QPointF, QPointF,
  )
  @overload(QWindow, int, NoneType, Qt.NativeGestureType, QPointF, QPointF)
  @overload(
      NoneType, int, QPointingDevice, Qt.NativeGestureType, QPointF, QPointF,
  )
  @overload(NoneType, int, NoneType, Qt.NativeGestureType, QPointF, QPointF)
  @overload(
      QWindow, int, QPointingDevice, Qt.NativeGestureType, QPointF, QPointF,
      int,
  )
  @overload(
      QWindow, int, NoneType, Qt.NativeGestureType, QPointF, QPointF, int,
  )
  @overload(
      NoneType, int, QPointingDevice, Qt.NativeGestureType, QPointF, QPointF,
      int,
  )
  @overload(
      NoneType, int, NoneType, Qt.NativeGestureType, QPointF, QPointF, int,
  )
  def handleGestureEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      type: Qt.NativeGestureType,
      local: QPointF,
      global_: QPointF,
      fingerCount: int = 0,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleGestureEvent(QWindow
    *window, ulong timestamp, const QPointingDevice *device,
    Qt::NativeGestureType type, const QPointF &local, const QPointF &global,
    int fingerCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleGestureEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.NativeGestureType
      Passed on as its number.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    fingerCount : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QWindowSystemInterface::handleGestureEvent(QWindow *window, ulong
    #      timestamp, const QPointingDevice *device, Qt::NativeGestureType
    #      type, const QPointF &local, const QPointF &global, int
    #      fingerCount)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface18handleGestureEventEP7QWindowmPK'
        '15QPointingDeviceN2Qt17NativeGestureTypeERK7QPointFS9_i',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), type.value, CuteMixin._valueOf(local,
        'QPointF'), CuteMixin._valueOf(global_, 'QPointF'), fingerCount,
    )

  @staticmethod
  @overload(
      QWindow, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF,
  )
  @overload(
      QWindow, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
  )
  @overload(
      NoneType, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF,
  )
  @overload(
      NoneType, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
  )
  @overload(
      QWindow, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF, int,
  )
  @overload(
      QWindow, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
      int,
  )
  @overload(
      NoneType, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF, int,
  )
  @overload(
      NoneType, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
      int,
  )
  def handleGestureEventWithRealValue(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      type: Qt.NativeGestureType,
      value: float,
      local: QPointF,
      global_: QPointF,
      fingerCount: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::handleGestureEventWithRealValue(QWindow *window,
    ulong timestamp, const QPointingDevice *device, Qt::NativeGestureType
    type, qreal value, const QPointF &local, const QPointF &global, int
    fingerCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.NativeGestureType
      Passed on as its number.

    value : float
      Passed on as it is.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    fingerCount : int
      Passed on as it is. May be left out, as in Qt: it is then 2.
    """
    #  bool QWindowSystemInterface::handleGestureEventWithRealValue(QWindow
    #      *window, ulong timestamp, const QPointingDevice *device,
    #      Qt::NativeGestureType type, qreal value, const QPointF &local,
    #      const QPointF &global, int fingerCount)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface31handleGestureEventWithRealValue'
        'EP7QWindowmPK15QPointingDeviceN2Qt17NativeGestureTypeEdRK7QPointFS'
        '9_i',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), type.value, value,
        CuteMixin._valueOf(local, 'QPointF'), CuteMixin._valueOf(global_,
        'QPointF'), fingerCount,
    )

  @staticmethod
  @overload(
      QWindow, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF, QPointF,
  )
  @overload(
      QWindow, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
      QPointF,
  )
  @overload(
      NoneType, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF, QPointF,
  )
  @overload(
      NoneType, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
      QPointF,
  )
  @overload(
      QWindow, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF, QPointF, int,
  )
  @overload(
      QWindow, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
      QPointF, int,
  )
  @overload(
      NoneType, int, QPointingDevice, Qt.NativeGestureType, float, QPointF,
      QPointF, QPointF, int,
  )
  @overload(
      NoneType, int, NoneType, Qt.NativeGestureType, float, QPointF, QPointF,
      QPointF, int,
  )
  def handleGestureEventWithValueAndDelta(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      type: Qt.NativeGestureType,
      value: float,
      delta: QPointF,
      local: QPointF,
      global_: QPointF,
      fingerCount: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::handleGestureEventWithValueAndDelta(QWindow
    *window, ulong timestamp, const QPointingDevice *device,
    Qt::NativeGestureType type, qreal value, const QPointF &delta, const
    QPointF &local, const QPointF &global, int fingerCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.NativeGestureType
      Passed on as its number.

    value : float
      Passed on as it is.

    delta : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    fingerCount : int
      Passed on as it is. May be left out, as in Qt: it is then 2.
    """
    #  bool QWindowSystemInterface::handleGestureEventWithValueAndDelta(
    #      QWindow *window, ulong timestamp, const QPointingDevice *device,
    #      Qt::NativeGestureType type, qreal value, const QPointF &delta,
    #      const QPointF &local, const QPointF &global, int fingerCount)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface35handleGestureEventWithValueAndD'
        'eltaEP7QWindowmPK15QPointingDeviceN2Qt17NativeGestureTypeEdRK7QPoi'
        'ntFS9_S9_i',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), type.value, value,
        CuteMixin._valueOf(delta, 'QPointF'), CuteMixin._valueOf(local,
        'QPointF'), CuteMixin._valueOf(global_, 'QPointF'), fingerCount,
    )

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  def handlePlatformPanelEvent(window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handlePlatformPanelEvent(QWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterface::handlePlatformPanelEvent(QWindow *window)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface24handlePlatformPanelEventEP7QWin'
        'dow',
        CuteMixin._addressOf(window),
    )

  @staticmethod
  def handleEnterWhatsThisEvent() -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleEnterWhatsThisEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html
    """
    #  void QWindowSystemInterface::handleEnterWhatsThisEvent()
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface25handleEnterWhatsThisEventEv',
    )

  @staticmethod
  @overload(QEventLoop.ProcessEventsFlags)
  def sendWindowSystemEvents(flags: QEventLoop.ProcessEventsFlags) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::sendWindowSystemEvents(QEventLoop::
    ProcessEventsFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#sendWindowSystemEvents

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number.
    """
    #  bool QWindowSystemInterface::sendWindowSystemEvents(QEventLoop::
    #      ProcessEventsFlags flags)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface22sendWindowSystemEventsE6QFlagsI'
        'N10QEventLoop17ProcessEventsFlagEE',
        flags.value,
    )

  @staticmethod
  @overload(bool)
  def setSynchronousWindowSystemEvents(enable: bool) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::setSynchronousWindowSystemEvents(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QWindowSystemInterface::setSynchronousWindowSystemEvents(bool
    #      enable)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface32setSynchronousWindowSystemEvent'
        'sEb',
        enable,
    )

  @staticmethod
  @overload()
  @overload(QEventLoop.ProcessEventsFlags)
  def flushWindowSystemEvents(
      flags: QEventLoop.ProcessEventsFlags = (
          QEventLoop.ProcessEventsFlags.AllEvents),
  ) -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterface::flushWindowSystemEvents(QEventLoop::
    ProcessEventsFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QEventLoop.ProcessEventsFlags.AllEvents.
    """
    #  bool QWindowSystemInterface::flushWindowSystemEvents(QEventLoop::
    #      ProcessEventsFlags flags)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface23flushWindowSystemEventsE6QFlags'
        'IN10QEventLoop17ProcessEventsFlagEE',
        flags.value,
    )

  @staticmethod
  @overload(QEventLoop.ProcessEventsFlags)
  def deferredFlushWindowSystemEvents(
      flags: QEventLoop.ProcessEventsFlags,
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::deferredFlushWindowSystemEvents(QEventLoop::
    ProcessEventsFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number.
    """
    #  void QWindowSystemInterface::deferredFlushWindowSystemEvents(
    #      QEventLoop::ProcessEventsFlags flags)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface31deferredFlushWindowSystemEvents'
        'E6QFlagsIN10QEventLoop17ProcessEventsFlagEE',
        flags.value,
    )

  @staticmethod
  def windowSystemEventsQueued() -> int:
    """
    Calls Qt's 'int QWindowSystemInterface::windowSystemEventsQueued()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html
    """
    #  int QWindowSystemInterface::windowSystemEventsQueued()
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface24windowSystemEventsQueuedEv',
    )

  @staticmethod
  def nonUserInputEventsQueued() -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::nonUserInputEventsQueued()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html
    """
    #  bool QWindowSystemInterface::nonUserInputEventsQueued()
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface24nonUserInputEventsQueuedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowSystemInterface'

  #  Qt's '~QWindowSystemInterface()'. Naming it makes this a value class:
  #  Python owns every C++ QWindowSystemInterface behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QWindowSystemInterfaceD1Ev'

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

  def __copy__(self) -> QWindowSystemInterface:
    """
    Gives a new QWindowSystemInterface made by Qt's copy constructor: a C++
    QWindowSystemInterface of its own, which Python owns, holding what this
    one holds.
    """
    return QWindowSystemInterface(self)

  def __deepcopy__(self, memo: dict) -> QWindowSystemInterface:
    """As '__copy__': C++ copies a QWindowSystemInterface whole."""
    return QWindowSystemInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWindowSystemInterface::QWindowSystemInterface()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#QWindowSystemInterface
    """
    #  QWindowSystemInterface::QWindowSystemInterface()
    self._noteCreation(QWindowSystemInterface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QWindowSystemInterfaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWindowSystemInterface) -> None:
    """
    Notes what was given, for Qt's
    'QWindowSystemInterface::QWindowSystemInterface(const
    QWindowSystemInterface &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#QWindowSystemInterface

    Parameters
    ----------

    other : QWindowSystemInterface
      Passed on as a value: Qt reads the C++ QWindowSystemInterface, which
      stays Python's own.
    """
    #  QWindowSystemInterface::QWindowSystemInterface(const
    #      QWindowSystemInterface &other)
    self._noteCreation(QWindowSystemInterface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QWindowSystemInterfaceC1ERKS_',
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

  @staticmethod
  @overload(Qt.ApplicationState)
  @overload(Qt.ApplicationState, bool)
  def handleApplicationStateChanged(
      newState: Qt.ApplicationState,
      forcePropagate: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleApplicationStateChanged(
    Qt::ApplicationState newState, bool forcePropagate)', of the template
    whose one parameter, the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleApplicationStateChanged

    Parameters
    ----------

    newState : Qt.ApplicationState
      Passed on as its number.

    forcePropagate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QWindowSystemInterface::handleApplicationStateChanged(
    #      Qt::ApplicationState newState, bool forcePropagate)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface29handleApplicationStateChangedINS'
        '_15DefaultDeliveryEEEvN2Qt16ApplicationStateEb',
        newState.value, forcePropagate,
    )

  @staticmethod
  @overload()
  def handleApplicationTermination() -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleApplicationTermination()',
    of the template whose one parameter, the delivery, has a default: as C++
    calls it, with QWindowSystemInterface::DefaultDelivery. Written by hand:
    a template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleApplicationTermination
    """
    #  bool QWindowSystemInterface::handleApplicationTermination()
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface28handleApplicationTerminationINS_'
        '15DefaultDeliveryEEEbv',
    )

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  def handleCloseEvent(window: Optional[QWindow]) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleCloseEvent(QWindow
    *window)', of the template whose one parameter, the delivery, has a
    default: as C++ calls it, with QWindowSystemInterface::DefaultDelivery.
    Written by hand: a template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleCloseEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWindowSystemInterface::handleCloseEvent(QWindow *window)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleCloseEventINS_15DefaultDel'
        'iveryEEEbP7QWindow',
        CuteMixin._addressOf(window),
    )

  @staticmethod
  @overload(QWindow, bool, QPoint, QPoint, Qt.KeyboardModifiers)
  @overload(NoneType, bool, QPoint, QPoint, Qt.KeyboardModifiers)
  def handleContextMenuEvent(
      window: Optional[QWindow],
      mouseTriggered: bool,
      pos: QPoint,
      globalPos: QPoint,
      modifiers: Qt.KeyboardModifiers,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleContextMenuEvent(QWindow
    *window, bool mouseTriggered, const QPoint &pos, const QPoint &globalPos,
    Qt::KeyboardModifiers modifiers)', of the template whose one parameter,
    the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleContextMenuEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mouseTriggered : bool
      Passed on as it is.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    globalPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.
    """
    #  bool QWindowSystemInterface::handleContextMenuEvent(QWindow *window,
    #      bool mouseTriggered, const QPoint &pos, const QPoint &globalPos,
    #      Qt::KeyboardModifiers modifiers)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface22handleContextMenuEventINS_15Defa'
        'ultDeliveryEEEbP7QWindowbRK6QPointS6_6QFlagsIN2Qt16KeyboardModifier'
        'EE',
        CuteMixin._addressOf(window), mouseTriggered,
        CuteMixin._valueOf(pos), CuteMixin._valueOf(globalPos),
        modifiers.value,
    )

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  @overload(QWindow, QPointF)
  @overload(NoneType, QPointF)
  @overload(QWindow, QPointF, QPointF)
  @overload(NoneType, QPointF, QPointF)
  def handleEnterEvent(
      window: Optional[QWindow],
      local: Optional[QPointF] = None,
      global_: Optional[QPointF] = None,
  ) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleEnterEvent(QWindow
    *window, const QPointF &local, const QPointF &global)', of the template
    whose one parameter, the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleEnterEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    global_ : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.
    """
    #  void QWindowSystemInterface::handleEnterEvent(QWindow *window, const
    #      QPointF &local, const QPointF &global)
    if local is None:
      from ..QtCore import QPointF
      local = QPointF()
    if global_ is None:
      from ..QtCore import QPointF
      global_ = QPointF()
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleEnterEventINS_15DefaultDel'
        'iveryEEEvP7QWindowRK7QPointFS6_',
        CuteMixin._addressOf(window), CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'),
    )

  @staticmethod
  @overload(QWindow, QRegion)
  @overload(NoneType, QRegion)
  def handleExposeEvent(
      window: Optional[QWindow],
      region: QRegion,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleExposeEvent(QWindow
    *window, const QRegion &region)', of the template whose one parameter,
    the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleExposeEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  bool QWindowSystemInterface::handleExposeEvent(QWindow *window, const
    #      QRegion &region)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleExposeEventINS_15DefaultDe'
        'liveryEEEbP7QWindowRK7QRegion',
        CuteMixin._addressOf(window), CuteMixin._valueOf(region),
    )

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  @overload(QWindow, Qt.FocusReason)
  @overload(NoneType, Qt.FocusReason)
  def handleFocusWindowChanged(
      window: Optional[QWindow],
      r: Qt.FocusReason = Qt.FocusReason.OtherFocusReason,
  ) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleFocusWindowChanged(QWindow
    *window, Qt::FocusReason r)', of the template whose one parameter, the
    delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleFocusWindowChanged

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    r : Qt.FocusReason
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.FocusReason.OtherFocusReason.
    """
    #  void QWindowSystemInterface::handleFocusWindowChanged(QWindow *window,
    #      Qt::FocusReason r)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface24handleFocusWindowChangedINS_15De'
        'faultDeliveryEEEvP7QWindowN2Qt11FocusReasonE',
        CuteMixin._addressOf(window), r.value,
    )

  @staticmethod
  @overload(QWindow, QRect)
  @overload(NoneType, QRect)
  def handleGeometryChange(
      window: Optional[QWindow],
      newRect: QRect,
  ) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleGeometryChange(QWindow
    *window, const QRect &newRect)', of the template whose one parameter, the
    delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleGeometryChange

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QWindowSystemInterface::handleGeometryChange(QWindow *window,
    #      const QRect &newRect)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface20handleGeometryChangeINS_15Defaul'
        'tDeliveryEEEvP7QWindowRK5QRect',
        CuteMixin._addressOf(window), CuteMixin._valueOf(newRect),
    )

  @staticmethod
  @overload(QWindow, QEvent.Type, int, Qt.KeyboardModifiers)
  @overload(NoneType, QEvent.Type, int, Qt.KeyboardModifiers)
  @overload(QWindow, QEvent.Type, int, Qt.KeyboardModifiers, str)
  @overload(NoneType, QEvent.Type, int, Qt.KeyboardModifiers, str)
  @overload(QWindow, QEvent.Type, int, Qt.KeyboardModifiers, str, bool)
  @overload(NoneType, QEvent.Type, int, Qt.KeyboardModifiers, str, bool)
  @overload(QWindow, QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int)
  @overload(NoneType, QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int)
  def handleKeyEvent(
      window: Optional[QWindow],
      t: QEvent.Type,
      k: int,
      mods: Qt.KeyboardModifiers,
      text: str = '',
      autorep: bool = False,
      count: int = 1,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleKeyEvent(QWindow *window,
    QEvent::Type t, int k, Qt::KeyboardModifiers mods, const QString &text,
    bool autorep, ushort count)', of the template whose one parameter, the
    delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleKeyEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    t : QEvent.Type
      Passed on as its number.

    k : int
      Passed on as it is.

    mods : Qt.KeyboardModifiers
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QWindowSystemInterface::handleKeyEvent(QWindow *window,
    #      QEvent::Type t, int k, Qt::KeyboardModifiers mods, const QString
    #      &text, bool autorep, ushort count)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface14handleKeyEventINS_15DefaultDeliv'
        'eryEEEbP7QWindowN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEERK7Q'
        'Stringbt',
        CuteMixin._addressOf(window), t.value, k, mods.value, text, autorep,
        count,
    )

  @staticmethod
  @overload(QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers)
  @overload(NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers)
  @overload(QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str)
  @overload(NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str)
  @overload(QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool)
  @overload(NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool)
  @overload(
      QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int,
  )
  @overload(
      NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int,
  )
  def handleKeyEvent(
      window: Optional[QWindow],
      timestamp: int,
      t: QEvent.Type,
      k: int,
      mods: Qt.KeyboardModifiers,
      text: str = '',
      autorep: bool = False,
      count: int = 1,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleKeyEvent(QWindow *window,
    ulong timestamp, QEvent::Type t, int k, Qt::KeyboardModifiers mods, const
    QString &text, bool autorep, ushort count)', of the template whose one
    parameter, the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleKeyEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    t : QEvent.Type
      Passed on as its number.

    k : int
      Passed on as it is.

    mods : Qt.KeyboardModifiers
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    autorep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QWindowSystemInterface::handleKeyEvent(QWindow *window, ulong
    #      timestamp, QEvent::Type t, int k, Qt::KeyboardModifiers mods,
    #      const QString &text, bool autorep, ushort count)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface14handleKeyEventINS_15DefaultDeliv'
        'eryEEEbP7QWindowmN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEERK7'
        'QStringbt',
        CuteMixin._addressOf(window), timestamp, t.value, k, mods.value,
        text, autorep, count,
    )

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  def handleLeaveEvent(window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleLeaveEvent(QWindow
    *window)', of the template whose one parameter, the delivery, has a
    default: as C++ calls it, with QWindowSystemInterface::DefaultDelivery.
    Written by hand: a template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleLeaveEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterface::handleLeaveEvent(QWindow *window)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleLeaveEventINS_15DefaultDel'
        'iveryEEEvP7QWindow',
        CuteMixin._addressOf(window),
    )

  @staticmethod
  @overload(
      QWindow, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type,
  )
  @overload(
      NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type,
  )
  @overload(
      QWindow, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  @overload(
      NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  def handleMouseEvent(
      window: Optional[QWindow],
      local: QPointF,
      global_: QPointF,
      state: Qt.MouseButtons,
      button: Qt.MouseButton,
      type: QEvent.Type,
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleMouseEvent(QWindow
    *window, const QPointF &local, const QPointF &global, Qt::MouseButtons
    state, Qt::MouseButton button, QEvent::Type type, Qt::KeyboardModifiers
    mods, Qt::MouseEventSource source)', of the template whose one parameter,
    the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleMouseEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    state : Qt.MouseButtons
      Passed on as its number.

    button : Qt.MouseButton
      Passed on as its number.

    type : QEvent.Type
      Passed on as its number.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.
    """
    #  bool QWindowSystemInterface::handleMouseEvent(QWindow *window, const
    #      QPointF &local, const QPointF &global, Qt::MouseButtons state,
    #      Qt::MouseButton button, QEvent::Type type, Qt::KeyboardModifiers
    #      mods, Qt::MouseEventSource source)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleMouseEventINS_15DefaultDel'
        'iveryEEEbP7QWindowRK7QPointFS6_6QFlagsIN2Qt11MouseButtonEES9_N6QEve'
        'nt4TypeES7_INS8_16KeyboardModifierEENS8_16MouseEventSourceE',
        CuteMixin._addressOf(window), CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'), state.value, button.value,
        type.value, mods.value, source.value,
    )

  @staticmethod
  @overload(
      QWindow, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type,
  )
  @overload(
      QWindow, NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type,
  )
  @overload(
      NoneType, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type,
  )
  @overload(
      NoneType, NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type,
  )
  @overload(
      QWindow, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
      Qt.MouseEventSource,
  )
  @overload(
      QWindow, NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  @overload(
      NoneType, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
      Qt.MouseEventSource,
  )
  @overload(
      NoneType, NoneType, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  def handleMouseEvent(
      window: Optional[QWindow],
      device: Optional[QPointingDevice],
      local: QPointF,
      global_: QPointF,
      state: Qt.MouseButtons,
      button: Qt.MouseButton,
      type: QEvent.Type,
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleMouseEvent(QWindow
    *window, const QPointingDevice *device, const QPointF &local, const
    QPointF &global, Qt::MouseButtons state, Qt::MouseButton button,
    QEvent::Type type, Qt::KeyboardModifiers mods, Qt::MouseEventSource
    source)', of the template whose one parameter, the delivery, has a
    default: as C++ calls it, with QWindowSystemInterface::DefaultDelivery.
    Written by hand: a template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleMouseEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    state : Qt.MouseButtons
      Passed on as its number.

    button : Qt.MouseButton
      Passed on as its number.

    type : QEvent.Type
      Passed on as its number.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.
    """
    #  bool QWindowSystemInterface::handleMouseEvent(QWindow *window, const
    #      QPointingDevice *device, const QPointF &local, const QPointF
    #      &global, Qt::MouseButtons state, Qt::MouseButton button,
    #      QEvent::Type type, Qt::KeyboardModifiers mods,
    #      Qt::MouseEventSource source)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleMouseEventINS_15DefaultDel'
        'iveryEEEbP7QWindowPK15QPointingDeviceRK7QPointFS9_6QFlagsIN2Qt11Mou'
        'seButtonEESC_N6QEvent4TypeESA_INSB_16KeyboardModifierEENSB_16MouseE'
        'ventSourceE',
        CuteMixin._addressOf(window), CuteMixin._addressOf(device),
        CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'), state.value, button.value,
        type.value, mods.value, source.value,
    )

  @staticmethod
  @overload(
      QWindow, int, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type,
  )
  @overload(
      NoneType, int, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type,
  )
  @overload(
      QWindow, int, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  @overload(
      NoneType, int, QPointF, QPointF, Qt.MouseButtons, Qt.MouseButton,
      QEvent.Type, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  def handleMouseEvent(
      window: Optional[QWindow],
      timestamp: int,
      local: QPointF,
      global_: QPointF,
      state: Qt.MouseButtons,
      button: Qt.MouseButton,
      type: QEvent.Type,
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleMouseEvent(QWindow
    *window, ulong timestamp, const QPointF &local, const QPointF &global,
    Qt::MouseButtons state, Qt::MouseButton button, QEvent::Type type,
    Qt::KeyboardModifiers mods, Qt::MouseEventSource source)', of the
    template whose one parameter, the delivery, has a default: as C++ calls
    it, with QWindowSystemInterface::DefaultDelivery. Written by hand: a
    template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleMouseEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    state : Qt.MouseButtons
      Passed on as its number.

    button : Qt.MouseButton
      Passed on as its number.

    type : QEvent.Type
      Passed on as its number.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.
    """
    #  bool QWindowSystemInterface::handleMouseEvent(QWindow *window, ulong
    #      timestamp, const QPointF &local, const QPointF &global,
    #      Qt::MouseButtons state, Qt::MouseButton button, QEvent::Type type,
    #      Qt::KeyboardModifiers mods, Qt::MouseEventSource source)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleMouseEventINS_15DefaultDel'
        'iveryEEEbP7QWindowmRK7QPointFS6_6QFlagsIN2Qt11MouseButtonEES9_N6QEv'
        'ent4TypeES7_INS8_16KeyboardModifierEENS8_16MouseEventSourceE',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'), state.value, button.value,
        type.value, mods.value, source.value,
    )

  @staticmethod
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type,
  )
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
  )
  @overload(
      QWindow, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
      Qt.MouseEventSource,
  )
  @overload(
      QWindow, int, NoneType, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
      Qt.MouseEventSource,
  )
  @overload(
      NoneType, int, QPointingDevice, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
      Qt.MouseEventSource,
  )
  @overload(
      NoneType, int, NoneType, QPointF, QPointF, Qt.MouseButtons,
      Qt.MouseButton, QEvent.Type, Qt.KeyboardModifiers,
      Qt.MouseEventSource,
  )
  def handleMouseEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      local: QPointF,
      global_: QPointF,
      state: Qt.MouseButtons,
      button: Qt.MouseButton,
      type: QEvent.Type,
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleMouseEvent(QWindow
    *window, ulong timestamp, const QPointingDevice *device, const QPointF
    &local, const QPointF &global, Qt::MouseButtons state, Qt::MouseButton
    button, QEvent::Type type, Qt::KeyboardModifiers mods,
    Qt::MouseEventSource source)', of the template whose one parameter, the
    delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleMouseEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    global_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    state : Qt.MouseButtons
      Passed on as its number.

    button : Qt.MouseButton
      Passed on as its number.

    type : QEvent.Type
      Passed on as its number.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.
    """
    #  bool QWindowSystemInterface::handleMouseEvent(QWindow *window, ulong
    #      timestamp, const QPointingDevice *device, const QPointF &local,
    #      const QPointF &global, Qt::MouseButtons state, Qt::MouseButton
    #      button, QEvent::Type type, Qt::KeyboardModifiers mods,
    #      Qt::MouseEventSource source)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleMouseEventINS_15DefaultDel'
        'iveryEEEbP7QWindowmPK15QPointingDeviceRK7QPointFS9_6QFlagsIN2Qt11Mo'
        'useButtonEESC_N6QEvent4TypeESA_INSB_16KeyboardModifierEENSB_16Mouse'
        'EventSourceE',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), CuteMixin._valueOf(local, 'QPointF'),
        CuteMixin._valueOf(global_, 'QPointF'), state.value, button.value,
        type.value, mods.value, source.value,
    )

  @staticmethod
  @overload(QWindow, QRegion)
  @overload(NoneType, QRegion)
  def handlePaintEvent(
      window: Optional[QWindow],
      region: QRegion,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handlePaintEvent(QWindow
    *window, const QRegion &region)', of the template whose one parameter,
    the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handlePaintEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  bool QWindowSystemInterface::handlePaintEvent(QWindow *window, const
    #      QRegion &region)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handlePaintEventINS_15DefaultDel'
        'iveryEEEbP7QWindowRK7QRegion',
        CuteMixin._addressOf(window), CuteMixin._valueOf(region),
    )

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  def handleSafeAreaMarginsChanged(window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleSafeAreaMarginsChanged(
    QWindow *window)', of the template whose one parameter, the delivery, has
    a default: as C++ calls it, with QWindowSystemInterface::DefaultDelivery.
    Written by hand: a template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleSafeAreaMarginsChanged

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterface::handleSafeAreaMarginsChanged(QWindow
    #      *window)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface28handleSafeAreaMarginsChangedINS_'
        '15DefaultDeliveryEEEvP7QWindow',
        CuteMixin._addressOf(window),
    )

  @staticmethod
  @overload()
  def handleThemeChange() -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleThemeChange()', of the
    template whose one parameter, the delivery, has a default: as C++ calls
    it, with QWindowSystemInterface::DefaultDelivery. Written by hand: a
    template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleThemeChange
    """
    #  void QWindowSystemInterface::handleThemeChange()
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface17handleThemeChangeINS_15DefaultDe'
        'liveryEEEvv',
    )

  @staticmethod
  @overload(QWindow, QPointingDevice)
  @overload(QWindow, NoneType)
  @overload(NoneType, QPointingDevice)
  @overload(NoneType, NoneType)
  @overload(QWindow, QPointingDevice, Qt.KeyboardModifiers)
  @overload(QWindow, NoneType, Qt.KeyboardModifiers)
  @overload(NoneType, QPointingDevice, Qt.KeyboardModifiers)
  @overload(NoneType, NoneType, Qt.KeyboardModifiers)
  def handleTouchCancelEvent(
      window: Optional[QWindow],
      device: Optional[QPointingDevice],
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTouchCancelEvent(QWindow
    *window, const QPointingDevice *device, Qt::KeyboardModifiers mods)', of
    the template whose one parameter, the delivery, has a default: as C++
    calls it, with QWindowSystemInterface::DefaultDelivery. Written by hand:
    a template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTouchCancelEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTouchCancelEvent(QWindow *window,
    #      const QPointingDevice *device, Qt::KeyboardModifiers mods)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface22handleTouchCancelEventINS_15Defa'
        'ultDeliveryEEEbP7QWindowPK15QPointingDevice6QFlagsIN2Qt16KeyboardMo'
        'difierEE',
        CuteMixin._addressOf(window), CuteMixin._addressOf(device),
        mods.value,
    )

  @staticmethod
  @overload(QWindow, int, QPointingDevice)
  @overload(QWindow, int, NoneType)
  @overload(NoneType, int, QPointingDevice)
  @overload(NoneType, int, NoneType)
  @overload(QWindow, int, QPointingDevice, Qt.KeyboardModifiers)
  @overload(QWindow, int, NoneType, Qt.KeyboardModifiers)
  @overload(NoneType, int, QPointingDevice, Qt.KeyboardModifiers)
  @overload(NoneType, int, NoneType, Qt.KeyboardModifiers)
  def handleTouchCancelEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTouchCancelEvent(QWindow
    *window, ulong timestamp, const QPointingDevice *device,
    Qt::KeyboardModifiers mods)', of the template whose one parameter, the
    delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTouchCancelEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTouchCancelEvent(QWindow *window,
    #      ulong timestamp, const QPointingDevice *device,
    #      Qt::KeyboardModifiers mods)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface22handleTouchCancelEventINS_15Defa'
        'ultDeliveryEEEbP7QWindowmPK15QPointingDevice6QFlagsIN2Qt16KeyboardM'
        'odifierEE',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), mods.value,
    )

  @staticmethod
  @overload(QWindow, QPointingDevice, QList[TouchPoint])
  @overload(QWindow, NoneType, QList[TouchPoint])
  @overload(NoneType, QPointingDevice, QList[TouchPoint])
  @overload(NoneType, NoneType, QList[TouchPoint])
  @overload(
      QWindow, QPointingDevice, QList[TouchPoint], Qt.KeyboardModifiers,
  )
  @overload(QWindow, NoneType, QList[TouchPoint], Qt.KeyboardModifiers)
  @overload(
      NoneType, QPointingDevice, QList[TouchPoint], Qt.KeyboardModifiers,
  )
  @overload(NoneType, NoneType, QList[TouchPoint], Qt.KeyboardModifiers)
  def handleTouchEvent(
      window: Optional[QWindow],
      device: Optional[QPointingDevice],
      points: QList[QWindowSystemInterface.TouchPoint],
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTouchEvent(QWindow
    *window, const QPointingDevice *device, const QList<struct TouchPoint>
    &points, Qt::KeyboardModifiers mods)', of the template whose one
    parameter, the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTouchEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    points : QList[QWindowSystemInterface.TouchPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTouchEvent(QWindow *window, const
    #      QPointingDevice *device, const QList<struct TouchPoint> &points,
    #      Qt::KeyboardModifiers mods)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleTouchEventINS_15DefaultDel'
        'iveryEEEbP7QWindowPK15QPointingDeviceRK5QListINS_10TouchPointEE6QFl'
        'agsIN2Qt16KeyboardModifierEE',
        CuteMixin._addressOf(window), CuteMixin._addressOf(device),
        CuteMixin._valueOf(points), mods.value,
    )

  @staticmethod
  @overload(QWindow, int, QPointingDevice, QList[TouchPoint])
  @overload(QWindow, int, NoneType, QList[TouchPoint])
  @overload(NoneType, int, QPointingDevice, QList[TouchPoint])
  @overload(NoneType, int, NoneType, QList[TouchPoint])
  @overload(
      QWindow, int, QPointingDevice, QList[TouchPoint],
      Qt.KeyboardModifiers,
  )
  @overload(QWindow, int, NoneType, QList[TouchPoint], Qt.KeyboardModifiers)
  @overload(
      NoneType, int, QPointingDevice, QList[TouchPoint],
      Qt.KeyboardModifiers,
  )
  @overload(NoneType, int, NoneType, QList[TouchPoint], Qt.KeyboardModifiers)
  def handleTouchEvent(
      window: Optional[QWindow],
      timestamp: int,
      device: Optional[QPointingDevice],
      points: QList[QWindowSystemInterface.TouchPoint],
      mods: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> bool:
    """
    Calls Qt's 'bool QWindowSystemInterface::handleTouchEvent(QWindow
    *window, ulong timestamp, const QPointingDevice *device, const
    QList<struct TouchPoint> &points, Qt::KeyboardModifiers mods)', of the
    template whose one parameter, the delivery, has a default: as C++ calls
    it, with QWindowSystemInterface::DefaultDelivery. Written by hand: a
    template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleTouchEvent

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    timestamp : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    points : QList[QWindowSystemInterface.TouchPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    mods : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  bool QWindowSystemInterface::handleTouchEvent(QWindow *window, ulong
    #      timestamp, const QPointingDevice *device, const QList<struct
    #      TouchPoint> &points, Qt::KeyboardModifiers mods)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface16handleTouchEventINS_15DefaultDel'
        'iveryEEEbP7QWindowmPK15QPointingDeviceRK5QListINS_10TouchPointEE6QF'
        'lagsIN2Qt16KeyboardModifierEE',
        CuteMixin._addressOf(window), timestamp,
        CuteMixin._addressOf(device), CuteMixin._valueOf(points),
        mods.value,
    )

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  def handleWindowDevicePixelRatioChanged(window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterface::handleWindowDevicePixelRatioChanged(QWindow
    *window)', of the template whose one parameter, the delivery, has a
    default: as C++ calls it, with QWindowSystemInterface::DefaultDelivery.
    Written by hand: a template is no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleWindowDevicePixelRatioChanged

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterface::handleWindowDevicePixelRatioChanged(
    #      QWindow *window)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface35handleWindowDevicePixelRatioChan'
        'gedINS_15DefaultDeliveryEEEvP7QWindow',
        CuteMixin._addressOf(window),
    )

  @staticmethod
  @overload(QWindow, QScreen)
  @overload(QWindow, NoneType)
  @overload(NoneType, QScreen)
  @overload(NoneType, NoneType)
  def handleWindowScreenChanged(
      window: Optional[QWindow],
      newScreen: Optional[QScreen],
  ) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleWindowScreenChanged(
    QWindow *window, QScreen *newScreen)', of the template whose one
    parameter, the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleWindowScreenChanged

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newScreen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterface::handleWindowScreenChanged(QWindow
    #      *window, QScreen *newScreen)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface25handleWindowScreenChangedINS_15D'
        'efaultDeliveryEEEvP7QWindowP7QScreen',
        CuteMixin._addressOf(window), CuteMixin._addressOf(newScreen),
    )

  @staticmethod
  @overload(QWindow, Qt.WindowStates)
  @overload(NoneType, Qt.WindowStates)
  @overload(QWindow, Qt.WindowStates, int)
  @overload(NoneType, Qt.WindowStates, int)
  def handleWindowStateChanged(
      window: Optional[QWindow],
      newState: Qt.WindowStates,
      oldState: int = -1,
  ) -> None:
    """
    Calls Qt's 'void QWindowSystemInterface::handleWindowStateChanged(QWindow
    *window, Qt::WindowStates newState, int oldState)', of the template whose
    one parameter, the delivery, has a default: as C++ calls it, with
    QWindowSystemInterface::DefaultDelivery. Written by hand: a template is
    no single function the generator can call.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterface.html#handleWindowStateChanged

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newState : Qt.WindowStates
      Passed on as its number.

    oldState : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QWindowSystemInterface::handleWindowStateChanged(QWindow *window,
    #      Qt::WindowStates newState, int oldState)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QWindowSystemInterface24handleWindowStateChangedINS_15De'
        'faultDeliveryEEEvP7QWindow6QFlagsIN2Qt11WindowStateEEi',
        CuteMixin._addressOf(window), newState.value, oldState,
    )
