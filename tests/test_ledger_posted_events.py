"""
TestPostedEvents tests the events a program posts, and the 'compressEvent'
a program writes, which is handed the list of those that wait (the ledger's
P190 and his order of 2026-12-14).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import threading
import weakref
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QEvent, QObject, QSize
from cutienator.QtCore import QThread
from cutienator.QtGui import QKeyEvent, QResizeEvent
from cutienator.QtWidgets import QApplication, QGraphicsSceneMouseEvent
from cutienator.QtWidgets import QWidget
from cutienator.cute import EldritchError, PostedEvents
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover
  from typing import Any


class Progress(QEvent):
  """An event of a program, with what it tells."""

  def __init__(self, value: Any) -> None:
    super().__init__(QEvent.Type.User)
    self.value = value


class Wide(QResizeEvent):
  """An event of a program built on one Qt changes as it waits."""

  value = None


class Taker(QObject):
  """Notes each event of the program it is handed."""

  def __init__(self, *args) -> None:
    super().__init__(*args)
    self.got = []
    self.accepts = True

  def event(self, e: QEvent) -> bool:
    """Notes the event."""
    if isinstance(e, Progress):
      self.got.append((e, e.value, e.isAccepted()))
      e.setAccepted(self.accepts)
      return True
    return super().event(e)


class App(QApplication):
  """An application whose 'compressEvent' does what a test sets."""

  ask = None

  def compressEvent(self, event, receiver, postedEvents) -> bool:
    """Asks the test, or Qt."""
    if App.ask is None:
      return super().compressEvent(event, receiver, postedEvents)
    return App.ask(event, receiver, postedEvents)

  def leave(self, event, receiver, postedEvents) -> bool:
    """Qt's own answer."""
    return super().compressEvent(event, receiver, postedEvents)


def merge(event, receiver, postedEvents) -> bool:
  """Has the event that waits tell the newest value."""
  if isinstance(event, Progress):
    for posted in postedEvents:
      if posted.receiver is receiver and isinstance(posted.event, Progress):
        posted.event.value = event.value
        return True
  return QCoreApplication.instance().leave(event, receiver, postedEvents)


