"""
The ledger's P215: what Qt removes while the program still names it. The
nodes, geometries and materials of the scene graph, the rows of a graph in
three dimensions and the root entity of a QAspectEngine. And what ended the
program beside them: a nine patch node with no texture, images of different
sizes as a volume, a finger held down as a handler loses its scene, and the
functions that need an application where there is none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import importlib
import os
import subprocess
import sys
import time
import unittest
import weakref
from typing import Any, Callable, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

import test_ledger_p197_render_extensions as drawn  # NOQA
from cutienator.QtCore import QByteArray, QCoreApplication  # NOQA
from cutienator.QtCore import QEvent, QList, QPointF, QRectF  # NOQA
from cutienator.QtCore import QSize, Qt, QUrl, QVariant  # NOQA
from cutienator.QtGui import QColor, QEventPoint, QImage  # NOQA
from cutienator.QtGui import QInputMethodEvent, QMatrix4x4  # NOQA
from cutienator.QtGui import QPointingDevice  # NOQA
from cutienator.QtGui import QTextLayout, QTouchEvent, QVector3D  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA


def _part(name: str) -> Any:
  """Gives a package of cutienator, or skips the test where it is not
  installed."""
  try:
    return importlib.import_module('cutienator.%s' % name)
  except (ImportError, OSError) as error:
    raise unittest.SkipTest('no %s here: %s' % (name, error))


def _removed() -> None:
  """Has Qt remove at once what 'deleteLater' was asked for."""
  gc.collect()
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)


def _run(program: str, **more: str) -> Any:
  """Runs a program of its own, and gives what it printed and its end."""
  here = os.path.dirname(os.path.abspath(__file__))
  paths = [here, *(one for one in sys.path if one)]
  ran = subprocess.run(
      [sys.executable, '-B', '-X', 'faulthandler', '-c', program],
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=100,
      env=dict(os.environ, PYTHONPATH=os.pathsep.join(
          map(os.path.abspath, paths)), **more))
  return ran.stdout.decode('utf-8', 'replace'), ran.returncode


class TestSceneGraph(unittest.TestCase):
  """
  The objects of the scene graph of Qt Quick, drawn on a QRhi that draws
  nothing.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw by the Null backend."""
    quick = cls.quick = _part('QtQuick')
    cls.app = QApplication.instance() or QApplication(['p215'])
    quick.QQuickWindow.setSceneGraphBackend('rhi')
    quick.QQuickWindow.setGraphicsApi(
        quick.QSGRendererInterface.GraphicsApi.Null)

  def setUp(self) -> None:
    """A window drawn into a texture."""
    self.window, self.frame = self._window()

  def _window(self) -> List[Any]:
    """Gives a window, and a function drawing one frame of it."""
    from cutienator.QtGui import QRhiColorAttachment, QRhiTexture
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    quick = self.quick
    control = quick.QQuickRenderControl()
    window = quick.QQuickWindow(control)
    window.resize(128, 96)
    self.assertTrue(control.initialize())
    rhi = control.rhi()
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(128, 96), 1,
        QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    target = rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture)))
    passes = target.newCompatibleRenderPassDescriptor()
    target.setRenderPassDescriptor(passes)
    self.assertTrue(target.create())
    window.setRenderTarget(
        quick.QQuickRenderTarget.fromRhiRenderTarget(target))
    kept = (control, texture, target, passes)

    def frame() -> None:
      """Draws one frame."""
      control = kept[0]
      control.polishItems()
      control.beginFrame()
      control.sync()
      control.render()
      control.endFrame()

    return [window, frame]

  def _item(self, make: Callable, parent: Any = None) -> Any:
    """Gives an item of the window that draws the node 'make' makes. What Qt
    handed it last is in 'seen'."""
    quick = self.quick

    class Item(quick.QQuickItem):
      """An item with a node of the program."""

      def updatePaintNode(self, old: Any, data: Any) -> Any:
        """Gives the node, made once."""
        self.seen = data, data.transformNode
        return old or make()

    item = Item()
    item.setFlag(quick.QQuickItem.Flag.ItemHasContents)
    item.setParentItem(parent or self.window.contentItem())
    item.setWidth(64)
    item.setHeight(48)
    return item

  def _geometryNode(self, count: int = 40) -> Any:
    """Gives a node that owns its geometry and its material."""
    quick = self.quick
    kinds, node = quick.QSGGeometry, quick.QSGGeometryNode()
    node.setGeometry(kinds(kinds.defaultAttributes_ColoredPoint2D(), count))
    node.setMaterial(quick.QSGVertexColorMaterial())
    node.setFlag(quick.QSGNode.Flag.OwnsGeometry)
    node.setFlag(quick.QSGNode.Flag.OwnsMaterial)
    return node

  def _fromQml(self, text: str) -> Any:
    """Gives an item of the window that QML makes of a text, or skips the
    test where it has no QtQuick."""
    qml = _part('QtQml')
    self.engine = qml.QQmlEngine()
    component = qml.QQmlComponent(self.engine)
    component.setData(('import QtQuick\n%s' % text).encode(), QUrl())
    item = component.create()
    if item is None:
      self.skipTest('QML has no QtQuick here')
    item.setParentItem(self.window.contentItem())
    return item

  def _picture(self) -> Any:
    """Gives a texture of 8 by 8."""
    return self.window.createTextureFromImage(
        QImage(8, 8, QImage.Format.Format_ARGB32))

  def _assertGone(self, *calls: Callable) -> None:
    """Each call raises RuntimeError."""
    for place, call in enumerate(calls):
      with self.subTest(call=place):
        with self.assertRaises(RuntimeError):
          call()

  def test_what_python_made_goes_with_the_item(self) -> None:
    """The node of an item that leaves the window, its child, its geometry
    and its material, and what was read of the geometry."""
    quick = self.quick
    node = self._geometryNode()
    geometry, material = node.geometry(), node.material()
    vertex = geometry.vertexDataAsColoredPoint2D()[1]
    vertex.set(1.0, 2.0, 3, 4, 5, 6)
    view = geometry.vertexData()
    child = quick.QSGSimpleRectNode(QRectF(0, 0, 5, 5), QColor(255, 0, 0))
    inner = child.geometry()
    node.appendChildNode(child)
    item = self._item(lambda: node)
    self.frame()
    self.assertEqual((node.childCount(), geometry.vertexCount()), (1, 40))
    self.assertEqual((vertex.x, view[20], inner.vertexCount()), (1.0, 3, 4))
    item.setParentItem(None)
    self.frame()
    self._assertGone(
        node.childCount, node.flags, node.parent, geometry.vertexCount,
        material.flags, child.rect, inner.vertexCount, lambda: vertex.x,
        lambda: vertex.set(1.0, 2.0, 3, 4, 5, 6),
        lambda: quick.QSGNode().appendChildNode(node),
        lambda: quick.QSGGeometryNode().setMaterial(material))
    with self.assertRaises(ValueError):
      view[0] = 1

  def test_a_material_is_replaced(self) -> None:
    """A node that owns its material removes the one it had."""
    node = self._geometryNode()
    first, second = node.material(), self.quick.QSGFlatColorMaterial()
    node.setMaterial(second)
    self.assertIs(node.activeMaterial(), second)
    self._assertGone(first.flags)
    self.assertEqual(second.color(), QColor(255, 255, 255))

  def test_a_node_qt_made_for_the_program(self) -> None:
    """Qt's own classes of nodes, made by the window: each goes with the
    node it is in, and so does what was found by it."""
    window, root = self.window, self.quick.QSGNode()
    rectangle, image = window.createRectangleNode(), window.createImageNode()
    nine, text = window.createNinePatchNode(), window.createTextNode()
    rectangle.setRect(QRectF(0, 0, 5, 5))
    rectangle.setColor(QColor(255, 0, 0))
    image.setTexture(self._picture())
    image.setRect(QRectF(0, 0, 8, 8))
    nine.setTexture(self._picture())
    nine.setBounds(QRectF(0, 0, 9, 9))
    nine.update()
    nodes = rectangle, image, nine, text
    for node in nodes:
      root.appendChildNode(node)
    found = [node.geometry() for node in nodes[:3]]
    found += [node.material() for node in nodes[:3]]
    vertex = found[1].vertexDataAsTexturedPoint2D()[3]
    self.assertEqual((vertex.x, vertex.y), (8.0, 8.0))
    item = self._item(lambda: root)
    self.frame()
    self.assertIs(rectangle.geometry(), found[0])
    self.assertIs(rectangle.nextSibling(), image)
    item.setParentItem(None)
    self.frame()
    self._assertGone(
        rectangle.rect, image.rect, nine.childCount, text.clear,
        *(each.uglySide.getAddress for each in found), lambda: vertex.x)

  def test_the_memory_inside_a_node_is_copied(self) -> None:
    """A geometry that is part of its node goes with it, whatever still reads
    the memory: the bytes of it are a copy, and the vertices are written in
    place."""
    image = self.window.createImageNode()
    image.setTexture(self._picture())
    image.setRect(QRectF(0, 0, 8, 8))
    plain = self.quick.QSGSimpleRectNode(
        QRectF(0, 0, 8, 8), QColor(255, 0, 0))
    for node, name in ((image, 'TexturedPoint2D'), (plain, 'Point2D')):
      with self.subTest(node=type(node).__name__):
        geometry, item = node.geometry(), self._item(lambda: node)
        vertex = getattr(geometry, 'vertexDataAs%s' % name)()[3]
        piece, before = geometry.vertexData()[:8], node.geometry()
        self.assertTrue(piece.readonly)
        vertex.x = 7.0
        self.assertEqual(geometry.vertexData().cast('f')[
            3 * geometry.sizeOfVertex() // 4], 7.0)
        self.frame()
        item.setParentItem(None)
        self.frame()
        self._assertGone(
            node.childCount, node.rect, geometry.vertexCount,
            before.vertexCount, lambda: vertex.x)
        self.assertEqual(piece.tolist(), [0] * 8)

  def test_a_node_of_qt_alone_in_its_item(self) -> None:
    """A node of Qt that is all an item draws, and what Qt's own
    'updatePaintNode' of a class gave."""
    quick, made = self.quick, []

    class Painted(quick.QQuickPaintedItem):
      """An item painted by a QPainter, whose node is Qt's."""

      def paint(self, painter: Any) -> None:
        """Paints nothing."""

      def updatePaintNode(self, old: Any, data: Any) -> Any:
        """Keeps what Qt gave."""
        made.append(super().updatePaintNode(old, data))
        return made[-1]

    painted = Painted()
    painted.setParentItem(self.window.contentItem())
    painted.setWidth(20)
    painted.setHeight(20)
    node = self.window.createRectangleNode()
    item = self._item(lambda: node)
    self.frame()
    painted.update()
    self.frame()
    self.assertIs(made[0], made[-1])
    self.assertEqual((made[0].childCount(), node.childCount()), (0, 0))
    for each in (painted, item):
      each.setParentItem(None)
    self.frame()
    self._assertGone(made[0].childCount, node.childCount)

  def test_the_child_that_tells_is_not_seen(self) -> None:
    """The node that tells of the end of one of Qt's is no program's to see,
    and it stays where all children are taken out."""
    quick = self.quick
    node, seen = self.window.createImageNode(), []
    for given in (node.firstChild(), node.lastChild(), node.childAtIndex(0)):
      self.assertIsNone(given)
    first, second = quick.QSGNode(), quick.QSGNode()
    node.appendChildNode(second)
    node.prependChildNode(first)
    self.assertEqual(node.childCount(), 2)
    self.assertIs(node.firstChild(), first)
    self.assertIs(node.lastChild(), second)
    self.assertIs(first.nextSibling(), second)
    self.assertIs(second.previousSibling(), first)
    self.assertIsNone(first.previousSibling())
    self.assertIsNone(second.nextSibling())
    self.assertIs(node.childAtIndex(1), second)
    self.assertIsNone(node.childAtIndex(2))
    self.assertIsNone(node.childAtIndex(-1))

    class Visitor(quick.QSGNodeVisitor):
      """Notes each node it comes to."""

      def visitNode(self, one: Any) -> None:
        """Notes the node, and goes on to its children."""
        seen.append(one)
        super().visitNode(one)

    Visitor().visitNode(node)
    self.assertEqual(len(seen), 3)
    other = quick.QSGNode()
    node.reparentChildNodesTo(other)
    self.assertEqual((node.childCount(), other.childCount()), (0, 2))
    node.removeAllChildNodes()
    item = self._item(lambda: node)
    self.frame()
    item.setParentItem(None)
    self.frame()
    self._assertGone(node.childCount)
    self.assertIs(first.parent(), other)

  def test_a_text_is_cleared(self) -> None:
    """Qt's 'clear' of a text node removes all its children, and the node
    tells of its end all the same."""
    text, layout = self.window.createTextNode(), QTextLayout('text')
    layout.beginLayout()
    layout.createLine().setLineWidth(100)
    layout.endLayout()
    text.addTextLayout(QPointF(0, 0), layout)
    self.assertGreater(text.childCount(), 0)
    text.clear()
    self.assertEqual(text.childCount(), 0)
    text.addTextLayout(QPointF(0, 0), layout)
    item = self._item(lambda: text)
    self.frame()
    item.setParentItem(None)
    self.frame()
    self._assertGone(text.childCount)

  def test_the_nodes_of_qts_own_items(self) -> None:
    """The nodes above the one an item gave are looked for from that before
    each use. What Qt lends 'updatePaintNode' ends with the call, but for the
    transform node, which is above the node."""
    node = self._geometryNode()
    item = self._item(lambda: node)
    self.frame()
    data, transform = item.seen
    self._assertGone(lambda: data.transformNode)
    parent = node.parent()
    self.assertIsNotNone(transform.matrix())
    above = parent.parent()
    self.assertGreater(above.childCount(), 0)
    self.assertIs(parent.firstChild(), node)
    node.parent().removeChildNode(node)
    self._assertGone(transform.matrix, parent.childCount, above.childCount)
    self.assertIsNone(node.parent())
    self.assertEqual(node.geometry().vertexCount(), 40)
    item.setParentItem(None)
    self.frame()
    self.assertEqual(node.childCount(), 0)

  def test_a_copy_of_what_qt_lent(self) -> None:
    """A copy of the data of 'updatePaintNode' names the transform node as
    well, and gives it for the call alone."""
    quick, kept = self.quick, []

    class Item(quick.QQuickItem):
      """Keeps copies of what it is lent."""

      def updatePaintNode(self, old: Any, data: Any) -> Any:
        """Copies the data, and a copy of it."""
        first = copy.copy(data)
        kept.append((first, copy.copy(first)))
        kept.append([each.transformNode for each in kept[0]])
        kept.append(kept[1][0].matrix())
        return old or quick.QSGNode()

    item = Item()
    item.setFlag(quick.QQuickItem.Flag.ItemHasContents)
    item.setParentItem(self.window.contentItem())
    self.frame()
    copies, given = kept[:2]
    self.assertIs(given[0], given[1])
    self.assertIsNotNone(given[0].matrix())
    item.setParentItem(None)
    self.frame()
    self._assertGone(
        given[0].matrix, *(lambda one=one: one.transformNode
                           for one in copies))

  def test_a_shader_of_qt_is_given_back(self) -> None:
    """The shader 'super().createShader' gave is Qt's as soon as the
    function of the program returns it, and Qt tells nobody of its end."""
    quick, kept = self.quick, []

    class Material(quick.QSGFlatColorMaterial):
      """Keeps the shader Qt made."""

      def createShader(self, mode: Any) -> Any:
        """Has Qt make it."""
        shader = super().createShader(mode)
        kept.append((shader, shader.flags()))
        return shader

    kinds, node = quick.QSGGeometry, quick.QSGGeometryNode()
    node.setGeometry(kinds(kinds.defaultAttributes_Point2D(), 4))
    material = Material()
    node.setMaterial(material)
    item = self._item(lambda: node)
    self.frame()
    self.assertEqual(len(kept), 1)
    self._assertGone(kept[0][0].flags)
    self.assertIsNotNone((item, material))

  def test_a_clip_node_of_qt(self) -> None:
    """The QSGClipNode Qt notes in a node: it is looked for above the node,
    its geometry in it, and a vertex in that, which Qt may give other memory.
    The bytes of such a geometry are a copy."""
    clipped = self._fromQml('Item { width: 90; height: 90; clip: true }')
    node = self._geometryNode()
    self.assertIsNone(node.clipList())
    item = self._item(lambda: node, clipped)
    self.frame()
    clip = node.clipList()
    self.assertEqual((clip.isRectangular(), clip.clipRect().width()),
                     (True, 90.0))
    geometry = clip.geometry()
    vertex, view = geometry.vertexDataAsPoint2D()[2], geometry.vertexData()
    self.assertEqual((vertex.x, view.readonly, len(view)), (90.0, True, 32))
    before = bytes(view)
    #  As Qt does it, with nobody told.
    geometry.uglySide.call('ritual_ZN11QSGGeometry8allocateEii', 400, 0)
    self._assertGone(lambda: vertex.x, lambda: vertex.set(1.0, 2.0))
    self.assertEqual(geometry.vertexCount(), 400)
    vertex = geometry.vertexDataAsPoint2D()[399]
    vertex.set(1.0, 2.0)
    self.assertEqual(geometry.vertexDataAsPoint2D()[399].y, 2.0)
    self.assertEqual(bytes(view), before)
    item.setParentItem(None)
    self.frame()
    self._assertGone(clip.clipRect, geometry.vertexCount, lambda: vertex.x)

  def test_a_visitor_is_lent_the_nodes_of_qt(self) -> None:
    """A node of Qt a visitor comes to is known for that call alone, with
    all that was found by it. One of the program stays as it is."""
    quick, kept = self.quick, []
    painted = self._fromQml(
        'Rectangle { width: 30; height: 30; radius: 5; color: "red" }')
    node = self._geometryNode()
    item = self._item(lambda: node)
    self.frame()

    class Visitor(quick.QSGNodeVisitor):
      """Keeps the geometry nodes it comes to, and what is theirs."""

      def enterGeometryNode(self, one: Any) -> None:
        """Keeps the node, its geometry and the bytes of that."""
        geometry = one.geometry()
        kept.append((one, geometry, geometry.vertexData()))
        geometry.vertexData()[:4].tolist()

    top = node
    while top.parent() is not None:
      top = top.parent()
    Visitor().visitNode(top)
    self.assertEqual(len(kept), 2)
    for one, geometry, view in kept:
      if one is node:
        self.assertEqual((geometry.vertexCount(), len(view)), (40, 480))
        continue
      self._assertGone(one.childCount, geometry.vertexCount)
      self.assertTrue(view.readonly)
    self.assertIsNotNone((painted, item))

  def test_a_piece_of_the_memory_outlasts_the_node(self) -> None:
    """Nobody can take the memory away from a piece of a 'memoryview', so
    the geometry is Python's again as its node goes, until the last piece of
    it does."""
    from cutienator.occult import SceneUgly
    node = self._geometryNode()
    geometry = node.geometry()
    view = geometry.vertexData()
    piece = view[12:24]
    address = geometry.uglySide.getAddress()
    item = self._item(lambda: node)
    self.frame()
    item.setParentItem(None)
    self.frame()
    self._assertGone(node.childCount)
    self.assertEqual(geometry.vertexCount(), 40)
    with self.assertRaises(ValueError):
      view[0] = 1
    del geometry, view
    gc.collect()
    piece[:] = bytes(range(12))
    self.assertEqual(piece.tolist(), [*range(12)])
    self.assertIn(address, SceneUgly.__told_of__)
    del piece
    gc.collect()
    self.assertNotIn(address, SceneUgly.__told_of__)

  def test_memory_a_node_of_qt_took_away(self) -> None:
    """A node of Qt removes a geometry of the program it was told to own.
    Where a piece of its memory is still in use, that is raised."""
    quick = self.quick
    kinds, node = quick.QSGGeometry, self.window.createRectangleNode()
    geometry = kinds(kinds.defaultAttributes_ColoredPoint2D(), 40)
    first, second = geometry.vertexData(), geometry.vertexData()
    piece, vertex = first[:4], geometry.vertexDataAsColoredPoint2D()[1]
    node.setMaterial(quick.QSGVertexColorMaterial())
    node.setGeometry(geometry)
    node.setFlag(quick.QSGNode.Flag.OwnsGeometry)
    item = self._item(lambda: node)
    self.frame()
    item.setParentItem(None)
    with self.assertRaises(BufferError):
      self.frame()
    del piece
    self._assertGone(
        geometry.vertexCount, node.childCount, lambda: vertex.x)
    with self.assertRaises(ValueError):
      second[0] = 1

  def test_a_nine_patch_with_no_texture(self) -> None:
    """Qt's 'update' reads the texture without a look, and 'setTexture'
    removes the one there is before it takes the next."""
    node, texture = self.window.createNinePatchNode(), self._picture()
    with self.assertRaises(ValueError):
      node.update()
    node.setTexture(texture)
    node.setBounds(QRectF(0, 0, 20, 20))
    node.setPadding(2, 2, 2, 2)
    node.update()
    self.assertEqual(node.geometry().vertexCount(), 16)
    other = self.window.createNinePatchNode()
    for each in (node, other):
      with self.assertRaises(ValueError):
        each.setTexture(texture)
    node.update()
    node.setTexture(self._picture())
    self._assertGone(texture.textureSize)
    node.update()
    node.setTexture(None)
    with self.assertRaises(ValueError):
      node.update()
    #  The texture goes with the node that has it, and another is taken.
    picture = self._picture()
    other.setTexture(picture)
    item = self._item(lambda: other)
    self.frame()
    item.setParentItem(None)
    self.frame()
    self._assertGone(other.childCount, picture.textureSize)
    node.setTexture(self._picture())

  def test_an_attribute_is_equal_to_another(self) -> None:
    """Qt's 'operator==' of a QInputMethodEvent::Attribute."""
    kind = QInputMethodEvent.Attribute
    types = QInputMethodEvent.AttributeType
    one = kind(types.Cursor, 1, 2, QVariant(3))
    self.assertTrue(one == kind(types.Cursor, 1, 2, QVariant(3)))
    self.assertFalse(one != copy.copy(one))
    for other in (kind(types.Selection, 1, 2, QVariant(3)),
                  kind(types.Cursor, 0, 2, QVariant(3)),
                  kind(types.Cursor, 1, 0, QVariant(3)),
                  kind(types.Cursor, 1, 2), 3, None):
      self.assertFalse(one == other)
      self.assertTrue(one != other)
    event = QInputMethodEvent('text', [one])
    self.assertIn(one, event.attributes())
    self.assertEqual(event.attributes().indexOf(copy.copy(one)), 0)

  def test_the_limit_and_the_policy_of_a_group(self) -> None:
    """The two optional members of the data of a group are written."""
    tasks = _part('QtTaskTree')
    data, policies = tasks.GroupItem.GroupData(), tasks.WorkflowPolicy
    self.assertEqual((data.m_parallelLimit, data.m_workflowPolicy),
                     (None, None))
    data.m_parallelLimit, data.m_workflowPolicy = 3, policies.StopOnError
    other = copy.copy(data)
    self.assertEqual((other.m_parallelLimit, other.m_workflowPolicy),
                     (3, policies.StopOnError))
    for wrong, error in ((-1, ValueError), (2 ** 31, OverflowError),
                         (True, TypeError), ('3', TypeError)):
      with self.assertRaises(error):
        data.m_parallelLimit = wrong
    for wrong in (0, 'StopOnError', tasks.CallDone.Always):
      with self.assertRaises(TypeError):
        data.m_workflowPolicy = wrong
    data.m_parallelLimit = data.m_workflowPolicy = None
    self.assertEqual((data.m_parallelLimit, data.m_workflowPolicy),
                     (None, None))
    self.assertEqual(other.m_parallelLimit, 3)

  def test_the_matrices_of_a_node(self) -> None:
    """They are copies, as Qt's own change and go with the node, and one
    there is not is refused."""
    quick, seen = self.quick, []

    class Drawn(quick.QSGRenderNode):
      """A node that draws itself."""

      def flags(self) -> Any:
        """Qt draws nothing around it."""
        return quick.QSGRenderNode.RenderingFlag.BoundedRectRendering

      def rect(self) -> QRectF:
        """Where it draws."""
        return QRectF(0., 0., 20., 20.)

      def render(self, state: Any) -> None:
        """Notes the matrices."""
        seen.append((self.matrix(), self.projectionMatrix(),
                     self.projectionMatrix(0)))

    node = Drawn()
    item = self._item(lambda: node)
    item.setSize(QRectF(0., 0., 20., 20.).size())
    self.frame()
    own, first, same = seen[0]
    self.assertTrue(own.isIdentity())
    self.assertEqual(first, same)
    self.assertFalse(first.isIdentity())
    self.assertTrue(first.uglySide.isOwned())
    for wrong in (1, -1, 1000):
      with self.assertRaises(IndexError):
        node.projectionMatrix(wrong)
    plain, place = quick.QSGSimpleRectNode(), quick.QSGTransformNode()
    self.assertIsNone(plain.matrix())
    place.appendChildNode(plain)
    given = QMatrix4x4()
    given.translate(5., 0.)
    place.setMatrix(given)
    other = self._item(lambda: place)
    other.setSize(QRectF(0., 0., 20., 20.).size())
    self.frame()
    kept = plain.matrix()
    item.setParentItem(None)
    other.setParentItem(None)
    self.frame()
    gc.collect()
    self.assertTrue(kept is None or kept == given)
    self._assertGone(node.projectionMatrix)

  #  What Qt has is held, and goes as another takes its place

  def _giver(self, give: Callable) -> Any:
    """Gives an item of the window whose 'updatePaintNode' is 'give', handed
    the item, the last node and the data. The last nodes it was handed are
    in 'olds', by their numbers alone."""
    quick = self.quick

    class Giver(quick.QQuickItem):
      """An item that asks the test."""

      olds = None  # type: List[Any]

      def updatePaintNode(self, old: Any, data: Any) -> Any:
        """What the test gives."""
        self.olds.append(None if old is None else id(old))
        return give(self, old, data)

    item = Giver()
    item.olds = []
    item.setFlag(quick.QQuickItem.Flag.ItemHasContents)
    item.setParentItem(self.window.contentItem())
    item.setSize(QRectF(0., 0., 20., 20.).size())
    return item

  def _again(self, item: Any) -> None:
    """Has an item asked for its node once more."""
    gc.collect()
    item.update()
    self.frame()

  def test_the_last_node_is_the_very_one(self) -> None:
    """A program that names its node no more gets it back, with what it
    holds, its child and its material."""
    quick, seen = self.quick, []

    class Mine(quick.QSGGeometryNode):
      """A node of the program, with something of its own."""

      def __init__(self) -> None:
        """Its own geometry, and a material nothing names."""
        super().__init__()
        self.word = 'here'
        self.shape = quick.QSGGeometry(
            quick.QSGGeometry.defaultAttributes_Point2D(), 4)
        self.setGeometry(self.shape)
        self.setMaterial(quick.QSGFlatColorMaterial())
        self.setFlag(quick.QSGNode.Flag.OwnsMaterial)

    def give(item: Any, old: Any, data: Any) -> Any:
      """The ordinary shape of the function."""
      node = old
      if node is None:
        node = quick.QSGSimpleRectNode()
        node.appendChildNode(Mine())
        item.number = id(node)
      else:
        child = node.firstChild()
        seen.append((child.word, child.geometry() is child.shape,
                     type(child.material())))
      node.setRect(QRectF(0., 0., 20., 20.))
      return node

    item = self._giver(give)
    self.frame()
    for _ in range(3):
      self._again(item)
    self.assertEqual(item.olds, [None] + [item.number] * 3)
    self.assertEqual(
        seen, [('here', True, quick.QSGFlatColorMaterial)] * 3)

  def test_what_a_program_writes_on_a_node_is_called(self) -> None:
    """Qt calls 'preprocess' of a node nothing of the program names, and
    'createShader' of a material and its 'updateUniformData' are there."""
    quick, called = self.quick, []

    class Mine(quick.QSGNode):
      """A node Qt asks before it draws."""

      def preprocess(self) -> None:
        """Noted."""
        called.append(self.word)

    def give(item: Any, old: Any, data: Any) -> Any:
      """One node, made once."""
      if old is None:
        old = Mine()
        old.word = 'mine'
        old.setFlag(quick.QSGNode.Flag.UsePreprocess)
      return old

    item = self._giver(give)
    self.frame()
    self._again(item)
    self._again(item)
    self.assertEqual(called, ['mine'] * 3)

  def test_none_takes_the_node_away(self) -> None:
    """Python has no word for 'delete oldNode': None is enough, and so is
    Qt's own function, as in C++."""
    quick, seen = self.quick, []

    def give(item: Any, old: Any, data: Any) -> Any:
      """A node, and nothing after it."""
      if old is None and not item.gone:
        node = quick.QSGSimpleRectNode()
        item.held, seen[:] = weakref.ref(node), [node]
        return node
      item.gone = True
      if item.own and old is not None:
        return quick.QQuickItem.updatePaintNode(item, old, data)
      return None

    for own in (False, True):
      with self.subTest(own=own):
        item = self._giver(give)
        item.gone, item.own = False, own
        self.frame()
        item.setClip(False)
        self.assertIsNotNone(seen[0].parent())
        self._again(item)
        with self.assertRaises(RuntimeError):
          seen[0].parent()
        seen.clear()
        self._again(item)
        self.assertIsNone(item.held())
        self.assertIsNone(item.olds[-1])

  def test_another_node_takes_its_place(self) -> None:
    """One each time: Qt has the last alone, and nothing is kept of the
    others."""
    from cutienator.occult import SceneUgly
    quick, before = self.quick, len(SceneUgly.__held_sides__)
    made = []

    def give(item: Any, old: Any, data: Any) -> Any:
      """A new one, with a child."""
      node = quick.QSGNode()
      node.appendChildNode(quick.QSGSimpleRectNode())
      made.append(weakref.ref(node))
      return node

    item = self._giver(give)
    self.frame()
    for _ in range(20):
      self._again(item)
    self.assertEqual(len(made), 21)
    gc.collect()
    self.assertEqual([one() is None for one in made], [True] * 20 + [False])
    parent = made[-1]().parent()
    self.assertEqual(parent.childCount(), 1)
    self.assertLessEqual(len(SceneUgly.__held_sides__), before + 2)
    del parent
    item.setParentItem(None)
    self.frame()
    gc.collect()
    self.assertIsNone(made[-1]())
    self.assertLessEqual(len(SceneUgly.__held_sides__), before)

  def test_two_nodes_in_turn(self) -> None:
    """The program takes the last one out itself, and has it back later."""
    quick = self.quick

    def give(item: Any, old: Any, data: Any) -> Any:
      """The other one."""
      if old is not None:
        old.parent().removeChildNode(old)
      item.turn = 1 - item.turn
      return item.pair[item.turn]

    item = self._giver(give)
    item.pair, item.turn = [
        quick.QSGSimpleRectNode(), quick.QSGSimpleRectNode()], 0
    self.frame()
    for _ in range(4):
      self._again(item)
    self.assertEqual(item.olds, [None] + [
        id(item.pair[turn]) for turn in (1, 0, 1, 0)])
    self.assertIsNone(item.pair[item.turn - 1].parent())
    self.assertEqual(item.pair[item.turn].parent().childCount(), 1)

  def test_a_function_that_fails(self) -> None:
    """The error comes out of the frame, the last node goes once, and the
    next one is asked for anew."""
    quick = self.quick

    def raising(item: Any, old: Any, data: Any) -> Any:
      """Raises, having had Qt remove the node or not."""
      if item.first:
        quick.QQuickItem.updatePaintNode(item, old, data)
      raise ValueError('mine')

    def above(item: Any, old: Any, data: Any) -> Any:
      """A node that is below the last one."""
      child = quick.QSGNode()
      old.appendChildNode(child)
      return child

    for word, first, wrong, error in (
        ('raises', False, raising, ValueError),
        ('raises, and the node is gone', True, raising, ValueError),
        ('a number', False, lambda *_: 5, TypeError),
        ('a node below the last', False, above, ValueError),
        ('one that is gone', False,
         lambda item, old, data: item.lost, RuntimeError)):
      with self.subTest(what=word):
        item = self._giver(
            lambda one, old, data: one.answer(one, old, data))
        item.first, item.lost = first, None
        item.answer = lambda one, old, data: quick.QSGSimpleRectNode()
        self.frame()
        self._again(item)
        item.answer = lambda one, old, data: old
        self._again(item)
        if error is RuntimeError:
          other = self._giver(lambda one, old, data: one.node)
          other.node = item.lost = quick.QSGNode()
          self.frame()
          other.node = None
          self._again(other)
        item.answer = wrong
        with self.assertRaises(error):
          self._again(item)
        item.answer = lambda one, old, data: old or quick.QSGNode()
        self._again(item)
        self._again(item)
        self.assertIsNone(item.olds[-2])
        self.assertIsNotNone(item.olds[-1])

  def test_a_tree_is_a_tree(self) -> None:
    """What Qt only asserts is refused, and nothing has changed after it."""
    quick = self.quick
    root, child, below, other = (quick.QSGNode() for _ in range(4))
    root.appendChildNode(child)
    child.appendChildNode(below)
    for call in (
        lambda: other.appendChildNode(child),
        lambda: other.prependChildNode(child),
        lambda: root.appendChildNode(child),
        lambda: root.appendChildNode(root),
        lambda: below.appendChildNode(root),
        lambda: root.insertChildNodeBefore(other, below),
        lambda: root.insertChildNodeAfter(other, below),
        lambda: root.insertChildNodeAfter(child, child),
        lambda: root.removeChildNode(below),
        lambda: root.removeChildNode(other),
        lambda: root.reparentChildNodesTo(root),
        lambda: root.reparentChildNodesTo(below)):
      with self.assertRaises(ValueError):
        call()
    for call in (
        root.appendChildNode, root.prependChildNode, root.removeChildNode,
        root.reparentChildNodesTo,
        lambda none: root.insertChildNodeBefore(other, none),
        lambda none: root.insertChildNodeAfter(none, child)):
      with self.assertRaises(TypeError):
        call(None)
    self.assertEqual(root.childCount(), 1)
    self.assertIsNone(other.parent())
    root.insertChildNodeBefore(other, child)
    self.assertEqual(
        [root.childAtIndex(i) for i in range(2)], [other, child])
    child.reparentChildNodesTo(other)
    self.assertIs(below.parent(), other)
    #  Taken out, it is held by the program alone.
    leaves = [quick.QSGNode() for _ in range(2)]
    seen = [weakref.ref(leaf) for leaf in leaves]
    for leaf in leaves:
      root.appendChildNode(leaf)
    leaf = leaves[:] = ()
    gc.collect()
    self.assertIs(root.lastChild(), seen[1]())
    root.removeChildNode(root.lastChild())
    gc.collect()
    self.assertIsNone(seen[1]())
    self.assertIsNotNone(seen[0]())
    root.removeAllChildNodes()
    gc.collect()
    self.assertIsNone(seen[0]())
    self.assertIsNone(other.parent())
    self.assertIs(below.parent(), other)

  def test_what_a_node_owns(self) -> None:
    """Qt removes it together with the node: a part of the node itself, or
    what goes with another one already, would go twice."""
    quick = self.quick
    flag, node = quick.QSGNode.Flag, quick.QSGSimpleRectNode()
    for part in (flag.OwnsGeometry, flag.OwnsMaterial):
      with self.assertRaises(ValueError):
        node.setFlag(part)
      with self.assertRaises(ValueError):
        node.setFlags(quick.QSGNode.Flags(part | flag.UsePreprocess))
      node.setFlag(part, False)
    self.assertEqual(node.flags(), flag.OwnedByParent)
    shape = quick.QSGGeometry(
        quick.QSGGeometry.defaultAttributes_Point2D(), 4)
    paint, one, two = quick.QSGFlatColorMaterial(), *(
        quick.QSGGeometryNode() for _ in range(2))
    one.setGeometry(shape)
    two.setGeometry(shape)
    one.setFlag(flag.OwnsGeometry)
    one.setFlag(flag.OwnsGeometry)
    with self.assertRaises(ValueError):
      two.setFlag(flag.OwnsGeometry)
    one.setFlag(flag.OwnsGeometry, False)
    self.assertTrue(shape.uglySide.isOwned())
    two.setFlag(flag.OwnsGeometry)
    self.assertFalse(shape.uglySide.isOwned())
    one.setFlag(flag.OwnsMaterial)
    one.setFlag(flag.OwnsOpaqueMaterial)
    one.setMaterial(paint)
    one.setMaterial(paint)
    for call in (one.setOpaqueMaterial, two.setMaterial):
      two.setFlag(flag.OwnsMaterial)
      with self.assertRaises(ValueError):
        call(paint)
    #  Another material: Qt removes the one before, whose place is free.
    one.setMaterial(quick.QSGFlatColorMaterial())
    with self.assertRaises(RuntimeError):
      paint.color()
    self.assertIsInstance(one.material(), quick.QSGFlatColorMaterial)

  def test_a_geometry_goes_with_who_has_it(self) -> None:
    """One the node does not own is Python's, held by the node; one it owns
    is Qt's. Neither is there once the node is gone."""
    quick, seen = self.quick, []

    def give(item: Any, old: Any, data: Any) -> Any:
      """A node with a geometry nothing names, each time anew."""
      node = quick.QSGGeometryNode()
      if item.before:
        node.setFlag(quick.QSGNode.Flag.OwnsGeometry)
      node.setGeometry(quick.QSGGeometry(
          quick.QSGGeometry.defaultAttributes_Point2D(), 4))
      if item.after:
        node.setFlag(quick.QSGNode.Flag.OwnsGeometry)
      node.setMaterial(quick.QSGFlatColorMaterial())
      node.setFlag(quick.QSGNode.Flag.OwnsMaterial)
      seen.append([weakref.ref(one) for one in (
          node, node.geometry(), node.material())])
      return node

    for before, after in ((False, False), (True, False), (False, True)):
      with self.subTest(before=before, after=after):
        item, seen[:] = self._giver(give), ()
        item.before, item.after = before, after
        self.frame()
        for _ in range(3):
          self._again(item)
        gc.collect()
        self.assertEqual(
            [[one() is None for one in three] for three in seen],
            [[True] * 3] * 3 + [[False] * 3])
        shape = seen[-1][1]()
        self.assertEqual(shape.vertexCount(), 4)
        self.assertEqual(shape.uglySide.isOwned(), not (before or after))
        del shape
        item.setParentItem(None)
        self.frame()
        gc.collect()
        self.assertEqual([one() for one in seen[-1]], [None] * 3)


