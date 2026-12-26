"""
TestQWaylandWlShellSurface asks each function of QWaylandWlShellSurface what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QPointF, QSize, QSizeF, Qt
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandOutput, QWaylandSurface
from cutienator.QtWaylandCompositor import QWaylandWlShellSurface

from tests.charon_test import CharonTest


class TestQWaylandWlShellSurface(CharonTest):
  """The functions of QWaylandWlShellSurface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandWlShellSurface()
    self.other = QWaylandWlShellSurface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandWlShellSurface::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaylandWlShellSurface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandWlShellSurface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandWlShellSurface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandWlShellSurface.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandWlShellSurface::interface()
    self.assertIsNotNone(QWaylandWlShellSurface.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandWlShellSurface::interfaceName()
    self.assertAnswer(
        QWaylandWlShellSurface.interfaceName(),
        QByteArray(b'wl_shell_surface'))

  def test_role(self) -> None:
    """What 'role' answers."""
    #  QWaylandSurfaceRole *QWaylandWlShellSurface::role()
    self.assertIsNotNone(QWaylandWlShellSurface.role())

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandWlShellSurface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QWaylandWlShellSurface::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_class_name(self) -> None:
    """What 'className' answers."""
    one, other = self.one, self.other
    #  QString QWaylandWlShellSurface::className() const
    self.assertAnswer(one.className(), '')
    self.assertAnswer(other.className(), '')

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface *QWaylandWlShellSurface::surface() const
    self.assertIsNone(one.surface())
    self.assertIsNone(other.surface())

  def test_shell(self) -> None:
    """What 'shell' answers."""
    one, other = self.one, self.other
    #  QWaylandWlShell *QWaylandWlShellSurface::shell() const
    self.assertIsNone(one.shell())
    self.assertIsNone(other.shell())

  def test_window_type(self) -> None:
    """What 'windowType' answers."""
    one, other = self.one, self.other
    #  Qt::WindowType QWaylandWlShellSurface::windowType() const
    self.assertAnswer(one.windowType(), Qt.WindowType.Window)
    self.assertAnswer(other.windowType(), Qt.WindowType.Window)

  def test_set_default_toplevel(self) -> None:
    """What 'setDefaultToplevel' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::setDefaultToplevel()
    self.assertEmits(one.setDefaultToplevel, (), ())
    self.assertEmits(other.setDefaultToplevel, (), ())

  def test_set_transient(self) -> None:
    """What 'setTransient' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::setTransient(QWaylandSurface
    #      *parentSurface, const QPoint &relativeToParent, bool inactive)
    parentSurface = QWaylandSurface()
    self.assertEmits(
        one.setTransient,
        (parentSurface, QPoint(3, -4), True),
        (parentSurface, QPoint(3, -4), True))
    parentSurface2 = QWaylandSurface()
    self.assertEmits(
        other.setTransient,
        (parentSurface2, QPoint(-7, 5), False),
        (parentSurface2, QPoint(-7, 5), False))

  def test_set_full_screen(self) -> None:
    """What 'setFullScreen' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::setFullScreen(FullScreenMethod method,
    #      uint framerate, QWaylandOutput *output)
    output = QWaylandOutput()
    self.assertEmits(
        one.setFullScreen,
        (QWaylandWlShellSurface.FullScreenMethod.ScaleFullScreen, 2, output),
        (QWaylandWlShellSurface.FullScreenMethod.ScaleFullScreen, 2, output))
    output2 = QWaylandOutput()
    self.assertEmits(
        other.setFullScreen,
        (QWaylandWlShellSurface.FullScreenMethod.FillFullScreen, 3, output2),
        (QWaylandWlShellSurface.FullScreenMethod.FillFullScreen, 3, output2))

  def test_set_maximized(self) -> None:
    """What 'setMaximized' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::setMaximized(QWaylandOutput *output)
    output = QWaylandOutput()
    self.assertEmits(one.setMaximized, (output,), (output,))
    output2 = QWaylandOutput()
    self.assertEmits(other.setMaximized, (output2,), (output2,))

  def test_made(self) -> None:
    """What a new QWaylandWlShellSurface answers."""
    #  QWaylandWlShellSurface::QWaylandWlShellSurface()
    made = QWaylandWlShellSurface()

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::initialize()
    one.initialize()
    other.initialize()

  def test_size_for_resize(self) -> None:
    """What 'sizeForResize' answers."""
    one, other = self.one, self.other
    #  QSize QWaylandWlShellSurface::sizeForResize(const QSizeF &size, const
    #      QPointF &delta, ResizeEdge edges)
    self.assertAnswer(
        one.sizeForResize(
            QSizeF(2.5, 4.0),
            QPointF(1.5, -2.0),
            QWaylandWlShellSurface.ResizeEdge.TopEdge),
        QSize(3, 6))
    self.assertAnswer(
        other.sizeForResize(
            QSizeF(6.25, 1.5),
            QPointF(-0.75, 3.25),
            QWaylandWlShellSurface.ResizeEdge.BottomRightEdge),
        QSize(6, 5))

  def test_send_configure(self) -> None:
    """What 'sendConfigure' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::sendConfigure(const QSize &size,
    #      ResizeEdge edges)
    one.sendConfigure(
        QSize(30, 20), QWaylandWlShellSurface.ResizeEdge.TopEdge)
    other.sendConfigure(
        QSize(7, 45), QWaylandWlShellSurface.ResizeEdge.BottomRightEdge)

  def test_send_popup_done(self) -> None:
    """What 'sendPopupDone' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::sendPopupDone()
    one.sendPopupDone()
    other.sendPopupDone()

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::surfaceChanged()
    self.assertEmits(one.surfaceChanged, (), ())
    self.assertEmits(other.surfaceChanged, (), ())

  def test_shell_changed(self) -> None:
    """What 'shellChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::shellChanged()
    self.assertEmits(one.shellChanged, (), ())
    self.assertEmits(other.shellChanged, (), ())

  def test_title_changed(self) -> None:
    """What 'titleChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::titleChanged()
    self.assertEmits(one.titleChanged, (), ())
    self.assertEmits(other.titleChanged, (), ())

  def test_class_name_changed(self) -> None:
    """What 'classNameChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::classNameChanged()
    self.assertEmits(one.classNameChanged, (), ())
    self.assertEmits(other.classNameChanged, (), ())

  def test_pong(self) -> None:
    """What 'pong' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShellSurface::pong()
    self.assertEmits(one.pong, (), ())
    self.assertEmits(other.pong, (), ())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QWaylandWlShellSurface::data()
    one.data()
    other.data()

class TestQWaylandWlShellSurfaceOfQt(TestQWaylandWlShellSurface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
