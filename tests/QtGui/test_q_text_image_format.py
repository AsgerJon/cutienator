"""
TestQTextImageFormat asks each function of QTextImageFormat what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant
from cutienator.QtGui import QGuiApplication, QTextFormat, QTextImageFormat
from cutienator.QtGui import QTextLength

from tests.charon_test import CharonTest


class TestQTextImageFormat(CharonTest):
  """The functions of QTextImageFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextImageFormat(QTextFormat(2))
    self.other = QTextImageFormat()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextImageFormat::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), True)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QTextImageFormat::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  qreal QTextImageFormat::width() const
    self.assertAnswer(one.width(), 0.0)
    self.assertAnswer(other.width(), 0.0)

  def test_maximum_width(self) -> None:
    """What 'maximumWidth' answers."""
    one, other = self.one, self.other
    #  QTextLength QTextImageFormat::maximumWidth() const
    self.assertAnswer(
        one.maximumWidth(), QTextLength(QTextLength.Type(0), 0.0))
    self.assertAnswer(
        other.maximumWidth(), QTextLength(QTextLength.Type(0), 0.0))

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  qreal QTextImageFormat::height() const
    self.assertAnswer(one.height(), 0.0)
    self.assertAnswer(other.height(), 0.0)

  def test_quality(self) -> None:
    """What 'quality' answers."""
    one, other = self.one, self.other
    #  int QTextImageFormat::quality() const
    self.assertAnswer(one.quality(), 0)
    self.assertAnswer(other.quality(), 0)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QTextImageFormat::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({20480: QVariant('Hello World')}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {12032: QVariant(1), 20480: QVariant('abcdefgh')}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QTextImageFormat::setWidth(qreal width)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({20496: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(1), 20496: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_maximum_width(self) -> None:
    """What 'setMaximumWidth' answers."""
    one, other = self.one, self.other
    #  void QTextImageFormat::setMaximumWidth(QTextLength maxWidth)
    one.setMaximumWidth(QTextLength(QTextLength.Type.FixedLength, 2.5))
    self.assertAnswer(
        one.maximumWidth(), QTextLength(QTextLength.Type(1), 2.5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setMaximumWidth(
        QTextLength(QTextLength.Type.PercentageLength, 40.0))
    self.assertAnswer(
        other.maximumWidth(), QTextLength(QTextLength.Type(2), 40.0))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QTextImageFormat::setHeight(qreal height)
    one.setHeight(1.5)
    self.assertAnswer(one.height(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({20497: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setHeight(0.25)
    self.assertAnswer(other.height(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(1), 20497: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_quality(self) -> None:
    """What 'setQuality' answers."""
    one, other = self.one, self.other
    #  void QTextImageFormat::setQuality(int quality)
    one.setQuality(2)
    self.assertAnswer(one.quality(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({20500: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setQuality(3)
    self.assertAnswer(other.quality(), 3)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(1), 20500: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 2)
    #  void QTextImageFormat::setQuality()
    one.setQuality()
    self.assertAnswer(one.quality(), 100)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({20500: QVariant(100)}))
    other.setQuality()
    self.assertAnswer(other.quality(), 100)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(1), 20500: QVariant(100)}))

  def test_made(self) -> None:
    """What a new QTextImageFormat answers."""
    one, other = self.one, self.other
    #  QTextImageFormat::QTextImageFormat()
    made = QTextImageFormat()
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(
        made.properties(), QMap[int, QVariant]({12032: QVariant(1)}))
    self.assertAnswer(made.propertyCount(), 1)
    self.assertAnswer(made.objectType(), 1)
    self.assertAnswer(made.isImageFormat(), True)
    #  QTextImageFormat::QTextImageFormat(const QTextImageFormat &other)
    made = QTextImageFormat(other)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(
        made.properties(), QMap[int, QVariant]({12032: QVariant(1)}))
    self.assertAnswer(made.propertyCount(), 1)
    self.assertAnswer(made.objectType(), 1)
    self.assertAnswer(made.isImageFormat(), True)
    made = QTextImageFormat(one)
    #  QTextImageFormat::QTextImageFormat(const QTextFormat &format)
    made = QTextImageFormat(QTextFormat(2))
    made = QTextImageFormat(QTextFormat(1))
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
