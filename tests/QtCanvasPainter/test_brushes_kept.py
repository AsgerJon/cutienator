"""
TestBrushesKept has the brushes of QCanvasPainter written down as bytes, read
back, and said in words. By hand: Charon has no words for a stream it hands
over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
from typing import Any

from cutienator.QtCanvasPainter import QCanvasBoxShadow, QCanvasBrush
from cutienator.QtCanvasPainter import QCanvasConicalGradient
from cutienator.QtCanvasPainter import QCanvasCustomBrush, QCanvasGradient
from cutienator.QtCanvasPainter import QCanvasGradientStop
from cutienator.QtCanvasPainter import QCanvasGridPattern, QCanvasImage
from cutienator.QtCanvasPainter import QCanvasImagePattern
from cutienator.QtCanvasPainter import QCanvasLinearGradient
from cutienator.QtCanvasPainter import QCanvasRadialGradient
from cutienator.QtCore import QBuffer, QByteArray, QDataStream, QDebug
from cutienator.QtCore import QIODevice, QPointF, QSizeF
from cutienator.QtGui import QColor, QVector4D

from tests.kept_test import KeptTest

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)
MODE = QIODevice.OpenModeFlag


class TestBrushesKept(KeptTest):
  """The brushes, as bytes and as words."""

  @staticmethod
  def written(one: Any) -> bytes:
    """Gives the bytes something is written down as."""
    data = QByteArray()
    stream = QDataStream(data, MODE.WriteOnly)
    one.__rlshift__(stream)
    return bytes(data)

  @staticmethod
  def said(one: Any) -> str:
    """Gives the words QDebug has for something."""
    data = QByteArray()
    paper = QBuffer(data)
    paper.open(MODE.WriteOnly)
    one.__rlshift__(QDebug(paper))
    paper.close()
    return bytes(data).decode().strip()

  def assertNumbers(self, data: bytes, *wanted: float) -> None:
    """Asserts that bytes begin with numbers, as Qt writes them."""
    count = len(wanted)
    self.assertEqual(
        struct.unpack('>%dd' % count, data[:8 * count]), wanted)

  def test_shadow(self) -> None:
    """Where it lies, how round and how soft, and its color."""
    one = QCanvasBoxShadow(1., 2., 30., 40.)
    one.setRadius(5.)
    one.setBlur(6.)
    one.setSpread(7.)
    one.setTopLeftRadius(8.)
    one.setTopRightRadius(9.)
    one.setBottomLeftRadius(10.)
    one.setBottomRightRadius(11.)
    one.setColor(RED)
    data = self.written(one)
    self.assertNumbers(
        data, 1., 2., 30., 40., 5., 6., 7., 8., 9., 10., 11.)
    color = QColor()
    QDataStream(QByteArray(data[88:])) >> color
    self.assertEqual(color, RED)
    self.assertEqual(self.said(one), 'QCanvasBoxShadow(QRectF(1,2 30x40))')

  def test_grid(self) -> None:
    """Its cells, its lines and its colors."""
    one = QCanvasGridPattern(1., 2., 30., 40.)
    one.setLineWidth(3.)
    one.setFeather(4.)
    one.setRotation(.5)
    one.setLineColor(RED)
    one.setBackgroundColor(BLUE)
    data = self.written(one)
    self.assertNumbers(data, 1., 2., 30., 40., 3., 4., .5)
    colors = QColor(), QColor()
    stream = QDataStream(QByteArray(data[56:]))
    for color in colors:
      stream >> color
    self.assertEqual(colors, (RED, BLUE))
    self.assertEqual(self.said(one), 'QCanvasGridPattern(QPointF(1,2))')

  def test_pattern_of_an_image(self) -> None:
    """All but the image itself, which lies on the graphics card."""
    one = QCanvasImagePattern(
        QCanvasImage(), QPointF(1., 2.), QSizeF(3., 4.))
    one.setRotation(.25)
    one.setTintColor(BLUE)
    data = self.written(one)
    self.assertNumbers(data, 1., 2., 3., 4., .25)
    color = QColor()
    QDataStream(QByteArray(data[40:])) >> color
    self.assertEqual(color, BLUE)
    self.assertEqual(
        self.said(one), 'QCanvasImagePattern(QPointF(1,2), QSizeF(3, 4))')

  def test_numbers_of_patterns(self) -> None:
    """Each pattern has a number of its own, and a copy the same."""
    one, other = QCanvasImagePattern(), QCanvasImagePattern()
    self.assertNotEqual(one.serialNumber(), other.serialNumber())
    same = QCanvasImagePattern(one)
    self.assertEqual(same.serialNumber(), one.serialNumber())

  def test_gradients(self) -> None:
    """The kind, the stops, and what the kind has of its own."""
    kinds = QCanvasBrush.BrushType
    for one, name, kind, numbers in (
        (QCanvasLinearGradient(1., 2., 3., 4.), 'Linear',
         kinds.LinearGradient, (1., 2., 3., 4.)),
        (QCanvasRadialGradient(1., 2., 3., 4., 5., 6.), 'Radial',
         kinds.RadialGradient, (1., 2., 3., 4., 5., 6.)),
        (QCanvasConicalGradient(1., 2., .5), 'Conical',
         kinds.ConicalGradient, (1., 2., .5))):
      with self.subTest(name=name):
        one.setStartColor(RED)
        one.setEndColor(BLUE)
        data = self.written(one)
        self.assertEqual(struct.unpack('>ii', data[:8]), (kind.value, 2))
        self.assertEqual(data[8:16], struct.pack('>d', 0.))
        self.assertNumbers(data[-8 * len(numbers):], *numbers)
        said = self.said(one)
        self.assertTrue(
            said.startswith('QCanvas%sGradient(' % name), said)
        self.assertEqual(said.count('QCanvasGradientStop('), 2)
        #  As the plain class it is written as the kind it has.
        self.assertEqual(self.written(QCanvasGradient(one)), data)

  def test_stop(self) -> None:
    """One stop alone."""
    one = QCanvasGradientStop()
    one.position, one.color = .25, BLUE
    data, color = self.written(one), QColor()
    self.assertNumbers(data, .25)
    QDataStream(QByteArray(data[8:])) >> color
    self.assertEqual(color, BLUE)
    self.assertTrue(
        self.said(one).startswith('QCanvasGradientStop(0.25, QColor('))

  def test_gradients_swapped(self) -> None:
    """Two change places."""
    one = QCanvasLinearGradient(1., 2., 3., 4.)
    other = QCanvasConicalGradient(1., 2., .5)
    one.setStartColor(RED)
    other.setStartColor(BLUE)
    first, second = QCanvasGradient(one), QCanvasGradient(other)
    first.swap(second)
    kinds = QCanvasBrush.BrushType
    self.assertEqual((first.type(), second.type()),
                     (kinds.ConicalGradient, kinds.LinearGradient))
    self.assertEqual((first.startColor(), second.startColor()), (BLUE, RED))

  def test_custom(self) -> None:
    """The numbers its shader gets; it has no shader here."""
    one = QCanvasCustomBrush()
    one.setData1(QVector4D(1., 2., 3., 4.))
    one.setData4(QVector4D(5., 6., 7., 8.))
    data = self.written(one)
    #  Two shaders that are not there, a clock that stands, its time, and
    #  the numbers; a stream makes each number eight bytes long.
    self.assertEqual(data[:3], b'\0\0\0')
    self.assertEqual(struct.unpack('>17d', data[3:]), (
        0., 1., 2., 3., 4., 0., 0., 0., 0., 0., 0., 0., 0., 5., 6., 7., 8.))
    self.assertEqual(self.said(one), 'QCanvasCustomBrush()')

  def test_plain(self) -> None:
    """The class all brushes are built on, and an image."""
    one = QCanvasLinearGradient(1., 2., 3., 4.)
    brush = QCanvasBrush(one)
    kinds = QCanvasBrush.BrushType
    self.assertEqual(brush.type(), kinds.LinearGradient)
    copy = QCanvasBrush(brush)
    self.assertEqual(copy.type(), kinds.LinearGradient)
    self.assertEqual(copy, brush)
    self.assertEqual(QCanvasBrush().type(), kinds.Invalid)
    said = self.said(brush)
    self.assertTrue(said.startswith('QCanvasBrush('), said)
    self.assertNotEqual(said, self.said(QCanvasBrush()))
    self.assertEqual(self.said(QCanvasImage()), 'QCanvasImage(0: 0 X 0)')
