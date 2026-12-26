"""
TestValuesKept writes the small values of QtGui into a stream and reads them
back, has a QDebug say what they are, copies them and compares the copies.
By hand: Charon has no words for these values, or nothing to hand over for
them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import struct
import sys
from typing import Any, List, Tuple

from cutienator.QtCore import QBuffer, QDataStream, QDebug, QIODevice
from cutienator.QtCore import QPoint, QPointF, QRect, QSize, QString, Qt
from cutienator.QtGui import QAbstractTextDocumentLayout, QBrush, QColor
from cutienator.QtGui import QColorSpace, QFont, QGuiApplication, QImage
from cutienator.QtGui import QKeySequence, QMatrix4x4
from cutienator.QtGui import QOpenGLExtraFunctionsPrivate
from cutienator.QtGui import QOpenGLFunctionsPrivate, QPageRanges, QPainter
from cutienator.QtGui import QPainterPath, QPalette, QPen, QPixelFormat
from cutienator.QtGui import QPixmap, QPolygon, QQuaternion, QRegion
from cutienator.QtGui import QSurfaceFormat, QTextBlockFormat
from cutienator.QtGui import QTextCharFormat, QTextCursor, QTextDocument
from cutienator.QtGui import QTextFormat, QTextFrameFormat, QTextLength
from cutienator.QtGui import QTextOption, QTextTableCellFormat, QTransform
from cutienator.QtGui import QVector2D, QVector3D, QVector4D
from cutienator.QtGui import QVulkanExtension, QVulkanLayer

from tests.kept_test import KeptTest

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)
FORMAT = QImage.Format


def said(value: Any) -> str:
  """Gives what a QDebug says of a value."""
  text = QString()
  out = value.__rlshift__(QDebug(text))
  del out
  return str(text).strip()


class TestValuesKept(KeptTest):
  """The values of QtGui that Charon left."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures and palettes need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def written(value: Any) -> Tuple[bytes, QDataStream]:
    """Gives the bytes a stream has of a value, and the stream at their
    begin."""
    device = QBuffer()
    device.open(QIODevice.OpenModeFlag.ReadWrite)
    stream = QDataStream(device)
    value.__rlshift__(stream)
    device.seek(0)
    return bytes(device.data()), stream

  @staticmethod
  def values() -> List[Any]:
    """Gives a value of each class a stream can take, none of them as it is
    made by itself."""
    path = QPainterPath(QPointF(1.0, 2.0))
    path.cubicTo(QPointF(3.0, 4.0), QPointF(5.0, 6.0), QPointF(7.0, 8.0))
    pen = QPen(BLUE, 3.5)
    pen.setStyle(Qt.PenStyle.DashLine)
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Link, QColor(1, 2, 3))
    form = QTextFormat(77)
    form.setProperty(QTextFormat.Property.UserProperty.value + 1, 'hay')
    block, char = QTextBlockFormat(), QTextCharFormat()
    block.setIndent(3)
    char.setFontUnderline(True)
    frame, cell = QTextFrameFormat(), QTextTableCellFormat()
    frame.setPadding(4.5)
    cell.setLeftPadding(6.5)
    return [
        QColor(1, 2, 3, 4), QKeySequence('Ctrl+K, Ctrl+B'), path, pen,
        palette, QRegion(1, 2, 3, 4).united(QRegion(20, 30, 4, 5)), form,
        block, char, frame, cell,
        QTextLength(QTextLength.Type.PercentageLength, 25.0)]

  def test_streams(self) -> None:
    """Each is read as what was written, and nothing is left over."""
    for value in self.values():
      kind = type(value)
      with self.subTest(kind=kind.__name__):
        data, stream = self.written(value)
        found = stream >> kind
        self.assertIsInstance(found, kind)
        self.assertTrue(found == value)
        self.assertFalse(kind() == value)
        self.assertTrue(stream.atEnd())
        self.assertGreater(len(data), 3)

  def test_bytes(self) -> None:
    """What the first of them look like, as Qt writes it down for others."""
    data, _ = self.written(QColor(1, 2, 3, 4))
    #  The kind of color, and each part twice: as 16 bits, and one empty.
    self.assertEqual(data, struct.pack(
        '>bHHHHH', QColor.Spec.Rgb.value, 0x404, 0x101, 0x202, 0x303, 0))
    data, _ = self.written(QTextLength(
        QTextLength.Type.PercentageLength, 25.0))
    self.assertEqual(data, struct.pack(
        '>id', QTextLength.Type.PercentageLength.value, 25.0))

  def test_said(self) -> None:
    """What a QDebug says has what the value has."""
    matrix = QMatrix4x4()
    matrix.translate(7.0, 8.0, 9.0)
    text = said(matrix)
    self.assertTrue(text.startswith('QMatrix4x4('), text)
    for part in ('Translation', '7', '8', '9'):
      self.assertIn(part, text)
    form = QSurfaceFormat()
    form.setDepthBufferSize(23)
    form.setVersion(4, 1)
    text = said(form)
    for part in ('QSurfaceFormat(', 'version 4.1', 'depthBufferSize 23'):
      self.assertIn(part, text)
    text = said(QImage.toPixelFormat(FORMAT.Format_RGB16))
    for part in ('QPixelFormat(', 'RGB', 'bpp=16'):
      self.assertIn(part, text)
    self.assertNotIn('bpp=16', said(QPixelFormat()))
    text = said(QColorSpace(QColorSpace.NamedColorSpace.AdobeRgb))
    self.assertIn('AdobeRgb', text)
    self.assertNotIn('SRgb', text)

  def test_colors(self) -> None:
    """By a name, by inks, and with a picture to paint with."""
    self.assertEqual(QColor('#0a141e'), QColor(10, 20, 30))
    self.assertEqual(QColor('steelblue'), QColor(70, 130, 180))
    self.assertEqual(QColor(b'steelblue'), QColor(70, 130, 180))
    self.assertFalse(QColor('hay').isValid())
    one = QColor.fromCmyk(255, 0, 51, 102, 77)
    self.assertEqual(
        (one.cyan(), one.magenta(), one.yellow(), one.black(), one.alpha()),
        (255, 0, 51, 102, 77))
    self.assertEqual(one.spec(), QColor.Spec.Cmyk)
    picture = QPixmap(3, 2)
    picture.fill(BLUE)
    for brush, color in ((QBrush(picture), QColor(0, 0, 0)),
                         (QBrush(RED, picture), RED),
                         (QBrush(Qt.GlobalColor.green, picture),
                          QColor(0, 255, 0))):
      self.assertEqual(brush.style(), Qt.BrushStyle.TexturePattern)
      self.assertEqual(brush.color(), color)
      self.assertEqual(brush.texture().size(), QSize(3, 2))
      self.assertEqual(brush.textureImage().pixelColor(1, 1), BLUE)

  def test_spaces_of_color(self) -> None:
    """The four points a space of colors is made of."""
    kind = QColorSpace.Primaries
    one = QColorSpace.PrimaryPoints.fromPrimaries(kind.AdobeRgb)
    none = QColorSpace.PrimaryPoints()
    self.assertTrue(one.isValid())
    self.assertFalse(none.isValid())
    same = QColorSpace.PrimaryPoints(one)
    one.redPoint = QPointF(.5, .25)
    self.assertNotEqual(same.redPoint, one.redPoint)
    self.assertEqual(same.greenPoint, one.greenPoint)
    curve = QColorSpace.TransferFunction
    space = QColorSpace(same, curve.Gamma, 2.5)
    self.assertTrue(space.isValid())
    self.assertEqual((space.transferFunction(), space.gamma()),
                     (curve.Gamma, 2.5))
    self.assertSamePoints(space.primaryPoints(), same)
    other = QColorSpace.PrimaryPoints.fromPrimaries(kind.ProPhotoRgb)
    space.setPrimaryPoints(other)
    self.assertSamePoints(space.primaryPoints(), other)

  def assertSamePoints(self, found: Any, wanted: Any) -> None:
    """Asserts that the four points are the same, whichever is called what:
    Qt 6.12 gives them back in another order than it names them."""
    names = ('whitePoint', 'redPoint', 'greenPoint', 'bluePoint')
    points = [getattr(found, name) for name in names]
    for name in names:
      at = getattr(wanted, name)
      self.assertEqual([1 for each in points if abs(
          each.x() - at.x()) + abs(each.y() - at.y()) < .001], [1], name)

  def test_images(self) -> None:
    """Changed into others: fewer colors, a mask, another size."""
    one = QImage(4, 2, FORMAT.Format_RGB32)
    one.fill(RED)
    one.setPixelColor(1, 1, BLUE)
    table = [RED.rgb(), BLUE.rgb()]
    few = one.convertToFormat(FORMAT.Format_Indexed8, table)
    self.assertEqual([*few.colorTable()], table)
    self.assertEqual((few.pixelIndex(0, 0), few.pixelIndex(1, 1)), (0, 1))
    for other in (one.convertedTo(FORMAT.Format_ARGB32),
                  one.convertToFormat_helper(
                      FORMAT.Format_ARGB32,
                      Qt.ImageConversionFlag.AutoColor)):
      self.assertEqual(other.format(), FORMAT.Format_ARGB32)
      self.assertEqual(other.pixelColor(1, 1), BLUE)
    self.assertEqual(one.format(), FORMAT.Format_RGB32)
    wide = one.scaled(
        QSize(8, 8), Qt.AspectRatioMode.KeepAspectRatio)
    self.assertEqual(wide.size(), QSize(8, 4))
    self.assertEqual((wide.pixelColor(3, 3), wide.pixelColor(7, 0)),
                     (BLUE, RED))
    self.assertEqual(one.scaled(QSize(8, 8)).size(), QSize(8, 8))
    inside = one.createMaskFromColor(
        BLUE.rgb(), Qt.MaskMode.MaskInColor)
    outside = one.createMaskFromColor(
        BLUE.rgb(), Qt.MaskMode.MaskOutColor)
    for x, y in ((0, 0), (1, 1), (3, 1)):
      self.assertNotEqual(
          inside.pixelIndex(x, y), outside.pixelIndex(x, y))
    self.assertNotEqual(inside.pixelIndex(1, 1), inside.pixelIndex(0, 0))

  def test_image_that_guesses(self) -> None:
    """What stands out from the edge is taken for the picture."""
    one = QImage(9, 9, FORMAT.Format_RGB32)
    one.fill(RED)
    for x in range(3, 6):
      for y in range(3, 6):
        one.setPixelColor(x, y, BLUE)
    tight = one.createHeuristicMask(True)
    loose = one.createHeuristicMask(False)
    counts = [sum(mask.pixelIndex(x, y) == mask.pixelIndex(4, 4)
                  for x in range(9) for y in range(9))
              for mask in (tight, loose)]
    self.assertEqual(counts[0], 9)
    self.assertGreater(counts[1], 9)
    self.assertNotEqual(tight.pixelIndex(4, 4), tight.pixelIndex(0, 0))

  def test_image_from_memory(self) -> None:
    """Read from the bytes of a file, and known by a number of its own."""
    one, device = QImage(4, 2, FORMAT.Format_RGB32), QBuffer()
    one.fill(BLUE)
    device.open(QIODevice.OpenModeFlag.WriteOnly)
    self.assertTrue(one.save(device, 'PNG'))
    data = bytes(device.data())
    found = QImage.fromData(data, len(data), 'PNG')
    self.assertEqual((found.size(), found.pixelColor(3, 1)),
                     (QSize(4, 2), BLUE))
    self.assertTrue(QImage.fromData(data, 20).isNull())
    same, key = QImage(one), one.cacheKey()
    self.assertEqual(same.cacheKey(), key)
    self.assertNotEqual(found.cacheKey(), key)
    one.fill(RED)
    self.assertNotEqual(one.cacheKey(), key)
    self.assertEqual(same.cacheKey(), key)

  def test_keys(self) -> None:
    """Keys by their names."""
    keys, native = Qt.Key, QKeySequence.SequenceFormat.PortableText
    one = QKeySequence.fromString('Ctrl+K, Shift+F3', native)
    self.assertEqual(
        [(each.key(), each.keyboardModifiers()) for each in one],
        [(keys.Key_K, Qt.KeyboardModifier.ControlModifier),
         (keys.Key_F3, Qt.KeyboardModifier.ShiftModifier)])
    many = QKeySequence.listFromString('Ctrl+K; Alt+X', native)
    self.assertEqual([each.toString(native) for each in many],
                     ['Ctrl+K', 'Alt+X'])
    self.assertEqual(len(QKeySequence.fromString('')), 0)

  def test_ranges_of_pages(self) -> None:
    """Pages from one to another."""
    kind = QPageRanges.Range
    one, none = kind(), kind()
    one.from_, one.to = 2, 5
    self.assertEqual(
        [one.contains(page) for page in (1, 2, 5, 6)],
        [False, True, True, False])
    self.assertFalse(none.contains(2))
    same = kind(one)
    self.assertTrue(same == one)
    self.assertFalse(same != one)
    same.to = 6
    self.assertTrue(same != one)
    self.assertFalse(same == one)
    self.assertEqual(one.to, 5)
    same.from_, same.to = 3, 4
    self.assertTrue(one < same)
    self.assertFalse(same < one)

  def test_parts_of_a_path(self) -> None:
    """A path is a move, a curve of three points and a line."""
    path = QPainterPath(QPointF(1.0, 2.0))
    path.cubicTo(QPointF(3.0, 4.0), QPointF(5.0, 6.0), QPointF(7.0, 8.0))
    path.lineTo(9.0, 9.0)
    parts = [path.elementAt(at) for at in range(path.elementCount())]
    self.assertEqual([each.isMoveTo() for each in parts],
                     [True, False, False, False, False])
    self.assertEqual([each.isCurveTo() for each in parts],
                     [False, True, False, False, False])
    self.assertTrue(parts[1] == path.elementAt(1))
    self.assertFalse(parts[1] != path.elementAt(1))
    self.assertTrue(parts[1] != parts[2])
    self.assertFalse(parts[1] == parts[2])
    same, new = QPainterPath.Element(parts[4]), QPainterPath.Element()
    self.assertTrue(same == parts[4])
    same.x = 0.0
    self.assertTrue(same != parts[4])
    new.type, new.x, new.y = parts[4].type, 9.0, 9.0
    self.assertTrue(new == parts[4])

  def test_turns(self) -> None:
    """The axes of a turn."""
    Axis, Axes = QQuaternion.Axis, QQuaternion.Axes
    one = Axis.fromVector3D(QVector3D(1.0, 2.0, 3.0))
    self.assertEqual((one.x, one.y, one.z), (1.0, 2.0, 3.0))
    same = Axis(one)
    one.x = 9.0
    self.assertEqual(same.toVector3D(), QVector3D(1.0, 2.0, 3.0))
    self.assertEqual(Axis().toVector3D(), QVector3D())
    turn = QQuaternion.fromAxisAndAngle(QVector3D(0.0, 0.0, 1.0), 90.0)
    axes = Axes(turn.toAxes())
    for found, wanted in ((axes.x, (0.0, 1.0, 0.0)),
                          (axes.y, (-1.0, 0.0, 0.0)),
                          (axes.z, (0.0, 0.0, 1.0))):
      for at, name in enumerate('xyz'):
        self.assertAlmostEqual(
            getattr(found, name), wanted[at], delta=1e-6)

  def test_not_set_yet(self) -> None:
    """Made without a beginning, and filled by hand: as one that was made
    with it."""
    way = Qt.Initialization.Uninitialized
    for make, names in ((QVector2D, 'XY'), (QVector3D, 'XYZ'),
                        (QVector4D, 'XYZW')):
      one = make(way)
      for at, name in enumerate(names):
        getattr(one, 'set%s' % name)(at + 1.0)
      self.assertEqual(one, make(*(at + 1.0 for at in range(len(names)))))
    turn = QQuaternion(way)
    turn.setScalar(1.0)
    turn.setVector(2.0, 3.0, 4.0)
    self.assertEqual(turn, QQuaternion(1.0, 2.0, 3.0, 4.0))
    matrix, flat = QMatrix4x4(way), QTransform(way)
    matrix.setToIdentity()
    self.assertTrue(matrix.isIdentity())
    flat.setMatrix(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 5.0, 6.0, 1.0)
    self.assertEqual(flat, QTransform.fromTranslate(5.0, 6.0))

  def test_corners(self) -> None:
    """The corners of a polygon from a row of numbers."""
    one = QPolygon()
    one.setPoints(3, array.array('i', [1, 2, 30, 4, 5, 60]))
    self.assertEqual([*one], [QPoint(1, 2), QPoint(30, 4), QPoint(5, 60)])
    self.assertEqual(one.boundingRect(), QRect(1, 2, 30, 59))

  def test_palettes(self) -> None:
    """Which colors a palette says it has been given."""
    one, other = QPalette(), QPalette()
    role = QPalette.ColorRole.Window
    one.setColor(role, RED)
    other.setColor(role, BLUE)
    self.assertNotEqual(one.resolveMask(), 0)
    self.assertEqual(one.resolve(other).color(role), RED)
    mask = one.resolveMask()
    #  A palette that says it was given nothing takes all from the other.
    one.setResolveMask(0)
    self.assertEqual(one.resolveMask(), 0)
    self.assertEqual(one.resolve(other).color(role), BLUE)
    one.setResolveMask(mask)
    self.assertEqual(one.resolve(other).color(role), RED)

  def test_tabs_of_a_paragraph(self) -> None:
    """The stops of a paragraph are given back as they were set."""
    kind, stops = QTextOption.TabType, []
    for place, way in ((30.0, kind.RightTab), (70.0, kind.CenterTab)):
      stops.append(QTextOption.Tab())
      stops[-1].position, stops[-1].type = place, way
    one = QTextBlockFormat()
    one.setTabPositions(stops)
    self.assertEqual(
        [(each.position, each.type) for each in one.tabPositions()],
        [(30.0, kind.RightTab), (70.0, kind.CenterTab)])
    one.setTabPositions([])
    self.assertEqual([*one.tabPositions()], [])

  def test_tables_of_opengl(self) -> None:
    """A table of the functions of OpenGL that nobody has filled knows
    none, and so does its copy."""
    for make, names in (
        (QOpenGLFunctionsPrivate.Functions,
         ('ActiveTexture', 'BindBuffer', 'BlendColor')),
        (QOpenGLExtraFunctionsPrivate.Functions,
         ('BeginQuery', 'BindVertexArray', 'BlendBarrier'))):
      one = make()
      for table in (one, make(one)):
        self.assertIsInstance(table, make)
        self.assertEqual([getattr(table, name) for name in names],
                         [None, None, None])

  def test_copies(self) -> None:
    """A copy has what the first had, and goes its own way."""
    document = QTextDocument('hay stack')
    one = QAbstractTextDocumentLayout.Selection()
    one.cursor = QTextCursor(document)
    one.cursor.setPosition(4)
    form = QTextCharFormat()
    form.setFont(QFont('Serif', 21))
    one.format = form
    two = QAbstractTextDocumentLayout.Selection(one)
    self.assertEqual(two.cursor, one.cursor)
    self.assertEqual(two.format.fontPointSize(), 21.0)
    piece = QPainter.PixmapFragment()
    names = ('x', 'y', 'sourceLeft', 'sourceTop', 'width', 'height',
             'scaleX', 'scaleY', 'rotation', 'opacity')
    for at, name in enumerate(names):
      setattr(piece, name, at + .5)
    same = QPainter.PixmapFragment(piece)
    piece.x = 99.0
    self.assertEqual([getattr(same, name) for name in names],
                     [at + .5 for at in range(len(names))])
    layer, more = QVulkanLayer(), QVulkanExtension()
    layer.name, layer.version, more.name, more.version = b'a', 3, b'b', 4
    same, other = QVulkanLayer(layer), QVulkanExtension(more)
    layer.version = more.version = 9
    self.assertEqual((bytes(same.name), same.version), (b'a', 3))
    self.assertEqual((bytes(other.name), other.version), (b'b', 4))
