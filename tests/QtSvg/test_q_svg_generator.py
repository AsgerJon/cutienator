"""
TestQSvgGenerator asks each function of QSvgGenerator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QRect, QRectF, QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtSvg import QSvgGenerator

from tests.charon_test import CharonTest


class TestQSvgGenerator(CharonTest):
  """The functions of QSvgGenerator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSvgGenerator()
    self.other = QSvgGenerator()

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QSvgGenerator::title() const
    self.assertAnswer(one.title(), 'Qt SVG Document')
    self.assertAnswer(other.title(), 'Qt SVG Document')

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QSvgGenerator::description() const
    self.assertAnswer(one.description(), 'Generated with Qt')
    self.assertAnswer(other.description(), 'Generated with Qt')

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QSvgGenerator::size() const
    self.assertAnswer(one.size(), QSize(-1, -1))
    self.assertAnswer(other.size(), QSize(-1, -1))

  def test_view_box(self) -> None:
    """What 'viewBox' answers."""
    one, other = self.one, self.other
    #  QRect QSvgGenerator::viewBox() const
    self.assertAnswer(one.viewBox(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.viewBox(), QRect(0, 0, 0, 0))

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QSvgGenerator::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_output_device(self) -> None:
    """What 'outputDevice' answers."""
    one, other = self.one, self.other
    #  QIODevice *QSvgGenerator::outputDevice() const
    self.assertIsNone(one.outputDevice())
    self.assertIsNone(other.outputDevice())

  def test_resolution(self) -> None:
    """What 'resolution' answers."""
    one, other = self.one, self.other
    #  int QSvgGenerator::resolution() const
    self.assertAnswer(one.resolution(), 72)
    self.assertAnswer(other.resolution(), 72)

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QSvgGenerator::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QSvgGenerator::setDescription(const QString &description)
    one.setDescription('Hello World')
    self.assertAnswer(one.description(), 'Hello World')
    other.setDescription('abcdefgh')
    self.assertAnswer(other.description(), 'abcdefgh')

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QSvgGenerator::setSize(const QSize &size)
    one.setSize(QSize(30, 20))
    self.assertAnswer(one.size(), QSize(30, 20))
    other.setSize(QSize(7, 45))
    self.assertAnswer(other.size(), QSize(7, 45))

  def test_set_view_box(self) -> None:
    """What 'setViewBox' answers."""
    one, other = self.one, self.other
    #  void QSvgGenerator::setViewBox(const QRect &viewBox)
    one.setViewBox(QRect(2, 3, 40, 30))
    self.assertAnswer(one.viewBox(), QRect(2, 3, 40, 30))
    other.setViewBox(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.viewBox(), QRect(-5, 10, 25, 15))
    #  void QSvgGenerator::setViewBox(const QRectF &viewBox)
    one.setViewBox(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.viewBox(), QRect(2, 2, 40, 31))
    other.setViewBox(QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QSvgGenerator::setFileName(const QString &fileName)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_output_device(self) -> None:
    """What 'setOutputDevice' answers."""
    one, other = self.one, self.other
    #  void QSvgGenerator::setOutputDevice(QIODevice *outputDevice)
    outputDevice = QBuffer()
    one.setOutputDevice(outputDevice)
    outputDevice2 = QBuffer()
    other.setOutputDevice(outputDevice2)

  def test_set_resolution(self) -> None:
    """What 'setResolution' answers."""
    one, other = self.one, self.other
    #  void QSvgGenerator::setResolution(int dpi)
    one.setResolution(2)
    self.assertAnswer(one.resolution(), 2)
    other.setResolution(3)
    self.assertAnswer(other.resolution(), 3)

  def test_made(self) -> None:
    """What a new QSvgGenerator answers."""
    #  QSvgGenerator::QSvgGenerator()
    made = QSvgGenerator()
    #  QSvgGenerator::QSvgGenerator(SvgVersion version)
    made = QSvgGenerator(QSvgGenerator.SvgVersion.Svg11)
    made = QSvgGenerator(QSvgGenerator.SvgVersion.Svg11)

class TestQSvgGeneratorOfQt(TestQSvgGenerator):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
