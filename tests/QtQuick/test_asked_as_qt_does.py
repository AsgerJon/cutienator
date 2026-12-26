"""
TestAskedAsQtDoes calls what Qt calls of items, nodes and what draws them
the way it goes for those Qt made itself: Python asks C++, and C++ asks the
object. By hand: Qt hands out none of them, so each is one of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QEvent, QPoint, QRectF, QSize
from cutienator.QtGui import QColor, QGuiApplication, QImage, QMatrix4x4
from cutienator.QtGui import QOffscreenSurface, QOpenGLContext, QPainter
from cutienator.QtGui import QWindow
from cutienator.QtQuick import QNativeInterface, QQuickAsyncImageProvider
from cutienator.QtQuick import QQuickFramebufferObject, QQuickImageResponse
from cutienator.QtQuick import QQuickItem, QQuickPaintedItem
from cutienator.QtQuick import QQuickRenderControl, QQuickRhiItem
from cutienator.QtQuick import QQuickRhiItemRenderer, QQuickTextureFactory
from cutienator.QtQuick import QQuickTransform, QQuickWindow, QSGClipNode
from cutienator.QtQuick import QSGDynamicTexture, QSGGeometry
from cutienator.QtQuick import QSGGeometryNode, QSGImageNode
from cutienator.QtQuick import QSGMaterialShader, QSGNinePatchNode, QSGNode
from cutienator.QtQuick import QSGNodeVisitor, QSGOpacityNode
from cutienator.QtQuick import QSGOpaqueTextureMaterial, QSGRectangleNode
from cutienator.QtQuick import QSGRendererInterface, QSGRenderNode
from cutienator.QtQuick import QSGTexture, QSGTextureProvider
from cutienator.QtQuick import QSGTransformNode
from cutienator.QtQuick import QSGVertexColorMaterial
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written

CHANGE, VALUE = QQuickItem.ItemChange, QQuickItem.ItemChangeData
RENDER = QQuickFramebufferObject.Renderer
PIPELINE = QSGMaterialShader.GraphicsPipelineState


class TestAskedAsQtDoes(AskedThroughCpp):
  """Items, their renderers, nodes, materials and what gives pictures."""

  @classmethod
  def setUpClass(cls) -> None:
    """Items want an application."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_visitor(self) -> None:
    """Each node of a small tree is entered and left, in its turn."""
    names = [begin + kind for kind in (
        'TransformNode', 'ClipNode', 'GeometryNode', 'OpacityNode')
        for begin in ('enter', 'leave')]
    kinds = {'TransformNode': QSGTransformNode, 'ClipNode': QSGClipNode,
             'GeometryNode': QSGGeometryNode, 'OpacityNode': QSGOpacityNode}
    for name in names:
      self.asked(QSGNodeVisitor, name, kinds[name[5:]]())
    root, move, clip = QSGNode(), QSGTransformNode(), QSGClipNode()
    shape, fade = QSGGeometryNode(), QSGOpacityNode()
    root.appendChildNode(move)
    move.appendChildNode(clip)
    move.appendChildNode(shape)
    root.appendChildNode(fade)
    kind = written(QSGNodeVisitor, **{name: None for name in names})
    one = kind()
    within = [
        ('enterClipNode', clip), ('leaveClipNode', clip),
        ('enterGeometryNode', shape), ('leaveGeometryNode', shape)]
    whole = [('enterTransformNode', move), *within,
             ('leaveTransformNode', move), ('enterOpacityNode', fade),
             ('leaveOpacityNode', fade)]
    for name, node, wanted in (
        ('visitNode', root, whole), ('visitChildren', root, whole),
        ('visitNode', move, whole[:6]), ('visitChildren', move, within),
        ('visitChildren', clip, [])):
      with self.subTest(name=name, node=node):
        del kind.heard[:]
        with asQts(one):
          getattr(QSGNodeVisitor, name)(one, node)
        self.assertEqual([word for word, _ in kind.heard],
                         [word for word, _ in wanted])
        for (_, given), (_, each) in zip(kind.heard, wanted):
          self.assertIs(given[0], each)

  def test_visitor_overruled(self) -> None:
    """What walks on is a function of the program too."""
    root = QSGNode()
    self.asked(QSGNodeVisitor, 'visitNode', root)
    self.asked(QSGNodeVisitor, 'visitChildren', root)

  def test_node_that_draws(self) -> None:
    """QSGRenderNode: what it says of itself, and that it is to draw."""
    base = QSGRenderNode
    states, flags = base.StateFlag, base.RenderingFlag
    self.asked(base, 'changedStates',
               answer=states.StencilState | states.ColorState)
    self.asked(base, 'flags',
               answer=flags.DepthAwareRendering | flags.OpaqueRendering)
    self.asked(base, 'rect', answer=QRectF(1., 2., 3., 4.))
    self.asked(base, 'prepare')
    self.asked(base, 'releaseResources')
    state = written(base.RenderState)()
    self.asked(base, 'render', state)
    #  What Qt says for a program that writes no more than 'render'.
    one = written(base)()
    for isOurs in (False, True):
      with self.subTest(isOurs=isOurs):
        one.uglySide.__is_ours__ = isOurs
        self.assertEqual(one.changedStates(), base.StateFlags())
        self.assertEqual(one.flags(), base.RenderingFlags())
        self.assertEqual(one.rect(), QRectF())
        self.assertIsNone(one.prepare())
        self.assertIsNone(one.releaseResources())

  def items(self, base: type, **more: Any) -> None:
    """Asks an item what each of the three that hand on a texture is
    asked."""
    provider, node = written(QSGTextureProvider)(), QSGNode()
    self.held = [provider, node]  # type: List[Any]
    self.asked(base, 'isTextureProvider', answer=False, **more)
    self.asked(base, 'textureProvider', answer=provider, **more)
    self.asked(base, 'updatePaintNode', None, None, answer=node, **more)
    self.asked(base, 'releaseResources', **more)
    one = written(base, **more)()
    with asQts(one):
      self.assertIs(base.isTextureProvider(one), True)

  def test_item_of_a_card(self) -> None:
    """QQuickRhiItem and QQuickRhiItemRenderer."""
    base = QQuickRhiItem
    self.items(base)
    renderer = written(QQuickRhiItemRenderer)()
    self.held.append(renderer)
    self.asked(base, 'createRenderer', answer=renderer)
    self.asked(base, 'event', QEvent(QEvent.Type.Show), answer=True)
    self.asked(base, 'geometryChange', QRectF(1., 2., 3., 4.),
               QRectF(5., 6., 7., 8.))
    item = written(base)()
    self.asked(QQuickRhiItemRenderer, 'synchronize', item)
    #  Qt's own: an event of a program is taken, one of a window is not.
    with asQts(item):
      self.assertIs(
          base.event(item, QEvent(QEvent.Type.User)), True)
      self.assertIs(
          base.event(item, QEvent(QEvent.Type.EnterWhatsThisMode)), False)

  def test_item_painted(self) -> None:
    """QQuickPaintedItem."""
    base = QQuickPaintedItem
    self.items(base)
    image = QImage(4, 4, QImage.Format.Format_RGB32)
    image.fill(QColor('white'))
    painter = QPainter(image)
    self.asked(base, 'paint', painter)
    one = written(base, paint=lambda brush: brush.fillRect(
        0, 0, 2, 4, QColor('red')))()
    with asQts(one):
      base.paint(one, painter)
    painter.end()
    self.assertEqual([image.pixelColor(x, 1).name() for x in (1, 2)],
                     ['#ff0000', '#ffffff'])
    kind = written(base, itemChange=None)
    one = kind()
    del kind.heard[:]
    with asQts(one):
      base.itemChange(one, CHANGE.ItemOpacityHasChanged, VALUE(.25))
    (_, (change, value)), = kind.heard
    self.assertEqual(change, CHANGE.ItemOpacityHasChanged)
    self.assertEqual(value.realValue, .25)

  def test_item_of_opengl(self) -> None:
    """QQuickFramebufferObject and its renderer."""
    base = QQuickFramebufferObject
    self.items(base)
    self.asked(base, 'geometryChange', QRectF(1., 2., 3., 4.),
               QRectF(5., 6., 7., 8.))
    self.asked(RENDER, 'render')
    self.asked(RENDER, 'synchronize', written(base)())
    with asQts(written(RENDER)()) as one:
      with self.assertRaises(RuntimeError):
        RENDER.createFramebufferObject(one, QSize(7, 5))

  def test_framebuffer(self) -> None:
    """What the renderer draws into is made where OpenGL is at hand."""
    if 'QtOpenGL' not in Rituals.getInstalledParts():
      self.skipTest('QtOpenGL is not installed here')
    from cutienator.QtOpenGL import QOpenGLFramebufferObject
    context, surface = QOpenGLContext(), QOffscreenSurface()
    surface.create()
    if not (context.create() and context.makeCurrent(surface)):
      self.skipTest('this machine has no OpenGL')
    self.addCleanup(context.doneCurrent)
    made = QOpenGLFramebufferObject(QSize(7, 5))
    self.asked(RENDER, 'createFramebufferObject', QSize(7, 5), answer=made)
    with asQts(written(RENDER)()) as one:
      own = RENDER.createFramebufferObject(one, QSize(9, 4))
    self.assertIsInstance(own, QOpenGLFramebufferObject)
    self.assertEqual(own.size(), QSize(9, 4))

  def test_window_of_a_control(self) -> None:
    """QQuickRenderControl: a program says where its window is seen."""
    real, base = QWindow(), QQuickRenderControl
    one = self.asked(base, 'renderWindow', QPoint(1, 2), answer=real)
    self.asked(base, 'renderWindow', None, answer=real)
    self.assertIsNotNone(one)

    def shift(place: Any) -> Any:
      """Says where, in the point it is handed."""
      place.setX(12)
      place.setY(34)
      return real

    one, place = written(base, renderWindow=shift)(), QPoint(1, 2)
    with asQts(one):
      self.assertIs(base.renderWindow(one, place), real)
    self.assertEqual(place, QPoint(12, 34))
    plain = base()
    with asQts(plain):
      self.assertIsNone(plain.renderWindow(None))

  def test_pictures(self) -> None:
    """What gives a picture later, and what makes a texture of it."""
    image = QImage(3, 2, QImage.Format.Format_RGB32)
    factory = QQuickTextureFactory.textureFactoryForImage(image)
    base = QQuickImageResponse
    self.asked(base, 'textureFactory', answer=factory)
    self.asked(base, 'errorString', answer='needle')
    self.asked(base, 'cancel')
    plain = written(base)()
    with asQts(plain):
      self.assertEqual(plain.errorString(), '')
      self.assertIsNone(plain.cancel())
    self.asked(QQuickAsyncImageProvider, 'requestImageResponse', 'hay',
               QSize(3, 4), answer=plain)
    for answer in (True, False):
      self.asked(QSGDynamicTexture, 'updateTexture', answer=answer)

  def test_moved(self) -> None:
    """QQuickTransform is handed the matrix it is to change."""
    one = written(QQuickTransform, applyTo=lambda matrix:
                  matrix.translate(3., 4.))()
    matrix, wanted = QMatrix4x4(), QMatrix4x4()
    wanted.translate(3., 4.)
    with asQts(one):
      QQuickTransform.applyTo(one, matrix)
    self.assertEqual(matrix, wanted)
    self.asked(QQuickTransform, 'applyTo', matrix)

  def test_materials_compared(self) -> None:
    """Two materials: by a program, and by Qt."""
    first, second = [
        written(QSGTexture, comparisonKey=key, textureSize=QSize(1, 1),
                hasAlphaChannel=False, hasMipmaps=False)()
        for key in (5, 9)]
    base, linear = QSGOpaqueTextureMaterial, QSGTexture.Filtering.Linear

    def material(texture: Any, *how: Any) -> Any:
      """Gives one with a texture."""
      one = base()
      one.setTexture(texture)
      for each in how:
        one.setFiltering(each)
      return one

    kind = written(base, compare=-7)
    one, other = kind(), material(second)
    one.setTexture(first)
    del kind.heard[:]
    with asQts(one):
      self.assertEqual(base.compare(one, other), -7)
    self.assertIs(kind.heard[0][1][0], other)
    #  By the key of the texture, and then by how it is made smaller.
    with asQts(material(first)) as one:
      self.assertEqual(one.compare(material(first)), 0)
      self.assertEqual(one.compare(other), -1)
      self.assertEqual(one.compare(material(first, linear)), -1)
    with asQts(other):
      self.assertEqual(other.compare(material(first, linear)), 1)
    other = QSGVertexColorMaterial()
    self.asked(QSGVertexColorMaterial, 'compare', other, answer=5)
    with asQts(QSGVertexColorMaterial()) as one:
      #  All of them draw with the colors of the corners.
      self.assertEqual(one.compare(other), 0)

  def test_built_on_what_qt_leaves_open(self) -> None:
    """Three nodes and what tells of a card, each written by a program."""
    where, color = QRectF(1., 2., 3., 4.), QColor('red')
    for base, answers in (
        (QSGRectangleNode, {'rect': where, 'color': color}),
        (QSGImageNode, {'rect': where, 'sourceRect': QRectF(5., 6., 7., 8.),
                        'ownsTexture': True}),
        (QSGNinePatchNode, {})):
      with self.subTest(base=base.__name__):
        one = written(base, **answers)()
        self.assertEqual(one.type(), QSGNode.NodeType.GeometryNodeType)
        with asQts(one):
          for name, answer in answers.items():
            self.assertEqual(getattr(base, name)(one), answer)
    self.asked(QSGNinePatchNode, 'setBounds', where)
    self.asked(QSGNinePatchNode, 'setPadding', 1., 2., 3., 4.)
    base = QSGRendererInterface
    api, shader = base.GraphicsApi, base.ShaderType
    sort, source = base.ShaderCompilationType, base.ShaderSourceType
    one = written(
        base, graphicsApi=api.Vulkan, shaderType=shader.RhiShader,
        shaderCompilationType=base.ShaderCompilationTypes(
            sort.OfflineCompilation),
        shaderSourceType=base.ShaderSourceTypes(
            source.ShaderSourceFile))()
    with asQts(one):
      self.assertEqual(base.graphicsApi(one), api.Vulkan)
      self.assertEqual(base.shaderType(one), shader.RhiShader)
      self.assertEqual(base.shaderCompilationType(one),
                       sort.OfflineCompilation)
      self.assertEqual(base.shaderSourceType(one), source.ShaderSourceFile)
      window = QQuickWindow()
      #  Qt's own has nothing to give.
      self.assertIsNone(base.getResource(
          one, window, base.Resource.DeviceResource))

  def test_made_and_copied(self) -> None:
    """Small structures: made, set, and a copy that goes its own way."""
    one = QQuickWindow.GraphicsStateInfo()
    one.currentFrameSlot, one.framesInFlight = 1, 2
    other = QQuickWindow.GraphicsStateInfo(one)
    one.currentFrameSlot = 0
    self.assertEqual((other.currentFrameSlot, other.framesInFlight), (1, 2))
    one = PIPELINE()
    culls, modes = PIPELINE.CullMode, PIPELINE.PolygonMode
    one.cullMode, one.polygonMode = culls.CullBack, modes.Line
    other = PIPELINE(one)
    one.cullMode = culls.CullFront
    self.assertEqual((other.cullMode, other.polygonMode),
                     (culls.CullBack, modes.Line))
    one = QSGGeometry.Attribute()
    one.position, one.tupleSize = 3, 2
    other = QSGGeometry.Attribute(one)
    one.tupleSize = 4
    self.assertEqual((other.position, other.tupleSize), (3, 2))
    #  They hold nothing: a copy is one more of them.
    for base in (QNativeInterface.QSGOpenGLTexture,
                 QNativeInterface.QSGVulkanTexture):
      with self.subTest(base=base.__name__):
        one = base.TypeInfo()
        other = base.TypeInfo(one)
        self.assertIs(type(other), base.TypeInfo)
        self.assertNotEqual(one.uglySide.getAddress(),
                            other.uglySide.getAddress())
