"""
TestQWaylandSeat asks each function of QWaylandSeat what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QKeyEvent, QTouchEvent
from cutienator.QtWaylandCompositor import QWaylandCompositor, QWaylandDrag
from cutienator.QtWaylandCompositor import QWaylandKeymap, QWaylandSeat
from cutienator.QtWaylandCompositor import QWaylandSurface, QWaylandView

from tests.charon_test import CharonTest


class TestQWaylandSeat(CharonTest):
  """The functions of QWaylandSeat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWaylandCompositor()
    otherHolder = self.otherHolder = QWaylandCompositor()
    self.one = oneHolder.createSeat()
    self.other = otherHolder.createSeat()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandSeat::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandSeat.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWaylandSeat.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandSeat.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandSeat.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandSeat::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_initialized(self) -> None:
    """What 'isInitialized' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSeat::isInitialized() const
    self.assertAnswer(one.isInitialized(), False)
    self.assertAnswer(other.isInitialized(), False)

  def test_pointer(self) -> None:
    """What 'pointer' answers."""
    one, other = self.one, self.other
    #  QWaylandPointer *QWaylandSeat::pointer() const
    self.assertIsNone(one.pointer())
    self.assertIsNone(other.pointer())

  def test_mouse_focus(self) -> None:
    """What 'mouseFocus' answers."""
    one, other = self.one, self.other
    #  QWaylandView *QWaylandSeat::mouseFocus() const
    self.assertIsNone(one.mouseFocus())
    self.assertIsNone(other.mouseFocus())

  def test_keyboard(self) -> None:
    """What 'keyboard' answers."""
    one, other = self.one, self.other
    #  QWaylandKeyboard *QWaylandSeat::keyboard() const
    self.assertIsNone(one.keyboard())
    self.assertIsNone(other.keyboard())

  def test_keyboard_focus(self) -> None:
    """What 'keyboardFocus' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface *QWaylandSeat::keyboardFocus() const
    self.assertIsNone(one.keyboardFocus())
    self.assertIsNone(other.keyboardFocus())

  def test_touch(self) -> None:
    """What 'touch' answers."""
    one, other = self.one, self.other
    #  QWaylandTouch *QWaylandSeat::touch() const
    self.assertIsNone(one.touch())
    self.assertIsNone(other.touch())

  def test_compositor(self) -> None:
    """What 'compositor' answers."""
    one, other = self.one, self.other
    #  QWaylandCompositor *QWaylandSeat::compositor() const
    self.assertIs(type(one.compositor()), QWaylandCompositor)
    self.assertIs(type(other.compositor()), QWaylandCompositor)

  def test_drag(self) -> None:
    """What 'drag' answers."""
    one, other = self.one, self.other
    #  QWaylandDrag *QWaylandSeat::drag() const
    self.assertIs(type(one.drag()), QWaylandDrag)
    self.assertIs(type(other.drag()), QWaylandDrag)

  def test_capabilities(self) -> None:
    """What 'capabilities' answers."""
    one, other = self.one, self.other
    #  QWaylandSeat::CapabilityFlags QWaylandSeat::capabilities() const
    self.assertAnswer(
        one.capabilities(), QWaylandSeat.CapabilityFlags.DefaultCapabilities)
    self.assertAnswer(
        other.capabilities(),
        QWaylandSeat.CapabilityFlags.DefaultCapabilities)

  def test_set_mouse_focus(self) -> None:
    """What 'setMouseFocus' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::setMouseFocus(QWaylandView *view)
    view = QWaylandView()
    one.setMouseFocus(view)
    view2 = QWaylandView()
    other.setMouseFocus(view2)

  def test_set_keyboard_focus(self) -> None:
    """What 'setKeyboardFocus' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSeat::setKeyboardFocus(QWaylandSurface *surface)
    surface = QWaylandSurface()
    self.assertAnswer(one.setKeyboardFocus(surface), True)
    surface2 = QWaylandSurface()
    self.assertAnswer(other.setKeyboardFocus(surface2), True)
    surface3 = QWaylandSurface()
    self.assertAnswer(one.setKeyboardFocus(surface3), True)
    surface4 = QWaylandSurface()
    self.assertAnswer(other.setKeyboardFocus(surface4), True)

  def test_made(self) -> None:
    """What a new QWaylandSeat answers."""
    #  QWaylandSeat::QWaylandSeat(QWaylandCompositor *compositor,
    #      CapabilityFlags capabilityFlags)
    compositor3 = QWaylandCompositor()
    made = QWaylandSeat(compositor3, QWaylandSeat.CapabilityFlags.Pointer)
    self.assertAnswer(
        made.capabilities(), QWaylandSeat.CapabilityFlags.Pointer)
    compositor4 = QWaylandCompositor()
    made = QWaylandSeat(
        compositor4, QWaylandSeat.CapabilityFlags.DefaultCapabilities)
    compositor5 = QWaylandCompositor()
    made = QWaylandSeat(compositor5)

  def test_send_full_key_event(self) -> None:
    """What 'sendFullKeyEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::sendFullKeyEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.sendFullKeyEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.sendFullKeyEvent(event)

  def test_send_key_event(self) -> None:
    """What 'sendKeyEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::sendKeyEvent(int qtKey, bool pressed)
    one.sendKeyEvent(2, True)
    other.sendKeyEvent(3, False)

  def test_send_unicode_key_press_event(self) -> None:
    """What 'sendUnicodeKeyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::sendUnicodeKeyPressEvent(uint unicode)
    one.sendUnicodeKeyPressEvent(2)
    other.sendUnicodeKeyPressEvent(3)

  def test_send_unicode_key_release_event(self) -> None:
    """What 'sendUnicodeKeyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::sendUnicodeKeyReleaseEvent(uint unicode)
    one.sendUnicodeKeyReleaseEvent(2)
    other.sendUnicodeKeyReleaseEvent(3)

  def test_send_touch_point_event(self) -> None:
    """What 'sendTouchPointEvent' answers."""
    one, other = self.one, self.other
    #  uint QWaylandSeat::sendTouchPointEvent(QWaylandSurface *surface, int
    #      id, const QPointF &point, Qt::TouchPointState state)
    surface = QWaylandSurface()
    self.assertAnswer(
        one.sendTouchPointEvent(
            surface,
            2,
            QPointF(1.5, -2.0),
            Qt.TouchPointState.TouchPointPressed),
        0)
    surface2 = QWaylandSurface()
    self.assertAnswer(
        other.sendTouchPointEvent(
            surface2,
            3,
            QPointF(-0.75, 3.25),
            Qt.TouchPointState.TouchPointReleased),
        0)

  def test_send_touch_point_pressed(self) -> None:
    """What 'sendTouchPointPressed' answers."""
    one, other = self.one, self.other
    #  uint QWaylandSeat::sendTouchPointPressed(QWaylandSurface *surface, int
    #      id, const QPointF &position)
    surface = QWaylandSurface()
    self.assertAnswer(
        one.sendTouchPointPressed(surface, 2, QPointF(1.5, -2.0)), 0)
    surface2 = QWaylandSurface()
    self.assertAnswer(
        other.sendTouchPointPressed(surface2, 3, QPointF(-0.75, 3.25)), 0)

  def test_send_touch_point_released(self) -> None:
    """What 'sendTouchPointReleased' answers."""
    one, other = self.one, self.other
    #  uint QWaylandSeat::sendTouchPointReleased(QWaylandSurface *surface,
    #      int id, const QPointF &position)
    surface = QWaylandSurface()
    self.assertAnswer(
        one.sendTouchPointReleased(surface, 2, QPointF(1.5, -2.0)), 0)
    surface2 = QWaylandSurface()
    self.assertAnswer(
        other.sendTouchPointReleased(surface2, 3, QPointF(-0.75, 3.25)), 0)

  def test_send_touch_point_moved(self) -> None:
    """What 'sendTouchPointMoved' answers."""
    one, other = self.one, self.other
    #  uint QWaylandSeat::sendTouchPointMoved(QWaylandSurface *surface, int
    #      id, const QPointF &position)
    surface = QWaylandSurface()
    self.assertAnswer(
        one.sendTouchPointMoved(surface, 2, QPointF(1.5, -2.0)), 0)
    surface2 = QWaylandSurface()
    self.assertAnswer(
        other.sendTouchPointMoved(surface2, 3, QPointF(-0.75, 3.25)), 0)

  def test_send_full_touch_event(self) -> None:
    """What 'sendFullTouchEvent' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::sendFullTouchEvent(QWaylandSurface *surface,
    #      QTouchEvent *event)
    surface = QWaylandSurface()
    event = QTouchEvent(QEvent.Type.TouchBegin)
    one.sendFullTouchEvent(surface, event)
    surface2 = QWaylandSurface()
    event = QTouchEvent(QEvent.Type.TouchEnd)
    other.sendFullTouchEvent(surface2, event)

  def test_keymap(self) -> None:
    """What 'keymap' answers."""
    one, other = self.one, self.other
    #  QWaylandKeymap *QWaylandSeat::keymap()
    self.assertIs(type(one.keymap()), QWaylandKeymap)
    self.assertIs(type(other.keymap()), QWaylandKeymap)

  def test_mouse_focus_changed(self) -> None:
    """What 'mouseFocusChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::mouseFocusChanged(QWaylandView *newFocus,
    #      QWaylandView *oldFocus)
    newFocus = QWaylandView()
    oldFocus = QWaylandView()
    self.assertEmits(
        one.mouseFocusChanged, (newFocus, oldFocus), (newFocus, oldFocus))
    newFocus2 = QWaylandView()
    oldFocus2 = QWaylandView()
    self.assertEmits(
        other.mouseFocusChanged,
        (newFocus2, oldFocus2),
        (newFocus2, oldFocus2))

  def test_keyboard_focus_changed(self) -> None:
    """What 'keyboardFocusChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::keyboardFocusChanged(QWaylandSurface *newFocus,
    #      QWaylandSurface *oldFocus)
    newFocus = QWaylandSurface()
    oldFocus = QWaylandSurface()
    self.assertEmits(
        one.keyboardFocusChanged, (newFocus, oldFocus), (newFocus, oldFocus))
    newFocus2 = QWaylandSurface()
    oldFocus2 = QWaylandSurface()
    self.assertEmits(
        other.keyboardFocusChanged,
        (newFocus2, oldFocus2),
        (newFocus2, oldFocus2))

  def test_cursor_surface_request(self) -> None:
    """What 'cursorSurfaceRequest' answers."""
    one, other = self.one, self.other
    #  void QWaylandSeat::cursorSurfaceRequest(QWaylandSurface *surface, int
    #      hotspotX, int hotspotY)
    surface = QWaylandSurface()
    self.assertEmits(
        one.cursorSurfaceRequest, (surface, 2, 3), (surface, 2, 3))
    surface2 = QWaylandSurface()
    self.assertEmits(
        other.cursorSurfaceRequest, (surface2, 3, 5), (surface2, 3, 5))
