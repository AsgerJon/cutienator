"""
TestQQuick3DTextureData asks each function of QQuick3DTextureData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3D import QQuick3DObject, QQuick3DTextureData

from tests.charon_test import CharonTest


class TestQQuick3DTextureData(CharonTest):
  """The functions of QQuick3DTextureData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuick3DTextureData()
    self.other = QQuick3DTextureData()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuick3DTextureData::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQuick3DTextureData.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQuick3DTextureData.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQuick3DTextureData.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuick3DTextureData.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuick3DTextureData::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_texture_data(self) -> None:
    """What 'textureData' answers."""
    one, other = self.one, self.other
    #  const QByteArray QQuick3DTextureData::textureData() const
    self.assertAnswer(one.textureData(), QByteArray(b''))
    self.assertAnswer(other.textureData(), QByteArray(b''))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QQuick3DTextureData::size() const
    self.assertAnswer(one.size(), QSize(-1, -1))
    self.assertAnswer(other.size(), QSize(-1, -1))

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  int QQuick3DTextureData::depth() const
    self.assertAnswer(one.depth(), 0)
    self.assertAnswer(other.depth(), 0)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  Format QQuick3DTextureData::format() const
    self.assertAnswer(one.format(), QQuick3DTextureData.Format.RGBA8)
    self.assertAnswer(other.format(), QQuick3DTextureData.Format.RGBA8)

  def test_has_transparency(self) -> None:
    """What 'hasTransparency' answers."""
    one, other = self.one, self.other
    #  bool QQuick3DTextureData::hasTransparency() const
    self.assertAnswer(one.hasTransparency(), False)
    self.assertAnswer(other.hasTransparency(), False)

  def test_set_texture_data(self) -> None:
    """What 'setTextureData' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureData::setTextureData(const QByteArray &data)
    one.setTextureData(QByteArray(b'Hello World'))
    self.assertAnswer(one.textureData(), QByteArray(b'Hello World'))
    other.setTextureData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.textureData(), QByteArray(b'abcdefgh'))

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureData::setSize(const QSize &size)
    one.setSize(QSize(30, 20))
    self.assertAnswer(one.size(), QSize(30, 20))
    other.setSize(QSize(7, 45))
    self.assertAnswer(other.size(), QSize(7, 45))

  def test_set_depth(self) -> None:
    """What 'setDepth' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureData::setDepth(int depth)
    one.setDepth(2)
    self.assertAnswer(one.depth(), 2)
    other.setDepth(3)
    self.assertAnswer(other.depth(), 3)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureData::setFormat(Format format)
    one.setFormat(QQuick3DTextureData.Format.RGBA8)
    other.setFormat(QQuick3DTextureData.Format.ASTC_12x12)
    self.assertAnswer(other.format(), QQuick3DTextureData.Format.ASTC_12x12)

  def test_set_has_transparency(self) -> None:
    """What 'setHasTransparency' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureData::setHasTransparency(bool hasTransparency)
    one.setHasTransparency(True)
    self.assertAnswer(one.hasTransparency(), True)
    other.setHasTransparency(False)

  def test_made(self) -> None:
    """What a new QQuick3DTextureData answers."""
    #  QQuick3DTextureData::QQuick3DTextureData(QQuick3DObject *parent)
    parent = QQuick3DObject()
    made = QQuick3DTextureData(parent)
    parent2 = QQuick3DObject()
    made = QQuick3DTextureData(parent2)
    made = QQuick3DTextureData()

  def test_texture_data_node_dirty(self) -> None:
    """What 'textureDataNodeDirty' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureData::textureDataNodeDirty()
    self.assertEmits(one.textureDataNodeDirty, (), ())
    self.assertEmits(other.textureDataNodeDirty, (), ())

  def test_mark_all_dirty(self) -> None:
    """What 'markAllDirty' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureData::markAllDirty()
    one.markAllDirty()
    other.markAllDirty()

class TestQQuick3DTextureDataOfQt(TestQQuick3DTextureData):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
