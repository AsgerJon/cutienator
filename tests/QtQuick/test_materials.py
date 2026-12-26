"""
TestMaterials has a program write what tells a graphics card how to draw:
materials, their shaders, textures, and nodes that draw by themselves. By
hand: Qt calls them while it draws a frame, and Charon draws none. The
backend is the one of Qt that draws nothing, and still asks for all.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
from typing import Any, List

from cutienator.QtCore import QRect, QRectF, QSize
from cutienator.QtGui import QColor, QImage, QMatrix4x4, QRhiCommandBuffer
from cutienator.QtQuick import QQuickWindow, QSGClipNode
from cutienator.QtQuick import QSGDynamicTexture, QSGGeometry
from cutienator.QtQuick import QSGGeometryNode, QSGMaterial
from cutienator.QtQuick import QSGMaterialShader, QSGMaterialType
from cutienator.QtQuick import QSGOpacityNode, QSGOpaqueTextureMaterial
from cutienator.QtQuick import QSGRendererInterface, QSGRenderNode
from cutienator.QtQuick import QSGTexture, QSGTransformNode
from cutienator.QtQuick import QSGVertexColorMaterial

from tests.quick_scene import QuickScene

#  Where Qt keeps the shaders of its own materials.
SHADERS = ':/qt-project.org/scenegraph/shaders_ng/'
STAGE, FLAG = QSGMaterialShader.Stage, QSGMaterialShader.Flag
FILTER, WRAP = QSGTexture.Filtering, QSGTexture.WrapMode
MODE = QSGRendererInterface.RenderMode


class Shader(QSGMaterialShader):
  """Notes what Qt asks for, and has a shader of Qt's own answer."""

  def __init__(self, inner: Any, seen: List[Any]) -> None:
    """Takes the shader of Qt."""
    super().__init__()
    self.inner, self.seen, self.failed = inner, seen, []  # type: Any
    self.setShaderFileName(
        STAGE.VertexStage, SHADERS + 'opaquetexture.vert.qsb')
    #  With one view the name is taken as it is.
    self.setShaderFileName(
        STAGE.FragmentStage, SHADERS + 'opaquetexture.frag.qsb', 1)
    self.setFlag(FLAG.UpdatesGraphicsPipelineState)

  def updateUniformData(self, state: Any, new: Any, old: Any) -> bool:
    """Reads all that the state of the frame has."""
    found = {name: getattr(state, name)() for name in (
        'isMatrixDirty', 'isOpacityDirty', 'opacity', 'combinedMatrix',
        'modelViewMatrix', 'projectionMatrix', 'projectionMatrixCount',
        'viewportRect', 'deviceRect', 'determinant', 'devicePixelRatio',
        'dirtyStates')}
    found['first'] = (state.combinedMatrix(0), state.projectionMatrix(0))
    found['samplers'] = [
        self.combinedImageSamplerCount(place) for place in (0, 1, 2, -1)]
    found['size'] = state.uniformData().size()
    plain = QSGMaterialShader.updateUniformData(self, state, new, old)
    changed = self.inner.updateUniformData(state, new, old)
    found['data'] = bytes(state.uniformData())
    self.seen.append(('uniform', found, new, old, plain, changed))
    return changed

  def updateSampledImage(self, state: Any, binding: int, texture: Any,
                         new: Any, old: Any) -> None:
    """Has the shader of Qt write which texture it is."""
    place = ctypes.c_void_p.from_address(texture)
    before = place.value
    super().updateSampledImage(state, binding, texture, new, old)
    between = place.value
    self.inner.updateSampledImage(state, binding, texture, new, old)
    self.seen.append(
        ('image', binding, before, between, place.value, new, old))

  def updateGraphicsPipelineState(self, state: Any, how: Any, new: Any,
                                  old: Any) -> bool:
    """Notes how it is to be drawn, and changes nothing."""
    plain = super().updateGraphicsPipelineState(state, how, new, old)
    copy = QSGMaterialShader.GraphicsPipelineState(how)
    kept = [(one.cullMode, one.blendEnable, one.polygonMode)
            for one in (how, copy)]
    changed = self.inner.updateGraphicsPipelineState(state, how, new, old)
    self.seen.append(('pipeline', kept, new, old, plain, changed))
    return False