class TestGraphs(unittest.TestCase):
  """
  The data of the graphs in three dimensions, the root of a scene of Qt 3D
  and the nodes of Qt Quick 3D.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = QApplication.instance() or QApplication(['p215'])

  def _assertGone(self, *calls: Callable) -> None:
    """Each call raises RuntimeError."""
    for place, call in enumerate(calls):
      with self.subTest(call=place):
        with self.assertRaises(RuntimeError):
          call()

  def test_a_row_of_bars_goes(self) -> None:
    """A QBarDataRow handed to 'addRows' and its like is Qt's row, and is of
    no use once Qt has removed that, whichever way."""
    graphs = _part('QtDataVisualization')
    Row, Item = graphs.QBarDataRow, graphs.QBarDataItem

    def removes(proxy: Any) -> None:
      """Has Qt remove the first row."""
      proxy.removeRows(0, 1)

    for way in (removes, lambda proxy: proxy.resetArray(),
                lambda proxy: proxy.setRows(0, [[Item(5.0)]]),
                lambda proxy: proxy.setRow(0, [Item(5.0)])):
      proxy, row = graphs.QBarDataProxy(), Row([Item(1.0), Item(2.0)])
      proxy.addRows([row, [Item(3.0)]])
      row.append(Item(4.0))
      self.assertEqual([bar.value() for bar in proxy.rowAt(0)],
                       [1.0, 2.0, 4.0])
      way(proxy)
      self._assertGone(
          lambda: len(row), lambda: row[0], lambda: row.append(Item(6.0)),
          lambda: proxy.addRow(row), lambda: proxy.addRows([row]))

  def test_a_row_goes_in_the_call_that_adds_it(self) -> None:
    """A function connected to a signal of the proxy has Qt remove the row
    while 'addRows' still runs."""
    graphs, said = _part('QtDataVisualization'), []
    for Proxy, Row, item in (
        (graphs.QBarDataProxy, graphs.QBarDataRow, graphs.QBarDataItem(1.0)),
        (graphs.QSurfaceDataProxy, graphs.QSurfaceDataRow,
         QVector3D(1, 2, 3))):
      proxy, row = Proxy(), Row([item])

      def trims(start: int, count: int) -> None:
        """Has Qt remove what it was just handed."""
        said.append(len(row))
        proxy.removeRows(start, count)
        with self.assertRaises(RuntimeError):
          said.append(len(row))

      proxy.rowsAdded.connect(trims)
      proxy.addRows([row])
      self.assertEqual((said.pop(), proxy.rowCount()), (1, 0))
      self._assertGone(lambda: len(row))

  def test_a_row_where_another_was(self) -> None:
    """C++ makes a new row where a removed one was: the old one stands for
    nothing all the same."""
    graphs = _part('QtDataVisualization')
    Row, Item = graphs.QBarDataRow, graphs.QBarDataItem
    proxy, before = graphs.QBarDataProxy(), []
    for number in range(20):
      row = Row([Item(float(number))])
      proxy.addRows([row])
      before.append(row)
      if number:
        proxy.removeRows(0, 1)
        self._assertGone(lambda: len(before[-2]))
      self.assertEqual(row[0].value(), number)

  def test_a_row_is_of_one_proxy(self) -> None:
    """Two proxies would both remove a row, and an array handed over has the
    addresses of the rows alone."""
    graphs = _part('QtDataVisualization')
    Row, Item = graphs.QBarDataRow, graphs.QBarDataItem
    proxy, other = graphs.QBarDataProxy(), graphs.QBarDataProxy()
    row = Row([Item(1.0)])
    array = graphs.QBarDataArray([row])
    proxy.insertRows(0, array)
    self._assertGone(lambda: len(array), lambda: array[0])
    for call in (lambda: other.addRows([row]), lambda: proxy.addRows([row])):
      with self.assertRaises(ValueError):
        call()
    other.addRow(row)
    self.assertEqual(other.array()[0][0].value(), 1.0)
    proxy.removeRows(0, 1)
    self.assertEqual(len(other.array()[0]), 1)

  def test_a_row_of_a_surface_goes(self) -> None:
    """As the rows of bars."""
    graphs = _part('QtDataVisualization')
    row = graphs.QSurfaceDataRow([QVector3D(1, 2, 3), QVector3D(4, 5, 6)])
    proxy = graphs.QSurfaceDataProxy()
    proxy.addRows([row])
    given = proxy.array()
    self.assertEqual([[item.y() for item in one] for one in given],
                     [[2.0, 5.0]])
    self.assertEqual(len(row), 2)
    proxy.resetArray([])
    self._assertGone(lambda: len(row))
    self.assertEqual((given[0][1].y(), proxy.array()), (5.0, ()))

  def test_the_data_of_a_proxy_is_read(self) -> None:
    """'array' and 'rowAt' give copies, no numbers, and what they give can
    be handed back."""
    graphs = _part('QtDataVisualization')
    Item, proxy = graphs.QBarDataItem, graphs.QBarDataProxy()
    self.assertEqual(proxy.array(), ())
    proxy.resetArray([[Item(1.0)], [Item(2.0), Item(3.0)]])
    proxy.addRow(None)
    rows, row = proxy.array(), proxy.rowAt(1)
    self.assertEqual([None if one is None else len(one) for one in rows],
                     [1, 2, None])
    self.assertIsNone(proxy.rowAt(2))
    row.append(Item(9.0))
    self.assertEqual(len(proxy.rowAt(1)), 2)
    proxy.resetArray(rows[:2])
    self.assertEqual([bar.value() for bar in rows[1]], [2.0, 3.0])
    self.assertEqual(proxy.itemAt(1, 1).value(), 3.0)
    points = graphs.QScatterDataProxy()
    self.assertEqual(len(points.array()), 0)
    points.resetArray([QVector3D(1, 2, 3)])
    given = points.array()
    self.assertIsInstance(given, graphs.QScatterDataArray)
    points.removeItems(0, 1)
    self.assertEqual(given[0].position().y(), 2.0)

  def test_a_volume_of_images(self) -> None:
    """Qt copies as many bytes out of each image as the first has, and looks
    at the size of some alone. What it gives are the bytes."""
    plain, deep = QImage.Format.Format_RGB32, QImage.Format.Format_ARGB32
    grey = QImage.Format.Format_Indexed8
    for name in ('QtDataVisualization', 'QtGraphs'):
      volume = _part(name).QCustom3DVolume()
      self.assertIsNone(volume.textureData())
      for images in (
          [QImage(200, 200, plain), QImage(1, 1, plain)],
          [QImage(20, 20, deep), QImage(20, 20, plain), QImage(1, 1, plain)],
          [QImage(2, 2, deep), QImage(1, 1, deep)],
          [QImage(bytes(4), 2, 2, 2, grey), QImage(2, 2, grey)],
          [QImage(4000, 4000, deep)] * 40):
        with self.subTest(package=name, count=len(images)):
          with self.assertRaises(ValueError):
            volume.createTextureData(images)
      first, second = QImage(2, 1, deep), QImage(2, 1, plain)
      first.fill(0xff010203)
      second.fill(0xff040506)
      made = volume.createTextureData([first, second])
      self.assertEqual(made.hex(), '030201ff' * 2 + '060504ff' * 2)
      self.assertEqual(volume.textureData(), made)
      volume.setTextureData([1, 2])
      self.assertEqual(volume.textureData(), b'\x01\x02')
      self.assertIsNone(volume.createTextureData([]))

  def test_a_list_holds_its_images(self) -> None:
    """A 'QList[QImage]' has the addresses of images nobody takes over: it
    keeps them, so that Qt reads none that is gone."""
    volume = _part('QtGraphs').QCustom3DVolume()
    images = QList[QImage]()
    for shade in range(6):
      image = QImage(4, 4, QImage.Format.Format_ARGB32)
      image.fill(0xff000000 + shade)
      images.append(image)
    del image
    gc.collect()
    others = [QImage(4, 4, QImage.Format.Format_ARGB32) for _ in range(20)]
    self.assertEqual([one.width() for one in images], [4] * 6)
    made = volume.createTextureData(images)
    self.assertEqual([made[64 * place] for place in range(6)], [*range(6)])
    self.assertEqual(len(others), 20)

  def test_a_finger_is_down_as_the_scene_goes(self) -> None:
    """Qt's clock of a finger held down reads the scene as it runs out. It
    is stopped as the scene goes, and runs for the next one."""
    graphs = _part('QtDataVisualization')
    handler, scenes = graphs.QTouch3DInputHandler(), []
    handler.sceneChanged.connect(scenes.append)
    spot = QPointF(5, 5)
    touch = QTouchEvent(
        QEvent.Type.TouchBegin, QPointingDevice.primaryPointingDevice(),
        Qt.KeyboardModifier.NoModifier,
        [QEventPoint(1, QEventPoint.State.Pressed, spot, spot)])
    scene = graphs.Q3DScene()
    handler.setScene(scene)
    handler.touchEvent(touch)
    handler.setScene(None)
    self.assertEqual(scenes, [scene, None])
    self._wait(1.0)
    self.assertEqual(scene.selectionQueryPosition().x(), -1)
    handler.setScene(scene)
    handler.touchEvent(touch)
    self._wait(1.0)
    self.assertNotEqual(scene.selectionQueryPosition().x(), -1)

  def _wait(self, seconds: float) -> None:
    """Lets Qt's loop of events run for so long."""
    end = time.time() + seconds
    while time.time() < end:
      QCoreApplication.processEvents()
      time.sleep(0.002)

  def test_the_root_outlives_its_engine(self) -> None:
    """The root entity the program holds is its own again as the engine goes,
    to hand to another one, and so is one the engine had before."""
    core, logic = _part('Qt3DCore'), _part('Qt3DLogic')
    root, other = core.QEntity(), core.QEntity()
    child, action, ticks = core.QEntity(root), logic.QFrameAction(), []
    action.triggered.connect(ticks.append)
    child.addComponent(action)
    for more in ((), (None,), (other,), (None, root)):
      with self.subTest(more=len(more)):
        engine = core.QAspectEngine()
        engine.registerAspect(logic.QLogicAspect())
        del ticks[:]
        for each in (root, *more):
          engine.setRootEntity(each)
        if not more or more[-1] is root:
          self._wait(0.2)
          self.assertTrue(ticks)
          self.assertIs(engine.rootEntity(), root)
        del engine
        _removed()
        self.assertIsNone(root.parent())
        self.assertIs(child.parent(), root)
        self.assertEqual(len(child.components()), 1)
    del child, action, root, other
    _removed()

  def test_an_engine_keeps_its_root(self) -> None:
    """A root the program lets go of stays the engine's, and goes with it
    where nobody holds it."""
    core = _part('Qt3DCore')
    engine = core.QAspectEngine()
    engine.setRootEntity(core.QEntity())
    _removed()
    gone = []
    engine.rootEntity().destroyed.connect(lambda *_: gone.append(True))
    _removed()
    self.assertEqual(gone, [])
    del engine
    _removed()
    self.assertEqual(gone, [True])

  def test_an_engine_qt_made_takes_its_root(self) -> None:
    """Qt removes the engine of a QQmlAspectEngine with nobody asked, and
    the root entity of a program with it, once."""
    core, more = _part('Qt3DCore'), _part('Qt3DQuick')
    self.assertIsNotNone(more)
    owner, root = core.Quick.QQmlAspectEngine(), core.QEntity()
    engine, child = owner.aspectEngine(), core.QEntity(root)
    engine.setRootEntity(root)
    engine.setRootEntity(root)
    self.assertIs(engine.rootEntity(), root)
    mine, shared = core.QAspectEngine(), core.QEntity()
    mine.setRootEntity(shared)
    for wrong in (shared, child):
      with self.assertRaises(TypeError):
        engine.setRootEntity(wrong)
    del engine, owner
    _removed()
    self._assertGone(root.parent, child.parent)
    self.assertIs(mine.rootEntity(), shared)

  def test_a_node_nobody_took_is_removed(self) -> None:
    """What Qt's own 'updateSpatialNode' made is removed where the program
    gives something else, or raises. The bytes of a texture say so: they are
    shared as long as a node has them."""
    threeD, quick = _part('QtQuick3D'), _part('QtQuick')
    quick.QQuickWindow.setSceneGraphBackend('rhi')
    quick.QQuickWindow.setGraphicsApi(
        quick.QSGRendererInterface.GraphicsApi.Null)
    scene = drawn._Scene()
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)
    does = []

    class Picture(threeD.QQuick3DTextureData):
      """Bytes of a texture."""

      def updateSpatialNode(self, node: Any) -> Any:
        """Has Qt make a node, and loses it."""
        made = super().updateSpatialNode(node)
        if does[-1] == 'raise':
          raise KeyError('a mistake of the program')
        if does[-1] == 'another':
          return super().updateSpatialNode(None)
        return made if does[-1] == 'give' else None

    for how in ('nothing', 'raise', 'another', 'give'):
      with self.subTest(how=how):
        does.append(how)
        picture = Picture()
        picture.setSize(QSize(32, 32))
        picture.setFormat(threeD.QQuick3DTextureData.Format.RGBA8)
        data = QByteArray(b'\x7f' * 4096)
        picture.setTextureData(data)
        scene.find('tex').setProperty('textureData', picture)
        if how == 'raise':
          with self.assertRaises(KeyError):
            scene.draw()
        else:
          scene.draw()
        does.append('give')
        #  Now the node alone has them, where there is one.
        picture.setTextureData(QByteArray())
        self.assertEqual(data.isDetached(), how != 'give')
        scene.draw()
        self.assertTrue(data.isDetached())
    scene.view.close()
    scene.remove(scene.view)
    scene.folder.cleanup()


