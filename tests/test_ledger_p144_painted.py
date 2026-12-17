"""
TestLedgerP144Painted tests what is asked of a picture while a QPainter is at
work on it. Before 2026-12-17 'image.loadFromData(data)' put another picture
in the place of the one painted on, as C++ does, and the painter's next line
ended the program (the ledger's P144). It raises RuntimeError now, and so do
the other functions that take the memory of the picture away.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import tempfile
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QBuffer, QByteArray, QIODeviceBase, QSize, Qt
from cutienator.QtCore import QList, QPoint, QRect
from cutienator.QtGui import QBitmap, QColor, QColorSpace, QImage
from cutienator.QtGui import QImageIOHandler, QImageReader, QPainter
from cutienator.QtGui import QPicture, QPixmap
from cutienator.QtWidgets import QApplication

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict

FORMAT = QImage.Format
GREEN = Qt.GlobalColor.green


class TestLedgerP144Painted(BaseTest):
  """Tests what puts another picture in the place of one painted on."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _image(width: int = 64, form: Any = FORMAT.Format_ARGB32) -> QImage:
    """A red picture."""
    made = QImage(width, width, form)
    made.fill(QColor(255, 0, 0))
    return made

  def _png(self) -> QByteArray:
    """The bytes of a PNG file, 8 pixels wide."""
    data = QByteArray()
    buffer = QBuffer(data)
    buffer.open(QIODeviceBase.OpenModeFlag.WriteOnly)
    self.assertTrue(self._image(8).save(buffer, 'PNG'))
    buffer.close()
    return data

  @staticmethod
  def _recorded() -> QPicture:
    """A picture with a line recorded."""
    made = QPicture()
    painter = QPainter(made)
    painter.drawLine(0, 0, 9, 9)
    painter.end()
    return made

  def _refused(self, target: Any, changes: Dict[str, Callable]) -> None:
    """Each change raises RuntimeError under a painter, which goes on."""
    for name, change in changes.items():
      painter = QPainter(target)
      painter.fillRect(0, 0, 5, 5, GREEN)
      with self.assertRaises(RuntimeError, msg=name) as context:
        change()
      said = str(context.exception)
      self.assertIn("call 'end()' of the painter first", said, name)
      self.assertIn("'%s'" % type(target).__name__, said, name)
      self.assertTrue(target.paintingActive(), name)
      painter.fillRect(0, 0, 60, 60, GREEN)
      painter.end()

  def _isPainted(self, target: Any) -> None:
    """What the painter did is in the picture, and nothing else is."""
    image = target if isinstance(target, QImage) else target.toImage()
    self.assertEqual((image.width(), image.height()), (64, 64))
    self.assertEqual(image.pixelColor(50, 50).name(), '#00ff00')
    self.assertEqual(image.pixelColor(62, 62).name(), '#ff0000')

  #@ TESTS

  def test_image(self) -> None:
    """Everything that gives a QImage another picture."""
    data, target = self._png(), self._image()
    other = self._image(8)
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'one.png')
      with open(path, 'wb') as file:
        file.write(bytes(data))
      self._refused(target, {
          'load': lambda: target.load(path),
          'load, no such file': lambda: target.load(path + 'x'),
          'load, device': lambda: target.load(QBuffer(data), None),
          'loadFromData, bytes': lambda: target.loadFromData(bytes(data)),
          'loadFromData': lambda: target.loadFromData(data),
          'loadFromData, a count': lambda: target.loadFromData(
              bytes(data), data.size()),
          'loadFromData, no picture': lambda: target.loadFromData(b'no'),
          'swap': lambda: target.swap(other),
          'swap from the other': lambda: other.swap(target),
          'read': lambda: QImageReader(path).read(target),
          'allocateImage': lambda: QImageIOHandler.allocateImage(
              QSize(8, 8), FORMAT.Format_ARGB32, target),
          'fromImageInPlace': lambda: QPixmap.fromImageInPlace(target),
      })
      self._isPainted(target)
      self.assertEqual(other.width(), 8)
      #  With the painter ended each does what Qt says.
      self.assertTrue(target.load(path))
      self.assertEqual(target.width(), 8)
      target.swap(self._image(16))
      self.assertEqual(target.width(), 16)
      self.assertTrue(QImageReader(path).read(target))
      self.assertEqual(target.width(), 8)

  def test_image_of_the_same_size(self) -> None:
    """'allocateImage' leaves a picture that fits where it is."""
    target = self._image()
    painter = QPainter(target)
    self.assertTrue(QImageIOHandler.allocateImage(
        QSize(64, 64), FORMAT.Format_ARGB32, target))
    painter.fillRect(0, 0, 60, 60, GREEN)
    painter.end()
    self._isPainted(target)

  def test_another_format(self) -> None:
    """A change of the format, and of the colors with a format."""
    target = self._image()
    flags = Qt.ImageConversionFlag.AutoColor
    other = FORMAT.Format_RGBA8888
    srgb = QColorSpace(QColorSpace.NamedColorSpace.SRgb)
    linear = QColorSpace(QColorSpace.NamedColorSpace.SRgbLinear)
    change = srgb.transformationToColorSpace(linear)
    target.setColorSpace(srgb)
    self._refused(target, {
        'convertTo': lambda: target.convertTo(other),
        'convertTo, wider': lambda: target.convertTo(
            FORMAT.Format_RGBA64),
        'convertToFormat_inplace': lambda: target.convertToFormat_inplace(
            other, flags),
        'convertToColorSpace': lambda: target.convertToColorSpace(
            linear, FORMAT.Format_RGBA64),
        'applyColorTransform': lambda: target.applyColorTransform(
            change, FORMAT.Format_RGBA64),
    })
    self._isPainted(target)
    painter = QPainter(target)
    target.convertTo(FORMAT.Format_ARGB32)
    painter.end()
    target.convertTo(other)
    self.assertIs(target.format(), other)

  def test_colors_in_place(self) -> None:
    """Colors are changed under a painter where Qt does it in place."""
    srgb = QColorSpace(QColorSpace.NamedColorSpace.SRgb)
    linear = QColorSpace(QColorSpace.NamedColorSpace.SRgbLinear)
    change = srgb.transformationToColorSpace(linear)
    for form in (FORMAT.Format_ARGB32, FORMAT.Format_RGBX8888,
                 FORMAT.Format_RGBA64):
      target = self._image(64, form)
      target.setColorSpace(srgb)
      painter = QPainter(target)
      target.convertToColorSpace(linear)
      target.applyColorTransform(change)
      target.invertPixels()
      painter.fillRect(0, 0, 60, 60, GREEN)
      painter.end()
      self.assertEqual(target.pixelColor(9, 9).name(), '#00ff00', form)
      self.assertIs(target.format(), form)
    for form in (FORMAT.Format_RGB16, FORMAT.Format_RGB888,
                 FORMAT.Format_RGBA16FPx4):
      target = self._image(64, form)
      target.setColorSpace(srgb)
      self._refused(target, {
          'convertToColorSpace': lambda: target.convertToColorSpace(linear),
          'applyColorTransform': lambda: target.applyColorTransform(change),
      })
    narrow = self._image(64, FORMAT.Format_ARGB4444_Premultiplied)
    self._refused(narrow, {'invertPixels': narrow.invertPixels})
    narrow.invertPixels()

  def test_what_stays(self) -> None:
    """What Qt changes where it lies is not refused."""
    target = self._image()
    painter = QPainter(target)
    target.mirror()
    target.flip()
    target.rgbSwap()
    target.detach()
    target.setOffset(QPoint(1, 1))
    target.setText('a', 'b')
    target.setColorTable(QList['quint32']([1]))
    target.setPixel(3, 3, 7)
    target.setDevicePixelRatio(1.0)
    target.fill(QColor(255, 0, 0))
    painter.fillRect(0, 0, 60, 60, GREEN)
    painter.end()
    self._isPainted(target)

  def test_pixmap(self) -> None:
    """Everything that gives a QPixmap another picture."""
    data = self._png()
    target = QPixmap.fromImage(self._image())
    other = QPixmap(8, 8)
    self._refused(target, {
        'load': lambda: target.load('/nonexistent.png'),
        'loadFromData': lambda: target.loadFromData(data),
        'loadFromData, a count': lambda: target.loadFromData(
            bytes(data), data.size()),
        'convertFromImage': lambda: target.convertFromImage(
            self._image(8)),
        'swap': lambda: target.swap(other),
        'swap from the other': lambda: other.swap(target),
    })
    self._isPainted(target)
    self.assertTrue(target.loadFromData(data))
    self.assertEqual(target.width(), 8)

  def test_bitmap(self) -> None:
    """A QBitmap, whose 'swap' is its own."""
    target, other = QBitmap(64, 64), QBitmap(8, 8)
    painter = QPainter(target)
    for change in (lambda: target.swap(other), lambda: other.swap(target),
                   lambda: target.loadFromData(self._png())):
      with self.assertRaises(RuntimeError):
        change()
    painter.end()
    target.swap(other)
    self.assertEqual((target.width(), other.width()), (8, 64))

  def test_picture(self) -> None:
    """A QPicture, whose recording goes on."""
    source = self._recorded()
    saved = bytes(source.data())
    target, other = QPicture(), self._recorded()
    painter = QPainter(target)
    painter.drawLine(0, 0, 5, 5)
    for name, change in (
        ('setData', lambda: target.setData(saved)),
        ('load', lambda: target.load('/nonexistent.pic')),
        ('load, device', lambda: target.load(QBuffer(QByteArray(saved)))),
        ('swap', lambda: target.swap(other)),
        ('swap from the other', lambda: other.swap(target))):
      with self.assertRaises(RuntimeError, msg=name):
        change()
    target.detach()
    target.setBoundingRect(QRect(0, 0, 20, 20))
    painter.drawLine(0, 0, 9, 9)
    painter.end()
    self.assertGreater(target.size(), len(saved))
    target.setData(saved)
    self.assertEqual(bytes(target.data()), saved)

  def test_picture_shared(self) -> None:
    """A copy made while painting shares the recording, as in C++."""
    target = QPicture()
    painter = QPainter(target)
    copied = QPicture(target)
    with self.assertRaises(RuntimeError):
      target.detach()
    del copied
    target.detach()
    painter.drawLine(0, 0, 9, 9)
    painter.end()
    self.assertFalse(target.isNull())
