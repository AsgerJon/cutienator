"""
TestTouched has fingers touch a window: a QTouchEventSequence of QtGui says
where each finger is, and the window is told of it. By hand, as what a touch
does is seen at the window that is touched.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect
from cutienator.QtGui import QEventPoint, QGuiApplication
from cutienator.QtGui import QPointingDevice, QTest, QTouchEvent, QWindow

from tests.kept_test import KeptTest

Kind, State = QEvent.Type, QEventPoint.State


class Touched(QWindow):
  """A window that notes how it is touched."""

  def __init__(self, isTaken: bool = True) -> None:
    """Notes nothing yet."""
    super().__init__()
    self.isTaken, self.noted = isTaken, []

  def touchEvent(self, event: QTouchEvent) -> None:
    """Notes the event and its fingers, and takes it, or not."""
    self.noted.append((event.type(), [
        (point.id(), point.state(), point.position(), point.globalPosition())
        for point in event.points()]))
    event.setAccepted(self.isTaken)


class Counting(QTest.QTouchEventSequence):
  """A sequence of a program, which notes that it is sent."""

  sent = 0

  def commit(self, processEvents: bool = True) -> bool:
    """Counts it, and hands it on."""
    self.sent += 1
    return super().commit(processEvents)


class TestTouched(KeptTest):
  """Fingers on a window."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the program, and finds what is to be touched: Qt takes touches
    from a device it knows alone, and the mouse is one."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    cls.device = QPointingDevice.primaryPointingDevice()

  def window(self, isTaken: bool = True) -> Touched:
    """Gives a window that is shown."""
    one = Touched(isTaken)
    self.addCleanup(one.destroy)
    one.setGeometry(QRect(100, 80, 200, 150))
    one.show()
    self.until(one.isExposed)
    return one

  def fingers(self, one: Touched, *wanted: Any) -> List[Any]:
    """Gives the fingers as the window is to be told of them: each its
    number, what it does and where it is."""
    return [(number, state, QPointF(*place),
             one.mapToGlobal(QPointF(*place)))
            for number, state, place in wanted]

  def test_two_fingers(self) -> None:
    """Has two fingers press, move, rest and go."""
    one = self.window()
    touch = QTest.QTouchEventSequence(one, self.device, False)
    self.assertIs(touch.press(3, QPoint(10, 20)), touch)
    self.assertIs(touch.press(5, QPoint(70, 90), one), touch)
    self.assertEqual(one.noted, [])
    self.assertTrue(touch.commit())
    self.assertEqual(one.noted, [(Kind.TouchBegin, self.fingers(
        one, (3, State.Pressed, (10, 20)), (5, State.Pressed, (70, 90))))])
    del one.noted[:]
    self.assertIs(touch.move(3, QPoint(12, 25)), touch)
    touch.stationary(5)
    self.assertTrue(touch.commit(False))
    self.assertEqual(one.noted, [(Kind.TouchUpdate, self.fingers(
        one, (3, State.Updated, (12, 25)),
        (5, State.Stationary, (70, 90))))])
    del one.noted[:]
    #  One goes, and the other one after it.
    self.assertIs(touch.release(3, QPoint(13, 26)), touch)
    touch.stationary(5)
    touch.commit()
    touch.release(5, QPoint(71, 91), one).commit()
    self.assertEqual(one.noted, [
        (Kind.TouchUpdate, self.fingers(
            one, (3, State.Released, (13, 26)),
            (5, State.Stationary, (70, 90)))),
        (Kind.TouchEnd, self.fingers(one, (5, State.Released, (71, 91))))])
    #  With no finger there is nothing to send.
    self.assertIs(touch.commit(), False)
    self.assertEqual(len(one.noted), 2)

  def test_taken_back(self) -> None:
    """Has the touch taken back, as where a hand is laid on the screen."""
    one = self.window()
    touch = QTest.QTouchEventSequence(one, self.device, False)
    touch.press(1, QPoint(30, 40)).commit()
    self.assertEqual([kind for kind, _ in one.noted], [Kind.TouchBegin])
    self.assertTrue(touch.cancel())
    self.assertEqual([kind for kind, _ in one.noted],
                     [Kind.TouchBegin, Kind.TouchCancel])
    #  With no window nobody is told.
    self.assertIs(QTest.QTouchEventSequence(
        None, self.device, False).cancel(False), False)
    self.assertEqual(len(one.noted), 2)

  def test_where_on_the_screen(self) -> None:
    """Reckons where on the screen a place in a window is."""
    one, other = self.window(), QWindow()
    self.addCleanup(other.destroy)
    other.setGeometry(QRect(400, 300, 50, 50))
    touch = QTest.QTouchEventSequence(one, self.device, False)
    place = QPoint(7, 9)
    self.assertEqual(
        touch.mapToScreen(None, place), one.mapToGlobal(QPointF(place)))
    self.assertEqual(
        touch.mapToScreen(other, place), other.mapToGlobal(QPointF(place)))
    self.assertNotEqual(
        touch.mapToScreen(other, place), touch.mapToScreen(None, place))
    alone = QTest.QTouchEventSequence(None, self.device, False)
    self.assertEqual(alone.mapToScreen(None, place), QPointF(7, 9))
    #  A finger is put there by a window of its own as well.
    touch.press(2, place, other)
    self.assertEqual(touch.point(2).globalPosition(),
                     other.mapToGlobal(QPointF(place)))

  def test_a_finger_of_before(self) -> None:
    """Finds a finger as it was last sent, and makes one that was not."""
    one = self.window()
    touch = QTest.QTouchEventSequence(one, self.device, False)
    touch.press(4, QPoint(31, 41)).commit()
    self.assertEqual(len(touch.points), 0)
    before = touch.pointOrPreviousPoint(4)
    self.assertEqual(
        (before.id(), before.state(), before.globalPosition()),
        (4, State.Pressed, one.mapToGlobal(QPointF(31, 41))))
    other = touch.pointOrPreviousPoint(6)
    self.assertEqual((other.id(), other.state(), other.globalPosition()),
                     (6, State.Unknown, QPointF()))
    self.assertEqual(len(touch.points), 2)

  def test_a_copy(self) -> None:
    """Copies a sequence: it has the fingers there are, and hears of no more
    of them."""
    one = self.window()
    touch = QTest.QTouchEventSequence(one, self.device, False)
    touch.press(8, QPoint(51, 61))
    copied = QTest.QTouchEventSequence(touch)
    self.assertNotEqual(
        copied.uglySide.getAddress(), touch.uglySide.getAddress())
    self.assertIs(copied.targetWindow, one)
    self.assertIs(copied.device, self.device)
    self.assertFalse(copied.commitWhenDestroyed)
    touch.press(9, QPoint(1, 2))
    self.assertEqual((len(copied.points), len(touch.points)), (1, 2))
    self.assertTrue(copied.commit())
    self.assertEqual(one.noted, [(Kind.TouchBegin, self.fingers(
        one, (8, State.Pressed, (51, 61))))])
    self.assertEqual((len(copied.points), len(touch.points)), (0, 2))

  def test_a_sequence_of_a_program(self) -> None:
    """Has a class of a program send the fingers, and Qt do it."""
    one = self.window()
    touch = Counting(one, self.device, False)
    touch.press(1, QPoint(5, 6))
    self.assertTrue(touch.commit())
    self.assertEqual((touch.sent, len(one.noted)), (1, 1))
    self.assertIs(touch.commit(False), False)
    self.assertEqual((touch.sent, len(one.noted)), (2, 1))