class TestProgramsOfTheirOwn(unittest.TestCase):
  """
  What a program settles once: its application, and how Qt Quick draws.
  """

  def _check(self, program: str, wanted: List[str], **more: str) -> None:
    """Runs a program, which prints the lines wanted last."""
    said, code = _run(program, **more)
    if 'No module' in said or 'skipped' in said:
      self.skipTest(said[-200:])
    lines = [line for line in said.split('\n') if line]
    self.assertEqual(lines[-len(wanted):], wanted, said[-3000:])
    self.assertEqual(code, 0)

  def test_no_application(self) -> None:
    """What asks the application for the platform says that there is none,
    and works once there is one."""
    self._check(_NO_APPLICATION, [
        'none: 0 of 8 went on', 'a QCoreApplication: 0 of 8 went on',
        'a QGuiApplication: 7 of 8 went on',
        'a QApplication: 8 of 8 went on'])

  def test_the_renderer_in_software(self) -> None:
    """A node of Qt's renderer in software has no geometry and no material:
    Qt notes the address 1 for them."""
    self._check(_IN_SOFTWARE, ['None None None', 'gone 3', 'ended well'])

  def test_a_thread_of_its_own(self) -> None:
    """Qt draws on another thread and removes the nodes there, while the
    program looks at them."""
    self._check(_THREADED, ['threads 1 False', 'gone 25', 'ended well'],
                QSG_RENDER_LOOP='threaded')