class TestPostedEvents(BaseTest):
  """The events a program posts."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or App(sys.argv)

  def setUp(self) -> None:
    """Qt's own 'compressEvent' answers."""
    App.ask = None

  def tearDown(self) -> None:
    """Nothing of a test waits."""
    App.ask = None
    gc.collect()
    QCoreApplication.sendPostedEvents()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  postEvent  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_event_let_go_of(self) -> None:
    """The receiver is handed the very object, though the program held it
    nowhere, and it is let go of once Qt has deleted the copy."""
    taker = Taker()
    held = {'a': [1, 2]}
    event = Progress(held)
    gone = weakref.ref(event)
    QCoreApplication.postEvent(taker, event)
    del event
    gc.collect()
    QCoreApplication.sendPostedEvents(taker)
    self.assertIs(taker.got[0][1], held)
    self.assertIs(taker.got[0][0], gone())
    taker.got.clear()
    gc.collect()
    self.assertIsNone(gone())

  def test_an_event_kept(self) -> None:
    """An event the program keeps is its own after it was delivered, and
    may be posted again, to two objects at once as well."""
    taker, other = Taker(), Taker()
    event = Progress(3)
    for _ in range(2):
      QCoreApplication.postEvent(taker, event)
      QCoreApplication.postEvent(other, event)
      QCoreApplication.sendPostedEvents()
      self.assertIs(event.type(), QEvent.Type.User)
    self.assertEqual([len(taker.got), len(other.got)], [2, 2])
    self.assertIs(event.uglySide.isOwned(), True)

  def test_an_event_posted_on(self) -> None:
    """A function handed an event may post that one to another object."""
    other = Taker()

    class Handing(Taker):
      """Hands each event on."""

      def event(self, e: QEvent) -> bool:
        """Posts it to the other."""
        if e.type() is QEvent.Type.KeyPress or isinstance(e, Progress):
          QCoreApplication.postEvent(other, e)
          return True
        return super().event(e)

    handing = Handing()
    QCoreApplication.postEvent(handing, Progress(5))
    QCoreApplication.sendPostedEvents(handing)
    QCoreApplication.sendPostedEvents(other)
    self.assertEqual(other.got[0][1], 5)

  def test_accepted_goes_both_ways(self) -> None:
    """What the program sets on its event Qt reads off the copy, and the
    other way round."""
    taker = Taker()
    seen = []

    class Watching(QObject):
      """Sees the event before the receiver does."""

      def eventFilter(self, watched: QObject, e: QEvent) -> bool:
        """Leaves it unaccepted."""
        if isinstance(e, Progress):
          e.ignore()
          seen.append(e)
        return False

    watching = Watching()
    taker.installEventFilter(watching)
    event = Progress(1)
    event.accept()
    QCoreApplication.postEvent(taker, event)
    QCoreApplication.sendPostedEvents(taker)
    self.assertIs(seen[0], event)
    self.assertEqual(taker.got, [(event, 1, False)])
    self.assertIs(event.isAccepted(), True)

  def test_what_qt_merges(self) -> None:
    """Qt writes the newest size into the 'Resize' that waits, and the
    window is told that one, for an event of Qt's class and for one of the
    program's."""
    told = []

    class Window(QWidget):
      """Notes its sizes."""

      def resizeEvent(self, e: QResizeEvent) -> None:
        """Notes one."""
        told.append((type(e), e.size().width(), getattr(e, 'value', None)))

    window = Window()
    for cls in (QResizeEvent, Wide):
      told.clear()
      for width in (10, 20, 30):
        event = cls(QSize(width, 5), QSize(1, 1))
        if cls is Wide:
          event.value = width
        QCoreApplication.postEvent(window, event)
      QCoreApplication.sendPostedEvents(window)
      first = 10 if cls is Wide else None
      self.assertEqual(told, [(cls, 30, first)])

  def test_an_event_of_qt(self) -> None:
    """An event of a class of Qt comes as one of that class."""
    seen = []

    class Window(QWidget):
      """Notes the keys."""

      def keyPressEvent(self, e: QKeyEvent) -> None:
        """Notes one."""
        seen.append((type(e), e.text()))

    from cutienator.QtCore import Qt
    window = Window()
    QCoreApplication.postEvent(window, QKeyEvent(
        QEvent.Type.KeyPress, Qt.Key.Key_A.value,
        Qt.KeyboardModifier.NoModifier, 'a'))
    QCoreApplication.sendPostedEvents(window)
    self.assertEqual(seen, [(QKeyEvent, 'a')])

  def test_what_is_refused(self) -> None:
    """None, and an event Qt copies none of: one of a class of the program
    is refused, and the use of one of Qt's class ends as it is posted."""
    taker = Taker()
    with self.assertRaises(TypeError):
      QCoreApplication.postEvent(taker, None)

    class Own(QGraphicsSceneMouseEvent):
      """An event of the scene that holds something."""

    with self.assertRaises(TypeError):
      QCoreApplication.postEvent(taker, Own(QEvent.Type.User))
    event = QGraphicsSceneMouseEvent(QEvent.Type.User)
    QCoreApplication.postEvent(taker, event)
    with self.assertRaises(RuntimeError):
      event.type()
    QCoreApplication.sendPostedEvents(taker)

  def test_a_receiver_that_goes(self) -> None:
    """The events posted to an object go with it."""
    taker = Taker()
    event = Progress(1)
    gone = weakref.ref(event)
    QCoreApplication.postEvent(taker, event)
    QCoreApplication.removePostedEvents(taker)
    del event
    gc.collect()
    self.assertIsNone(gone())
    self.assertEqual(taker.got, [])

  def test_a_state_machine(self) -> None:
    """A transition of the program is handed the very event posted to the
    machine."""
    try:
      from cutienator.QtStateMachine import QAbstractTransition
      from cutienator.QtStateMachine import QState, QStateMachine
    except ImportError:  # pragma: no cover
      self.skipTest('no QtStateMachine here')
    seen = []

    class Own(QAbstractTransition):
      """Notes what it is asked about."""

      def eventTest(self, event: QEvent) -> bool:
        """Notes one."""
        if isinstance(event, Progress):
          seen.append(event.value)
        return False

      def onTransition(self, event: QEvent) -> None:
        """Nothing to do."""

    machine = QStateMachine()
    state = QState(machine)
    transition = Own(state)
    state.addTransition(transition)
    machine.setInitialState(state)
    machine.start()
    for _ in range(5):
      QCoreApplication.processEvents()
    machine.postEvent(Progress(4))
    gc.collect()
    for _ in range(5):
      QCoreApplication.processEvents()
    machine.stop()
    QCoreApplication.processEvents()
    self.assertEqual(seen, [4])
    with self.assertRaises(TypeError):
      machine.postEvent(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  compressEvent  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_newest_value(self) -> None:
    """A program has the event that waits tell the newest value."""
    App.ask = merge
    taker = Taker()
    for value in range(5):
      QCoreApplication.postEvent(taker, Progress(value))
    QCoreApplication.sendPostedEvents(taker)
    self.assertEqual([value for _, value, _ in taker.got], [4])
    PostedEvents.settle()
    self.assertEqual(len(PostedEvents.__standing__), 0)

  def test_reading_the_list(self) -> None:
    """What waits, in the order it will be sent."""
    taker, other = Taker(), Taker()
    kept = []

    def ask(event, receiver, posted) -> bool:
      """Reads all there is."""
      kept.append((posted, [*posted], len(posted), posted.isEmpty()))
      self.assertEqual(posted.at(0).priority, 7)
      self.assertIs(posted[-1].receiver, taker)
      self.assertEqual(len(posted[:2]), 2)
      for wrong in (99, -99):
        with self.assertRaises(IndexError):
          _ = posted[wrong]
      for wrong in (-1, 99):
        with self.assertRaises(IndexError):
          posted.at(wrong)
      return False

    first, second = Progress(1), Progress(2)
    QCoreApplication.postEvent(taker, first)
    QCoreApplication.postEvent(other, second, 7)
    QCoreApplication.postEvent(other, QEvent(QEvent.Type.User))
    App.ask = None
    key = QResizeEvent(QSize(3, 4), QSize(1, 1))
    QCoreApplication.postEvent(taker, key)
    App.ask = ask
    QCoreApplication.postEvent(taker, Progress(3))
    App.ask = None
    posted, entries, count, empty = kept[0]
    self.assertEqual((count, empty), (4, False))
    self.assertIs(entries[0].event, second)
    self.assertIs(entries[0].receiver, other)
    self.assertIs(entries[1].event, first)
    self.assertIs(entries[3].receiver, taker)
    self.assertIsInstance(entries[3].event, QResizeEvent)
    self.assertEqual(entries[3].event.size().width(), 3)
    QCoreApplication.sendPostedEvents()
    self.assertEqual(entries[0].priority, 7)
    self.assertIs(entries[1].event.type(), QEvent.Type.User)
    with self.assertRaises(RuntimeError):
      len(posted)
    with self.assertRaises(EldritchError):
      type(posted)()
    with self.assertRaises(EldritchError):
      type(entries[0])()

  def test_what_a_function_may_do(self) -> None:
    """The function posts events, lets go of a QObject and has Python
    collect, each of which would wait for Qt's lock for ever."""
    App.ask = None
    taker, other = Taker(), Taker()

    def ask(event, receiver, posted) -> bool:
      """Does all that."""
      if receiver is taker:
        QCoreApplication.postEvent(other, Progress('more'))
        thing = QObject()
        thing.myself = thing
        del thing
        gc.collect()
      return False

    App.ask = ask
    for value in range(3):
      QCoreApplication.postEvent(taker, Progress(value))
    App.ask = None
    QCoreApplication.sendPostedEvents()
    self.assertEqual([value for _, value, _ in taker.got], [0, 1, 2])
    self.assertEqual(len(other.got), 2)

  def test_an_event_sent_meanwhile(self) -> None:
    """The function has Qt send what waits, and what it read of the list
    before is still good."""
    taker = Taker()
    values = []

    def ask(event, receiver, posted) -> bool:
      """Sends all, then reads."""
      entries = [one for one in posted if one.receiver is taker]
      QCoreApplication.sendPostedEvents(taker)
      values.append([one.event.value for one in entries])
      values.append(len([one for one in posted if one.receiver is taker]))
      return False

    QCoreApplication.postEvent(taker, Progress(1))
    App.ask = ask
    QCoreApplication.postEvent(taker, Progress(2))
    App.ask = None
    self.assertEqual(values, [[1], 0])
    QCoreApplication.sendPostedEvents(taker)
    self.assertEqual([value for _, value, _ in taker.got], [1, 2])

  def test_what_the_function_raises(self) -> None:
    """What it raises 'postEvent' raises, and the event is sent, also where
    Qt had dropped it: then it is over."""
    taker = Taker()

    def ask(event, receiver, posted) -> bool:
      """Raises."""
      raise KeyError('mine')

    def dropped(event, receiver, posted) -> bool:
      """Raises after Qt dropped the event."""
      self.assertIs(self.app.leave(event, receiver, posted), True)
      with self.assertRaises(ValueError):
        self.app.leave(event, receiver, posted)
      raise KeyError('mine')

    QCoreApplication.postEvent(taker, Progress(1))
    App.ask = ask
    with self.assertRaises(KeyError):
      QCoreApplication.postEvent(taker, Progress(2))
    App.ask = None
    QCoreApplication.sendPostedEvents(taker)
    self.assertEqual([value for _, value, _ in taker.got], [1, 2])
    window = QWidget()
    QCoreApplication.postEvent(window, QEvent(QEvent.Type.LayoutRequest))
    App.ask = dropped
    with self.assertRaises(KeyError):
      QCoreApplication.postEvent(window, QEvent(QEvent.Type.LayoutRequest))
    App.ask = None

  def test_another_event_is_refused(self) -> None:
    """Qt's own is asked about the one event being posted."""
    taker = Taker()

    def ask(event, receiver, posted) -> bool:
      """Asks about another."""
      with self.assertRaises(ValueError):
        self.app.leave(Progress(1), receiver, posted)
      return False

    QCoreApplication.postEvent(taker, Progress(1))
    App.ask = ask
    QCoreApplication.postEvent(taker, Progress(2))

  def test_a_receiver_that_leaves(self) -> None:
    """The function moves the receiver to another thread, which is sent the
    event; or removes it, and the event with it."""
    thread = QThread()
    thread.start()
    taker = Taker()

    def move(event, receiver, posted) -> bool:
      """Moves it."""
      App.ask = None
      receiver.moveToThread(thread)
      return False

    QCoreApplication.postEvent(taker, Progress(1))
    App.ask = move
    QCoreApplication.postEvent(taker, Progress(2))
    for _ in range(200):
      if len(taker.got) == 2:
        break
      QThread.msleep(10)
    thread.quit()
    self.assertIs(thread.wait(5000), True)
    self.assertEqual([value for _, value, _ in taker.got], [1, 2])
    parent = QObject()
    child = Taker(parent)
    event = Progress(3)
    gone = weakref.ref(event)

    def remove(event, receiver, posted) -> bool:
      """Removes it, as Qt removes the child of an object that goes."""
      App.ask = None
      parent.deleteLater()
      QCoreApplication.sendPostedEvents(
          parent, QEvent.Type.DeferredDelete.value)
      return False

    App.ask = None
    QCoreApplication.postEvent(child, Progress(1))
    App.ask = remove
    QCoreApplication.postEvent(child, event)
    del event
    gc.collect()
    self.assertIs(child.uglySide.isGone(), True)
    self.assertIsNone(gone())

  def test_posts_from_other_threads(self) -> None:
    """Three threads post to an object of this one, which sends what waits
    all the while: the last value of each thread arrives, and nothing waits
    for ever."""
    taker = Taker()
    asked = []

    def ask(event, receiver, posted) -> bool:
      """Merges with one of the same thread."""
      if not isinstance(event, Progress):
        return self.app.leave(event, receiver, posted)
      name, value = event.value
      asked.append(threading.get_ident())
      for one in posted:
        if one.receiver is receiver and isinstance(one.event, Progress):
          if one.event.value[0] == name and value < 299:
            one.event.value = event.value
            return True
      return False

    def post(name: str) -> None:
      """Posts three hundred values."""
      for value in range(300):
        QCoreApplication.postEvent(taker, Progress((name, value)))

    App.ask = ask
    threads = [threading.Thread(target=post, args=(name,), daemon=True)
               for name in 'abc']
    for thread in threads:
      thread.start()
    for _ in range(20000):
      QCoreApplication.sendPostedEvents(taker)
      if not any(thread.is_alive() for thread in threads):
        break
    for thread in threads:
      thread.join(20)
      self.assertIs(thread.is_alive(), False)
    App.ask = None
    QCoreApplication.sendPostedEvents(taker)
    last = {}
    for _, (name, value), _ in taker.got:
      last[name] = max(value, last.get(name, -1))
    self.assertEqual(last, {'a': 299, 'b': 299, 'c': 299})
    self.assertGreater(len(asked), 0)
