"""
TestQProxyStyle asks each function of QProxyStyle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QRect
from cutienator.QtGui import QImage, QPalette, QPixmap
from cutienator.QtWidgets import QApplication, QCommonStyle, QProxyStyle
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQProxyStyle(CharonTest):
  """The functions of QProxyStyle."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProxyStyle()
    self.other = QProxyStyle()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QProxyStyle::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QProxyStyle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QProxyStyle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QProxyStyle.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QProxyStyle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QProxyStyle::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_item_pixmap_rect(self) -> None:
    """What 'itemPixmapRect' answers."""
    one, other = self.one, self.other
    #  QRect QProxyStyle::itemPixmapRect(const QRect &r, int flags, const
    #      QPixmap &pixmap) const
    self.assertAnswer(
        one.itemPixmapRect(
            QRect(2, 3, 40, 30),
            2,
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))),
        QRect(39, 3, 3, 2))
    self.assertAnswer(
        other.itemPixmapRect(
            QRect(-5, 10, 25, 15),
            3,
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))),
        QRect(18, 10, 2, 2))

  def test_standard_palette(self) -> None:
    """What 'standardPalette' answers."""
    one, other = self.one, self.other
    #  QPalette QProxyStyle::standardPalette() const
    given = one.standardPalette()
    self.assertIs(type(given), QPalette)
    given = other.standardPalette()
    self.assertIs(type(given), QPalette)

  def test_set_base_style(self) -> None:
    """What 'setBaseStyle' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::setBaseStyle(QStyle *style)
    style = QCommonStyle()
    one.setBaseStyle(style)
    self.assertEqual(len(one.children()), 1)
    style2 = QCommonStyle()
    other.setBaseStyle(style2)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QProxyStyle answers."""
    #  QProxyStyle::QProxyStyle(QStyle *style)
    style = QCommonStyle()
    made = QProxyStyle(style)
    self.assertEqual(len(made.children()), 1)
    style2 = QCommonStyle()
    made = QProxyStyle(style2)
    self.assertEqual(len(made.children()), 1)
    made = QProxyStyle()
    #  QProxyStyle::QProxyStyle(const QString &key)
    made = QProxyStyle('Hello World')
    made = QProxyStyle('abcdefgh')

  def test_polish(self) -> None:
    """What 'polish' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::polish(QWidget *widget)
    widget = QWidget()
    one.polish(widget)
    self.assertEqual(len(one.children()), 1)
    widget2 = QWidget()
    other.polish(widget2)
    self.assertEqual(len(other.children()), 1)

  def test_unpolish(self) -> None:
    """What 'unpolish' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::unpolish(QWidget *widget)
    widget = QWidget()
    one.unpolish(widget)
    self.assertEqual(len(one.children()), 1)
    widget2 = QWidget()
    other.unpolish(widget2)
    self.assertEqual(len(other.children()), 1)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QProxyStyle::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
