"""
TestQTextureWrapMode asks each function of QTextureWrapMode what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QTextureWrapMode
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTextureWrapMode(CharonTest):
  """The functions of QTextureWrapMode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureWrapMode()
    self.other = QTextureWrapMode()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTextureWrapMode::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTextureWrapMode.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTextureWrapMode.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextureWrapMode.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextureWrapMode.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTextureWrapMode::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  WrapMode Qt3DRender::QTextureWrapMode::x() const
    self.assertAnswer(one.x(), QTextureWrapMode.WrapMode.ClampToEdge)
    self.assertAnswer(other.x(), QTextureWrapMode.WrapMode.ClampToEdge)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  WrapMode Qt3DRender::QTextureWrapMode::y() const
    self.assertAnswer(one.y(), QTextureWrapMode.WrapMode.ClampToEdge)
    self.assertAnswer(other.y(), QTextureWrapMode.WrapMode.ClampToEdge)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  WrapMode Qt3DRender::QTextureWrapMode::z() const
    self.assertAnswer(one.z(), QTextureWrapMode.WrapMode.ClampToEdge)
    self.assertAnswer(other.z(), QTextureWrapMode.WrapMode.ClampToEdge)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureWrapMode::setX(WrapMode x)
    one.setX(QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(one.x(), QTextureWrapMode.WrapMode.Repeat)
    other.setX(QTextureWrapMode.WrapMode.ClampToBorder)
    self.assertAnswer(other.x(), QTextureWrapMode.WrapMode.ClampToBorder)

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureWrapMode::setY(WrapMode y)
    one.setY(QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(one.y(), QTextureWrapMode.WrapMode.Repeat)
    other.setY(QTextureWrapMode.WrapMode.ClampToBorder)
    self.assertAnswer(other.y(), QTextureWrapMode.WrapMode.ClampToBorder)

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureWrapMode::setZ(WrapMode z)
    one.setZ(QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(one.z(), QTextureWrapMode.WrapMode.Repeat)
    other.setZ(QTextureWrapMode.WrapMode.ClampToBorder)
    self.assertAnswer(other.z(), QTextureWrapMode.WrapMode.ClampToBorder)

  def test_made(self) -> None:
    """What a new QTextureWrapMode answers."""
    #  Qt3DRender::QTextureWrapMode::QTextureWrapMode(WrapMode wrapMode,
    #      QObject *parent)
    parent = QObject()
    made = QTextureWrapMode(QTextureWrapMode.WrapMode.Repeat, parent)
    self.assertAnswer(made.x(), QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(made.y(), QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(made.z(), QTextureWrapMode.WrapMode.Repeat)
    parent2 = QObject()
    made = QTextureWrapMode(QTextureWrapMode.WrapMode.ClampToBorder, parent2)
    self.assertAnswer(made.x(), QTextureWrapMode.WrapMode.ClampToBorder)
    self.assertAnswer(made.y(), QTextureWrapMode.WrapMode.ClampToBorder)
    self.assertAnswer(made.z(), QTextureWrapMode.WrapMode.ClampToBorder)
    made = QTextureWrapMode()
    made = QTextureWrapMode(QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(made.x(), QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(made.y(), QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(made.z(), QTextureWrapMode.WrapMode.Repeat)
    #  Qt3DRender::QTextureWrapMode::QTextureWrapMode(WrapMode x, WrapMode y,
    #      WrapMode z, QObject *parent)
    parent3 = QObject()
    made = QTextureWrapMode(
        QTextureWrapMode.WrapMode.Repeat,
        QTextureWrapMode.WrapMode.ClampToBorder,
        QTextureWrapMode.WrapMode.ClampToEdge,
        parent3)
    self.assertAnswer(made.x(), QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(made.y(), QTextureWrapMode.WrapMode.ClampToBorder)
    parent4 = QObject()
    made = QTextureWrapMode(
        QTextureWrapMode.WrapMode.ClampToBorder,
        QTextureWrapMode.WrapMode.ClampToEdge,
        QTextureWrapMode.WrapMode.MirroredRepeat,
        parent4)
    self.assertAnswer(made.x(), QTextureWrapMode.WrapMode.ClampToBorder)
    self.assertAnswer(made.z(), QTextureWrapMode.WrapMode.MirroredRepeat)
    made = QTextureWrapMode(
        QTextureWrapMode.WrapMode.Repeat,
        QTextureWrapMode.WrapMode.ClampToBorder,
        QTextureWrapMode.WrapMode.ClampToEdge)
    self.assertAnswer(made.x(), QTextureWrapMode.WrapMode.Repeat)
    self.assertAnswer(made.y(), QTextureWrapMode.WrapMode.ClampToBorder)

  def test_x_changed(self) -> None:
    """What 'xChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureWrapMode::xChanged(WrapMode x)
    self.assertEmits(
        one.xChanged,
        (QTextureWrapMode.WrapMode.Repeat,),
        (QTextureWrapMode.WrapMode.Repeat,))
    self.assertEmits(
        other.xChanged,
        (QTextureWrapMode.WrapMode.ClampToBorder,),
        (QTextureWrapMode.WrapMode.ClampToBorder,))

  def test_y_changed(self) -> None:
    """What 'yChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureWrapMode::yChanged(WrapMode y)
    self.assertEmits(
        one.yChanged,
        (QTextureWrapMode.WrapMode.Repeat,),
        (QTextureWrapMode.WrapMode.Repeat,))
    self.assertEmits(
        other.yChanged,
        (QTextureWrapMode.WrapMode.ClampToBorder,),
        (QTextureWrapMode.WrapMode.ClampToBorder,))

  def test_z_changed(self) -> None:
    """What 'zChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureWrapMode::zChanged(WrapMode z)
    self.assertEmits(
        one.zChanged,
        (QTextureWrapMode.WrapMode.Repeat,),
        (QTextureWrapMode.WrapMode.Repeat,))
    self.assertEmits(
        other.zChanged,
        (QTextureWrapMode.WrapMode.ClampToBorder,),
        (QTextureWrapMode.WrapMode.ClampToBorder,))
