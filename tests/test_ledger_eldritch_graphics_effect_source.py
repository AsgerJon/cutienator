"""
TestLedgerEldritchGraphicsEffectSource tests what was written by hand on
2026-12-15 so that an effect knows what it is put on: the eldritch class
QGraphicsEffectSource of QtWidgets, 'source' of QGraphicsEffect, and
'sourcePixmap', which ended the program for a widget outside of a drawing.
Widgets and items are drawn for real, into pictures, on Qt's 'offscreen'
platform.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import sys
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.QtCore import QCoreApplication, QEvent, QObject, QPoint, Qt
from cutienator.QtGui import QColor, QImage, QPainter, QPixmap
from cutienator.QtWidgets import QGraphicsBlurEffect, QGraphicsEffect
from cutienator.QtWidgets import QGraphicsEffectSource, QGraphicsPixmapItem
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene, QWidget
from cutienator.QtWidgets import QStyleOptionGraphicsItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple

_LOGICAL = Qt.CoordinateSystem.LogicalCoordinates
_DEVICE = Qt.CoordinateSystem.DeviceCoordinates
_NO_PAD = QGraphicsEffect.PixmapPadMode.NoPad


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class _Looking(QGraphicsEffect):
  """An effect that runs a function on its source as it is drawn, and
  then draws the source as it is."""

  look = None
  found = None

  def draw(self, painter: QPainter) -> None:
    """Looks, and draws."""
    source = self.source()
    if self.look is not None:
      self.found = self.look(source)
    source.draw(painter)


class TestLedgerEldritchGraphicsEffectSource(BaseTest):
  """An effect knows what it is put on."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  @staticmethod
  def _numbers(rect: Any) -> Tuple[float, float, float, float]:
    """The four numbers of a rectangle."""
    return rect.x(), rect.y(), rect.width(), rect.height()

  @staticmethod
  def _createWidget(effect: QGraphicsEffect) -> QWidget:
    """A red widget of 40 by 20 points with an effect on it."""
    widget = QWidget()
    widget.resize(40, 20)
    widget.setStyleSheet('background: #ff0000')
    widget.setGraphicsEffect(effect)
    return widget

  @staticmethod
  def _createItem(effect: QGraphicsEffect, pixmap: bool = False) -> Any:
    """A scene and a red item of 40 by 20 points with an effect on it."""
    scene = QGraphicsScene()
    scene.setSceneRect(0, 0, 40, 20)
    if pixmap:
      picture = QPixmap(40, 20)
      picture.fill(QColor(255, 0, 0))
      item = QGraphicsPixmapItem(picture)
    else:
      item = QGraphicsRectItem(0, 0, 40, 20)
      item.setBrush(QColor(255, 0, 0))
    scene.addItem(item)
    item.setGraphicsEffect(effect)
    return scene, item

  @staticmethod
  def _drawScene(scene: QGraphicsScene) -> QImage:
    """Draws a scene into a picture."""
    image = QImage(40, 20, QImage.Format.Format_ARGB32)
    image.fill(0)
    painter = QPainter(image)
    scene.render(painter)
    painter.end()
    return image

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """Qt hands one out, and a program cannot make one."""
    self.assertTrue(QGraphicsEffectSource.isEldritch())
    self.assertTrue(issubclass(QGraphicsEffectSource, QObject))
    with self.assertRaises(EldritchError):
      QGraphicsEffectSource()

  def test_each_ritual_is_called(self) -> None:
    """Each ritual of the new ritual file is in its sigil file, and a class
    file names it."""
    import cutienator
    root = os.path.dirname(cutienator.__file__)
    stem = os.path.join(root, 'occult', 'rituals', 'QtWidgetsRituals',
                        'q_graphics_effect_source')
    with open('%s.cpp' % stem) as file:
      rituals = re.findall(r'\b(ritual_cute_\w+)\(', file.read())
    with open('%s.json' % stem) as file:
      self.assertEqual(sorted(json.load(file)['sigils']), sorted(rituals))
    self.assertEqual(len(rituals), 9)
    text = ''
    for name in ('_q_graphics_effect.py', '_q_graphics_effect_source.py'):
      with open(os.path.join(root, 'QtWidgets', name)) as file:
        text += file.read()
    for name in rituals:
      with self.subTest(name=name):
        self.assertEqual(text.count("'%s'" % name), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What an effect is put on # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_effect_on_nothing_has_no_source(self) -> None:
    """None, and an empty picture."""
    effect = QGraphicsBlurEffect()
    self.assertIsNone(effect.source())
    self.assertTrue(effect.sourcePixmap().isNull())

  def test_the_source_tells_the_widget(self) -> None:
    """The very cute object the program put the effect on."""
    effect = _Looking()
    widget = self._createWidget(effect)
    source = effect.source()
    self.assertIs(type(source), QGraphicsEffectSource)
    self.assertIs(source, effect.source())
    self.assertIs(source.widget(), widget)
    self.assertIsNone(source.graphicsItem())
    self.assertIsNone(source.styleOption())
    self.assertFalse(source.isPixmap())
    self.assertEqual(self._numbers(source.boundingRect()), (0, 0, 40, 20))

  def test_the_source_tells_the_item(self) -> None:
    """An item of a scene, and whether it is a picture."""
    for pixmap in (False, True):
      with self.subTest(pixmap=pixmap):
        effect = _Looking()
        scene, item = self._createItem(effect, pixmap)
        source = effect.source()
        self.assertIs(source.graphicsItem(), item)
        self.assertIsNone(source.widget())
        self.assertIs(source.isPixmap(), pixmap)
        self.assertIs(item.scene(), scene)

  def test_the_source_goes_with_what_it_is_of(self) -> None:
    """Put on another widget, the effect has another source, and the one
    kept raises; the widget gone, the effect is gone too."""
    effect = _Looking()
    first = self._createWidget(effect)
    kept = effect.source()
    second = self._createWidget(effect)
    with self.assertRaises(RuntimeError):
      kept.widget()
    self.assertIs(effect.source().widget(), second)
    self.assertIsNone(first.graphicsEffect())
    last = effect.source()
    second.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    for what in (last.isPixmap, effect.source):
      with self.assertRaises(RuntimeError):
        what()

  def test_update_has_the_widget_drawn_again(self) -> None:
    """The widget is told to draw itself. A real screen may take its time to
    show it first."""
    effect = _Looking()
    widget = self._createWidget(effect)
    shown, drawn = [], []
    effect.look = shown.append
    widget.show()
    self._turnUntil(shown)
    #  What showing it asks for beside that is over then.
    self._turnUntil([], 0.2)
    effect.look = drawn.append
    effect.source().update()
    self._turnUntil(drawn)
    widget.hide()
    self.assertTrue(drawn)

  def _turnUntil(self, heard: list, seconds: float = 10.) -> None:
    """Lets the events turn until something was heard, or for so long."""
    end = time.monotonic() + seconds
    while not heard and time.monotonic() < end:
      self.app.processEvents()
      time.sleep(0.002)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  While Qt draws the effect  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_source_draws_a_widget(self) -> None:
    """Everything there is to ask of a widget inside 'draw'."""
    effect = _Looking()
    widget = self._createWidget(effect)

    def look(source: QGraphicsEffectSource) -> Any:
      """The rectangles, and the picture in both coordinates."""
      offset = QPoint(7, 7)
      return (self._numbers(source.boundingRect(_DEVICE)),
              source.pixmap(_LOGICAL, offset, _NO_PAD).toImage(),
              (offset.x(), offset.y()),
              source.pixmap(_DEVICE, None, _NO_PAD).width())

    effect.look = look
    image = widget.grab().toImage()
    self.assertEqual(image.pixelColor(20, 10).name(), '#ff0000')
    device, picture, offset, width = effect.found
    self.assertEqual(device, (0, 0, 40, 20))
    self.assertEqual((picture.width(), picture.height()), (40, 20))
    self.assertEqual(picture.pixelColor(20, 10).name(), '#ff0000')
    self.assertEqual((offset, width), ((0, 0), 40))

  def test_the_source_draws_an_item(self) -> None:
    """The item, its picture, and what it is drawn with, which the
    program may keep."""
    effect = _Looking()
    scene, item = self._createItem(effect)
    effect.look = lambda source: (
        source.pixmap().toImage(), source.styleOption())
    image = self._drawScene(scene)
    self.assertEqual(image.pixelColor(20, 10).name(), '#ff0000')
    picture, option = effect.found
    self.assertIs(type(option), QStyleOptionGraphicsItem)
    self.assertFalse(option.exposedRect.isEmpty())
    self.assertFalse(picture.isNull())
    self.assertIsNone(effect.source().styleOption())
    self.assertIsNotNone(item)

  def test_an_effect_that_draws_by_its_source(self) -> None:
    """What the class is for: an effect going by the widget it is on."""

    class Shade(QGraphicsEffect):
      """Leaves out a widget that is not enabled."""

      def draw(self, painter: QPainter) -> None:
        """Draws the source, or nothing."""
        source = self.source()
        if source.widget().isEnabled():
          source.draw(painter)

    effect = Shade()
    widget = self._createWidget(effect)
    image = widget.grab().toImage()
    self.assertEqual(image.pixelColor(20, 10).name(), '#ff0000')
    widget.setEnabled(False)
    image = widget.grab().toImage()
    self.assertNotEqual(image.pixelColor(20, 10).name(), '#ff0000')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  At any other time  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_picture_of_a_widget_is_refused(self) -> None:
    """RuntimeError, where the program ended: Qt reads the painter of a
    drawing that is not there."""
    for effect in (_Looking(), QGraphicsBlurEffect()):
      with self.subTest(effect=type(effect).__name__):
        widget = self._createWidget(effect)
        for what in (effect.sourcePixmap, effect.source().pixmap):
          with self.assertRaises(RuntimeError) as caught:
            what()
          self.assertIn('QWidget.grab()', str(caught.exception))
          with self.assertRaises(RuntimeError):
            what(_LOGICAL, QPoint(), _NO_PAD)
          self.assertTrue(what(_DEVICE).isNull())
        self.assertTrue(widget.grab().width())

  def test_a_blur_of_a_widget_is_refused(self) -> None:
    """'draw' of Qt's own blur, which asks for that picture: refused
    outside of a drawing, where the program ended, and right inside."""

    class Blur(QGraphicsBlurEffect):
      """Draws as Qt's own does."""

      drawn = 0

      def draw(self, painter: QPainter) -> None:
        """Counts, and has Qt draw."""
        self.drawn += 1
        super().draw(painter)

    effect = Blur()
    widget = self._createWidget(effect)
    image = QImage(40, 20, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    with self.assertRaises(RuntimeError):
      effect.draw(painter)
    effect.setBlurRadius(0.5)
    effect.draw(painter)
    painter.end()
    effect.setBlurRadius(5)
    effect.drawn = 0
    self.assertGreater(widget.grab().width(), 0)
    self.assertEqual(effect.drawn, 1)

  def test_the_picture_of_an_item_is_there(self) -> None:
    """Qt needs no drawing for an item."""
    effect = QGraphicsBlurEffect()
    scene, item = self._createItem(effect)
    offset = QPoint(7, 7)
    picture = effect.source().pixmap(_LOGICAL, offset, _NO_PAD)
    self.assertGreaterEqual(picture.width(), 40)
    self.assertNotEqual((offset.x(), offset.y()), (7, 7))
    self.assertEqual(effect.sourcePixmap(_LOGICAL, None, _NO_PAD).width(),
                     picture.width())
    self.assertIs(item.scene(), scene)

  def test_no_painter_is_refused(self) -> None:
    """None in the place of a painter never reaches C++."""
    effect = _Looking()
    widget = self._createWidget(effect)
    with self.assertRaises(TypeError):
      effect.source().draw(None)
    self.assertIs(effect.source().widget(), widget)
