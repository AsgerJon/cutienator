"""
TestNodesDrawn has a program build what is drawn from the nodes a window
gives: text, images, boxes and frames, with no graphics card, and looks at
the dots. By hand: a node is made while a window draws, and Charon opens
none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QPointF, QRectF, QSize, QSizeF, QUrl
from cutienator.QtGui import QColor, QFont, QGuiApplication, QImage
from cutienator.QtGui import QMatrix4x4, QTextDocument, QTextLayout
from cutienator.QtGui import QTextLine, QVector4D
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQuick import QQuickItem, QQuickWindow, QSGClipNode
from cutienator.QtQuick import QSGGeometry, QSGGeometryNode, QSGImageNode
from cutienator.QtQuick import QSGNinePatchNode, QSGNode, QSGNodeVisitor
from cutienator.QtQuick import QSGOpacityNode, QSGRendererInterface
from cutienator.QtQuick import QSGSimpleTextureNode, QSGTextNode
from cutienator.QtQuick import QSGTexture, QSGTransformNode

from tests.kept_test import KeptTest

RED, LIME, BLUE = QColor('red'), QColor('lime'), QColor('blue')
WHITE = QColor('white')
FILTER = QSGTexture.Filtering


class Drawn(QQuickItem):
  """An item that has a function build its nodes, once."""

  def __init__(self, build: Callable) -> None:
    """It has something to draw."""
    super().__init__()
    self.build, self.failed, self.count = build, [], 0  # type: Any
    self.setFlag(QQuickItem.Flag.ItemHasContents)
    self.setSize(QSizeF(60., 40.))

  def updatePaintNode(self, node: Any, data: Any) -> Any:
    """Builds what is drawn below one node."""
    self.count += 1
    if node is None:
      node = QSGNode()
      try:
        self.build(self.window(), node)
      except Exception as exception:
        self.failed.append(exception)
    return node


class Walk(QSGNodeVisitor):
  """Goes through nodes, and notes them."""

  def __init__(self) -> None:
    """It has seen none."""
    super().__init__()
    self.seen = []  # type: List[Any]


def noting(name: str) -> Callable:
  """Gives a function of Walk that notes the node, and hands it on."""

  def own(self, node: Any) -> None:
    """Notes it."""
    self.seen.append((name, node))
    getattr(super(Whole, self), name)(node)

  own.__name__ = name
  return own


STEPS = [begin + kind for kind in (
    'TransformNode', 'ClipNode', 'GeometryNode', 'OpacityNode')
    for begin in ('enter', 'leave')]
Whole = type(Walk)('Whole', (Walk,), {
    '__module__': __name__, '__qualname__': 'Whole',
    **{name: noting(name) for name in STEPS + ['visitChildren']}})


class TestNodesDrawn(KeptTest):
  """QSGTextNode, QSGImageNode, QSGRectangleNode, QSGNinePatchNode."""

  @classmethod
  def setUpClass(cls) -> None:
    """The scene is drawn by the processor."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def drawn(self, build: Callable) -> QImage:
    """Has the nodes built and drawn, and gives the picture of 60 by 40."""
    one, item, frames = QQuickWindow(), Drawn(build), []
    one.setColor(WHITE)
    one.resize(60, 40)
    item.setParentItem(one.contentItem())
    one.frameSwapped.connect(lambda: frames.append(1))
    one.show()
    self.until(lambda: frames and item.count)
    picture = one.grabWindow()
    for each in item.failed:
      raise each
    one.close()
    return picture

  @staticmethod
  def halves() -> QImage:
    """An image, red to the left and green to the right, white below."""
    image = QImage(20, 20, QImage.Format.Format_ARGB32)
    for x in range(20):
      for y in range(20):
        image.setPixelColor(
            x, y, WHITE if y > 9 else RED if x < 10 else LIME)
    return image

  def dots(self, image: QImage, *places: Any) -> List[str]:
    """Gives the colors at some places of a picture of 60 by 40."""
    ratio = image.width() / 60
    return [image.pixelColor(int(x * ratio), int(y * ratio)).name()
            for x, y in places]

  def test_text_settings(self) -> None:
    """Each is read back."""
    counts = []  # type: List[int]

    def build(window: Any, root: Any) -> None:
      """Sets all that a node of text has."""
      one = window.createTextNode()
      self.assertIsInstance(one, QSGTextNode)
      root.appendChildNode(one)
      for number, name in enumerate((
          'color', 'styleColor', 'linkColor', 'selectionColor',
          'selectionTextColor')):
        self.assertKept(
            one, name, QColor(number, 2, 3), QColor(4, number, 6))
      styles, kinds = QSGTextNode.TextStyle, QSGTextNode.RenderType
      self.assertEqual(one.textStyle(), styles.Normal)
      self.assertKept(one, 'textStyle', styles.Outline, styles.Raised,
                      styles.Sunken, styles.Normal)
      self.assertKept(one, 'renderType', kinds.NativeRendering,
                      kinds.CurveRendering, kinds.QtRendering)
      self.assertEqual(one.renderTypeQuality(), -1)
      self.assertKept(one, 'renderTypeQuality', 52, 104)
      self.assertKept(one, 'filtering', FILTER.Linear, FILTER.Nearest)
      self.assertEqual(one.viewport(), QRectF())
      self.assertKept(one, 'viewport', QRectF(1., 2., 30., 40.))
      counts.append(one.childCount())

    self.drawn(build)
    self.assertEqual(counts, [0])

  def test_text(self) -> None:
    """A line and a document are drawn in the colors that were set."""
    held, counts, ends = [], [], []  # type: Any

    def build(window: Any, root: Any) -> None:
      """Of two blocks the second is chosen: blue on green, and the first
      is red."""
      font = QFont()
      font.setPixelSize(30)
      layout = QTextLayout('\u2588\u2588', font)
      layout.beginLayout()
      line = layout.createLine()
      self.assertIsInstance(line, QTextLine)
      line.setPosition(QPointF(0., 0.))
      layout.endLayout()
      one = window.createTextNode()
      root.appendChildNode(one)
      one.setColor(RED)
      one.setSelectionColor(LIME)
      one.setSelectionTextColor(BLUE)
      one.addTextLayout(QPointF(0., 0.), layout)
      counts.append(one.childCount())
      one.clear()
      counts.append(one.childCount())
      one.addTextLayout(QPointF(0., 0.), layout, 1, 1)
      paper = QTextDocument()
      paper.setPlainText('hay')
      other = window.createTextNode()
      root.appendChildNode(other)
      other.addTextDocument(QPointF(0., 30.), paper)
      counts.append(other.childCount())
      ends.extend((line.cursorToX(1), line.naturalTextWidth()))
      held.extend((layout, paper))

    picture = self.drawn(build)
    self.assertGreater(counts[0], 0)
    self.assertEqual(counts[1], 0)
    self.assertGreater(counts[2], 0)
    ratio = picture.width() / 60
    first, second = [
        [picture.pixelColor(int(x * ratio), int(y * ratio))
         for x in range(int(begin) + 1, int(min(end, 60.)) - 1)
         for y in range(25)] for begin, end in (
             (0., ends[0]), (ends[0], ends[1]))]
    #  The glyphs are the font's: a block hides what lies behind it, and an
    #  empty frame, where the font has none, does not.
    chosen = {LIME.name(), BLUE.name()}
    self.assertFalse(chosen & {each.name() for each in first})
    self.assertTrue([each for each in first if each.red() > 200
                     and each.green() < 100 and each.blue() < 100])
    self.assertTrue(chosen & {each.name() for each in second})
    self.assertNotIn(RED.name(), {each.name() for each in second})

  def test_images(self) -> None:
    """A part of an image is drawn, and turned over."""
    held, modes = [], QSGImageNode.TextureCoordinatesTransformFlag

    def build(window: Any, root: Any) -> None:
      """Four times the same image."""
      texture = window.createTextureFromImage(self.halves())
      held.append(texture)
      made = []
      for number in range(4):
        one = window.createImageNode()
        self.assertIsInstance(one, QSGImageNode)
        self.assertIsNone(one.texture())
        one.setTexture(texture)
        self.assertIs(one.texture(), texture)
        self.assertFalse(one.ownsTexture())
        one.setRect(float(number * 15), 0., 10., 20.)
        self.assertEqual(one.rect(), QRectF(number * 15., 0., 10., 20.))
        one.setSourceRect(QRectF(0., 0., 20., 20.))
        self.assertEqual(one.sourceRect(), QRectF(0., 0., 20., 20.))
        self.assertKept(one, 'filtering', FILTER.Linear, FILTER.Nearest)
        root.appendChildNode(one)
        made.append(one)
      made[1].setSourceRect(10., 0., 5., 10.)
      self.assertEqual(made[1].sourceRect(), QRectF(10., 0., 5., 10.))
      for one, mode in ((made[2], modes.MirrorHorizontally),
                        (made[3], modes.MirrorVertically)):
        one.setTextureCoordinatesTransform(mode)
        self.assertEqual(one.textureCoordinatesTransform(), mode)

    red, lime, white = RED.name(), LIME.name(), WHITE.name()
    self.assertEqual(
        self.dots(self.drawn(build), (2, 5), (8, 5), (5, 15), (17, 5),
                  (23, 15), (32, 5), (38, 5), (47, 5), (47, 15), (53, 15)),
        [red, lime, white, lime, lime, lime, red, white, red, lime])

  def test_texture_owned(self) -> None:
    """A node may take its texture with it."""

    def build(window: Any, root: Any) -> None:
      """One that owns, and one that does not any more."""
      for number, owns in enumerate((True, False)):
        one = window.createImageNode()
        texture = window.createTextureFromImage(self.halves())
        one.setTexture(texture)
        one.setRect(QRectF(number * 20., 0., 20., 20.))
        one.setSourceRect(QRectF(0., 0., 20., 20.))
        one.setOwnsTexture(True)
        self.assertTrue(one.ownsTexture())
        one.setOwnsTexture(owns)
        self.assertEqual(one.ownsTexture(), owns)
        held.append(texture)
        root.appendChildNode(one)

    held = []  # type: List[Any]
    self.assertEqual(self.dots(self.drawn(build), (2, 5), (35, 5)),
                     [RED.name(), LIME.name()])

  def test_boxes(self) -> None:
    """A box has a place and a color; a frame keeps its corners."""
    held = []  # type: List[Any]

    def build(window: Any, root: Any) -> None:
      """A box to the left, a frame to the right."""
      one = window.createRectangleNode()
      one.setRect(2., 3., 10., 20.)
      self.assertEqual(one.rect(), QRectF(2., 3., 10., 20.))
      one.setColor(RED)
      self.assertEqual(one.color(), RED)
      root.appendChildNode(one)
      image = QImage(8, 8, QImage.Format.Format_ARGB32)
      image.fill(LIME)
      for x in range(2, 6):
        for y in range(2, 6):
          image.setPixelColor(x, y, BLUE)
      for number, ratio in enumerate((1., 2.)):
        frame = window.createNinePatchNode()
        self.assertIsInstance(frame, QSGNinePatchNode)
        #  Each takes its texture with it as it goes.
        texture = window.createTextureFromImage(image)
        held.append(texture)
        frame.setTexture(texture)
        frame.setBounds(QRectF(20. + 20 * number, 0., 16., 16.))
        frame.setPadding(2., 2., 2., 2.)
        frame.setDevicePixelRatio(ratio)
        frame.update()
        root.appendChildNode(frame)

    picture = self.drawn(build)
    lime, blue = LIME.name(), BLUE.name()
    self.assertEqual(
        self.dots(picture, (5, 5), (1, 5), (11, 22), (13, 5)),
        [RED.name(), WHITE.name(), RED.name(), WHITE.name()])
    self.assertEqual(
        self.dots(picture, (20, 0), (21, 8), (24, 4), (28, 8), (35, 15),
                  (40, 0), (48, 8)),
        [lime, lime, blue, blue, lime, lime, blue])

  def test_geometry_of_an_image(self) -> None:
    """Where the corners of an image go, by the numbers."""
    given, modes = [], QSGImageNode.TextureCoordinatesTransformFlag

    def corners(geometry: Any) -> List[Any]:
      """The corners, each with its place in the texture."""
      return [(one.x, one.y, one.tx, one.ty)
              for one in geometry.vertexDataAsTexturedPoint2D()]

    def build(window: Any, root: Any) -> None:
      """Has them reckoned."""
      texture = window.createTextureFromImage(self.halves())
      place = QRectF(1., 2., 30., 40.)
      for part, mode in (
          (QRectF(5., 0., 10., 20.), modes.NoTransform),
          (QRectF(5., 0., 10., 20.), modes.MirrorHorizontally),
          (QRectF(), modes.MirrorVertically)):
        shape = QSGGeometry(
            QSGGeometry.defaultAttributes_TexturedPoint2D(), 4)
        QSGImageNode.rebuildGeometry(shape, texture, place, part, mode)
        given.append(corners(shape))
      shape = QSGGeometry(
          QSGGeometry.defaultAttributes_TexturedPoint2D(), 4)
      QSGNinePatchNode.rebuildGeometry(
          texture, shape, QVector4D(2., 3., 4., 5.), place, 1.)
      given.append((shape.vertexCount(), shape.indexCount(),
                    corners(shape)))

    self.drawn(build)
    self.assertEqual(given[0], [
        (1., 2., .25, 0.), (1., 42., .25, 1.), (31., 2., .75, 0.),
        (31., 42., .75, 1.)])
    self.assertEqual(given[1], [
        (1., 2., .75, 0.), (1., 42., .75, 1.), (31., 2., .25, 0.),
        (31., 42., .25, 1.)])
    self.assertEqual(given[2], [
        (1., 2., 0., 1.), (1., 42., 0., 0.), (31., 2., 1., 1.),
        (31., 42., 1., 0.)])
    self.assertEqual(given[3][:2], (16, 28))
    for number, wanted in ((0, (1., 2., 0., 0.)), (5, (3., 5., .1, .15)),
                           (10, (27., 37., .8, .75)),
                           (15, (31., 42., 1., 1.))):
      for found, value in zip(given[3][2][number], wanted):
        self.assertAlmostEqual(found, value, places=5)

  def test_simple_texture(self) -> None:
    """The node a program makes itself draws an image too."""
    held = []  # type: List[Any]

    def build(window: Any, root: Any) -> None:
      """The right half of an image."""
      texture = window.createTextureFromImage(self.halves())
      held.append(texture)
      one = QSGSimpleTextureNode()
      one.setTexture(texture)
      self.assertIs(one.texture(), texture)
      one.setFiltering(FILTER.Nearest)
      one.setRect(QRectF(10., 10., 20., 20.))
      one.setSourceRect(QRectF(10., 0., 10., 10.))
      root.appendChildNode(one)

    self.assertEqual(
        self.dots(self.drawn(build), (5, 15), (12, 12), (28, 28), (35, 15)),
        [WHITE.name(), LIME.name(), LIME.name(), WHITE.name()])

  def test_textures(self) -> None:
    """How a texture is read, and where a part of it lies."""

    def build(window: Any, root: Any) -> None:
      """Sets all that a texture has."""
      one = window.createTextureFromImage(self.halves())
      held.append(one)
      self.assertKept(one, 'filtering', FILTER.Linear, FILTER.Nearest)
      self.assertKept(one, 'mipmapFiltering', FILTER.Nearest, FILTER.Linear,
                      FILTER.NULL)
      levels, wraps = QSGTexture.AnisotropyLevel, QSGTexture.WrapMode
      self.assertEqual(one.anisotropyLevel(), levels.AnisotropyNone)
      self.assertKept(one, 'anisotropyLevel', levels.Anisotropy4x,
                      levels.Anisotropy16x)
      self.assertEqual(one.horizontalWrapMode(), wraps.ClampToEdge)
      self.assertKept(one, 'horizontalWrapMode', wraps.Repeat,
                      wraps.MirroredRepeat)
      self.assertEqual(one.verticalWrapMode(), wraps.ClampToEdge)
      self.assertKept(one, 'verticalWrapMode', wraps.MirroredRepeat,
                      wraps.Repeat)
      self.assertEqual(one.horizontalWrapMode(), wraps.MirroredRepeat)
      self.assertEqual(one.textureSize(), QSize(20, 20))
      self.assertFalse(one.hasMipmaps())
      self.assertFalse(one.isAtlasTexture())
      self.assertEqual(
          one.normalizedTextureSubRect(), QRectF(0., 0., 1., 1.))
      self.assertEqual(
          one.convertToNormalizedSourceRect(QRectF(5., 10., 10., 5.)),
          QRectF(.25, .5, .5, .25))
      #  The kind of texture that is drawn with no card has no key at all.
      self.assertEqual(one.comparisonKey(), 0)

    held = []  # type: List[Any]
    self.drawn(build)

  def test_box_of_qml(self) -> None:
    """An item QML made builds its node for an item of the program."""
    engine, nodes = QQmlEngine(), []
    component = QQmlComponent(engine)
    component.setData(b'import QtQuick\nRectangle { x: 90; width: 20; '
                      b'height: 10; color: "red" }\n', QUrl())
    self.assertEqual(component.errorString(), '')
    box = component.create()

    class Asks(Drawn):
      """Has the box build what is drawn here."""

      def updatePaintNode(self, node: Any, data: Any) -> Any:
        """Asks it."""
        self.count += 1
        nodes.append(box.updatePaintNode(node, data))
        return nodes[-1]

    one, item, frames = QQuickWindow(), Asks(lambda: None), []
    one.setColor(WHITE)
    one.resize(60, 40)
    for each in (item, box):
      each.setParentItem(one.contentItem())
    one.frameSwapped.connect(lambda: frames.append(1))
    one.show()
    self.until(lambda: frames and nodes)
    self.assertIsInstance(nodes[0], QSGNode)
    self.assertEqual(self.dots(one.grabWindow(), (5, 5), (15, 5), (30, 5)),
                     [RED.name(), RED.name(), WHITE.name()])
    one.close()

  def test_walked(self) -> None:
    """One that goes through nodes comes to each, from above, and back."""
    move, clip, fade = QSGTransformNode(), QSGClipNode(), QSGOpacityNode()
    shape, last, top = QSGGeometryNode(), QSGNode(), QSGNode()
    top.appendChildNode(move)
    move.appendChildNode(clip)
    clip.appendChildNode(shape)
    top.appendChildNode(last)
    top.insertChildNodeAfter(fade, move)
    self.assertIs(move.nextSibling(), fade)
    self.assertIs(fade.nextSibling(), last)
    self.assertEqual(top.childCount(), 3)
    matrix = QMatrix4x4()
    matrix.translate(3., 4.)
    move.setMatrix(matrix)
    walk = Whole()
    walk.visitNode(top)
    self.assertEqual([name for name, _ in walk.seen], [
        'visitChildren', 'enterTransformNode', 'visitChildren',
        'enterClipNode', 'visitChildren', 'enterGeometryNode',
        'visitChildren', 'leaveGeometryNode', 'leaveClipNode',
        'leaveTransformNode', 'enterOpacityNode', 'visitChildren',
        'leaveOpacityNode', 'visitChildren'])
    wanted = [top, move, move, clip, clip, shape, shape, shape, clip, move,
              fade, fade, fade, last]
    for (name, found), one in zip(walk.seen, wanted):
      with self.subTest(name=name):
        self.assertIs(found, one)
    #  Asked for the children alone, the node itself is not entered.
    del walk.seen[:]
    walk.visitChildren(move)
    self.assertEqual(walk.seen[1], ('enterClipNode', clip))
    self.assertEqual(len(walk.seen), 7)
    #  One that notes nothing goes the same way, and leaves all as it was.
    QSGNodeVisitor().visitNode(top)
    self.assertEqual(top.childCount(), 3)
