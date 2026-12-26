"""
TestQIcon asks each function of QIcon what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QRect, QSize, Qt
from cutienator.QtGui import QGuiApplication, QIcon, QImage, QPainter
from cutienator.QtGui import QPixmap, QWindow

from tests.charon_test import CharonTest


class TestQIcon(CharonTest):
  """The functions of QIcon."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIcon()
    self.other = QIcon()

  def test_from_theme(self) -> None:
    """What 'fromTheme' answers."""
    one, other = self.one, self.other
    #  QIcon QIcon::fromTheme(const QString &name)
    given = QIcon.fromTheme('Hello World')
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isDetached(), False)
    given = QIcon.fromTheme('abcdefgh')
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isDetached(), False)
    #  QIcon QIcon::fromTheme(const QString &name, const QIcon &fallback)
    given = QIcon.fromTheme('Hello World', other)
    self.assertIs(type(given), QIcon)
    given = QIcon.fromTheme('abcdefgh', one)
    self.assertIs(type(given), QIcon)
    #  QIcon QIcon::fromTheme(ThemeIcon icon)
    given = QIcon.fromTheme(QIcon.ThemeIcon.ApplicationExit)
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isDetached(), False)
    given = QIcon.fromTheme(QIcon.ThemeIcon.WeatherStorm)
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isDetached(), False)
    #  QIcon QIcon::fromTheme(ThemeIcon icon, const QIcon &fallback)
    given = QIcon.fromTheme(QIcon.ThemeIcon.ApplicationExit, other)
    self.assertIs(type(given), QIcon)
    given = QIcon.fromTheme(QIcon.ThemeIcon.WeatherStorm, one)
    self.assertIs(type(given), QIcon)

  def test_has_theme_icon(self) -> None:
    """What 'hasThemeIcon' answers."""
    #  bool QIcon::hasThemeIcon(const QString &name)
    self.assertAnswer(QIcon.hasThemeIcon('Hello World'), False)
    self.assertAnswer(QIcon.hasThemeIcon('abcdefgh'), False)
    self.assertAnswer(QIcon.hasThemeIcon('x=1; y=2'), False)
    self.assertAnswer(QIcon.hasThemeIcon('Hello World'), False)
    #  bool QIcon::hasThemeIcon(ThemeIcon icon)
    self.assertAnswer(
        QIcon.hasThemeIcon(QIcon.ThemeIcon.ApplicationExit), False)
    self.assertAnswer(
        QIcon.hasThemeIcon(QIcon.ThemeIcon.WeatherStorm), False)
    self.assertAnswer(
        QIcon.hasThemeIcon(QIcon.ThemeIcon.SystemShutdown), False)
    self.assertAnswer(QIcon.hasThemeIcon(QIcon.ThemeIcon.ListRemove), False)

  def test_pixmap(self) -> None:
    """What 'pixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QIcon::pixmap(const QSize &size, Mode mode, State state) const
    given = one.pixmap(QSize(30, 20), QIcon.Mode.Disabled, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = other.pixmap(QSize(7, 45), QIcon.Mode.Selected, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(QSize(30, 20))
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(QSize(30, 20), QIcon.Mode.Disabled)
    self.assertIs(type(given), QPixmap)
    #  QPixmap QIcon::pixmap(int w, int h, Mode mode, State state) const
    given = one.pixmap(2, 3, QIcon.Mode.Disabled, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = other.pixmap(3, 5, QIcon.Mode.Selected, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(2, 3)
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(2, 3, QIcon.Mode.Disabled)
    self.assertIs(type(given), QPixmap)
    #  QPixmap QIcon::pixmap(int extent, Mode mode, State state) const
    given = one.pixmap(2, QIcon.Mode.Disabled, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = other.pixmap(3, QIcon.Mode.Selected, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(2)
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(2, QIcon.Mode.Disabled)
    self.assertIs(type(given), QPixmap)
    #  QPixmap QIcon::pixmap(const QSize &size, qreal devicePixelRatio, Mode
    #      mode, State state) const
    given = one.pixmap(
        QSize(30, 20), 1.5, QIcon.Mode.Disabled, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = other.pixmap(
        QSize(7, 45), 0.25, QIcon.Mode.Selected, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(QSize(30, 20), 1.5)
    self.assertIs(type(given), QPixmap)
    given = one.pixmap(QSize(30, 20), 1.5, QIcon.Mode.Disabled)
    self.assertIs(type(given), QPixmap)
    #  QPixmap QIcon::pixmap(QWindow *window, const QSize &size, Mode mode,
    #      State state) const
    window = QWindow()
    given = one.pixmap(
        window, QSize(30, 20), QIcon.Mode.Disabled, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    window2 = QWindow()
    given = other.pixmap(
        window2, QSize(7, 45), QIcon.Mode.Selected, QIcon.State.Off)
    self.assertIs(type(given), QPixmap)
    window3 = QWindow()
    given = one.pixmap(window3, QSize(30, 20))
    self.assertIs(type(given), QPixmap)
    window4 = QWindow()
    given = one.pixmap(window4, QSize(30, 20), QIcon.Mode.Disabled)
    self.assertIs(type(given), QPixmap)

  def test_actual_size(self) -> None:
    """What 'actualSize' answers."""
    one, other = self.one, self.other
    #  QSize QIcon::actualSize(const QSize &size, Mode mode, State state)
    #      const
    self.assertAnswer(
        one.actualSize(QSize(30, 20), QIcon.Mode.Disabled, QIcon.State.Off),
        QSize(-1, -1))
    self.assertAnswer(
        other.actualSize(QSize(7, 45), QIcon.Mode.Selected, QIcon.State.Off),
        QSize(-1, -1))
    self.assertAnswer(one.actualSize(QSize(30, 20)), QSize(-1, -1))
    self.assertAnswer(
        one.actualSize(QSize(30, 20), QIcon.Mode.Disabled), QSize(-1, -1))
    #  QSize QIcon::actualSize(QWindow *window, const QSize &size, Mode mode,
    #      State state) const
    window = QWindow()
    self.assertAnswer(
        one.actualSize(
            window, QSize(30, 20), QIcon.Mode.Disabled, QIcon.State.Off),
        QSize(-1, -1))
    window2 = QWindow()
    self.assertAnswer(
        other.actualSize(
            window2, QSize(7, 45), QIcon.Mode.Selected, QIcon.State.Off),
        QSize(-1, -1))
    window3 = QWindow()
    self.assertAnswer(one.actualSize(window3, QSize(30, 20)), QSize(-1, -1))
    window4 = QWindow()
    self.assertAnswer(
        one.actualSize(window4, QSize(30, 20), QIcon.Mode.Disabled),
        QSize(-1, -1))

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QIcon::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QIcon::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other = self.one, self.other
    #  bool QIcon::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)

  def test_cache_key(self) -> None:
    """What 'cacheKey' answers."""
    one, other = self.one, self.other
    #  qint64 QIcon::cacheKey() const
    self.assertAnswer(one.cacheKey(), 0)
    self.assertAnswer(other.cacheKey(), 0)

  def test_available_sizes(self) -> None:
    """What 'availableSizes' answers."""
    one, other = self.one, self.other
    #  QList<QSize> QIcon::availableSizes(Mode mode, State state) const
    self.assertAnswer(
        one.availableSizes(QIcon.Mode.Disabled, QIcon.State.Off),
        QList[QSize]([]))
    self.assertAnswer(
        other.availableSizes(QIcon.Mode.Selected, QIcon.State.Off),
        QList[QSize]([]))
    self.assertAnswer(one.availableSizes(), QList[QSize]([]))
    self.assertAnswer(
        one.availableSizes(QIcon.Mode.Disabled), QList[QSize]([]))

  def test_is_mask(self) -> None:
    """What 'isMask' answers."""
    one, other = self.one, self.other
    #  bool QIcon::isMask() const
    self.assertAnswer(one.isMask(), False)
    self.assertAnswer(other.isMask(), False)

  def test_set_is_mask(self) -> None:
    """What 'setIsMask' answers."""
    one, other = self.one, self.other
    #  void QIcon::setIsMask(bool isMask)
    one.setIsMask(True)
    self.assertAnswer(one.isMask(), True)
    other.setIsMask(False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QIcon &a1)
    self.assertAnswer(self.written(one), QByteArray(b'\xff\xff\xff\xff'))
    self.assertAnswer(self.written(other), QByteArray(b'\xff\xff\xff\xff'))

  def test_made(self) -> None:
    """What a new QIcon answers."""
    one, other = self.one, self.other
    #  QIcon::QIcon()
    made = QIcon()
    #  QIcon::QIcon(const QPixmap &pixmap)
    made = QIcon(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertAnswer(made.isNull(), False)
    made = QIcon(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    self.assertAnswer(made.isNull(), False)
    #  QIcon::QIcon(const QIcon &other)
    made = QIcon(other)
    made = QIcon(one)
    #  QIcon::QIcon(const QString &fileName)
    made = QIcon('Hello World')
    made = QIcon('abcdefgh')

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QIcon::swap(QIcon &other)
    one.swap(other)
    other.swap(one)

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QIcon::paint(QPainter *painter, const QRect &rect, Qt::Alignment
    #      alignment, Mode mode, State state) const
    painter = QPainter(QPixmap(40, 30))
    one.paint(
        painter,
        QRect(2, 3, 40, 30),
        Qt.Alignment.AlignLeft,
        QIcon.Mode.Disabled,
        QIcon.State.Off)
    painter2 = QPainter(QPixmap(40, 30))
    other.paint(
        painter2,
        QRect(-5, 10, 25, 15),
        Qt.Alignment.AlignCenter,
        QIcon.Mode.Selected,
        QIcon.State.Off)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QRect(2, 3, 40, 30))
    painter4 = QPainter(QPixmap(40, 30))
    one.paint(painter4, QRect(2, 3, 40, 30), Qt.Alignment.AlignLeft)
    painter5 = QPainter(QPixmap(40, 30))
    one.paint(
        painter5,
        QRect(2, 3, 40, 30),
        Qt.Alignment.AlignLeft,
        QIcon.Mode.Disabled)
    #  void QIcon::paint(QPainter *painter, int x, int y, int w, int h,
    #      Qt::Alignment alignment, Mode mode, State state) const
    painter6 = QPainter(QPixmap(40, 30))
    one.paint(
        painter6,
        2,
        3,
        5,
        7,
        Qt.Alignment.AlignLeft,
        QIcon.Mode.Disabled,
        QIcon.State.Off)
    painter7 = QPainter(QPixmap(40, 30))
    other.paint(
        painter7,
        3,
        5,
        7,
        2,
        Qt.Alignment.AlignCenter,
        QIcon.Mode.Selected,
        QIcon.State.Off)
    painter8 = QPainter(QPixmap(40, 30))
    one.paint(painter8, 2, 3, 5, 7)
    painter9 = QPainter(QPixmap(40, 30))
    one.paint(painter9, 2, 3, 5, 7, Qt.Alignment.AlignLeft)
    painter10 = QPainter(QPixmap(40, 30))
    one.paint(
        painter10, 2, 3, 5, 7, Qt.Alignment.AlignLeft, QIcon.Mode.Disabled)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QIcon::detach()
    one.detach()
    other.detach()

  def test_add_pixmap(self) -> None:
    """What 'addPixmap' answers."""
    one, other = self.one, self.other
    #  void QIcon::addPixmap(const QPixmap &pixmap, Mode mode, State state)
    one.addPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QIcon.Mode.Disabled,
        QIcon.State.Off)
    self.assertAnswer(one.isNull(), False)
    other.addPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QIcon.Mode.Selected,
        QIcon.State.Off)
    self.assertAnswer(other.isNull(), False)
    one.addPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    one.addPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QIcon.Mode.Disabled)

  def test_add_file(self) -> None:
    """What 'addFile' answers."""
    one, other = self.one, self.other
    #  void QIcon::addFile(const QString &fileName, const QSize &size, Mode
    #      mode, State state)
    one.addFile(
        'Hello World', QSize(30, 20), QIcon.Mode.Disabled, QIcon.State.Off)
    other.addFile(
        'abcdefgh', QSize(7, 45), QIcon.Mode.Selected, QIcon.State.Off)
    one.addFile('Hello World')
    one.addFile('Hello World', QSize(30, 20))
    one.addFile('Hello World', QSize(30, 20), QIcon.Mode.Disabled)
