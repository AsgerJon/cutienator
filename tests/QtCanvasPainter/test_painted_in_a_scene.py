"""
TestPaintedInAScene has a program paint an item of QtQuick with
QCanvasPainter, frame by frame. By hand: Qt calls the painter of an item
while it draws, and Charon draws nothing. The backend is the one of Qt that
draws nothing, and still asks for all.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCanvasPainter import QCanvasPainter, QCanvasPainterItem
from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
from cutienator.QtCore import QCoreApplication, QEvent, QPointF, QSize
from cutienator.QtCore import QSizeF
from cutienator.QtGui import QColor

from tests.quick_scene import QuickScene

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)


class Renderer(QCanvasPainterItemRenderer):
  """Paints a box, and one more into a canvas that nobody sees."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.seen, self.canvas = [], None  # type: Any

  def initializeResources(self, painter: QCanvasPainter) -> None:
    """Makes the canvas."""
    super().initializeResources(painter)
    self.canvas = painter.createCanvas(QSize(8, 6))
    self.seen.append(('initializeResources', painter))

  def synchronizeData(self, item: QCanvasPainterItem) -> None:
    """Reads the item, while the program stands still."""
    super().synchronizeData(item)
    self.seen.append(('synchronizeData', item))

  def synchronize(self, item: Any) -> None:
    """What it stands at before and after Qt has read the item."""
    before = self.fillColor()
    super().synchronize(item)
    self.seen.append(('synchronize', item, before, self.fillColor()))

  def prePaint(self, painter: QCanvasPainter) -> None:
    """Paints into the canvas first."""
    super().prePaint(painter)
    painter.translate(5., 6.)
    before = painter.getTransform().map(QPointF(1., 1.))
    self.beginCanvasPainting(self.canvas)
    after = painter.getTransform().map(QPointF(1., 1.))
    painter.setFillStyle(BLUE)
    painter.fillRect(0., 0., 8., 6.)
    self.endCanvasPainting()
    self.seen.append(('prePaint', painter, before, after))

  def paint(self, painter: QCanvasPainter) -> None:
    """Paints the box, and what lies in the canvas."""
    super().paint(painter)
    painter.fillRect(0., 0., 10., 10.)
    image = painter.addImage(self.canvas)
    painter.drawImage(image, 0., 0.)
    self.seen.append(('paint', painter, image.size()))


class Item(QCanvasPainterItem):
  """Has its renderer from the program."""

  def __init__(self) -> None:
    """It is seen."""
    super().__init__()
    self.made, self.heard = [], []  # type: Any
    self.setSize(QSizeF(20., 10.))

  def createItemRenderer(self) -> QCanvasPainterItemRenderer:
    """One of the program."""
    self.made.append(Renderer())
    return self.made[-1]

  def event(self, event: QEvent) -> bool:
    """Notes those that a program sends."""
    said = super().event(event)
    if event.type() == QEvent.Type.User:
      self.heard.append(said)
    return said


class TestPaintedInAScene(QuickScene):
  """QCanvasPainterItem and QCanvasPainterItemRenderer."""

  @classmethod
  def setUpClass(cls) -> None:
    """The backend, before the first window."""
    if 'QtCanvasPainter' not in Rituals.getInstalledParts():
      raise SkipTest('QtCanvasPainter is not installed here')
    super().setUpClass()

  def test_settings(self) -> None:
    """The color it is filled with, and what is told."""
    one = Item()
    self.assertKept(one, 'fillColor', RED, BLUE)
    for name in ('fillColorChanged', 'debugChanged'):
      heard = []  # type: List[str]
      getattr(one, name).connect(lambda: heard.append(name))
      getattr(one, name).emit()
      self.assertEqual(heard, [name])
    self.assertTrue(
        QCoreApplication.sendEvent(one, QEvent(QEvent.Type.User)))
    self.assertEqual(one.heard, [True])
    self.assertFalse(QCoreApplication.sendEvent(
        one, QEvent(QEvent.Type.EnterWhatsThisMode)))

  def test_renderer(self) -> None:
    """What Qt Quick asks for is what the program gives."""
    one = Item()
    self.assertEqual(one.made, [])
    given = one.createRenderer()
    self.assertEqual(len(one.made), 1)
    self.assertIs(given, one.made[0])
    self.assertIsNone(given.painter())
    self.assertEqual((given.width(), given.height()), (0., 0.))

  def test_counted(self) -> None:
    """How much was drawn is counted by name, and nothing was."""
    counts = Item().debug()
    self.assertGreater(len(counts), 0)
    for name, value in counts.items():
      with self.subTest(name=name):
        self.assertIsInstance(name, str)
        self.assertEqual(value.toInt(), (0, True))

  def test_painted(self) -> None:
    """The steps of a frame, in their order, with one painter."""
    item = Item()
    item.setFillColor(RED)
    item.setParentItem(self.scene().contentItem())
    self.frame()
    self.assertEqual(len(item.made), 1)
    one = item.made[0]
    self.assertEqual([step[0] for step in one.seen], [
        'initializeResources', 'synchronizeData', 'synchronize',
        'prePaint', 'paint'])
    painter = one.painter()
    self.assertIsInstance(painter, QCanvasPainter)
    for step in (0, 3, 4):
      self.assertIs(one.seen[step][1], painter)
    self.assertIs(one.seen[1][1], item)
    self.assertIs(one.seen[2][1], item)
    self.assertNotEqual(one.seen[2][2], RED)
    self.assertEqual(one.seen[2][3], RED)
    #  In the canvas the painter begins anew, at its corner.
    self.assertEqual(
        one.seen[3][2:], (QPointF(6., 7.), QPointF(1., 1.)))
    self.assertEqual(one.seen[4][2], QSize(8, 6))
    self.assertEqual((one.width(), one.height()), (20., 10.))
    self.assertEqual(one.fillColor(), RED)
    #  Another color or size is read anew; the first step comes no more.
    del one.seen[:]
    item.setFillColor(BLUE)
    item.setSize(QSizeF(30., 12.))
    self.frame()
    self.assertEqual([step[0] for step in one.seen], [
        'synchronizeData', 'synchronize', 'prePaint', 'paint'])
    self.assertEqual(one.fillColor(), BLUE)
    self.assertEqual((one.width(), one.height()), (30., 12.))
    self.assertEqual(len(item.made), 1)

  def test_canvas_too_late(self) -> None:
    """A canvas is painted into only while a frame is drawn."""
    item = Item()
    item.setParentItem(self.scene().contentItem())
    self.frame()
    one = item.made[0]
    self.assertFalse(one.canvas.isNull())
    self.assertEqual(one.canvas.size(), QSize(8, 6))
    one.beginCanvasPainting(one.canvas)
    one.endCanvasPainting()
    del one.seen[:]
    item.update()
    self.frame()
    self.assertEqual(one.seen[-1][0], 'paint')
