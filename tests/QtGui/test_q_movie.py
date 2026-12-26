"""
TestQMovie asks each function of QMovie what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QObject, QRect, QSize
from cutienator.QtGui import QColor, QGuiApplication, QImageReader, QMovie

from tests.charon_test import CharonTest


class TestQMovie(CharonTest):
  """The functions of QMovie."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMovie()
    self.other = QMovie()

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QMovie::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QMovie::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QByteArray QMovie::format() const
    self.assertAnswer(one.format(), QByteArray(b''))
    self.assertAnswer(other.format(), QByteArray(b''))

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QMovie::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor())
    self.assertAnswer(other.backgroundColor(), QColor())

  def test_speed(self) -> None:
    """What 'speed' answers."""
    one, other = self.one, self.other
    #  int QMovie::speed() const
    self.assertAnswer(one.speed(), 100)
    self.assertAnswer(other.speed(), 100)

  def test_cache_mode(self) -> None:
    """What 'cacheMode' answers."""
    one, other = self.one, self.other
    #  CacheMode QMovie::cacheMode() const
    self.assertAnswer(one.cacheMode(), QMovie.CacheMode.CacheNone)
    self.assertAnswer(other.cacheMode(), QMovie.CacheMode.CacheNone)

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QMovie::setDevice(QIODevice *device)
    device = QBuffer()
    one.setDevice(device)
    device2 = QBuffer()
    other.setDevice(device2)

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QMovie::setFileName(const QString &fileName)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QMovie::setFormat(const QByteArray &format)
    one.setFormat(QByteArray(b'Hello World'))
    self.assertAnswer(one.format(), QByteArray(b'Hello World'))
    other.setFormat(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.format(), QByteArray(b'abcdefgh'))

  def test_set_background_color(self) -> None:
    """What 'setBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QMovie::setBackgroundColor(const QColor &color)
    one.setBackgroundColor(QColor(12, 34, 56))
    other.setBackgroundColor(QColor(200, 100, 50, 128))

  def test_set_cache_mode(self) -> None:
    """What 'setCacheMode' answers."""
    one, other = self.one, self.other
    #  void QMovie::setCacheMode(CacheMode mode)
    one.setCacheMode(QMovie.CacheMode.CacheAll)
    self.assertAnswer(one.cacheMode(), QMovie.CacheMode.CacheAll)
    other.setCacheMode(QMovie.CacheMode.CacheAll)
    self.assertAnswer(other.cacheMode(), QMovie.CacheMode.CacheAll)

  def test_set_speed(self) -> None:
    """What 'setSpeed' answers."""
    one, other = self.one, self.other
    #  void QMovie::setSpeed(int percentSpeed)
    one.setSpeed(2)
    self.assertAnswer(one.speed(), 2)
    other.setSpeed(3)
    self.assertAnswer(other.speed(), 3)

  def test_made(self) -> None:
    """What a new QMovie answers."""
    #  QMovie::QMovie(QIODevice *device, const QByteArray &format, QObject
    #      *parent)
    device3 = QBuffer()
    parent = QObject()
    made = QMovie(device3, QByteArray(b'Hello World'), parent)
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    device4 = QBuffer()
    parent2 = QObject()
    made = QMovie(device4, QByteArray(b'abcdefgh'), parent2)
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    device5 = QBuffer()
    made = QMovie(device5)
    device6 = QBuffer()
    made = QMovie(device6, QByteArray(b'Hello World'))
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    #  QMovie::QMovie(QObject *parent)
    parent3 = QObject()
    made = QMovie(parent3)
    parent4 = QObject()
    made = QMovie(parent4)
    made = QMovie()
    #  QMovie::QMovie(const QString &fileName, const QByteArray &format,
    #      QObject *parent)
    parent5 = QObject()
    made = QMovie('Hello World', QByteArray(b'Hello World'), parent5)
    self.assertAnswer(made.fileName(), 'Hello World')
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    parent6 = QObject()
    made = QMovie('abcdefgh', QByteArray(b'abcdefgh'), parent6)
    self.assertAnswer(made.fileName(), 'abcdefgh')
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    made = QMovie('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')
    made = QMovie('Hello World', QByteArray(b'Hello World'))
    self.assertAnswer(made.fileName(), 'Hello World')
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))

  def test_started(self) -> None:
    """What 'started' answers."""
    one, other = self.one, self.other
    #  void QMovie::started()
    self.assertEmits(one.started, (), ())
    self.assertEmits(other.started, (), ())

  def test_resized(self) -> None:
    """What 'resized' answers."""
    one, other = self.one, self.other
    #  void QMovie::resized(const QSize &size)
    self.assertEmits(one.resized, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(other.resized, (QSize(7, 45),), (QSize(7, 45),))

  def test_updated(self) -> None:
    """What 'updated' answers."""
    one, other = self.one, self.other
    #  void QMovie::updated(const QRect &rect)
    self.assertEmits(
        one.updated, (QRect(2, 3, 40, 30),), (QRect(2, 3, 40, 30),))
    self.assertEmits(
        other.updated, (QRect(-5, 10, 25, 15),), (QRect(-5, 10, 25, 15),))

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QMovie::stateChanged(QMovie::MovieState state)
    self.assertEmits(
        one.stateChanged,
        (QMovie.MovieState.Paused,),
        (QMovie.MovieState.Paused,))
    self.assertEmits(
        other.stateChanged,
        (QMovie.MovieState.Running,),
        (QMovie.MovieState.Running,))

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  void QMovie::error(QImageReader::ImageReaderError error)
    self.assertEmits(
        one.error,
        (QImageReader.ImageReaderError.FileNotFoundError,),
        (QImageReader.ImageReaderError.FileNotFoundError,))
    self.assertEmits(
        other.error,
        (QImageReader.ImageReaderError.InvalidDataError,),
        (QImageReader.ImageReaderError.InvalidDataError,))

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QMovie::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_frame_changed(self) -> None:
    """What 'frameChanged' answers."""
    one, other = self.one, self.other
    #  void QMovie::frameChanged(int frameNumber)
    self.assertEmits(one.frameChanged, (2,), (2,))
    self.assertEmits(other.frameChanged, (3,), (3,))
