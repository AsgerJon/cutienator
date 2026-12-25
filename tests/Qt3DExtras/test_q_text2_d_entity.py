"""
TestQText2DEntity asks each function of QText2DEntity what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DExtras import QText2DEntity
from cutienator.QtCore import QStringList, Qt
from cutienator.QtGui import QColor, QFont, QGuiApplication

from tests.charon_test import CharonTest


class TestQText2DEntity(CharonTest):
  """The functions of QText2DEntity."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QText2DEntity()
    self.other = QText2DEntity()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QText2DEntity::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QText2DEntity.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QText2DEntity.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QText2DEntity.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QText2DEntity.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QText2DEntity::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_font(self) -> None:
    """What 'font' answers."""
    one, other = self.one, self.other
    #  QFont Qt3DExtras::QText2DEntity::font() const
    given = one.font()
    self.assertIs(type(given), QFont)
    self.assertAnswer(given.family(), 'Times')
    self.assertAnswer(given.families(), QStringList(['Times']))
    self.assertAnswer(given.pointSize(), 10)
    self.assertAnswer(given.pointSizeF(), 10.0)
    self.assertAnswer(
        given.key(), 'Times,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        given.toString(), 'Times,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(given.resolveMask(), 131074)
    given = other.font()
    self.assertIs(type(given), QFont)
    self.assertAnswer(given.family(), 'Times')
    self.assertAnswer(given.families(), QStringList(['Times']))
    self.assertAnswer(given.pointSize(), 10)
    self.assertAnswer(given.pointSizeF(), 10.0)
    self.assertAnswer(
        given.key(), 'Times,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        given.toString(), 'Times,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(given.resolveMask(), 131074)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QText2DEntity::color() const
    self.assertAnswer(one.color(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.color(), QColor(255, 255, 255, 255))

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString Qt3DExtras::QText2DEntity::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QText2DEntity::width() const
    self.assertAnswer(one.width(), 0.0)
    self.assertAnswer(other.width(), 0.0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QText2DEntity::height() const
    self.assertAnswer(one.height(), 0.0)
    self.assertAnswer(other.height(), 0.0)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment Qt3DExtras::QText2DEntity::alignment() const
    self.assertAnswer(
        one.alignment(), Qt.Alignment.AlignLeft | Qt.Alignment.AlignTop)
    self.assertAnswer(
        other.alignment(), Qt.Alignment.AlignLeft | Qt.Alignment.AlignTop)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    other.setFont(QFont('abcdefgh', 9, 75))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::setWidth(float width)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::setHeight(float height)
    one.setHeight(1.5)
    self.assertAnswer(one.height(), 1.5)
    other.setHeight(0.25)
    self.assertAnswer(other.height(), 0.25)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::colorChanged(const QColor &color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::textChanged(const QString &text)
    self.assertEmits(one.textChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textChanged, ('abcdefgh',), ('abcdefgh',))

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::widthChanged(float width)
    self.assertEmits(one.widthChanged, (1.5,), (1.5,))
    self.assertEmits(other.widthChanged, (0.25,), (0.25,))

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QText2DEntity::heightChanged(float height)
    self.assertEmits(one.heightChanged, (1.5,), (1.5,))
    self.assertEmits(other.heightChanged, (0.25,), (0.25,))
