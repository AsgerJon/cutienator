"""
QQuickPressHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpresshandler_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickPressHandler to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QTimerEvent
  from ..QtGui import QMouseEvent
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMouseEvent = WAIT['QMouseEvent']
  QQuickItem = WAIT['QQuickItem']
  QTimerEvent = WAIT['QTimerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPressHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickPressHandler: a plain Python object standing in
  front of one C++ QQuickPressHandler.

  What exists
  -----------

  Every function of Qt's QQuickPressHandler that has a ritual and that Python
  can call so far, 7 names in all: 'mousePressEvent', 'mouseMoveEvent',
  'mouseReleaseEvent', 'timerEvent', 'clearDelayedMouseEvent', 'isActive',
  'isSignalConnected'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQuickPressHandler that Python can read are
  attributes, 6 in all: 'control', 'pressPos', 'longPress',
  'pressAndHoldSignalIndex', 'pressedSignalIndex', 'releasedSignalIndex'; see
  the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickPressHandler is created at the first use, not by
    'QQuickPressHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPressHandler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickItem, str, int)
  @overload(QQuickItem, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def isSignalConnected(
      item: Optional[QQuickItem],
      signalName: Optional[str],
      signalIndex: int,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QQuickPressHandler::isSignalConnected(QQuickItem *item,
    const char *signalName, int &signalIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpresshandler.html#isSignalConnected

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signalName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    signalIndex : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'signalIndex'.
    """
    #  bool QQuickPressHandler::isSignalConnected(QQuickItem *item, const
    #      char *signalName, int &signalIndex)
    signalIndex = ctypes.c_int(signalIndex)
    given = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN18QQuickPressHandler17isSignalConnectedEP10QQuickItemPKcR'
        'i',
        CuteMixin._addressOf(item), CuteMixin._bytesOf(signalName),
        ctypes.addressof(signalIndex),
    )
    return given, signalIndex.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPressHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPressHandler, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  control = Field()
  pressPos = Field()
  longPress = Field()
  pressAndHoldSignalIndex = Field()
  pressedSignalIndex = Field()
  releasedSignalIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.GET
  def _getControl(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickPressHandler::control'.
    """
    #  reads the data member QQuickItem * QQuickPressHandler::control
    address = self.uglySide.call('ritual_get_18QQuickPressHandler7control')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @pressPos.GET
  def _getPressPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPressHandler::pressPos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickPressHandler. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QQuickPressHandler::pressPos
    address = self.uglySide.call('ritual_get_18QQuickPressHandler8pressPos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @longPress.GET
  def _getLongPress(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPressHandler::longPress'.
    """
    #  reads the data member bool QQuickPressHandler::longPress
    return self.uglySide.call('ritual_get_18QQuickPressHandler9longPress')

  @pressAndHoldSignalIndex.GET
  def _getPressAndHoldSignalIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickPressHandler::pressAndHoldSignalIndex'.
    """
    #  reads the data member int QQuickPressHandler::pressAndHoldSignalIndex
    return self.uglySide.call(
        'ritual_get_18QQuickPressHandler23pressAndHoldSignalIndex',
    )

  @pressedSignalIndex.GET
  def _getPressedSignalIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickPressHandler::pressedSignalIndex'.
    """
    #  reads the data member int QQuickPressHandler::pressedSignalIndex
    return self.uglySide.call(
        'ritual_get_18QQuickPressHandler18pressedSignalIndex',
    )

  @releasedSignalIndex.GET
  def _getReleasedSignalIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickPressHandler::releasedSignalIndex'.
    """
    #  reads the data member int QQuickPressHandler::releasedSignalIndex
    return self.uglySide.call(
        'ritual_get_18QQuickPressHandler19releasedSignalIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.SET
  def _setControl(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickPressHandler::control'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('control', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickPressHandler::control
    self.uglySide.call(
        'ritual_set_18QQuickPressHandler7control', self._addressOf(value),
    )

  @pressPos.SET
  def _setPressPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPressHandler::pressPos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pressPos', value, QPointF)
    #  writes the data member QPointF QQuickPressHandler::pressPos
    self.uglySide.call(
        'ritual_set_18QQuickPressHandler8pressPos',
        self._valueOf(value, 'QPointF'),
    )

  @longPress.SET
  def _setLongPress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPressHandler::longPress'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('longPress', value, bool)
    #  writes the data member bool QQuickPressHandler::longPress
    self.uglySide.call('ritual_set_18QQuickPressHandler9longPress', value)

  @pressAndHoldSignalIndex.SET
  def _setPressAndHoldSignalIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickPressHandler::pressAndHoldSignalIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressAndHoldSignalIndex', value, int)
    #  writes the data member int QQuickPressHandler::pressAndHoldSignalIndex
    self.uglySide.call(
        'ritual_set_18QQuickPressHandler23pressAndHoldSignalIndex', value,
    )

  @pressedSignalIndex.SET
  def _setPressedSignalIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPressHandler::pressedSignalIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressedSignalIndex', value, int)
    #  writes the data member int QQuickPressHandler::pressedSignalIndex
    self.uglySide.call(
        'ritual_set_18QQuickPressHandler18pressedSignalIndex', value,
    )

  @releasedSignalIndex.SET
  def _setReleasedSignalIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPressHandler::releasedSignalIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('releasedSignalIndex', value, int)
    #  writes the data member int QQuickPressHandler::releasedSignalIndex
    self.uglySide.call(
        'ritual_set_18QQuickPressHandler19releasedSignalIndex', value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPressHandler::QQuickPressHandler()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpresshandler.html#QQuickPressHandler
    """
    #  QQuickPressHandler::QQuickPressHandler()
    self._noteCreation(QQuickPressHandler, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN18QQuickPressHandlerC1Ev',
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

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickPressHandler::mousePressEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpresshandler.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPressHandler::mousePressEvent(QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN18QQuickPressHandler15mousePressEventEP11QMouseEvent',
        self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickPressHandler::mouseMoveEvent(QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpresshandler.html#mouseMoveEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPressHandler::mouseMoveEvent(QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN18QQuickPressHandler14mouseMoveEventEP11QMouseEvent',
        self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickPressHandler::mouseReleaseEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpresshandler.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPressHandler::mouseReleaseEvent(QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN18QQuickPressHandler17mouseReleaseEventEP11QMouseEvent',
        self._addressOf(event),
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QQuickPressHandler::timerEvent(QTimerEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpresshandler.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPressHandler::timerEvent(QTimerEvent *event)
    self.uglySide.call(
        'ritual_ZN18QQuickPressHandler10timerEventEP11QTimerEvent',
        self._addressOf(event),
    )

  def clearDelayedMouseEvent(self) -> None:
    """
    Calls Qt's 'void QQuickPressHandler::clearDelayedMouseEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpresshandler.html#clearDelayedMouseEvent
    """
    #  void QQuickPressHandler::clearDelayedMouseEvent()
    self.uglySide.call(
        'ritual_ZN18QQuickPressHandler22clearDelayedMouseEventEv',
    )

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QQuickPressHandler::isActive()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpresshandler.html#isActive
    """
    #  bool QQuickPressHandler::isActive()
    return self.uglySide.call('ritual_ZN18QQuickPressHandler8isActiveEv')
