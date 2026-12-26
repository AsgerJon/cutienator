"""
TestQWaylandXdgDecorationManagerV1 asks each function of
QWaylandXdgDecorationManagerV1 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandXdgDecorationManagerV1
from cutienator.QtWaylandCompositor import QWaylandXdgToplevel

from tests.charon_test import CharonTest


class TestQWaylandXdgDecorationManagerV1(CharonTest):
  """The functions of QWaylandXdgDecorationManagerV1."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandXdgDecorationManagerV1()
    self.other = QWaylandXdgDecorationManagerV1()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandXdgDecorationManagerV1::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QWaylandXdgDecorationManagerV1.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandXdgDecorationManagerV1.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QWaylandXdgDecorationManagerV1.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandXdgDecorationManagerV1.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandXdgDecorationManagerV1::interface()
    self.assertIsNotNone(QWaylandXdgDecorationManagerV1.interface())

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandXdgDecorationManagerV1::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_preferred_mode(self) -> None:
    """What 'preferredMode' answers."""
    one, other = self.one, self.other
    #  QWaylandXdgToplevel::DecorationMode
    #      QWaylandXdgDecorationManagerV1::preferredMode() const
    self.assertAnswer(
        one.preferredMode(),
        QWaylandXdgToplevel.DecorationMode.ClientSideDecoration)
    self.assertAnswer(
        other.preferredMode(),
        QWaylandXdgToplevel.DecorationMode.ClientSideDecoration)

  def test_set_preferred_mode(self) -> None:
    """What 'setPreferredMode' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgDecorationManagerV1::setPreferredMode(
    #      QWaylandXdgToplevel::DecorationMode preferredMode)
    one.setPreferredMode(
        QWaylandXdgToplevel.DecorationMode.ClientSideDecoration)
    other.setPreferredMode(
        QWaylandXdgToplevel.DecorationMode.ServerSideDecoration)
    self.assertAnswer(
        other.preferredMode(),
        QWaylandXdgToplevel.DecorationMode.ServerSideDecoration)

  def test_made(self) -> None:
    """What a new QWaylandXdgDecorationManagerV1 answers."""
    #  QWaylandXdgDecorationManagerV1::QWaylandXdgDecorationManagerV1()
    made = QWaylandXdgDecorationManagerV1()

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgDecorationManagerV1::initialize()
    one.initialize()
    other.initialize()

  def test_preferred_mode_changed(self) -> None:
    """What 'preferredModeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgDecorationManagerV1::preferredModeChanged()
    self.assertEmits(one.preferredModeChanged, (), ())
    self.assertEmits(other.preferredModeChanged, (), ())

class TestQWaylandXdgDecorationManagerV1OfQt(
    TestQWaylandXdgDecorationManagerV1):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
