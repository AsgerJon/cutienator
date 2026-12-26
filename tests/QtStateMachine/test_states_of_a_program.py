"""
TestStatesOfAProgram runs a state machine whose states and transitions are of
classes of the program: each hears when it is entered, left or asked, and
hands on what Qt has of its own. By hand: Charon starts no machine.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.cute import Signal
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtStateMachine' not in Rituals.getInstalledParts():
  raise SkipTest('QtStateMachine is not installed here')

from cutienator.QtStateMachine import QAbstractState, QAbstractTransition
from cutienator.QtStateMachine import QSignalTransition, QState
from cutienator.QtStateMachine import QStateMachine

NOTES = []  # type: List[Any]
GO = QEvent.Type(QEvent.registerEventType())


class Teller(QObject):
  """Says a number and a word."""

  said = Signal(int, str)


class Place(QAbstractState):
  """A state that has no states inside of it."""

  def onEntry(self, event: Any) -> None:
    """The machine comes here."""
    NOTES.append(('in', self.objectName(), event.type()))

  def onExit(self, event: Any) -> None:
    """The machine goes on."""
    NOTES.append(('out', self.objectName(), event.type()))

  def event(self, event: QEvent) -> bool:
    """What any object hears."""
    given = super().event(event)
    if event.type() == GO:
      NOTES.append(('heard', self.objectName(), given))
    return given


class Room(QState):
  """A state of Qt's, which hands on what it hears."""

  def onEntry(self, event: Any) -> None:
    """The machine comes here."""
    NOTES.append(('in', self.objectName(), event.type()))
    super().onEntry(event)

  def onExit(self, event: Any) -> None:
    """The machine goes on."""
    NOTES.append(('out', self.objectName(), event.type()))
    super().onExit(event)


class Door(QAbstractTransition):
  """Opens by one type of event."""

  def eventTest(self, event: QEvent) -> bool:
    """Is it that?"""
    return event.type() == GO

  def onTransition(self, event: Any) -> None:
    """Somebody goes through."""
    NOTES.append(('through', self.objectName(), event.type()))

  def event(self, event: QEvent) -> bool:
    """What any object hears."""
    given = super().event(event)
    if event.type() == GO:
      NOTES.append(('heard', self.objectName(), given))
    return given


class Told(QSignalTransition):
  """Opens by a signal, when it says what is wanted."""

  def eventTest(self, event: QEvent) -> bool:
    """Looks at what the signal said."""
    if not super().eventTest(event):
      return False
    method = event.sender().metaObject().method(event.signalIndex())
    NOTES.append((
        'asked', event.sender().objectName(), bytes(method.name()),
        [each.value() for each in event.arguments()]))
    again = QStateMachine.SignalEvent(event)
    self.same = (again.sender() is event.sender(),
                 again.signalIndex() == event.signalIndex(),
                 [each.value() for each in again.arguments()])
    return event.arguments()[0].value() == 7


class TestStatesOfAProgram(KeptTest):
  """QAbstractState, QAbstractTransition and QStateMachine.SignalEvent."""

  @classmethod
  def setUpClass(cls) -> None:
    """A machine goes on by the events of the application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """A machine with a room, and a place behind the door."""
    super().setUp()
    del NOTES[:]
    self.machine = QStateMachine()
    self.room, self.place = Room(self.machine), Place(self.machine)
    self.room.setObjectName('room')
    self.place.setObjectName('place')
    self.machine.setInitialState(self.room)

  def begin(self) -> None:
    """Starts it, and waits until it is in the room."""
    self.machine.start()
    self.until(lambda: self.room.active())
    self.assertEqual([each[:2] for each in NOTES], [('in', 'room')])
    del NOTES[:]

  def test_through_a_door(self) -> None:
    """An event that is none for the door changes nothing."""
    door = Door()
    door.setObjectName('door')
    door.setTargetState(self.place)
    self.room.addTransition(door)
    self.assertIs(door.sourceState(), self.room)
    self.assertIs(self.place.machine(), self.machine)
    self.assertEqual(self.place.parentState(), self.machine)
    self.begin()
    told = []  # type: List[Any]
    self.place.entered.connect(lambda: told.append('entered'))
    self.room.exited.connect(lambda: told.append('exited'))
    self.machine.postEvent(QEvent(QEvent.Type.User))
    self.app.processEvents()
    self.assertEqual((NOTES, self.room.active()), ([], True))
    self.machine.postEvent(QEvent(GO))
    self.until(lambda: self.place.active())
    #  Out of the one, through the door, into the other.
    self.assertEqual(NOTES, [
        ('out', 'room', GO), ('through', 'door', GO), ('in', 'place', GO)])
    self.assertEqual(sorted(told), ['entered', 'exited'])
    self.assertFalse(self.room.active())
    self.machine.stop()
    self.until(lambda: not self.machine.isRunning())

  def test_by_a_signal(self) -> None:
    """A transition reads what the signal said, and may refuse it."""
    teller = Teller()
    teller.setObjectName('teller')
    way = Told(teller.said)
    way.setTargetState(self.place)
    self.room.addTransition(way)
    self.begin()
    teller.said.emit(3, 'no')
    self.app.processEvents()
    self.assertEqual(NOTES, [('asked', 'teller', b'said', [3, 'no'])])
    self.assertEqual(way.same, (True, True, [3, 'no']))
    self.assertTrue(self.room.active())
    del NOTES[:]
    teller.said.emit(7, 'yes')
    self.until(lambda: self.place.active())
    self.assertEqual(NOTES[0], ('asked', 'teller', b'said', [7, 'yes']))
    self.assertEqual([each[:2] for each in NOTES[1:]], [
        ('out', 'room'), ('in', 'place')])
    self.machine.stop()

  def test_signal_event_by_hand(self) -> None:
    """One a program makes."""
    one = QObject()
    event = QStateMachine.SignalEvent(one, 2, [5, 'six'])
    self.assertEqual(event.type(), QEvent.Type.StateMachineSignal)
    self.assertIs(event.sender(), one)
    self.assertEqual(event.signalIndex(), 2)
    self.assertEqual(
        [each.value() for each in event.arguments()], [5, 'six'])

  def test_hears_as_any_object(self) -> None:
    """What is sent to a state or a transition itself is no matter of the
    machine: Qt takes an event of a program's own as heard."""
    door = Door(self.room)
    door.setObjectName('door')
    for one in (self.place, door):
      self.assertTrue(QCoreApplication.sendEvent(one, QEvent(GO)))
    self.assertEqual(
        NOTES, [('heard', 'place', True), ('heard', 'door', True)])
