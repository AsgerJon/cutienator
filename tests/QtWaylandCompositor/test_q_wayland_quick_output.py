"""
TestQWaylandQuickOutput asks each function of QWaylandQuickOutput what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtGui import QGuiApplication, QWindow
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandQuickOutput

from tests.charon_test import CharonTest


class TestQWaylandQuickOutput(CharonTest):
  """The functions of QWaylandQuickOutput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQuickOutput()
    self.other = QWaylandQuickOutput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQuickOutput::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandQuickOutput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandQuickOutput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandQuickOutput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQuickOutput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQuickOutput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_automatic_frame_callback(self) -> None:
    """What 'automaticFrameCallback' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickOutput::automaticFrameCallback() const
    self.assertAnswer(one.automaticFrameCallback(), True)
    self.assertAnswer(other.automaticFrameCallback(), True)

  def test_set_automatic_frame_callback(self) -> None:
    """What 'setAutomaticFrameCallback' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickOutput::setAutomaticFrameCallback(bool automatic)
    one.setAutomaticFrameCallback(True)
    other.setAutomaticFrameCallback(False)
    self.assertAnswer(other.automaticFrameCallback(), False)

  def test_made(self) -> None:
    """What a new QWaylandQuickOutput answers."""
    #  QWaylandQuickOutput::QWaylandQuickOutput()
    made = QWaylandQuickOutput()
    #  QWaylandQuickOutput::QWaylandQuickOutput(QWaylandCompositor
    #      *compositor, QWindow *window)
    compositor3 = QWaylandCompositor()
    window3 = QWindow()
    made = QWaylandQuickOutput(compositor3, window3)
    compositor4 = QWaylandCompositor()
    window4 = QWindow()
    made = QWaylandQuickOutput(compositor4, window4)

  def test_pick_clickable_item(self) -> None:
    """What 'pickClickableItem' answers."""
    one, other = self.one, self.other
    #  QQuickItem *QWaylandQuickOutput::pickClickableItem(const QPointF
    #      &position)
    self.assertIsNone(one.pickClickableItem(QPointF(1.5, -2.0)))
    self.assertIsNone(other.pickClickableItem(QPointF(-0.75, 3.25)))

  def test_update_started(self) -> None:
    """What 'updateStarted' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickOutput::updateStarted()
    one.updateStarted()
    other.updateStarted()

  def test_automatic_frame_callback_changed(self) -> None:
    """What 'automaticFrameCallbackChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickOutput::automaticFrameCallbackChanged()
    self.assertEmits(one.automaticFrameCallbackChanged, (), ())
    self.assertEmits(other.automaticFrameCallbackChanged, (), ())

  def test_class_begin(self) -> None:
    """What 'classBegin' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickOutput::classBegin()
    one.classBegin()
    other.classBegin()

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickOutput::componentComplete()
    one.componentComplete()
    other.componentComplete()

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QWaylandQuickOutput::data()
    one.data()
    other.data()

class TestQWaylandQuickOutputOfQt(TestQWaylandQuickOutput):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
