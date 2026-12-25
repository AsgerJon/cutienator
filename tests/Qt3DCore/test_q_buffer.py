"""
TestQBuffer asks each function of QBuffer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QBuffer, QNode
from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBuffer(CharonTest):
  """The functions of QBuffer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBuffer()
    self.other = QBuffer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QBuffer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBuffer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBuffer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBuffer.tr('Hello World'), 'Hello World')
    self.assertAnswer(QBuffer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QBuffer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_usage(self) -> None:
    """What 'usage' answers."""
    one, other = self.one, self.other
    #  UsageType Qt3DCore::QBuffer::usage() const
    self.assertAnswer(one.usage(), QBuffer.UsageType.StaticDraw)
    self.assertAnswer(other.usage(), QBuffer.UsageType.StaticDraw)

  def test_access_type(self) -> None:
    """What 'accessType' answers."""
    one, other = self.one, self.other
    #  AccessType Qt3DCore::QBuffer::accessType() const
    self.assertAnswer(one.accessType(), QBuffer.AccessType.Write)
    self.assertAnswer(other.accessType(), QBuffer.AccessType.Write)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DCore::QBuffer::data() const
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBuffer::setData(const QByteArray &bytes)
    one.setData(QByteArray(b'Hello World'))
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    other.setData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))

  def test_set_usage(self) -> None:
    """What 'setUsage' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBuffer::setUsage(UsageType usage)
    one.setUsage(QBuffer.UsageType.StreamDraw)
    self.assertAnswer(one.usage(), QBuffer.UsageType.StreamDraw)
    other.setUsage(QBuffer.UsageType.DynamicCopy)
    self.assertAnswer(other.usage(), QBuffer.UsageType.DynamicCopy)

  def test_set_access_type(self) -> None:
    """What 'setAccessType' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBuffer::setAccessType(AccessType access)
    one.setAccessType(QBuffer.AccessType.Write)
    other.setAccessType(QBuffer.AccessType.ReadWrite)
    self.assertAnswer(other.accessType(), QBuffer.AccessType.ReadWrite)

  def test_made(self) -> None:
    """What a new QBuffer answers."""
    #  Qt3DCore::QBuffer::QBuffer(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QBuffer(parent)
    parent2 = QNode()
    made = QBuffer(parent2)
    made = QBuffer()

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBuffer::dataChanged(const QByteArray &bytes)
    self.assertEmits(
        one.dataChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.dataChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_usage_changed(self) -> None:
    """What 'usageChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBuffer::usageChanged(UsageType usage)
    self.assertEmits(
        one.usageChanged,
        (QBuffer.UsageType.StreamDraw,),
        (QBuffer.UsageType.StreamDraw,))
    self.assertEmits(
        other.usageChanged,
        (QBuffer.UsageType.DynamicCopy,),
        (QBuffer.UsageType.DynamicCopy,))

  def test_access_type_changed(self) -> None:
    """What 'accessTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBuffer::accessTypeChanged(AccessType access)
    self.assertEmits(
        one.accessTypeChanged,
        (QBuffer.AccessType.Write,),
        (QBuffer.AccessType.Write,))
    self.assertEmits(
        other.accessTypeChanged,
        (QBuffer.AccessType.ReadWrite,),
        (QBuffer.AccessType.ReadWrite,))

  def test_data_available(self) -> None:
    """What 'dataAvailable' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBuffer::dataAvailable()
    self.assertEmits(one.dataAvailable, (), ())
    self.assertEmits(other.dataAvailable, (), ())
