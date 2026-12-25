"""
TestQScroller asks each function of QScroller what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, Qt
from cutienator.QtWidgets import QApplication, QScroller

from tests.charon_test import CharonTest


class TestQScroller(CharonTest):
  """The functions of QScroller."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScroller::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScroller.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QScroller.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScroller.tr('Hello World'), 'Hello World')
    self.assertAnswer(QScroller.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_has_scroller(self) -> None:
    """What 'hasScroller' answers."""
    #  bool QScroller::hasScroller(QObject *target)
    target = QObject()
    self.assertAnswer(QScroller.hasScroller(target), False)
    target2 = QObject()
    self.assertAnswer(QScroller.hasScroller(target2), False)
    target3 = QObject()
    self.assertAnswer(QScroller.hasScroller(target3), False)
    target4 = QObject()
    self.assertAnswer(QScroller.hasScroller(target4), False)

  def test_scroller(self) -> None:
    """What 'scroller' answers."""
    #  QScroller *QScroller::scroller(QObject *target)
    target = QObject()
    self.assertIs(type(QScroller.scroller(target)), QScroller)
    target2 = QObject()
    self.assertIs(type(QScroller.scroller(target2)), QScroller)

  def test_grab_gesture(self) -> None:
    """What 'grabGesture' answers."""
    #  Qt::GestureType QScroller::grabGesture(QObject *target,
    #      ScrollerGestureType gestureType)
    target = QObject()
    self.assertAnswer(
        QScroller.grabGesture(
            target, QScroller.ScrollerGestureType.LeftMouseButtonGesture),
        Qt.GestureType(257))
    target2 = QObject()
    self.assertAnswer(
        QScroller.grabGesture(
            target2, QScroller.ScrollerGestureType.MiddleMouseButtonGesture),
        Qt.GestureType(258))
    target3 = QObject()
    self.assertAnswer(QScroller.grabGesture(target3), Qt.GestureType(259))

  def test_grabbed_gesture(self) -> None:
    """What 'grabbedGesture' answers."""
    #  Qt::GestureType QScroller::grabbedGesture(QObject *target)
    target = QObject()
    self.assertAnswer(
        QScroller.grabbedGesture(target), Qt.GestureType.CustomGesture)
    target2 = QObject()
    self.assertAnswer(
        QScroller.grabbedGesture(target2), Qt.GestureType.CustomGesture)

  def test_active_scrollers(self) -> None:
    """What 'activeScrollers' answers."""
    #  QList<QScroller *> QScroller::activeScrollers()
    self.assertEqual(len(QScroller.activeScrollers()), 0)
