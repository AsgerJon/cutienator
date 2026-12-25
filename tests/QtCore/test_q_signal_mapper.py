"""
TestQSignalMapper asks each function of QSignalMapper what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QSignalMapper

from tests.charon_test import CharonTest


class TestQSignalMapper(CharonTest):
  """The functions of QSignalMapper."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSignalMapper()
    self.other = QSignalMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSignalMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSignalMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSignalMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSignalMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSignalMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSignalMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_mapping(self) -> None:
    """What 'mapping' answers."""
    one, other = self.one, self.other
    #  QObject *QSignalMapper::mapping(int id) const
    self.assertIsNone(one.mapping(2))
    self.assertIsNone(other.mapping(3))
    #  QObject *QSignalMapper::mapping(const QString &text) const
    self.assertIsNone(one.mapping('Hello World'))
    self.assertIsNone(other.mapping('abcdefgh'))
    #  QObject *QSignalMapper::mapping(QObject *object) const
    object = QObject()
    self.assertIsNone(one.mapping(object))
    object2 = QObject()
    self.assertIsNone(other.mapping(object2))

  def test_set_mapping(self) -> None:
    """What 'setMapping' answers."""
    one, other = self.one, self.other
    #  void QSignalMapper::setMapping(QObject *sender, int id)
    sender = QObject()
    one.setMapping(sender, 2)
    sender2 = QObject()
    other.setMapping(sender2, 3)
    #  void QSignalMapper::setMapping(QObject *sender, const QString &text)
    sender3 = QObject()
    one.setMapping(sender3, 'Hello World')
    sender4 = QObject()
    other.setMapping(sender4, 'abcdefgh')
    #  void QSignalMapper::setMapping(QObject *sender, QObject *object)
    sender5 = QObject()
    object = QObject()
    one.setMapping(sender5, object)
    sender6 = QObject()
    object2 = QObject()
    other.setMapping(sender6, object2)

  def test_made(self) -> None:
    """What a new QSignalMapper answers."""
    #  QSignalMapper::QSignalMapper(QObject *parent)
    parent = QObject()
    made = QSignalMapper(parent)
    parent2 = QObject()
    made = QSignalMapper(parent2)
    made = QSignalMapper()

  def test_remove_mappings(self) -> None:
    """What 'removeMappings' answers."""
    one, other = self.one, self.other
    #  void QSignalMapper::removeMappings(QObject *sender)
    sender = QObject()
    one.removeMappings(sender)
    sender2 = QObject()
    other.removeMappings(sender2)

  def test_mapped_int(self) -> None:
    """What 'mappedInt' answers."""
    one, other = self.one, self.other
    #  void QSignalMapper::mappedInt(int a0)
    self.assertEmits(one.mappedInt, (2,), (2,))
    self.assertEmits(other.mappedInt, (3,), (3,))

  def test_mapped_string(self) -> None:
    """What 'mappedString' answers."""
    one, other = self.one, self.other
    #  void QSignalMapper::mappedString(const QString &a0)
    self.assertEmits(one.mappedString, ('Hello World',), ('Hello World',))
    self.assertEmits(other.mappedString, ('abcdefgh',), ('abcdefgh',))

  def test_mapped_object(self) -> None:
    """What 'mappedObject' answers."""
    one, other = self.one, self.other
    #  void QSignalMapper::mappedObject(QObject *a0)
    a0 = QObject()
    self.assertEmits(one.mappedObject, (a0,), (a0,))
    a02 = QObject()
    self.assertEmits(other.mappedObject, (a02,), (a02,))

  def test_map(self) -> None:
    """What 'map' answers."""
    one, other = self.one, self.other
    #  void QSignalMapper::map()
    one.map()
    other.map()
    #  void QSignalMapper::map(QObject *sender)
    sender = QObject()
    one.map(sender)
    sender2 = QObject()
    other.map(sender2)
