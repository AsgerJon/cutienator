"""
TestColorsOfAPicture tests that a point of a QImage that names a color its
table has not is painted as a clear one, as Qt converts it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QPoint, QPointF, QRect, QRectF  # NOQA
from cutienator.QtGui import QBrush, QColor, QImage, QPainter  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

WHITE, RED, GREEN = 0xffffffff, 0xffff0000, 0xff00ff00
FORMS = QImage.Format


class TestColorsOfAPicture(BaseTest):
  """The ledger's P294."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _picture(form: Any, colors: list, index: int) -> QImage:
    """A picture whose first row is of the first color, and all else of the
    one with that number."""
    image = QImage(16, 16, form)
    image.setColorTable(colors)
    image.fill(index)
    for x in range(16):
      image.setPixel(x, 0, 0)
    return image

  @staticmethod
  def _painted(paints: Any) -> tuple:
    """Two points of what is painted on white, in the first row and below."""
    target = QImage(16, 16, FORMS.Format_ARGB32_Premultiplied)
    target.fill(QColor('white'))
    painter = QPainter(target)
    paints(painter)
    painter.end()
    return target.pixel(5, 0), target.pixel(5, 5)

  def _ways(self, image: QImage) -> tuple:
    """Each way to paint a picture where it is."""
    whole, exact = QRect(0, 0, 16, 16), QRectF(0, 0, 16, 16)
    return (
        lambda p: p.drawImage(0, 0, image),
        lambda p: p.drawImage(QPoint(0, 0), image),
        lambda p: p.drawImage(QPointF(0, 0), image),
        lambda p: p.drawImage(whole, image),
        lambda p: p.drawImage(exact, image),
        lambda p: p.drawImage(whole, image, whole),
        lambda p: p.drawImage(exact, image, exact),
        lambda p: p.drawImage(QPoint(0, 0), image, whole),
        lambda p: p.drawImage(QPointF(0, 0), image, exact),
        lambda p: p.fillRect(whole, QBrush(image)))

  def test_colors_that_are_not_there(self) -> None:
    """They let through what is below."""
    for form, colors, index in (
        (FORMS.Format_Indexed8, [RED, GREEN], 200),
        (FORMS.Format_Indexed8, [RED, GREEN], 2),
        (FORMS.Format_Indexed8, [RED] * 200, 255),
        (FORMS.Format_Mono, [RED], 1),
        (FORMS.Format_MonoLSB, [RED], 1)):
      image = self._picture(form, colors, index)
      size = len(colors)
      for number, way in enumerate(self._ways(image)):
        with self.subTest(form=str(form), size=size, number=number):
          self.assertEqual(self._painted(way), (RED, WHITE))
      self.assertEqual(image.colorCount(), size)
      self.assertEqual(image.pixelIndex(5, 5), index)

  def test_colors_that_are_there(self) -> None:
    """All as before, and no copy is made for them."""
    for form, colors, index in (
        (FORMS.Format_Indexed8, [RED, GREEN], 1),
        (FORMS.Format_Indexed8, [RED] + [GREEN] * 255, 255),
        (FORMS.Format_Mono, [RED, GREEN], 1),
        (FORMS.Format_ARGB32, [], GREEN)):
      image = QImage(16, 16, form)
      if colors:
        image = self._picture(form, colors, index)
      else:
        image.fill(QColor(0, 255, 0))
      self.assertFalse(Rituals.callFrom(
          'QtGui', 'ritual_cute_image_lacks_colors',
          image.uglySide.getAddress()))
      for number, way in enumerate(self._ways(image)):
        with self.subTest(form=str(form), number=number):
          self.assertEqual(
              self._painted(way), (RED if colors else GREEN, GREEN))

  def test_no_table_at_all(self) -> None:
    """Every color is one that is not there."""
    image = QImage(16, 16, FORMS.Format_Indexed8)
    image.fill(3)
    self.assertEqual(image.colorCount(), 0)
    for number, way in enumerate(self._ways(image)):
      with self.subTest(number=number):
        self.assertEqual(self._painted(way), (WHITE, WHITE))
    brush = QBrush()
    brush.setTextureImage(image)
    self.assertEqual(self._painted(
        lambda p: p.fillRect(QRect(0, 0, 16, 16), brush)), (WHITE, WHITE))
    #  One with nothing in it.
    empty = QImage()
    for way in self._ways(empty)[:-1]:
      self.assertEqual(self._painted(way), (WHITE, WHITE))


if __name__ == '__main__':
  unittest.main()