class Material(QSGOpaqueTextureMaterial):
  """One of Qt's with a shader of the program."""

  kind = QSGMaterialType()
  seen, held = [], []  # type: Any

  def type(self) -> QSGMaterialType:
    """All of these share their shader."""
    return self.kind

  def createShader(self, mode: Any) -> QSGMaterialShader:
    """Wraps the one of Qt."""
    inner = super().createShader(mode)
    one = Shader(inner, self.seen)
    self.seen.append(('shader', mode, inner))
    self.held.extend((inner, one))
    return one

  def compare(self, other: Any) -> int:
    """Hands it on."""
    said = super().compare(other)
    self.seen.append(('compare', self, other, said))
    return said


class Alone(QSGRenderNode):
  """Draws by itself, and notes what Qt asks."""

  def __init__(self, flags: Any) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.seen, self.asked, self.wanted = [], [], flags  # type: Any

  def changedStates(self) -> Any:
    """It touches the scissors."""
    self.asked.append(('changedStates', super().changedStates()))
    return QSGRenderNode.StateFlag.ScissorState

  def flags(self) -> Any:
    """What it is known to do."""
    self.asked.append(('flags', super().flags()))
    return self.wanted

  def rect(self) -> QRectF:
    """Where it draws."""
    self.asked.append(('rect', super().rect()))
    return QRectF(0., 0., 10., 10.)

  def prepare(self) -> None:
    """Notes that the frame begins."""
    self.seen.append(('prepare', self.inheritedOpacity()))
    super().prepare()

  def render(self, state: Any) -> None:
    """Reads all there is while it draws."""
    self.seen.append(('render', {
        name: getattr(state, name)() for name in (
            'scissorRect', 'scissorEnabled', 'stencilValue',
            'stencilEnabled', 'clipRegion')}, {
        'opacity': self.inheritedOpacity(), 'clip': self.clipList(),
        'matrix': QMatrix4x4(self.matrix()),
        'same': state.projectionMatrix() == self.projectionMatrix(),
        'none': state.get('none'), 'buffer': self.commandBuffer()}))

  def releaseResources(self) -> None:
    """Notes that it is to let go."""
    self.asked.append(('releaseResources', None))
    super().releaseResources()


def shape(place: QRectF) -> QSGGeometry:
  """Gives the four corners of a texture."""
  one = QSGGeometry(QSGGeometry.defaultAttributes_TexturedPoint2D(), 4)
  QSGGeometry.updateTexturedRectGeometry(one, place, QRectF(0., 0., 1., 1.))
  return one


def picture(color: str) -> QImage:
  """Gives an image in one color, with no holes."""
  image = QImage(8, 4, QImage.Format.Format_RGB32)
  image.fill(QColor(color))
  return image


