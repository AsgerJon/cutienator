"""
TestQWaylandObject asks each function of QWaylandObject what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandIdleInhibitManagerV1
from cutienator.QtWaylandCompositor import QWaylandObject

from tests.charon_test import CharonTest


class TestQWaylandObject(CharonTest):
  """The functions of QWaylandObject."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandObject()
    self.other = QWaylandObject()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandObject::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandObject.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandObject.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandObject.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandObject.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandObject::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_extensions(self) -> None:
    """What 'extensions' answers."""
    one, other = self.one, self.other
    #  QList<QWaylandCompositorExtension *> QWaylandObject::extensions()
    #      const
    self.assertEqual(len(one.extensions()), 0)
    self.assertEqual(len(other.extensions()), 0)

  def test_made(self) -> None:
    """What a new QWaylandObject answers."""
    #  QWaylandObject::QWaylandObject(QObject *parent)
    parent = QObject()
    made = QWaylandObject(parent)
    parent2 = QObject()
    made = QWaylandObject(parent2)
    made = QWaylandObject()

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QWaylandCompositorExtension *QWaylandObject::extension(const
    #      QByteArray &name)
    self.assertIsNone(one.extension(QByteArray(b'Hello World')))
    self.assertIsNone(other.extension(QByteArray(b'abcdefgh')))

  def test_add_extension(self) -> None:
    """What 'addExtension' answers."""
    one, other = self.one, self.other
    #  void QWaylandObject::addExtension(QWaylandCompositorExtension
    #      *extension)
    extension = QWaylandIdleInhibitManagerV1()
    one.addExtension(extension)
    self.assertEqual(len(one.extensions()), 1)
    extension2 = QWaylandIdleInhibitManagerV1()
    other.addExtension(extension2)
    self.assertEqual(len(other.extensions()), 1)

  def test_remove_extension(self) -> None:
    """What 'removeExtension' answers."""
    one, other = self.one, self.other
    #  void QWaylandObject::removeExtension(QWaylandCompositorExtension
    #      *extension)
    extension = QWaylandIdleInhibitManagerV1()
    one.removeExtension(extension)
    extension2 = QWaylandIdleInhibitManagerV1()
    other.removeExtension(extension2)
