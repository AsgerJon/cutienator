"""
TestQSplashScreen asks each function of QSplashScreen what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, Qt
from cutienator.QtGui import QImage, QPixmap
from cutienator.QtWidgets import QApplication, QSplashScreen

from tests.charon_test import CharonTest


class TestQSplashScreen(CharonTest):
  """The functions of QSplashScreen."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSplashScreen()
    self.other = QSplashScreen()

  def test_pixmap(self) -> None:
    """What 'pixmap' answers."""
    one, other = self.one, self.other
    #  const QPixmap QSplashScreen::pixmap() const
    given = one.pixmap()
    self.assertIs(type(given), QPixmap)
    given = other.pixmap()
    self.assertIs(type(given), QPixmap)

  def test_set_pixmap(self) -> None:
    """What 'setPixmap' answers."""
    one, other = self.one, self.other
    #  void QSplashScreen::setPixmap(const QPixmap &pixmap)
    one.setPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.setPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_made(self) -> None:
    """What a new QSplashScreen answers."""
    #  QSplashScreen::QSplashScreen(const QPixmap &pixmap, Qt::WindowFlags f)
    made = QSplashScreen(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        Qt.WindowFlags.Window)
    made = QSplashScreen(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QSplashScreen()
    made = QSplashScreen(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))

  def test_message_changed(self) -> None:
    """What 'messageChanged' answers."""
    one, other = self.one, self.other
    #  void QSplashScreen::messageChanged(const QString &message)
    self.assertEmits(one.messageChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.messageChanged, ('abcdefgh',), ('abcdefgh',))

class TestQSplashScreenOfQt(TestQSplashScreen):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
