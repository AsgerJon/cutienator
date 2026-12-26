"""
TestQWaylandCompositorExtension asks each function of
QWaylandCompositorExtension what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositorExtension
from cutienator.QtWaylandCompositor import QWaylandIdleInhibitManagerV1
from cutienator.QtWaylandCompositor import QWaylandObject

from tests.charon_test import CharonTest


class TestQWaylandCompositorExtension(CharonTest):
  """The functions of QWaylandCompositorExtension."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandIdleInhibitManagerV1()
    self.other = QWaylandIdleInhibitManagerV1()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandCompositorExtension::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QWaylandCompositorExtension.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandCompositorExtension.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QWaylandCompositorExtension.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandCompositorExtension.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandCompositorExtension::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_extension_container(self) -> None:
    """What 'extensionContainer' answers."""
    one, other = self.one, self.other
    #  QWaylandObject *QWaylandCompositorExtension::extensionContainer()
    #      const
    self.assertIsNone(one.extensionContainer())
    self.assertIsNone(other.extensionContainer())

  def test_is_initialized(self) -> None:
    """What 'isInitialized' answers."""
    one, other = self.one, self.other
    #  bool QWaylandCompositorExtension::isInitialized() const
    self.assertAnswer(one.isInitialized(), False)
    self.assertAnswer(other.isInitialized(), False)

  def test_extension_interface(self) -> None:
    """What 'extensionInterface' answers."""
    one, other = self.one, self.other
    #  const struct wl_interface
    #      *QWaylandCompositorExtension::extensionInterface() const
    self.assertIsNotNone(one.extensionInterface())
    self.assertIsNotNone(other.extensionInterface())

  def test_set_extension_container(self) -> None:
    """What 'setExtensionContainer' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositorExtension::setExtensionContainer(QWaylandObject
    #      *container)
    container = QWaylandObject()
    one.setExtensionContainer(container)
    container2 = QWaylandObject()
    other.setExtensionContainer(container2)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositorExtension::initialize()
    one.initialize()
    other.initialize()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QWaylandCompositorExtension::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQWaylandCompositorExtensionOfQt(TestQWaylandCompositorExtension):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