#  Runs each of eight calls with no application, and with each of the three.
_NO_APPLICATION = """
import subprocess, sys
from cutienator.QtCore import QCoreApplication
from cutienator.QtGui import QGuiApplication, QOffscreenSurface
from cutienator.QtGui import QOpenGLContext, QWindow
from cutienator.QtQuick import QQuickRenderControl
from cutienator.QtQuick3D import QQuick3D
from cutienator.QtWidgets import QApplication, QWidget
kinds = QCoreApplication, QGuiApplication, QApplication

def said(name):
  went = 0
  for call in (lambda: QOpenGLContext().create(),
               QOpenGLContext.supportsThreadedOpenGL,
               lambda: QOffscreenSurface().create(),
               lambda: QOffscreenSurface().supportsOpenGL(),
               QWindow, QWidget, QQuickRenderControl,
               QQuick3D.idealSurfaceFormat):
    try:
      call()
      went += 1
    except RuntimeError as error:
      assert 'Application' in str(error), error
  print('%s: %d of 8 went on' % (name, went), flush=True)

if len(sys.argv) < 2 and '__file__' not in globals():
  import os
  which = os.environ.get('P215_KIND', '')
  if which:
    app = kinds[int(which)](['p215'])
    said('a %s' % type(app).__name__)
  else:
    said('none')
    source = os.environ.get('P215_SOURCE')
    for number in range(3):
      ran = subprocess.run(
          [sys.executable, '-B', '-c', sys.orig_argv[-1]],
          env=dict(os.environ, P215_KIND=str(number)),
          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
      print(ran.stdout.decode().strip().split(chr(10))[-1], flush=True)
      assert ran.returncode == 0, ran.stdout.decode()[-2000:]
"""

