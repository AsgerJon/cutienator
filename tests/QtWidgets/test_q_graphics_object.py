"""
TestQGraphicsObject asks each function of QGraphicsObject what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, Qt
from cutienator.QtWidgets import QApplication, QGraphicsObject
from cutienator.QtWidgets import QGraphicsTextItem

from tests.charon_test import CharonTest


class TestQGraphicsObject(CharonTest):
  """The functions of QGraphicsObject."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsTextItem('Hello World')
    self.other = QGraphicsTextItem('abcdefgh')

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsObject::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsObject.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsObject.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsObject.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsObject.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsObject::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_grab_gesture(self) -> None:
    """What 'grabGesture' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::grabGesture(Qt::GestureType type,
    #      Qt::GestureFlags flags)
    one.grabGesture(
        Qt.GestureType.TapGesture,
        Qt.GestureFlags.DontStartGestureOnChildren)
    other.grabGesture(
        Qt.GestureType.CustomGesture,
        Qt.GestureFlags.IgnoredGesturesPropagateToParent)
    one.grabGesture(Qt.GestureType.TapGesture)

  def test_ungrab_gesture(self) -> None:
    """What 'ungrabGesture' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::ungrabGesture(Qt::GestureType type)
    one.ungrabGesture(Qt.GestureType.TapGesture)
    other.ungrabGesture(Qt.GestureType.CustomGesture)

  def test_update_micro_focus(self) -> None:
    """What 'updateMicroFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::updateMicroFocus()
    one.updateMicroFocus()
    other.updateMicroFocus()

  def test_parent_changed(self) -> None:
    """What 'parentChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::parentChanged()
    self.assertEmits(one.parentChanged, (), ())
    self.assertEmits(other.parentChanged, (), ())

  def test_opacity_changed(self) -> None:
    """What 'opacityChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::opacityChanged()
    self.assertEmits(one.opacityChanged, (), ())
    self.assertEmits(other.opacityChanged, (), ())

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::visibleChanged()
    self.assertEmits(one.visibleChanged, (), ())
    self.assertEmits(other.visibleChanged, (), ())

  def test_enabled_changed(self) -> None:
    """What 'enabledChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::enabledChanged()
    self.assertEmits(one.enabledChanged, (), ())
    self.assertEmits(other.enabledChanged, (), ())

  def test_x_changed(self) -> None:
    """What 'xChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::xChanged()
    self.assertEmits(one.xChanged, (), ())
    self.assertEmits(other.xChanged, (), ())

  def test_y_changed(self) -> None:
    """What 'yChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::yChanged()
    self.assertEmits(one.yChanged, (), ())
    self.assertEmits(other.yChanged, (), ())

  def test_z_changed(self) -> None:
    """What 'zChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::zChanged()
    self.assertEmits(one.zChanged, (), ())
    self.assertEmits(other.zChanged, (), ())

  def test_rotation_changed(self) -> None:
    """What 'rotationChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::rotationChanged()
    self.assertEmits(one.rotationChanged, (), ())
    self.assertEmits(other.rotationChanged, (), ())

  def test_scale_changed(self) -> None:
    """What 'scaleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::scaleChanged()
    self.assertEmits(one.scaleChanged, (), ())
    self.assertEmits(other.scaleChanged, (), ())

  def test_children_changed(self) -> None:
    """What 'childrenChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::childrenChanged()
    self.assertEmits(one.childrenChanged, (), ())
    self.assertEmits(other.childrenChanged, (), ())

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::widthChanged()
    self.assertEmits(one.widthChanged, (), ())
    self.assertEmits(other.widthChanged, (), ())

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsObject::heightChanged()
    self.assertEmits(one.heightChanged, (), ())
    self.assertEmits(other.heightChanged, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsObject::event(QEvent *ev)
    ev = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(ev), False)
    ev = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(ev), False)
    ev = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(ev), False)
    ev = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(ev), False)

class TestQGraphicsObjectOfQt(TestQGraphicsObject):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
