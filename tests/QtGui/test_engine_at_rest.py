"""
TestEngineAtRest asks an engine nobody paints with to draw, and hands text
objects that stand for nothing to a layout. By hand, on what Charon found on
2026-12-26 (the ledger's P329 and P330).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys

from worktoy.work_test import BaseTest

from cutienator.QtCore import QPoint, QPointF, QRect, QRectF
from cutienator.QtGui import QAbstractTextDocumentLayout, QColor
from cutienator.QtGui import QGuiApplication, QImage, QPainter, QPainterPath
from cutienator.QtGui import QPicture, QPixmap, QTextDocument, QTextFormat
from cutienator.QtGui import QTextInlineObject


class TestEngineAtRest(BaseTest):
  """Each is refused, and works while a QPainter paints."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_nobody_paints(self) -> None:
    """The engine of a picture, and that of an image."""
    image = QImage(20, 10, QImage.Format.Format_RGB32)
    image.fill(QColor(1, 2, 3))
    picture = QPicture()
    box, path = QRectF(0.0, 0.0, 5.0, 5.0), QPainterPath(QPointF(1.0, 2.0))
    path.lineTo(QPointF(3.0, 4.0))
    for device in (picture, QImage(image)):
      engine = device.paintEngine()
      self.assertFalse(engine.isActive())
      calls = {
          'end': engine.end,
          'ellipse': lambda: engine.drawEllipse(box),
          'round': lambda: engine.drawEllipse(QRect(0, 0, 5, 5)),
          'path': lambda: engine.drawPath(path),
          'rects': lambda: engine.drawRects([box]),
          'points': lambda: engine.drawPoints([QPoint(1, 2)]),
          'pixmap': lambda: engine.drawPixmap(
              box, QPixmap.fromImage(image), box),
          'tiled': lambda: engine.drawTiledPixmap(
              box, QPixmap.fromImage(image), QPointF(0.0, 0.0)),
          'image': lambda: engine.drawImage(box, image, box)}
      for name, call in calls.items():
        with self.subTest(name=name, device=type(device).__name__):
          self.assertRaises(RuntimeError, call)

  def test_somebody_paints(self) -> None:
    """The same engine draws while a QPainter is at work."""
    image = QImage(20, 10, QImage.Format.Format_RGB32)
    image.fill(QColor(255, 255, 255))
    painter = QPainter(image)
    engine = painter.paintEngine()
    self.assertTrue(engine.isActive())
    painter.setPen(QColor(255, 0, 0))
    engine.syncState()
    engine.drawRects([QRect(2, 2, 6, 6)])
    painter.end()
    self.assertEqual(image.pixelColor(2, 2), QColor(255, 0, 0))
    self.assertEqual(image.pixelColor(15, 5), QColor(255, 255, 255))

  def test_another_device(self) -> None:
    """An engine of a picture takes no pixmap for one."""
    engine = QPicture().paintEngine()
    for device in (QPixmap(4, 4), None):
      with self.assertRaises(ValueError):
        engine.begin(device)

  def test_no_object_in_a_line(self) -> None:
    """Neither placed, nor measured, nor drawn."""
    document = QTextDocument('Hello World')
    layout = document.documentLayout()
    self.assertIsInstance(layout, QAbstractTextDocumentLayout)
    none, shape = QTextInlineObject(), QTextFormat()
    image = QImage(20, 10, QImage.Format.Format_RGB32)
    painter = QPainter(image)
    with self.assertRaises(ValueError):
      layout.positionInlineObject(none, 2, shape)
    with self.assertRaises(ValueError):
      layout.resizeInlineObject(none, 2, shape)
    with self.assertRaises(ValueError):
      layout.drawInlineObject(
          painter, QRectF(0.0, 0.0, 5.0, 5.0), none, 2, shape)
    painter.end()