#  What the two programs drawing by Qt's own loop begin with.
_DRAWS = """
import sys, threading, time
from cutienator.QtCore import QRectF
from cutienator.QtGui import QColor, QImage
from cutienator.QtQuick import QQuickItem, QQuickWindow, QSGNode
from cutienator.QtQuick import QSGGeometry, QSGGeometryNode
from cutienator.QtQuick import QSGRendererInterface, QSGVertexColorMaterial
from cutienator.QtWidgets import QApplication
app = QApplication(sys.argv[:1])
nodes, threads = [], set()

def turn(seconds):
  end = time.time() + seconds
  while time.time() < end:
    app.processEvents()
    time.sleep(0.002)

def gone():
  count = 0
  for node in nodes:
    try:
      node.childCount()
    except RuntimeError:
      count += 1
  return count

class Item(QQuickItem):
  def updatePaintNode(self, old, data):
    threads.add(threading.get_ident())
    return old or make(self.window())

def add():
  item = Item()
  item.setFlag(QQuickItem.Flag.ItemHasContents)
  item.setWidth(20)
  item.setHeight(20)
  item.setParentItem(window.contentItem())
  return item
"""

_IN_SOFTWARE = _DRAWS + """
def make(window):
  node = window.createRectangleNode()
  node.setRect(QRectF(0, 0, 5, 5))
  node.setColor(QColor(255, 0, 0))
  nine, image = window.createNinePatchNode(), window.createImageNode()
  nine.update()
  image.setTexture(window.createTextureFromImage(
      QImage(4, 4, QImage.Format.Format_ARGB32)))
  nodes.extend((node, nine, image))
  node.appendChildNode(nine)
  node.appendChildNode(image)
  print(node.geometry(), node.material(), image.activeMaterial())
  return node

QQuickWindow.setSceneGraphBackend('software')
window = QQuickWindow()
window.resize(100, 100)
window.show()
item = add()
turn(0.2)
item.setParentItem(None)
turn(0.2)
print('gone', gone())
print('ended well')
"""

_THREADED = _DRAWS + """
def make(window):
  node = QSGGeometryNode()
  kind = QSGGeometry.defaultAttributes_ColoredPoint2D()
  node.setGeometry(QSGGeometry(kind, 40))
  node.setMaterial(QSGVertexColorMaterial())
  node.setFlag(QSGNode.Flag.OwnsGeometry)
  node.setFlag(QSGNode.Flag.OwnsMaterial)
  nodes.append(node)
  return node

QQuickWindow.setSceneGraphBackend('rhi')
QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
window = QQuickWindow()
window.resize(100, 100)
window.show()
for _ in range(25):
  item = add()
  turn(0.02)
  gone()
  item.setParentItem(None)
turn(0.3)
print('threads', len(threads), threading.get_ident() in threads)
print('gone', gone())
print('ended well')
"""


if __name__ == '__main__':
  unittest.main()
