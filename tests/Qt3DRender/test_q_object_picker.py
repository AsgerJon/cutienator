"""
TestQObjectPicker asks each function of QObjectPicker what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QObjectPicker, QPickEvent
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQObjectPicker(CharonTest):
  """The functions of QObjectPicker."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QObjectPicker()
    self.other = QObjectPicker()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QObjectPicker::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QObjectPicker.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QObjectPicker.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QObjectPicker.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QObjectPicker.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QObjectPicker::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_hover_enabled(self) -> None:
    """What 'isHoverEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QObjectPicker::isHoverEnabled() const
    self.assertAnswer(one.isHoverEnabled(), False)
    self.assertAnswer(other.isHoverEnabled(), False)

  def test_is_drag_enabled(self) -> None:
    """What 'isDragEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QObjectPicker::isDragEnabled() const
    self.assertAnswer(one.isDragEnabled(), False)
    self.assertAnswer(other.isDragEnabled(), False)

  def test_contains_mouse(self) -> None:
    """What 'containsMouse' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QObjectPicker::containsMouse() const
    self.assertAnswer(one.containsMouse(), False)
    self.assertAnswer(other.containsMouse(), False)

  def test_is_pressed(self) -> None:
    """What 'isPressed' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QObjectPicker::isPressed() const
    self.assertAnswer(one.isPressed(), False)
    self.assertAnswer(other.isPressed(), False)

  def test_priority(self) -> None:
    """What 'priority' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QObjectPicker::priority() const
    self.assertAnswer(one.priority(), 0)
    self.assertAnswer(other.priority(), 0)

  def test_set_hover_enabled(self) -> None:
    """What 'setHoverEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::setHoverEnabled(bool hoverEnabled)
    one.setHoverEnabled(True)
    self.assertAnswer(one.isHoverEnabled(), True)
    other.setHoverEnabled(False)

  def test_set_drag_enabled(self) -> None:
    """What 'setDragEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::setDragEnabled(bool dragEnabled)
    one.setDragEnabled(True)
    self.assertAnswer(one.isDragEnabled(), True)
    other.setDragEnabled(False)

  def test_set_priority(self) -> None:
    """What 'setPriority' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::setPriority(int priority)
    one.setPriority(2)
    self.assertAnswer(one.priority(), 2)
    other.setPriority(3)
    self.assertAnswer(other.priority(), 3)

  def test_made(self) -> None:
    """What a new QObjectPicker answers."""
    #  Qt3DRender::QObjectPicker::QObjectPicker(QNode *parent)
    parent = QNode()
    made = QObjectPicker(parent)
    parent2 = QNode()
    made = QObjectPicker(parent2)
    made = QObjectPicker()

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::pressed(Qt3DRender::QPickEvent *pick)
    pick = QPickEvent()
    self.assertEmits(one.pressed, (pick,), (pick,))
    pick2 = QPickEvent()
    self.assertEmits(other.pressed, (pick2,), (pick2,))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::released(Qt3DRender::QPickEvent *pick)
    pick = QPickEvent()
    self.assertEmits(one.released, (pick,), (pick,))
    pick2 = QPickEvent()
    self.assertEmits(other.released, (pick2,), (pick2,))

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::clicked(Qt3DRender::QPickEvent *pick)
    pick = QPickEvent()
    self.assertEmits(one.clicked, (pick,), (pick,))
    pick2 = QPickEvent()
    self.assertEmits(other.clicked, (pick2,), (pick2,))

  def test_moved(self) -> None:
    """What 'moved' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::moved(Qt3DRender::QPickEvent *pick)
    pick = QPickEvent()
    self.assertEmits(one.moved, (pick,), (pick,))
    pick2 = QPickEvent()
    self.assertEmits(other.moved, (pick2,), (pick2,))

  def test_entered(self) -> None:
    """What 'entered' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::entered()
    self.assertEmits(one.entered, (), ())
    self.assertEmits(other.entered, (), ())

  def test_exited(self) -> None:
    """What 'exited' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::exited()
    self.assertEmits(one.exited, (), ())
    self.assertEmits(other.exited, (), ())

  def test_hover_enabled_changed(self) -> None:
    """What 'hoverEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::hoverEnabledChanged(bool hoverEnabled)
    self.assertEmits(one.hoverEnabledChanged, (True,), (True,))
    self.assertEmits(other.hoverEnabledChanged, (False,), (False,))

  def test_drag_enabled_changed(self) -> None:
    """What 'dragEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::dragEnabledChanged(bool dragEnabled)
    self.assertEmits(one.dragEnabledChanged, (True,), (True,))
    self.assertEmits(other.dragEnabledChanged, (False,), (False,))

  def test_pressed_changed(self) -> None:
    """What 'pressedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::pressedChanged(bool pressed)
    self.assertEmits(one.pressedChanged, (True,), (True,))
    self.assertEmits(other.pressedChanged, (False,), (False,))

  def test_contains_mouse_changed(self) -> None:
    """What 'containsMouseChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::containsMouseChanged(bool
    #      containsMouse)
    self.assertEmits(one.containsMouseChanged, (True,), (True,))
    self.assertEmits(other.containsMouseChanged, (False,), (False,))

  def test_priority_changed(self) -> None:
    """What 'priorityChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QObjectPicker::priorityChanged(int priority)
    self.assertEmits(one.priorityChanged, (2,), (2,))
    self.assertEmits(other.priorityChanged, (3,), (3,))
