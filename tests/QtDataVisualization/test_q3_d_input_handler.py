"""
TestQ3DInputHandler asks each function of Q3DInputHandler what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, Qt
from cutienator.QtDataVisualization import Q3DInputHandler
from cutienator.QtGui import QGuiApplication, QMouseEvent

from tests.charon_test import CharonTest


class TestQ3DInputHandler(CharonTest):
  """The functions of Q3DInputHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DInputHandler()
    self.other = Q3DInputHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DInputHandler::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DInputHandler.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        Q3DInputHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DInputHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        Q3DInputHandler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DInputHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_rotation_enabled(self) -> None:
    """What 'isRotationEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DInputHandler::isRotationEnabled() const
    self.assertAnswer(one.isRotationEnabled(), True)
    self.assertAnswer(other.isRotationEnabled(), True)

  def test_is_zoom_enabled(self) -> None:
    """What 'isZoomEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DInputHandler::isZoomEnabled() const
    self.assertAnswer(one.isZoomEnabled(), True)
    self.assertAnswer(other.isZoomEnabled(), True)

  def test_is_selection_enabled(self) -> None:
    """What 'isSelectionEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DInputHandler::isSelectionEnabled() const
    self.assertAnswer(one.isSelectionEnabled(), True)
    self.assertAnswer(other.isSelectionEnabled(), True)

  def test_is_zoom_at_target_enabled(self) -> None:
    """What 'isZoomAtTargetEnabled' answers."""
    one, other = self.one, self.other
    #  bool Q3DInputHandler::isZoomAtTargetEnabled() const
    self.assertAnswer(one.isZoomAtTargetEnabled(), True)
    self.assertAnswer(other.isZoomAtTargetEnabled(), True)

  def test_set_rotation_enabled(self) -> None:
    """What 'setRotationEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::setRotationEnabled(bool enable)
    one.setRotationEnabled(True)
    other.setRotationEnabled(False)
    self.assertAnswer(other.isRotationEnabled(), False)

  def test_set_zoom_enabled(self) -> None:
    """What 'setZoomEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::setZoomEnabled(bool enable)
    one.setZoomEnabled(True)
    other.setZoomEnabled(False)
    self.assertAnswer(other.isZoomEnabled(), False)

  def test_set_selection_enabled(self) -> None:
    """What 'setSelectionEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::setSelectionEnabled(bool enable)
    one.setSelectionEnabled(True)
    other.setSelectionEnabled(False)
    self.assertAnswer(other.isSelectionEnabled(), False)

  def test_set_zoom_at_target_enabled(self) -> None:
    """What 'setZoomAtTargetEnabled' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::setZoomAtTargetEnabled(bool enable)
    one.setZoomAtTargetEnabled(True)
    other.setZoomAtTargetEnabled(False)
    self.assertAnswer(other.isZoomAtTargetEnabled(), False)

  def test_made(self) -> None:
    """What a new Q3DInputHandler answers."""
    #  Q3DInputHandler::Q3DInputHandler(QObject *parent)
    parent = QObject()
    made = Q3DInputHandler(parent)
    parent2 = QObject()
    made = Q3DInputHandler(parent2)
    made = Q3DInputHandler()

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::mouseReleaseEvent(QMouseEvent *event, const
    #      QPoint &mousePos)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event, QPoint(3, -4))
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event, QPoint(-7, 5))

  def test_rotation_enabled_changed(self) -> None:
    """What 'rotationEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::rotationEnabledChanged(bool enable)
    self.assertEmits(one.rotationEnabledChanged, (True,), (True,))
    self.assertEmits(other.rotationEnabledChanged, (False,), (False,))

  def test_zoom_enabled_changed(self) -> None:
    """What 'zoomEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::zoomEnabledChanged(bool enable)
    self.assertEmits(one.zoomEnabledChanged, (True,), (True,))
    self.assertEmits(other.zoomEnabledChanged, (False,), (False,))

  def test_selection_enabled_changed(self) -> None:
    """What 'selectionEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::selectionEnabledChanged(bool enable)
    self.assertEmits(one.selectionEnabledChanged, (True,), (True,))
    self.assertEmits(other.selectionEnabledChanged, (False,), (False,))

  def test_zoom_at_target_enabled_changed(self) -> None:
    """What 'zoomAtTargetEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DInputHandler::zoomAtTargetEnabledChanged(bool enable)
    self.assertEmits(one.zoomAtTargetEnabledChanged, (True,), (True,))
    self.assertEmits(other.zoomAtTargetEnabledChanged, (False,), (False,))

class TestQ3DInputHandlerOfQt(TestQ3DInputHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