class TestMaterials(QuickScene):
  """QSGMaterial, QSGMaterialShader, QSGRenderNode and QSGTexture."""

  def test_shader(self) -> None:
    """Qt asks the shader of a program for all it needs, each frame."""
    del Material.seen[:]
    window, held = self.scene(), []

    def build(window: Any, root: Any) -> None:
      """A texture, moved."""
      move, matrix = QSGTransformNode(), QMatrix4x4()
      matrix.translate(3., 4.)
      move.setMatrix(matrix)
      node, material = QSGGeometryNode(), Material()
      texture = window.createTextureFromImage(picture('red'))
      self.assertIsNone(material.texture())
      material.setTexture(texture)
      self.assertIs(material.texture(), texture)
      #  What Qt draws at once it moves itself, and says of no matrix.
      material.setFlag(QSGMaterial.Flag.NoBatching)
      material.setFiltering(FILTER.Linear)
      material.setHorizontalWrapMode(WRAP.Repeat)
      corners = shape(QRectF(0., 0., 10., 10.))
      node.setGeometry(corners)
      node.setMaterial(material)
      node.setOpaqueMaterial(material)
      self.assertIs(node.opaqueMaterial(), material)
      root.appendChildNode(move)
      move.appendChildNode(node)
      held.extend((move, material, texture, corners, node))

    item = self.built(build)
    steps = [one[0] for one in Material.seen]
    self.assertEqual(steps[0], 'shader')
    self.assertEqual({*steps}, {'shader', 'uniform', 'image', 'pipeline'})
    by = {one[0]: one for one in reversed(Material.seen)}
    self.assertEqual(by['shader'][1], MODE.RenderMode2D)
    self.assertIsInstance(by['shader'][2], QSGMaterialShader)
    material, texture = held[1], held[2]
    _, found, new, old, plain, changed = by['uniform']
    self.assertIs(new, material)
    self.assertIsNone(old)
    self.assertIs(plain, False)
    self.assertIs(changed, True)
    state = QSGMaterialShader.RenderState.DirtyState
    self.assertTrue(found['isMatrixDirty'] and found['isOpacityDirty'])
    self.assertTrue(found['dirtyStates'] & state.DirtyMatrix)
    self.assertTrue(found['dirtyStates'] & state.DirtyOpacity)
    self.assertEqual(found['opacity'], 1.)
    self.assertEqual(found['viewportRect'], QRect(0, 0, 64, 48))
    self.assertEqual(found['deviceRect'], QRect(0, 0, 64, 48))
    self.assertEqual(found['determinant'], 1.)
    self.assertEqual(found['devicePixelRatio'], 1.)
    self.assertEqual(found['projectionMatrixCount'], 1)
    moved = QMatrix4x4()
    moved.translate(3., 4.)
    self.assertEqual(found['modelViewMatrix'], moved)
    whole = found['projectionMatrix'] * moved
    self.assertEqual(found['combinedMatrix'], whole)
    self.assertEqual(
        found['first'], (whole, found['projectionMatrix']))
    #  Its place on the card is that of the left upper corner, from the
    #  middle, one half of the window being 1.
    self.assertAlmostEqual(whole(0, 3), 3. / 32. - 1.)
    self.assertAlmostEqual(whole(0, 0), 1. / 32.)
    self.assertEqual(found['samplers'], [0, 1, 0, 0])
    self.assertEqual(found['size'], 64)
    self.assertEqual(
        found['data'], b''.join(bytes(ctypes.c_float(value))
                                for value in whole.data()))
    _, binding, before, between, after, new, old = by['image']
    self.assertEqual(binding, 1)
    #  What lies there first may be anything; the plain function leaves it.
    self.assertEqual(between, before)
    self.assertEqual(after, texture.uglySide.getAddress())
    self.assertIs(new, material)
    self.assertEqual(texture.filtering(), FILTER.Linear)
    self.assertEqual(texture.horizontalWrapMode(), WRAP.Repeat)
    self.assertEqual(texture.verticalWrapMode(), WRAP.ClampToEdge)
    _, kept, new, old, plain, changed = by['pipeline']
    modes = QSGMaterialShader.GraphicsPipelineState
    self.assertEqual(kept, [(
        modes.CullMode.CullNone, False, modes.PolygonMode.Fill)] * 2)
    self.assertIs(new, material)
    self.assertFalse(plain)
    self.assertFalse(changed)
    self.assertIsNotNone((window, item))

  def test_compared(self) -> None:
    """Two of a kind are drawn at once if they are the same."""
    del Material.seen[:]
    self.scene()
    held = []  # type: List[Any]

    def build(window: Any, root: Any) -> None:
      """The same texture twice, and another."""
      textures = [window.createTextureFromImage(picture(color))
                  for color in ('red', 'blue')]
      for number, which in enumerate((0, 0, 1)):
        node, material = QSGGeometryNode(), Material()
        material.setTexture(textures[which])
        corners = shape(QRectF(12. * number, 0., 10., 10.))
        node.setGeometry(corners)
        node.setMaterial(material)
        root.appendChildNode(node)
        held.append((node, material, corners, textures[which]))

    self.built(build)
    first, second, third = [one[1] for one in held]
    said = [one for one in Material.seen if one[0] == 'compare']
    self.assertTrue(said)
    for _, one, other, number in said:
      with self.subTest(number=number):
        self.assertIn(one, (first, second, third))
        self.assertEqual(
            number == 0, one.texture() is other.texture())
    #  All stand at one place with one clearness: the first is told of
    #  both, and the next, which are drawn with the same shader, of a new
    #  matrix alone.
    state = QSGMaterialShader.RenderState.DirtyState
    found = [one for one in Material.seen if one[0] == 'uniform']
    self.assertGreater(len(found), 1)
    for _, given, _, old, _, _ in found:
      self.assertIs(given['isOpacityDirty'], old is None)
      self.assertIs(bool(given['dirtyStates'] & state.DirtyOpacity),
                    given['isOpacityDirty'])
      self.assertIs(bool(given['dirtyStates'] & state.DirtyMatrix),
                    given['isMatrixDirty'])
    self.assertEqual(first.compare(second), 0)
    self.assertEqual(second.compare(third), -third.compare(second))
    self.assertIn(third.compare(second), (-1, 1))
    second.setFiltering(FILTER.Linear)
    self.assertEqual(
        second.compare(first), FILTER.Linear.value - FILTER.Nearest.value)

  def test_own_material(self) -> None:
    """A material a program writes whole, and one of Qt compared."""
    kind, held = QSGMaterialType(), []

    class Own(QSGMaterial):
      """All of its own."""

      def __init__(self, number: int) -> None:
        """What sets it apart."""
        super().__init__()
        self.number, self.asked = number, []  # type: Any

      def type(self) -> QSGMaterialType:
        """Its own."""
        return kind

      def createShader(self, mode: Any) -> QSGMaterialShader:
        """The colors of the corners, as Qt draws them."""
        held.append((mode, QSGVertexColorMaterial().createShader(mode)))
        return held[-1][1]

      def compare(self, other: Any) -> int:
        """By the number."""
        self.asked.append((other, super().compare(other)))
        return self.number - other.number

    self.scene()
    made = [Own(3), Own(3), Own(5)]
    corners = []  # type: List[Any]

    def build(window: Any, root: Any) -> None:
      """Three boxes."""
      for number, material in enumerate(made):
        node = QSGGeometryNode()
        one = QSGGeometry(QSGGeometry.defaultAttributes_ColoredPoint2D(), 4)
        QSGGeometry.updateColoredRectGeometry(
            one, QRectF(12. * number, 0., 10., 10.))
        node.setGeometry(one)
        node.setMaterial(material)
        root.appendChildNode(node)
        corners.append((node, one))

    self.built(build)
    self.assertEqual([mode for mode, _ in held], [MODE.RenderMode2D])
    self.assertIsInstance(held[0][1], QSGMaterialShader)
    asked = [one for material in made for one in material.asked]
    self.assertTrue(asked)
    #  Qt goes by where the two lie in memory, and so never says 0.
    self.assertNotIn(0, [said for _, said in asked])
    self.assertEqual({type(other) for other, _ in asked}, {Own})
    one, other = QSGVertexColorMaterial(), QSGVertexColorMaterial()
    self.assertEqual(one.compare(other), 0)

  def test_materials_of_qt(self) -> None:
    """What Qt draws its own boxes with."""
    held = []  # type: List[Any]

    def build(window: Any, root: Any) -> None:
      """Two boxes, and an image."""
      for color in ('red', 'blue'):
        node = window.createRectangleNode()
        node.setRect(QRectF(0., 0., 10., 10.))
        node.setColor(QColor(color))
        root.appendChildNode(node)
        held.append(node)
      for number in range(2):
        node = window.createImageNode()
        node.setTexture(window.createTextureFromImage(picture('red')))
        node.setOwnsTexture(True)
        node.setRect(QRectF(20. + 10. * number, 0., 8., 4.))
        root.appendChildNode(node)
        held.append(node)

    self.scene()
    self.built(build)
    red, blue, image, other = [node.material() for node in held]
    for one in (red, blue, image):
      self.assertIsInstance(one, QSGMaterial)
      self.assertIsInstance(one.type(), QSGMaterialType)
    same = red.type().uglySide.getAddress()
    self.assertEqual(blue.type().uglySide.getAddress(), same)
    self.assertNotEqual(image.type().uglySide.getAddress(), same)
    #  The color lies in the corners of a box: all are drawn at once.
    self.assertEqual(red.compare(red), 0)
    self.assertEqual(red.compare(blue), 0)
    #  Two images are two textures, one of which comes before the other.
    self.assertEqual(image.compare(image), 0)
    self.assertNotEqual(image.compare(other), 0)
    self.assertEqual(image.compare(other), -other.compare(image))
    self.assertIsInstance(
        red.createShader(MODE.RenderMode2D), QSGMaterialShader)

  def test_node_that_draws_itself(self) -> None:
    """It is told where it is, how clear it is and what cuts it off."""
    flags = QSGRenderNode.RenderingFlag
    held = []  # type: List[Any]
    window = self.scene()

    def build(window: Any, root: Any) -> None:
      """Moved, cut off and half clear."""
      fade, move, clip = QSGOpacityNode(), QSGTransformNode(), QSGClipNode()
      fade.setOpacity(.5)
      matrix = QMatrix4x4()
      matrix.translate(3., 4.)
      move.setMatrix(matrix)
      clip.setIsRectangular(True)
      clip.setClipRect(QRectF(1., 2., 5., 6.))
      corners = QSGGeometry(QSGGeometry.defaultAttributes_Point2D(), 4)
      QSGGeometry.updateRectGeometry(corners, QRectF(1., 2., 5., 6.))
      clip.setGeometry(corners)
      node = Alone(flags.BoundedRectRendering | flags.NoExternalRendering)
      root.appendChildNode(fade)
      fade.appendChildNode(move)
      move.appendChildNode(clip)
      clip.appendChildNode(node)
      held.extend((node, clip, corners, fade, move))

    self.built(build)
    node, clip = held[:2]
    self.assertEqual([one[0] for one in node.seen], ['prepare', 'render'])
    self.assertEqual(node.seen[0][1], .5)
    _, state, own = node.seen[1]
    #  The card counts from below: 48 less 4, less 2 and less 6.
    self.assertEqual(state, {
        'scissorRect': QRect(4, 36, 5, 6), 'scissorEnabled': True,
        'stencilValue': 0, 'stencilEnabled': False, 'clipRegion': None})
    self.assertEqual(own['opacity'], .5)
    self.assertIs(own['clip'], clip)
    moved = QMatrix4x4()
    moved.translate(3., 4.)
    self.assertEqual(own['matrix'], moved)
    self.assertTrue(own['same'])
    self.assertIsNone(own['none'])
    self.assertIsInstance(own['buffer'], QRhiCommandBuffer)
    #  When the frame is over nothing of it is left.
    self.assertIsNone(node.matrix())
    self.assertIsNone(node.clipList())
    asked = dict(node.asked)
    self.assertFalse(asked['changedStates'])
    #  Until 2026-12-26 Qt never reached the 'flags' of a program (P360).
    self.assertIn('flags', asked)
    self.assertFalse(asked['flags'])
    self.assertNotIn('releaseResources', asked)
    node.releaseResources()
    self.assertIn('releaseResources', dict(node.asked))
    self.assertIsNotNone(window)

  def test_node_cut_off_by_a_shape(self) -> None:
    """What is no box cuts it off by a pattern, which has a number."""
    flags, held = QSGRenderNode.RenderingFlag, []
    self.scene()

    def build(window: Any, root: Any) -> None:
      """Within three corners."""
      clip = QSGClipNode()
      clip.setIsRectangular(False)
      corners = QSGGeometry(QSGGeometry.defaultAttributes_Point2D(), 3)
      for point, (x, y) in zip(corners.vertexDataAsPoint2D(), (
          (0., 0.), (20., 0.), (0., 20.))):
        point.set(x, y)
      clip.setGeometry(corners)
      node = Alone(flags.BoundedRectRendering | flags.NoExternalRendering)
      root.appendChildNode(clip)
      clip.appendChildNode(node)
      held.extend((node, clip, corners))

    self.built(build)
    state = held[0].seen[1][1]
    self.assertEqual((
        state['scissorEnabled'], state['stencilEnabled'],
        state['stencilValue']), (False, True, 1))

  def test_state_of_a_program(self) -> None:
    """A program may write the state itself, and hand it to a node."""
    matrix = QMatrix4x4()
    matrix.scale(2.)

    class State(QSGRenderNode.RenderState):
      """One that is cut off nowhere."""

      def projectionMatrix(self) -> QMatrix4x4:
        """Twice as large."""
        return matrix

      def scissorRect(self) -> QRect:
        """Where it would be cut off."""
        return QRect(1, 2, 3, 4)

      def scissorEnabled(self) -> bool:
        """It is not."""
        return False

      def stencilValue(self) -> int:
        """What the pattern would be."""
        return 7

      def stencilEnabled(self) -> bool:
        """There is one."""
        return True

      def clipRegion(self) -> Any:
        """There is none."""
        return None

      def get(self, name: str) -> Any:
        """Hands it on."""
        return super().get(name)

    node, state = Alone(QSGRenderNode.RenderingFlags()), State()
    self.assertIsNone(state.get('anything'))
    node.render = lambda given: node.seen.append((
        given.scissorRect(), given.stencilValue(),
        given.projectionMatrix()))
    node.render(state)
    self.assertEqual(node.seen, [(QRect(1, 2, 3, 4), 7, matrix)])

  def test_textures(self) -> None:
    """Small textures lie in a large one, unless they are asked not to."""
    window = self.scene()
    made, kinds = [], QQuickWindow.CreateTextureOption

    def build(window: Any, root: Any) -> None:
      """Three of them."""
      made.append(window.createTextureFromImage(picture('red')))
      made.append(window.createTextureFromImage(picture('blue')))
      made.append(window.createTextureFromImage(
          picture('lime'), kinds.TextureCanUseAtlas))

    self.built(build)
    one, other, part = made
    self.assertNotEqual(one.comparisonKey(), 0)
    self.assertEqual(one.comparisonKey(), one.comparisonKey())
    self.assertNotEqual(one.comparisonKey(), other.comparisonKey())
    self.assertFalse(one.isAtlasTexture())
    self.assertEqual(one.normalizedTextureSubRect(), QRectF(0., 0., 1., 1.))
    self.assertTrue(part.isAtlasTexture())
    self.assertEqual(part.textureSize(), QSize(8, 4))
    place = part.normalizedTextureSubRect()
    self.assertLess(place.width(), 1.)
    self.assertGreater(place.width(), 0.)
    half = part.convertToNormalizedSourceRect(QRectF(4., 0., 4., 4.))
    self.assertAlmostEqual(half.left(), place.center().x())
    self.assertAlmostEqual(half.right(), place.right())
    self.assertAlmostEqual(half.top(), place.top())
    self.assertFalse(one.hasMipmaps())
    one.setMipmapFiltering(FILTER.Linear)
    self.assertTrue(one.hasMipmaps())
    self.assertIsNotNone(window)

  def test_nodes_of_images(self) -> None:
    """How an image is read where it is drawn smaller or aslant."""
    held = []  # type: List[Any]

    def build(window: Any, root: Any) -> None:
      """Sets what the node has, and what it is drawn with."""
      one = window.createImageNode()
      texture = window.createTextureFromImage(picture('red'))
      one.setTexture(texture)
      one.setRect(QRectF(0., 0., 8., 4.))
      one.setSourceRect(QRectF(0., 0., 8., 4.))
      level = QSGTexture.AnisotropyLevel
      self.assertEqual(one.mipmapFiltering(), FILTER.NULL)
      self.assertEqual(one.anisotropyLevel(), level.AnisotropyNone)
      self.assertKept(one, 'mipmapFiltering', FILTER.Nearest, FILTER.Linear)
      self.assertKept(
          one, 'anisotropyLevel', level.Anisotropy2x, level.Anisotropy8x)
      self.assertEqual(one.mipmapFiltering(), FILTER.Linear)
      self.assertEqual(one.filtering(), FILTER.Nearest)
      root.appendChildNode(one)
      held.append((one, texture))

    self.scene()
    self.built(build)
    #  As it was drawn the texture was told.
    texture = held[0][1]
    self.assertEqual(texture.mipmapFiltering(), FILTER.Linear)
    self.assertEqual(
        texture.anisotropyLevel(), QSGTexture.AnisotropyLevel.Anisotropy8x)

  def test_frame(self) -> None:
    """The corners of a frame are as many dots of the image as it says:
    twice as many where one of the window is two of the image."""
    held = []  # type: List[Any]

    def build(window: Any, root: Any) -> None:
      """The same frame, by two ratios."""
      for ratio in (1., 2.):
        one = window.createNinePatchNode()
        texture = window.createTextureFromImage(picture('red'))
        #  The node takes its texture with it as it goes.
        one.setTexture(texture)
        one.setBounds(QRectF(10., 20., 30., 15.))
        one.setPadding(1., .5, 2., 1.)
        one.setDevicePixelRatio(ratio)
        one.update()
        root.appendChildNode(one)
        held.append((one, texture))

    self.scene()
    self.built(build)
    for (one, _), wanted in zip(held, (
        ((11., 20.5, .125, .125), (38., 34., .75, .75)),
        ((11., 20.5, .25, .25), (38., 34., .5, .5)))):
      corners = one.geometry().vertexDataAsTexturedPoint2D()
      self.assertEqual([(corners[at].x, corners[at].y, corners[at].tx,
                         corners[at].ty) for at in (5, 10)], [*wanted])

  def test_texture_of_a_program(self) -> None:
    """What a program says of its texture is what Qt reckons with."""

    class Own(QSGDynamicTexture):
      """The lower right quarter of a larger one."""

      changed = False

      def comparisonKey(self) -> int:
        """Its number."""
        return 7

      def textureSize(self) -> QSize:
        """How large it is."""
        return QSize(10, 20)

      def hasAlphaChannel(self) -> bool:
        """It has no holes."""
        return False

      def hasMipmaps(self) -> bool:
        """Nor smaller ones."""
        return False

      def isAtlasTexture(self) -> bool:
        """Hands it on, and says otherwise."""
        return not super().isAtlasTexture()

      def normalizedTextureSubRect(self) -> QRectF:
        """The quarter of what Qt says."""
        whole = super().normalizedTextureSubRect()
        return QRectF(whole.center(), whole.bottomRight())

      def updateTexture(self) -> bool:
        """Says whether it had to."""
        self.changed = not self.changed
        return self.changed

    one = Own()
    self.assertTrue(one.isAtlasTexture())
    self.assertEqual(
        one.normalizedTextureSubRect(), QRectF(.5, .5, .5, .5))
    self.assertEqual(
        one.convertToNormalizedSourceRect(QRectF(5., 0., 5., 10.)),
        QRectF(.75, .5, .25, .25))
    self.assertEqual([one.updateTexture() for _ in range(3)],
                     [True, False, True])
    self.assertIsInstance(one, QSGTexture)
