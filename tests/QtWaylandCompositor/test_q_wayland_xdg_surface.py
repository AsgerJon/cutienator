"""
TestQWaylandXdgSurface asks each function of QWaylandXdgSurface what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QRect, Qt
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandQuickShellSurfaceItem
from cutienator.QtWaylandCompositor import QWaylandXdgSurface

from tests.charon_test import CharonTest


class TestQWaylandXdgSurface(CharonTest):
  """The functions of QWaylandXdgSurface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandXdgSurface()
    self.other = QWaylandXdgSurface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandXdgSurface::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandXdgSurface.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandXdgSurface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandXdgSurface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandXdgSurface.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandXdgSurface::interface()
    self.assertIsNotNone(QWaylandXdgSurface.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandXdgSurface::interfaceName()
    self.assertAnswer(
        QWaylandXdgSurface.interfaceName(), QByteArray(b'xdg_surface'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandXdgSurface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_window_type(self) -> None:
    """What 'windowType' answers."""
    one, other = self.one, self.other
    #  Qt::WindowType QWaylandXdgSurface::windowType() const
    self.assertAnswer(one.windowType(), Qt.WindowType.Window)
    self.assertAnswer(other.windowType(), Qt.WindowType.Window)

  def test_shell(self) -> None:
    """What 'shell' answers."""
    one, other = self.one, self.other
    #  QWaylandXdgShell *QWaylandXdgSurface::shell() const
    self.assertIsNone(one.shell())
    self.assertIsNone(other.shell())

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface *QWaylandXdgSurface::surface() const
    self.assertIsNone(one.surface())
    self.assertIsNone(other.surface())

  def test_toplevel(self) -> None:
    """What 'toplevel' answers."""
    one, other = self.one, self.other
    #  QWaylandXdgToplevel *QWaylandXdgSurface::toplevel() const
    self.assertIsNone(one.toplevel())
    self.assertIsNone(other.toplevel())

  def test_popup(self) -> None:
    """What 'popup' answers."""
    one, other = self.one, self.other
    #  QWaylandXdgPopup *QWaylandXdgSurface::popup() const
    self.assertIsNone(one.popup())
    self.assertIsNone(other.popup())

  def test_window_geometry(self) -> None:
    """What 'windowGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QWaylandXdgSurface::windowGeometry() const
    self.assertAnswer(one.windowGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.windowGeometry(), QRect(0, 0, 0, 0))

  def test_made(self) -> None:
    """What a new QWaylandXdgSurface answers."""
    #  QWaylandXdgSurface::QWaylandXdgSurface()
    made = QWaylandXdgSurface()

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgSurface::initialize()
    one.initialize()
    other.initialize()

  def test_create_integration(self) -> None:
    """What 'createIntegration' answers."""
    one, other = self.one, self.other
    #  QWaylandQuickShellIntegration *QWaylandXdgSurface::createIntegration(
    #      QWaylandQuickShellSurfaceItem *item)
    item = QWaylandQuickShellSurfaceItem()
    self.assertIsNone(one.createIntegration(item))
    item2 = QWaylandQuickShellSurfaceItem()
    self.assertIsNone(other.createIntegration(item2))

  def test_shell_changed(self) -> None:
    """What 'shellChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgSurface::shellChanged()
    self.assertEmits(one.shellChanged, (), ())
    self.assertEmits(other.shellChanged, (), ())

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgSurface::surfaceChanged()
    self.assertEmits(one.surfaceChanged, (), ())
    self.assertEmits(other.surfaceChanged, (), ())

  def test_toplevel_created(self) -> None:
    """What 'toplevelCreated' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgSurface::toplevelCreated()
    self.assertEmits(one.toplevelCreated, (), ())
    self.assertEmits(other.toplevelCreated, (), ())

  def test_popup_created(self) -> None:
    """What 'popupCreated' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgSurface::popupCreated()
    self.assertEmits(one.popupCreated, (), ())
    self.assertEmits(other.popupCreated, (), ())

  def test_window_geometry_changed(self) -> None:
    """What 'windowGeometryChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgSurface::windowGeometryChanged()
    self.assertEmits(one.windowGeometryChanged, (), ())
    self.assertEmits(other.windowGeometryChanged, (), ())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QWaylandXdgSurface::data()
    one.data()
    other.data()

class TestQWaylandXdgSurfaceOfQt(TestQWaylandXdgSurface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
