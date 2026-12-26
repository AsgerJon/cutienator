"""
HandedOn is what the tests are built on that have a class of a program take
what Qt asks of a window or a widget, and hand it on: it has to do as Qt's
own class does.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import time
from typing import Any, Callable, Dict, List, Tuple

from cutienator.QtCore import QCoreApplication, QEvent, QMimeData, QPoint
from cutienator.QtCore import QPointF, QRect, QSize, QTimerEvent, Qt
from cutienator.QtGui import QCloseEvent, QDragEnterEvent, QDragLeaveEvent
from cutienator.QtGui import QDragMoveEvent, QDropEvent, QEventPoint
from cutienator.QtGui import QExposeEvent, QFocusEvent, QHideEvent
from cutienator.QtGui import QInputDevice, QKeyEvent, QMouseEvent
from cutienator.QtGui import QMoveEvent, QPaintEvent, QPointingDevice
from cutienator.QtGui import QPointingDeviceUniqueId, QRegion, QResizeEvent
from cutienator.QtGui import QShowEvent, QTabletEvent, QTouchEvent
from cutienator.QtGui import QWheelEvent

from tests.kept_test import KeptTest

LEFT, NONE = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
FREE = Qt.KeyboardModifier.NoModifier
KIND = QEvent.Type


class HandedOn(KeptTest):
  """Gives the class of a program, and one of each event."""

  @classmethod
  def handingOn(cls, base: type, *names: str) -> type:
    """Gives a class built on one of Qt's that takes the functions named,
    notes each call in 'taken' and hands it on."""

    def write(name: str) -> Callable:
      """Gives the function for a name."""

      def own(self, *args: Any) -> Any:
        """Notes the call, and hands it on."""
        taken.append(name)
        return getattr(super(made, self), name)(*args)

      own.__name__ = name
      return own

    taken = []  # type: List[str]
    space = {name: write(name) for name in names}
    space.update({'__module__': __name__, 'taken': taken,
                  '__qualname__': 'Own%s' % base.__name__})
    made = type(base)('Own%s' % base.__name__, (base,), space)
    return made

  @staticmethod
  def pen() -> QPointingDevice:
    """Gives a pen that lies on nothing."""
    can = QInputDevice.Capability
    return QPointingDevice(
        'pen', 7, QInputDevice.DeviceType.Stylus,
        QPointingDevice.PointerType.Pen, can.Position | can.Pressure, 1, 1,
        '', QPointingDeviceUniqueId())

  @staticmethod
  def screen() -> QPointingDevice:
    """Gives a screen that is touched."""
    return QPointingDevice(
        'screen', 8, QInputDevice.DeviceType.TouchScreen,
        QPointingDevice.PointerType.Finger,
        QInputDevice.Capability.Position, 5, 1, '',
        QPointingDeviceUniqueId())

  @classmethod
  def events(cls, at: QPointF, held: List[Any]) -> Dict[str, List[Any]]:
    """Gives events by the function each comes to, with what makes them.
    What an event does not keep itself goes into 'held'."""

    def mouse(kind: QEvent.Type, button: Any, buttons: Any) -> Callable:
      """Gives what makes an event of the mouse."""
      return lambda: QMouseEvent(kind, at, at, button, buttons, FREE)

    def key(kind: QEvent.Type, which: Any, text: str) -> Callable:
      """Gives what makes an event of a key."""
      return lambda: QKeyEvent(kind, which.value, FREE, text)

    def touch(kind: QEvent.Type, state: Any) -> Callable:
      """Gives what makes an event of a finger."""
      return lambda: QTouchEvent(
          kind, held[1], FREE, [QEventPoint(1, state, at, at)])

    def tablet(kind: QEvent.Type) -> Callable:
      """Gives what makes an event of a pen."""
      return lambda: QTabletEvent(
          kind, held[0], at, at, .5, 0., 0., 0., 0., 0., FREE, LEFT, LEFT)

    held.extend((cls.pen(), cls.screen(), QMimeData()))
    held[2].setText('needle')
    keys, states, copy = Qt.Key, QEventPoint.State, Qt.DropAction.CopyAction
    reason = Qt.FocusReason.OtherFocusReason
    return {
        'exposeEvent': [lambda: QExposeEvent(QRegion(0, 0, 9, 9))],
        'showEvent': [QShowEvent],
        'focusInEvent': [lambda: QFocusEvent(KIND.FocusIn, reason)],
        'mousePressEvent': [mouse(KIND.MouseButtonPress, LEFT, LEFT)],
        'mouseMoveEvent': [mouse(KIND.MouseMove, NONE, LEFT)],
        'mouseReleaseEvent': [mouse(KIND.MouseButtonRelease, LEFT, NONE)],
        'mouseDoubleClickEvent': [
            mouse(KIND.MouseButtonDblClick, LEFT, LEFT),
            mouse(KIND.MouseButtonRelease, LEFT, NONE)],
        'wheelEvent': [lambda: QWheelEvent(
            at, at, QPoint(), QPoint(0, 120), NONE, FREE,
            Qt.ScrollPhase.NoScrollPhase, False)],
        'keyPressEvent': [key(KIND.KeyPress, keys.Key_A, 'a')],
        'keyReleaseEvent': [key(KIND.KeyRelease, keys.Key_A, 'a')],
        'touchEvent': [touch(KIND.TouchBegin, states.Pressed),
                       touch(KIND.TouchEnd, states.Released)],
        'tabletEvent': [
            tablet(KIND.TabletPress), tablet(KIND.TabletRelease)],
        'dragEnterEvent': [lambda: QDragEnterEvent(
            at.toPoint(), copy, held[2], LEFT, FREE)],
        'dragMoveEvent': [lambda: QDragMoveEvent(
            at.toPoint(), copy, held[2], LEFT, FREE)],
        'dropEvent': [lambda: QDropEvent(at, copy, held[2], LEFT, FREE)],
        'dragLeaveEvent': [QDragLeaveEvent],
        'timerEvent': [lambda: QTimerEvent(12345)],
        'moveEvent': [lambda: QMoveEvent(QPoint(1, 2), QPoint())],
        'resizeEvent': [lambda: QResizeEvent(QSize(120, 80), QSize(9, 9))],
        'paintEvent': [lambda: QPaintEvent(QRect(0, 0, 9, 9))],
        'focusOutEvent': [lambda: QFocusEvent(KIND.FocusOut, reason)],
        'hideEvent': [QHideEvent],
        'closeEvent': [QCloseEvent]}

  def assertHandedOn(self, base: type, names: Tuple[str, ...],
                     make: Callable[[type], Any],
                     look: Callable[[Any], Any]) -> None:
    """
    Sends each event to an object of Qt's class and to one of the program's,
    and asserts that both answer and look the same, and that the function
    named was called.

    Parameters
    ----------

    base : type
      The class of Qt.

    names : Tuple[str, ...]
      The functions, each one of 'events'.

    make : Callable[[type], Any]
      Makes an object of the class it is given.

    look : Callable[[Any], Any]
      Gives what an object stands at.
    """
    own = self.handingOn(base, 'event', *names)
    both = []  # type: List[List[Any]]
    for kind in (base, own):
      #  One after the other: they share the mouse.
      one, held, said = make(kind), [], []  # type: Any
      events = self.events(QPointF(20.0, 15.0), held)
      said.append(('at first', look(one), {'event', 'at first'}))
      for name in names:
        del own.taken[:]
        for create in events[name]:
          event = create()
          answer = QCoreApplication.sendEvent(one, event)
          said.append((name, (answer, event.isAccepted(), look(one)),
                       {*own.taken}))
      both.append(said)
      one.hide()
    for (name, wanted, _), (_, found, taken) in zip(*both):
      with self.subTest(base=base.__name__, name=name):
        self.assertEqual(found, wanted)
        if not name.startswith('at'):
          self.assertIn('event', taken)
        self.assertIn(name, taken)

  def work(self, seconds: float = .05) -> None:
    """Lets Qt work for a moment."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
      QCoreApplication.processEvents()
