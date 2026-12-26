"""
TestQWaylandIviSurface asks each function of QWaylandIviSurface what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandIviSurface

from tests.charon_test import CharonTest


class TestQWaylandIviSurface(CharonTest):
  """The functions of QWaylandIviSurface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandIviSurface()
    self.other = QWaylandIviSurface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandIviSurface::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandIviSurface.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandIviSurface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandIviSurface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandIviSurface.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandIviSurface::interface()
    self.assertIsNotNone(QWaylandIviSurface.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandIviSurface::interfaceName()
    self.assertAnswer(
        QWaylandIviSurface.interfaceName(), QByteArray(b'ivi_surface'))

  def test_role(self) -> None:
    """What 'role' answers."""
    #  QWaylandSurfaceRole *QWaylandIviSurface::role()
    self.assertIsNotNone(QWaylandIviSurface.role())

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandIviSurface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface *QWaylandIviSurface::surface() const
    self.assertIsNone(one.surface())
    self.assertIsNone(other.surface())

  def test_ivi_id(self) -> None:
    """What 'iviId' answers."""
    one, other = self.one, self.other
    #  uint QWaylandIviSurface::iviId() const
    self.assertAnswer(one.iviId(), 4294967295)
    self.assertAnswer(other.iviId(), 4294967295)

  def test_made(self) -> None:
    """What a new QWaylandIviSurface answers."""
    #  QWaylandIviSurface::QWaylandIviSurface()
    made = QWaylandIviSurface()

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandIviSurface::initialize()
    one.initialize()
    other.initialize()

  def test_send_configure(self) -> None:
    """What 'sendConfigure' answers."""
    one, other = self.one, self.other
    #  void QWaylandIviSurface::sendConfigure(const QSize &size)
    one.sendConfigure(QSize(30, 20))
    other.sendConfigure(QSize(7, 45))

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandIviSurface::surfaceChanged()
    self.assertEmits(one.surfaceChanged, (), ())
    self.assertEmits(other.surfaceChanged, (), ())

  def test_ivi_id_changed(self) -> None:
    """What 'iviIdChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandIviSurface::iviIdChanged()
    self.assertEmits(one.iviIdChanged, (), ())
    self.assertEmits(other.iviIdChanged, (), ())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QWaylandIviSurface::data()
    one.data()
    other.data()

class TestQWaylandIviSurfaceOfQt(TestQWaylandIviSurface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
