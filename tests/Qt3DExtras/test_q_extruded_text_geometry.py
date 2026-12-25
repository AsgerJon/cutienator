"""
TestQExtrudedTextGeometry asks each function of QExtrudedTextGeometry what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute
from cutienator.Qt3DExtras import QExtrudedTextGeometry
from cutienator.QtCore import QStringList
from cutienator.QtGui import QFont, QGuiApplication

from tests.charon_test import CharonTest


class TestQExtrudedTextGeometry(CharonTest):
  """The functions of QExtrudedTextGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QExtrudedTextGeometry()
    self.other = QExtrudedTextGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QExtrudedTextGeometry::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QExtrudedTextGeometry.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QExtrudedTextGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QExtrudedTextGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QExtrudedTextGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QExtrudedTextGeometry::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_position_attribute(self) -> None:
    """What 'positionAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute
    #      *Qt3DExtras::QExtrudedTextGeometry::positionAttribute() const
    self.assertIs(type(one.positionAttribute()), QAttribute)
    self.assertIs(type(other.positionAttribute()), QAttribute)

  def test_normal_attribute(self) -> None:
    """What 'normalAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute
    #      *Qt3DExtras::QExtrudedTextGeometry::normalAttribute() const
    self.assertIs(type(one.normalAttribute()), QAttribute)
    self.assertIs(type(other.normalAttribute()), QAttribute)

  def test_index_attribute(self) -> None:
    """What 'indexAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute
    #      *Qt3DExtras::QExtrudedTextGeometry::indexAttribute() const
    self.assertIs(type(one.indexAttribute()), QAttribute)
    self.assertIs(type(other.indexAttribute()), QAttribute)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString Qt3DExtras::QExtrudedTextGeometry::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_font(self) -> None:
    """What 'font' answers."""
    one, other = self.one, self.other
    #  QFont Qt3DExtras::QExtrudedTextGeometry::font() const
    given = one.font()
    self.assertIs(type(given), QFont)
    self.assertAnswer(given.family(), 'Arial')
    self.assertAnswer(given.families(), QStringList(['Arial']))
    self.assertAnswer(given.pointSize(), 4)
    self.assertAnswer(given.pointSizeF(), 4.0)
    self.assertAnswer(
        given.key(), 'Arial,4,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        given.toString(), 'Arial,4,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(given.resolveMask(), 131074)
    given = other.font()
    self.assertIs(type(given), QFont)
    self.assertAnswer(given.family(), 'Arial')
    self.assertAnswer(given.families(), QStringList(['Arial']))
    self.assertAnswer(given.pointSize(), 4)
    self.assertAnswer(given.pointSizeF(), 4.0)
    self.assertAnswer(
        given.key(), 'Arial,4,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        given.toString(), 'Arial,4,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(given.resolveMask(), 131074)

  def test_extrusion_length(self) -> None:
    """What 'extrusionLength' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QExtrudedTextGeometry::extrusionLength() const
    self.assertAnswer(one.extrusionLength(), 1.0)
    self.assertAnswer(other.extrusionLength(), 1.0)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextGeometry::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextGeometry::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    other.setFont(QFont('abcdefgh', 9, 75))

  def test_set_depth(self) -> None:
    """What 'setDepth' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextGeometry::setDepth(float
    #      extrusionLength)
    one.setDepth(1.5)
    self.assertAnswer(one.extrusionLength(), 1.5)
    other.setDepth(0.25)
    self.assertAnswer(other.extrusionLength(), 0.25)

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextGeometry::textChanged(const QString
    #      &text)
    self.assertEmits(one.textChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textChanged, ('abcdefgh',), ('abcdefgh',))

  def test_depth_changed(self) -> None:
    """What 'depthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextGeometry::depthChanged(float
    #      extrusionLength)
    self.assertEmits(one.depthChanged, (1.5,), (1.5,))
    self.assertEmits(other.depthChanged, (0.25,), (0.25,))
