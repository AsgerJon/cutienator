"""
TestQExtrudedTextMesh asks each function of QExtrudedTextMesh what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QExtrudedTextMesh
from cutienator.QtGui import QFont, QGuiApplication

from tests.charon_test import CharonTest


class TestQExtrudedTextMesh(CharonTest):
  """The functions of QExtrudedTextMesh."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QExtrudedTextMesh()
    self.other = QExtrudedTextMesh()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QExtrudedTextMesh::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QExtrudedTextMesh.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QExtrudedTextMesh.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QExtrudedTextMesh.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QExtrudedTextMesh.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QExtrudedTextMesh::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString Qt3DExtras::QExtrudedTextMesh::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QExtrudedTextMesh::depth() const
    self.assertAnswer(one.depth(), 1.0)
    self.assertAnswer(other.depth(), 1.0)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextMesh::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextMesh::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_depth(self) -> None:
    """What 'setDepth' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextMesh::setDepth(float depth)
    one.setDepth(1.5)
    self.assertAnswer(one.depth(), 1.5)
    other.setDepth(0.25)
    self.assertAnswer(other.depth(), 0.25)

  def test_made(self) -> None:
    """What a new QExtrudedTextMesh answers."""
    #  Qt3DExtras::QExtrudedTextMesh::QExtrudedTextMesh(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QExtrudedTextMesh(parent)
    parent2 = QNode()
    made = QExtrudedTextMesh(parent2)
    made = QExtrudedTextMesh()

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextMesh::textChanged(const QString &text)
    self.assertEmits(one.textChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textChanged, ('abcdefgh',), ('abcdefgh',))

  def test_font_changed(self) -> None:
    """What 'fontChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextMesh::fontChanged(const QFont &font)
    self.assertEmits(
        one.fontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.fontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_depth_changed(self) -> None:
    """What 'depthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QExtrudedTextMesh::depthChanged(float depth)
    self.assertEmits(one.depthChanged, (1.5,), (1.5,))
    self.assertEmits(other.depthChanged, (0.25,), (0.25,))
