"""
TestQWaylandQuickItem asks each function of QWaylandQuickItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, QVariant, Qt
from cutienator.QtGui import QGuiApplication, QHoverEvent, QInputMethodEvent
from cutienator.QtGui import QKeyEvent, QMouseEvent, QTouchEvent, QWheelEvent
from cutienator.QtQuick import QQuickItem
from cutienator.QtWaylandCompositor import QWaylandOutput, QWaylandQuickItem
from cutienator.QtWaylandCompositor import QWaylandSurface, QWaylandView

from tests.charon_test import CharonTest


class TestQWaylandQuickItem(CharonTest):
  """The functions of QWaylandQuickItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQuickItem()
    self.other = QWaylandQuickItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQuickItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandQuickItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandQuickItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandQuickItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQuickItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQuickItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_compositor(self) -> None:
    """What 'compositor' answers."""
    one, other = self.one, self.other
    #  QWaylandCompositor *QWaylandQuickItem::compositor() const
    self.assertIsNone(one.compositor())
    self.assertIsNone(other.compositor())

  def test_view(self) -> None:
    """What 'view' answers."""
    one, other = self.one, self.other
    #  QWaylandView *QWaylandQuickItem::view() const
    self.assertIs(type(one.view()), QWaylandView)
    self.assertIs(type(other.view()), QWaylandView)

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface *QWaylandQuickItem::surface() const
    self.assertIsNone(one.surface())
    self.assertIsNone(other.surface())

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface::Origin QWaylandQuickItem::origin() const
    self.assertAnswer(one.origin(), QWaylandSurface.Origin.OriginTopLeft)
    self.assertAnswer(other.origin(), QWaylandSurface.Origin.OriginTopLeft)

  def test_is_texture_provider(self) -> None:
    """What 'isTextureProvider' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::isTextureProvider() const
    self.assertAnswer(one.isTextureProvider(), False)
    self.assertAnswer(other.isTextureProvider(), False)

  def test_texture_provider(self) -> None:
    """What 'textureProvider' answers."""
    one, other = self.one, self.other
    #  QSGTextureProvider *QWaylandQuickItem::textureProvider() const
    self.assertIsNone(one.textureProvider())
    self.assertIsNone(other.textureProvider())

  def test_is_paint_enabled(self) -> None:
    """What 'isPaintEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::isPaintEnabled() const
    self.assertAnswer(one.isPaintEnabled(), True)
    self.assertAnswer(other.isPaintEnabled(), True)

  def test_touch_events_enabled(self) -> None:
    """What 'touchEventsEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::touchEventsEnabled() const
    self.assertAnswer(one.touchEventsEnabled(), True)
    self.assertAnswer(other.touchEventsEnabled(), True)

  def test_input_events_enabled(self) -> None:
    """What 'inputEventsEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::inputEventsEnabled() const
    self.assertAnswer(one.inputEventsEnabled(), True)
    self.assertAnswer(other.inputEventsEnabled(), True)

  def test_focus_on_click(self) -> None:
    """What 'focusOnClick' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::focusOnClick() const
    self.assertAnswer(one.focusOnClick(), True)
    self.assertAnswer(other.focusOnClick(), True)

  def test_input_region_contains(self) -> None:
    """What 'inputRegionContains' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::inputRegionContains(const QPointF
    #      &localPosition) const
    self.assertAnswer(one.inputRegionContains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.inputRegionContains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.inputRegionContains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.inputRegionContains(QPointF(1.5, -2.0)), False)

  def test_map_to_surface(self) -> None:
    """What 'mapToSurface' answers."""
    one, other = self.one, self.other
    #  QPointF QWaylandQuickItem::mapToSurface(const QPointF &point) const
    self.assertAnswer(
        one.mapToSurface(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToSurface(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))

  def test_map_from_surface(self) -> None:
    """What 'mapFromSurface' answers."""
    one, other = self.one, self.other
    #  QPointF QWaylandQuickItem::mapFromSurface(const QPointF &point) const
    self.assertAnswer(
        one.mapFromSurface(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromSurface(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QWaylandQuickItem::inputMethodQuery(Qt::InputMethodQuery
    #      query) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant(False))
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())
    #  QVariant QWaylandQuickItem::inputMethodQuery(Qt::InputMethodQuery
    #      query, QVariant argument) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled, QVariant(5)),
        QVariant(False))
    self.assertAnswer(
        other.inputMethodQuery(
            Qt.InputMethodQuery.ImQueryAll, QVariant('12')),
        QVariant())

  def test_subsurface_handler(self) -> None:
    """What 'subsurfaceHandler' answers."""
    one, other = self.one, self.other
    #  QObject *QWaylandQuickItem::subsurfaceHandler() const
    self.assertIsNone(one.subsurfaceHandler())
    self.assertIsNone(other.subsurfaceHandler())

  def test_output(self) -> None:
    """What 'output' answers."""
    one, other = self.one, self.other
    #  QWaylandOutput *QWaylandQuickItem::output() const
    self.assertIsNone(one.output())
    self.assertIsNone(other.output())

  def test_is_buffer_locked(self) -> None:
    """What 'isBufferLocked' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::isBufferLocked() const
    self.assertAnswer(one.isBufferLocked(), False)
    self.assertAnswer(other.isBufferLocked(), False)

  def test_allow_discard_front_buffer(self) -> None:
    """What 'allowDiscardFrontBuffer' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickItem::allowDiscardFrontBuffer() const
    self.assertAnswer(one.allowDiscardFrontBuffer(), False)
    self.assertAnswer(other.allowDiscardFrontBuffer(), False)

  def test_set_touch_events_enabled(self) -> None:
    """What 'setTouchEventsEnabled' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setTouchEventsEnabled(bool enabled)
    one.setTouchEventsEnabled(True)
    other.setTouchEventsEnabled(False)
    self.assertAnswer(other.touchEventsEnabled(), False)

  def test_set_input_events_enabled(self) -> None:
    """What 'setInputEventsEnabled' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setInputEventsEnabled(bool enabled)
    one.setInputEventsEnabled(True)
    other.setInputEventsEnabled(False)
    self.assertAnswer(other.inputEventsEnabled(), False)
    self.assertAnswer(other.acceptedMouseButtons(), Qt.MouseButtons.NoButton)
    self.assertAnswer(other.acceptHoverEvents(), False)
    self.assertAnswer(other.acceptTouchEvents(), False)

  def test_set_focus_on_click(self) -> None:
    """What 'setFocusOnClick' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setFocusOnClick(bool focus)
    one.setFocusOnClick(True)
    other.setFocusOnClick(False)
    self.assertAnswer(other.focusOnClick(), False)

  def test_set_subsurface_handler(self) -> None:
    """What 'setSubsurfaceHandler' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setSubsurfaceHandler(QObject *a0)
    a0 = QObject()
    one.setSubsurfaceHandler(a0)
    a02 = QObject()
    other.setSubsurfaceHandler(a02)

  def test_set_output(self) -> None:
    """What 'setOutput' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setOutput(QWaylandOutput *output)
    output = QWaylandOutput()
    one.setOutput(output)
    output2 = QWaylandOutput()
    other.setOutput(output2)

  def test_set_buffer_locked(self) -> None:
    """What 'setBufferLocked' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setBufferLocked(bool locked)
    one.setBufferLocked(True)
    self.assertAnswer(one.isBufferLocked(), True)
    other.setBufferLocked(False)

  def test_set_allow_discard_front_buffer(self) -> None:
    """What 'setAllowDiscardFrontBuffer' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setAllowDiscardFrontBuffer(bool discard)
    one.setAllowDiscardFrontBuffer(True)
    self.assertAnswer(one.allowDiscardFrontBuffer(), True)
    other.setAllowDiscardFrontBuffer(False)

  def test_set_primary(self) -> None:
    """What 'setPrimary' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setPrimary()
    one.setPrimary()
    other.setPrimary()

  def test_set_paint_enabled(self) -> None:
    """What 'setPaintEnabled' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::setPaintEnabled(bool paintEnabled)
    one.setPaintEnabled(True)
    other.setPaintEnabled(False)
    self.assertAnswer(other.isPaintEnabled(), False)

  def test_made(self) -> None:
    """What a new QWaylandQuickItem answers."""
    #  QWaylandQuickItem::QWaylandQuickItem(QQuickItem *parent)
    parent = QQuickItem()
    made = QWaylandQuickItem(parent)
    parent2 = QQuickItem()
    made = QWaylandQuickItem(parent2)
    made = QWaylandQuickItem()

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_hover_enter_event(self) -> None:
    """What 'hoverEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::hoverEnterEvent(QHoverEvent *event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    one.hoverEnterEvent(event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    other.hoverEnterEvent(event)

  def test_hover_move_event(self) -> None:
    """What 'hoverMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::hoverMoveEvent(QHoverEvent *event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    one.hoverMoveEvent(event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    other.hoverMoveEvent(event)

  def test_hover_leave_event(self) -> None:
    """What 'hoverLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::hoverLeaveEvent(QHoverEvent *event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    one.hoverLeaveEvent(event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    other.hoverLeaveEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_touch_event(self) -> None:
    """What 'touchEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::touchEvent(QTouchEvent *event)
    event = QTouchEvent(QEvent.Type.TouchBegin)
    one.touchEvent(event)
    event = QTouchEvent(QEvent.Type.TouchEnd)
    other.touchEvent(event)

  def test_touch_ungrab_event(self) -> None:
    """What 'touchUngrabEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::touchUngrabEvent()
    one.touchUngrabEvent()
    other.touchUngrabEvent()

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::inputMethodEvent(QInputMethodEvent *event)
    event = QInputMethodEvent()
    one.inputMethodEvent(event)
    event = QInputMethodEvent()
    other.inputMethodEvent(event)

  def test_surface_changed_event(self) -> None:
    """What 'surfaceChangedEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::surfaceChangedEvent(QWaylandSurface
    #      *newSurface, QWaylandSurface *oldSurface)
    newSurface = QWaylandSurface()
    oldSurface = QWaylandSurface()
    one.surfaceChangedEvent(newSurface, oldSurface)
    newSurface2 = QWaylandSurface()
    oldSurface2 = QWaylandSurface()
    other.surfaceChangedEvent(newSurface2, oldSurface2)

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::surfaceChanged()
    self.assertEmits(one.surfaceChanged, (), ())
    self.assertEmits(other.surfaceChanged, (), ())

  def test_compositor_changed(self) -> None:
    """What 'compositorChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::compositorChanged()
    self.assertEmits(one.compositorChanged, (), ())
    self.assertEmits(other.compositorChanged, (), ())

  def test_paint_enabled_changed(self) -> None:
    """What 'paintEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::paintEnabledChanged()
    self.assertEmits(one.paintEnabledChanged, (), ())
    self.assertEmits(other.paintEnabledChanged, (), ())

  def test_touch_events_enabled_changed(self) -> None:
    """What 'touchEventsEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::touchEventsEnabledChanged()
    self.assertEmits(one.touchEventsEnabledChanged, (), ())
    self.assertEmits(other.touchEventsEnabledChanged, (), ())

  def test_origin_changed(self) -> None:
    """What 'originChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::originChanged()
    self.assertEmits(one.originChanged, (), ())
    self.assertEmits(other.originChanged, (), ())

  def test_surface_destroyed(self) -> None:
    """What 'surfaceDestroyed' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::surfaceDestroyed()
    self.assertEmits(one.surfaceDestroyed, (), ())
    self.assertEmits(other.surfaceDestroyed, (), ())

  def test_input_events_enabled_changed(self) -> None:
    """What 'inputEventsEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::inputEventsEnabledChanged()
    self.assertEmits(one.inputEventsEnabledChanged, (), ())
    self.assertEmits(other.inputEventsEnabledChanged, (), ())

  def test_focus_on_click_changed(self) -> None:
    """What 'focusOnClickChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::focusOnClickChanged()
    self.assertEmits(one.focusOnClickChanged, (), ())
    self.assertEmits(other.focusOnClickChanged, (), ())

  def test_mouse_move(self) -> None:
    """What 'mouseMove' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::mouseMove(const QPointF &windowPosition)
    self.assertEmits(
        one.mouseMove, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.mouseMove, (QPointF(-0.75, 3.25),), (QPointF(-0.75, 3.25),))

  def test_mouse_release(self) -> None:
    """What 'mouseRelease' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::mouseRelease()
    self.assertEmits(one.mouseRelease, (), ())
    self.assertEmits(other.mouseRelease, (), ())

  def test_subsurface_handler_changed(self) -> None:
    """What 'subsurfaceHandlerChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::subsurfaceHandlerChanged()
    self.assertEmits(one.subsurfaceHandlerChanged, (), ())
    self.assertEmits(other.subsurfaceHandlerChanged, (), ())

  def test_output_changed(self) -> None:
    """What 'outputChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::outputChanged()
    self.assertEmits(one.outputChanged, (), ())
    self.assertEmits(other.outputChanged, (), ())

  def test_buffer_locked_changed(self) -> None:
    """What 'bufferLockedChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::bufferLockedChanged()
    self.assertEmits(one.bufferLockedChanged, (), ())
    self.assertEmits(other.bufferLockedChanged, (), ())

  def test_allow_discard_front_buffer_changed(self) -> None:
    """What 'allowDiscardFrontBufferChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickItem::allowDiscardFrontBufferChanged()
    self.assertEmits(one.allowDiscardFrontBufferChanged, (), ())
    self.assertEmits(other.allowDiscardFrontBufferChanged, (), ())

class TestQWaylandQuickItemOfQt(TestQWaylandQuickItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
