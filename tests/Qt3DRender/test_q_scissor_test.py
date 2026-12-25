"""
TestQScissorTest asks each function of QScissorTest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QScissorTest
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQScissorTest(CharonTest):
  """The functions of QScissorTest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScissorTest()
    self.other = QScissorTest()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QScissorTest::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QScissorTest.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QScissorTest.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScissorTest.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScissorTest.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QScissorTest::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QScissorTest::left() const
    self.assertAnswer(one.left(), 0)
    self.assertAnswer(other.left(), 0)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QScissorTest::bottom() const
    self.assertAnswer(one.bottom(), 0)
    self.assertAnswer(other.bottom(), 0)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QScissorTest::width() const
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(other.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QScissorTest::height() const
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(other.height(), 0)

  def test_set_left(self) -> None:
    """What 'setLeft' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::setLeft(int left)
    one.setLeft(2)
    self.assertAnswer(one.left(), 2)
    other.setLeft(3)
    self.assertAnswer(other.left(), 3)

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::setBottom(int bottom)
    one.setBottom(2)
    self.assertAnswer(one.bottom(), 2)
    other.setBottom(3)
    self.assertAnswer(other.bottom(), 3)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::setWidth(int width)
    one.setWidth(2)
    self.assertAnswer(one.width(), 2)
    other.setWidth(3)
    self.assertAnswer(other.width(), 3)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::setHeight(int height)
    one.setHeight(2)
    self.assertAnswer(one.height(), 2)
    other.setHeight(3)
    self.assertAnswer(other.height(), 3)

  def test_made(self) -> None:
    """What a new QScissorTest answers."""
    #  Qt3DRender::QScissorTest::QScissorTest(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QScissorTest(parent)
    parent2 = QNode()
    made = QScissorTest(parent2)
    made = QScissorTest()

  def test_left_changed(self) -> None:
    """What 'leftChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::leftChanged(int left)
    self.assertEmits(one.leftChanged, (2,), (2,))
    self.assertEmits(other.leftChanged, (3,), (3,))

  def test_bottom_changed(self) -> None:
    """What 'bottomChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::bottomChanged(int bottom)
    self.assertEmits(one.bottomChanged, (2,), (2,))
    self.assertEmits(other.bottomChanged, (3,), (3,))

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::widthChanged(int width)
    self.assertEmits(one.widthChanged, (2,), (2,))
    self.assertEmits(other.widthChanged, (3,), (3,))

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QScissorTest::heightChanged(int height)
    self.assertEmits(one.heightChanged, (2,), (2,))
    self.assertEmits(other.heightChanged, (3,), (3,))
