"""
TestQWaylandShellSurface asks each function of QWaylandShellSurface what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandIviSurface
from cutienator.QtWaylandCompositor import QWaylandShellSurface

from tests.charon_test import CharonTest


class TestQWaylandShellSurface(CharonTest):
  """The functions of QWaylandShellSurface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandIviSurface()
    self.other = QWaylandIviSurface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandShellSurface::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandShellSurface.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandShellSurface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandShellSurface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandShellSurface.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandShellSurface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_window_type(self) -> None:
    """What 'windowType' answers."""
    one, other = self.one, self.other
    #  Qt::WindowType QWaylandShellSurface::windowType() const
    self.assertAnswer(one.windowType(), Qt.WindowType.Window)
    self.assertAnswer(other.windowType(), Qt.WindowType.Window)

  def test_is_modal(self) -> None:
    """What 'isModal' answers."""
    one, other = self.one, self.other
    #  bool QWaylandShellSurface::isModal() const
    self.assertAnswer(one.isModal(), False)
    self.assertAnswer(other.isModal(), False)

  def test_set_modal(self) -> None:
    """What 'setModal' answers."""
    one, other = self.one, self.other
    #  void QWaylandShellSurface::setModal(bool newModal)
    one.setModal(True)
    self.assertAnswer(one.isModal(), True)
    other.setModal(False)

  def test_window_type_changed(self) -> None:
    """What 'windowTypeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandShellSurface::windowTypeChanged()
    self.assertEmits(one.windowTypeChanged, (), ())
    self.assertEmits(other.windowTypeChanged, (), ())

  def test_modal_changed(self) -> None:
    """What 'modalChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandShellSurface::modalChanged()
    self.assertEmits(one.modalChanged, (), ())
    self.assertEmits(other.modalChanged, (), ())

class TestQWaylandShellSurfaceOfQt(TestQWaylandShellSurface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
