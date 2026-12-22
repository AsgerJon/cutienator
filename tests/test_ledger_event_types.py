"""
TestEventTypes tests that Qt is never handed an event that is not of the
class Qt reads an event of its type as (the ledger's P191), and that the
clone of an event and an event Qt only borrows stay Python's own (P193).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import sys
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QEvent, QObject, QPoint
from cutienator.QtCore import QPointF, Qt, QTimer, QTimerEvent
from cutienator.QtGui import QFocusEvent, QKeyEvent, QMouseEvent
from cutienator.QtWidgets import QApplication, QGraphicsScene, QLineEdit
from cutienator.QtWidgets import QGraphicsSceneEvent, QGraphicsView
from cutienator.QtWidgets import QWidget
from cutienator.cute import EventClasses, PostedEvents, Signal
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover
  from typing import Any, List


class App(QApplication):
  """Hands on every event Qt has it notify an object of, as a program that
  logs them does."""

  seen = []  # type: List[Any]

  def notify(self, receiver: QObject, event: QEvent) -> bool:
    """Notes the type and the class."""
    App.seen.append((event.type(), type(event)))
    return super().notify(receiver, event)


class Mine(QEvent):
  """An event of a program, with what it tells."""

  value = None


class Teller(QObject):
  """Has a signal a state machine listens to."""

  told = Signal(int, str)


class Widget(QWidget):
  """Notes the functions Qt calls for the events it is sent."""

  called = None

  def closeEvent(self, event: QEvent) -> None:
    """Notes it."""
    self.called = ('close', type(event).__name__)

  def showEvent(self, event: QEvent) -> None:
    """Notes it."""
    self.called = ('show', type(event).__name__)

  def dragLeaveEvent(self, event: QEvent) -> None:
    """Notes it."""
    self.called = ('dragLeave', type(event).__name__)


def key(text: str = 'a') -> QKeyEvent:
  """A key pressed."""
  return QKeyEvent(QEvent.Type.KeyPress, 65,
                   Qt.KeyboardModifier.NoModifier, text)


class TestEventTypes(BaseTest):
  """The class an event says it is of, and who removes an event."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = QCoreApplication.instance() or App(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is refused  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_every_road_to_qt(self) -> None:
    """A plain QEvent saying it is a key: refused by each function, each
    time, before Qt is asked; the message says what to make."""
    line = QLineEdit()
    wrong = QEvent(QEvent.Type.KeyPress)
    for road in (
        lambda: QCoreApplication.sendEvent(line, wrong),
        lambda: QCoreApplication.sendEvent(line, wrong),
        lambda: QCoreApplication.postEvent(line, wrong),
        lambda: line.event(wrong),
        lambda: line.eventFilter(line, wrong),
        lambda: self.app.notify(line, wrong),
        lambda: QGraphicsScene().event(wrong)):
      with self.assertRaises(ValueError) as caught:
        road()
      self.assertIn("'KeyPress' as a QKeyEvent", str(caught.exception))
      self.assertIn('Make a QKeyEvent', str(caught.exception))
    self.assertEqual(line.text(), '')
    self.assertIs(QCoreApplication.sendEvent(line, key()), True)
    self.assertEqual(line.text(), 'a')

  def test_every_type(self) -> None:
    """Each type Qt has a class for is refused in a plain QEvent, but
    those whose class holds nothing more; every other type passes."""
    #  It answers itself, so that no type does what it does in Qt.
    class Deaf(QObject):
      """Takes every event."""

      def event(self, event: QEvent) -> bool:
        """Does nothing."""
        return True

    deaf = Deaf()
    passing = {'Close', 'Show', 'Hide', 'IconDrag', 'DragLeave'}
    named = {name for classes in EventClasses.CLASSES.values()
             for types in classes.values() for name in types}
    self.assertGreater(len(named), 80)
    self.assertLessEqual(passing, named)
    kept = {*EventClasses.OWN_TYPES}
    for one in QEvent.Type:
      with self.subTest(type=one.name):
        event = QEvent(one)
        if one.name in (named - passing) | kept:
          with self.assertRaises(ValueError):
            QCoreApplication.sendEvent(deaf, event)
        else:
          self.assertIs(QCoreApplication.sendEvent(deaf, event), True)

  def test_an_event_of_another_class(self) -> None:
    """A mouse event saying it is a key, and a class of the program built
    on QEvent saying so, are refused; one built on QKeyEvent passes."""
    line = QLineEdit()
    at = QPointF(1, 1)
    none = Qt.MouseButton.NoButton
    mouse = QMouseEvent(QEvent.Type.KeyPress, at, at, at, none, none,
                        Qt.KeyboardModifier.NoModifier)

    class Key(QKeyEvent):
      """A key of the program."""

    for wrong in (mouse, Mine(QEvent.Type.KeyPress)):
      with self.assertRaises(ValueError):
        QCoreApplication.sendEvent(line, wrong)
    good = Key(QEvent.Type.KeyPress, 66, Qt.KeyboardModifier.NoModifier, 'b')
    QCoreApplication.sendEvent(line, good)
    self.assertEqual(line.text(), 'b')

  def test_a_tag(self) -> None:
    """A tag by which Qt reads an event as one of a mouse."""
    wrong = QEvent(QEvent.Type.User, QEvent.SinglePointEventTag())
    with self.assertRaises(ValueError) as caught:
      QCoreApplication.sendEvent(QObject(), wrong)
    self.assertIn('Make a Q', str(caught.exception))

  def test_the_type_written(self) -> None:
    """The type of an event can be written, to one its class may have."""
    event = QEvent(QEvent.Type.User)
    QCoreApplication.sendEvent(QObject(), event)
    for wrong in (QEvent.Type.KeyPress.value, QEvent.Type.MetaCall.value):
      with self.assertRaises(ValueError):
        event.t = wrong
    self.assertEqual(event.type(), QEvent.Type.User)
    event.t = QEvent.Type.Close.value
    self.assertEqual(event.type(), QEvent.Type.Close)
    for wrong in (65536 + QEvent.Type.KeyPress.value, -1):
      with self.assertRaises((ValueError, OverflowError, TypeError)):
        event.t = wrong

  def test_qts_own_types(self) -> None:
    """The types Qt has classes for that it keeps to itself; a removal
    that is sent works, as Qt reads no more than its type."""
    for name, instead in EventClasses.OWN_TYPES.items():
      with self.assertRaises(ValueError) as caught:
        QCoreApplication.sendEvent(
            QObject(), QEvent(getattr(QEvent.Type, name)))
      self.assertIn(instead, str(caught.exception))
    gone = []
    victim = QObject()
    victim.destroyed.connect(lambda *_: gone.append(1))
    removal = QEvent(QEvent.Type.DeferredDelete)
    with self.assertRaises(ValueError) as caught:
      QCoreApplication.postEvent(victim, removal)
    self.assertIn('deleteLater', str(caught.exception))
    self.assertEqual(gone, [])
    QCoreApplication.sendEvent(victim, removal)
    self.assertEqual(gone, [1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What passes   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_plain_events_that_hold_enough(self) -> None:
    """A plain 'Close', 'Show' and 'DragLeave' reach the functions of the
    widget as the class Qt says."""
    widget = Widget()
    for typeName, called in (
        ('Close', ('close', 'QCloseEvent')),
        ('Show', ('show', 'QShowEvent')),
        ('DragLeave', ('dragLeave', 'QDragLeaveEvent'))):
      widget.called = None
      QCoreApplication.sendEvent(
          widget, QEvent(getattr(QEvent.Type, typeName)))
      self.assertEqual(widget.called, called)

  def test_what_qt_makes_is_handed_on(self) -> None:
    """An application that hands on each event it is asked to notify an
    object of: Qt's own of the types it keeps to itself pass."""
    if not isinstance(self.app, App):  # pragma: no cover
      self.skipTest('another application was made before')
    App.seen.clear()
    done = []
    QTimer.singleShot(1, lambda: done.append('timer'))
    victim = QObject()
    victim.destroyed.connect(lambda *_: done.append('gone'))
    widget = QWidget()
    widget.show()
    victim.deleteLater()
    QTimer.singleShot(80, self.app.quit)
    self.app.exec()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertLessEqual({'timer', 'gone'}, {*done})
    types = {one for one, _ in App.seen}
    self.assertIn(QEvent.Type.DeferredDelete, types)
    self.assertIn(QEvent.Type.Paint, types)

  def test_the_scene_is_left(self) -> None:
    """Qt reads the view off a 'GraphicsSceneLeave'."""
    scene = QGraphicsScene()
    with self.assertRaises(ValueError) as caught:
      scene.event(QEvent(QEvent.Type.GraphicsSceneLeave))
    self.assertIn('QGraphicsSceneEvent', str(caught.exception))
    event = QGraphicsSceneEvent(QEvent.Type.GraphicsSceneLeave)
    for road in (scene.event,
                 lambda one: QCoreApplication.postEvent(scene, one)):
      with self.assertRaises(ValueError) as caught:
        road(event)
      self.assertIn("'setWidget'", str(caught.exception))
    view = QGraphicsView(scene)
    event.setWidget(view.viewport())
    self.assertIs(scene.event(event), True)
    event.setWidget(None)
    with self.assertRaises(ValueError):
      scene.event(event)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Who removes an event   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_clones(self) -> None:
    """A clone is Python's own, of the class of what it was made of, and
    holds the same; it outlives it."""
    event = key('text')
    twin = event.clone()
    self.assertIs(type(twin), QKeyEvent)
    self.assertIsNot(twin, event)
    self.assertTrue(twin.uglySide.isOwned())
    del event
    gc.collect()
    self.assertEqual((twin.text(), twin.key()), ('text', 65))
    self.assertEqual(QTimerEvent(7).clone().timerId(), 7)
    focus = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.TabFocusReason)
    self.assertEqual(focus.clone().reason(), Qt.FocusReason.TabFocusReason)
    #  One of a plain QEvent is a plain QEvent, whatever type it says.
    odd = QEvent(QEvent.Type.KeyPress).clone()
    self.assertIs(type(odd), QEvent)
    with self.assertRaises(ValueError):
      QCoreApplication.sendEvent(QObject(), odd)

  def test_a_clone_of_an_event_qt_lent(self) -> None:
    """A filter keeps the clone of a key, and sends it on later."""
    kept = []

    class Filter(QObject):
      """Holds the keys back."""

      def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        """Keeps a clone of a key."""
        if event.type() == QEvent.Type.KeyPress:
          kept.append((event, event.clone()))
          return True
        return False

    line, held = QLineEdit(), Filter()
    line.installEventFilter(held)
    QCoreApplication.postEvent(line, key('z'))
    QCoreApplication.sendPostedEvents(line)
    line.removeEventFilter(held)
    self.assertEqual(line.text(), '')
    lent, twin = kept.pop()
    with self.assertRaises(RuntimeError):
      lent.text()
    QCoreApplication.sendEvent(line, twin)
    QCoreApplication.postEvent(line, twin)
    QCoreApplication.sendPostedEvents(line)
    self.assertEqual(line.text(), 'zz')

  def test_qt_only_borrows(self) -> None:
    """An event handed to 'event' and its like stays Python's own."""
    line = QLineEdit()
    event = key('q')
    line.event(event)
    line.eventFilter(line, event)
    QCoreApplication.sendEvent(line, event)
    self.assertTrue(event.uglySide.isOwned())
    self.assertEqual(line.text(), 'qq')
    self.assertEqual(event.text(), 'q')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The state machine   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _machine(self) -> Any:
    """Gives the package, or skips."""
    try:
      from cutienator import QtStateMachine
    except ImportError:  # pragma: no cover
      self.skipTest('no QtStateMachine here')
    return QtStateMachine

  def _run(self, machine: Any, first: Any, act: Any) -> None:
    """Runs a machine, acts, and has it take what came."""
    machine.setInitialState(first)
    machine.start()
    for _ in range(3):
      QCoreApplication.processEvents()
    act()
    for _ in range(3):
      QCoreApplication.processEvents()
    machine.stop()
    QCoreApplication.processEvents()

  def test_the_event_of_a_signal(self) -> None:
    """A transition reads the sender and what the signal said."""
    parts = self._machine()
    seen = []

    class Told(parts.QSignalTransition):
      """Goes for a number above 3 alone."""

      def eventTest(self, event: QEvent) -> bool:
        """Reads the arguments."""
        if not super().eventTest(event):
          return False
        number, text = (one.value() for one in event.arguments())
        seen.append((type(event).__name__, event.sender(), number, text))
        return number > 3

    teller = Teller()
    machine = parts.QStateMachine()
    first, second = parts.QState(machine), parts.QState(machine)
    transition = Told(teller, '2told(qlonglong,QString)', first)
    transition.setTargetState(second)
    entered = []
    second.entered.connect(lambda: entered.append(len(seen)))

    def act() -> None:
      """Tells twice."""
      teller.told.emit(2, 'low')
      teller.told.emit(5, 'high')

    self._run(machine, first, act)
    self.assertEqual(seen, [('SignalEvent', teller, 2, 'low'),
                            ('SignalEvent', teller, 5, 'high')])
    self.assertEqual(entered, [2])

  def test_a_transition_of_a_signal(self) -> None:
    """'addTransition(button.clicked, state)' and its like, as PySide6 has
    them: Qt's own signals, one of the program, one with two forms (P195)."""
    from cutienator.QtWidgets import QComboBox, QPushButton
    parts = self._machine()
    button, teller, box = QPushButton(), Teller(), QComboBox()
    box.addItems(['a', 'b'])
    cases = (
        (button.clicked, button.click, '2clicked(bool)'),
        (teller.told, lambda: teller.told.emit(1, 'one'),
         '2told(qlonglong,QString)'),
        (box.currentIndexChanged, lambda: box.setCurrentIndex(1),
         '2currentIndexChanged(int)'))
    for signal, act, text in cases:
      for made in ('addTransition', 'QSignalTransition'):
        with self.subTest(signal=text, made=made):
          box.setCurrentIndex(0)
          machine = parts.QStateMachine()
          first, second = parts.QState(machine), parts.QState(machine)
          if made == 'addTransition':
            transition = first.addTransition(signal, second)
          else:
            transition = parts.QSignalTransition(signal, first)
            transition.setTargetState(second)
          self.assertIsInstance(transition, parts.QSignalTransition)
          self.assertIs(transition.sourceState(), first)
          self.assertEqual(bytes(transition.signal()).decode(), text)
          entered = []
          second.entered.connect(lambda: entered.append(1))
          self._run(machine, first, act)
          self.assertEqual(entered, [1])
    machine = parts.QStateMachine()
    state = parts.QState(machine)
    self.assertIsNone(parts.QSignalTransition(button.clicked).sourceState())
    self.assertIsNone(state.addTransition(button.clicked, None))
    for wrong in (lambda: state.addTransition(QPushButton.clicked, state),
                  lambda: parts.QSignalTransition(QPushButton.clicked)):
      with self.assertRaises(TypeError):
        wrong()

  def test_the_event_of_an_object(self) -> None:
    """A transition reads the event an object got, which the machine wraps;
    the use of both ends with the call."""
    parts = self._machine()
    kept = []

    class Pressed(parts.QEventTransition):
      """Goes for a key."""

      def eventTest(self, event: QEvent) -> bool:
        """Reads the key."""
        if not super().eventTest(event):
          return False
        inner = event.event()
        kept.append((event, inner, event.object(), type(inner),
                     inner.text()))
        return True

    line = QLineEdit()
    machine = parts.QStateMachine()
    first, second = parts.QState(machine), parts.QState(machine)
    transition = Pressed(line, QEvent.Type.KeyPress, first)
    transition.setTargetState(second)
    self._run(machine, first,
              lambda: QCoreApplication.sendEvent(line, key('k')))
    self.assertEqual(len(kept), 1)
    event, inner, watched, kind, text = kept[0]
    self.assertIs(watched, line)
    self.assertEqual((kind, text), (QKeyEvent, 'k'))
    for ended in (event.object, inner.text):
      with self.assertRaises(RuntimeError):
        ended()

  def test_a_wrapped_event_of_the_program(self) -> None:
    """The wrapper has a copy, which goes with it: the event of the program
    stays its own, and copies of the wrapper hold copies of their own."""
    parts = self._machine()
    Wrapped = parts.QStateMachine.WrappedEvent
    receiver = QObject()
    mine = Mine(QEvent.Type.User)
    mine.value = 'told'
    wrapper = Wrapped(receiver, mine)
    self.assertIs(wrapper.event(), mine)
    self.assertIs(wrapper.object(), receiver)
    pressed = key('w')
    of = Wrapped(receiver, pressed)
    twins = [Wrapped(of), copy.copy(of), copy.deepcopy(of)]
    addresses = {one.event().uglySide.getAddress() for one in (of, *twins)}
    self.assertEqual(len(addresses), 4)
    del of
    gc.collect()
    self.assertEqual([one.event().text() for one in twins], ['w'] * 3)
    inner = twins[0].event()
    del twins, wrapper
    gc.collect()
    self.assertEqual((pressed.text(), mine.value), ('w', 'told'))
    self.assertEqual(inner.text(), 'w')
    del inner
    gc.collect()
    PostedEvents.settle()
    self.assertEqual(len(PostedEvents.__standing__), 0)
    with self.assertRaises(TypeError):
      Wrapped(receiver, None)
    with self.assertRaises(ValueError):
      Wrapped(receiver, QEvent(QEvent.Type.KeyPress))

  def test_a_wrapper_handed_to_qt(self) -> None:
    """What was read off a wrapper ends as Qt takes the wrapper over."""
    parts = self._machine()
    wrapper = parts.QStateMachine.WrappedEvent(QObject(), key('w'))
    inner = wrapper.event()
    receiver = QObject()
    QCoreApplication.postEvent(receiver, wrapper)
    for ended in (wrapper.event, inner.text):
      with self.assertRaises(RuntimeError):
        ended()
    QCoreApplication.sendPostedEvents(receiver)

  def test_plain_ones_are_refused(self) -> None:
    """Qt reads the sender off the event of a signal."""
    self._machine()
    for name in ('StateMachineSignal', 'StateMachineWrapped'):
      with self.assertRaises(ValueError) as caught:
        QCoreApplication.sendEvent(
            QObject(), QEvent(getattr(QEvent.Type, name)))
      self.assertIn('Make a QStateMachine.', str(caught.exception))

  def test_a_help_event_at_a_place(self) -> None:
    """The refusal costs an event of the right class nothing."""
    from cutienator.QtGui import QHelpEvent
    event = QHelpEvent(QEvent.Type.ToolTip, QPoint(1, 2), QPoint(3, 4))
    QWidget().event(event)
    self.assertEqual(event.globalPos(), QPoint(3, 4))
    self.assertFalse(event.__looks_first__)
