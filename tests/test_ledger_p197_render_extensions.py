"""
TestLedgerP197RenderExtensions tests what was written by hand on 2026-12-22
so that a program can draw into a 3D scene of Qt Quick 3D (the ledger's
P197): the classes of QtQuick3DRuntimeRender and the ids of QtQuick3DUtils,
'QQuick3DExtensionHelpers', and 'updateSpatialNode' of the six classes of
QtQuick3D that have one. They run against the real target files, with a
'View3D' that Qt draws through a QRhi of the Null backend, which needs no
display and no graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import struct
import sys
import tempfile
import threading
import time
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List

#  The scene: '%(head)s' is written into the View3D, '%(brings)s' above it.
_QML = """
import QtQuick
import QtQuick3D
%(brings)s
View3D {
  width: 200; height: 150
  camera: cam
  %(head)s
  PerspectiveCamera { id: cam; objectName: "cam"; z: 300 }
  PerspectiveCamera { objectName: "cam2"; z: 400 }
  DirectionalLight { }
  Model { objectName: "cube"; source: "#Cube"
    materials: PrincipledMaterial { objectName: "mat" } }
  Model { objectName: "ball"; source: "#Sphere"; x: 100
    materials: DefaultMaterial { diffuseMap: Texture {
      objectName: "tex" } } }
  PrincipledMaterial { objectName: "edge"; baseColor: "blue" }
}
"""


class _Scene:
  """A window with the scene, and a way to have it drawn anew."""

  def __init__(self, head: str = '', brings: str = '') -> None:
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlListReference
    from cutienator.QtQuick import QQuickView
    self.folder = tempfile.TemporaryDirectory()
    path = os.path.join(self.folder.name, 'scene.qml')
    with open(path, 'w', encoding='utf-8') as file:
      file.write(_QML % dict(head=head, brings=brings))
    self.view = QQuickView()
    self.view.setSource(QUrl.fromLocalFile(path))
    self.errors = [error.toString() for error in self.view.errors()]
    self.root = self.view.rootObject()
    self.frames, self.width = [], 200
    self.view.frameSwapped.connect(lambda: self.frames.append(1))
    if self.root is not None:
      self.listed = QQmlListReference(self.root, 'extensions')

  def find(self, name: str) -> Any:
    """Gives the object of the scene of a name."""
    from cutienator.QtCore import QObject
    return self.root.findChild(QObject, name)

  def draw(self, count: int = 3) -> None:
    """Has the scene drawn anew so many times. What a function of an
    extension raises is raised here."""
    from cutienator.QtCore import QCoreApplication
    self.view.show()
    for _ in range(count):
      self.width += 1
      self.root.setProperty('width', self.width)
      goal, end = len(self.frames) + 1, time.time() + 10
      while time.time() < end and len(self.frames) < goal:
        QCoreApplication.processEvents()
        time.sleep(0.001)

  @staticmethod
  def remove(item: Any) -> None:
    """Has Qt remove an object now, as its loop of events would."""
    from cutienator.QtCore import QCoreApplication, QEvent
    item.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)


def _createClasses() -> Any:
  """Gives the two classes a program writes to draw into a scene: an
  extension that runs what it is given in each of its functions and notes
  which ran, and an item that gives Qt the extension 'make' makes."""
  from cutienator.QtQuick3D import QQuick3DRenderExtension
  from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtension

  class Drawing(QSSGRenderExtension):
    """Runs 'calls', by the names of the functions."""

    def __init__(self, *args: Any, **calls: Callable) -> None:
      super().__init__(*args)
      self.calls, self.ran = calls, []

    def _run(self, name: str, data: Any) -> Any:
      """Notes the call and runs what was given for it."""
      self.ran.append(name)
      if name in self.calls:
        return self.calls[name](self, data)
      return None

    def prepareData(self, data: Any) -> bool:
      """There is something to draw, unless what was given says no."""
      return False if self._run('prepareData', data) is False else True

    def prepareRender(self, data: Any) -> None:
      """See '_run'."""
      self._run('prepareRender', data)

    def render(self, data: Any) -> None:
      """See '_run'."""
      self._run('render', data)

    def resetForFrame(self) -> None:
      """Notes the call."""
      self.ran.append('resetForFrame')

    def mode(self) -> Any:
      """Draws within the pass of the scene."""
      return QSSGRenderExtension.RenderMode.Main

    def stage(self) -> Any:
      """Draws over the scene."""
      return QSSGRenderExtension.RenderStage.PostColor

  class Item(QQuick3DRenderExtension):
    """Gives Qt what 'make' makes, and goes on with it."""

    def __init__(self, make: Callable) -> None:
      super().__init__()
      self.make = make

    def updateSpatialNode(self, node: Any) -> Any:
      """The extension Qt has, or a new one."""
      return node or self.make()
  return Drawing, Item


def _getHeld() -> Dict[int, Any]:
  """Gives the extensions held for Qt, by address."""
  from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtension
  return QSSGRenderExtension.__held_by_qt__


class TestLedgerP197RenderExtensions(BaseTest):
  """A program draws into a 3D scene, and nothing it does ends it."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the Null
    backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    from cutienator.QtWidgets import QApplication
    cls.app = QApplication(sys.argv[:1])
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    cls.Drawing, cls.Item = _createClasses()

  def _createScene(self, *args: str) -> _Scene:
    """Gives a scene, or skips where Qt's module of QML 'QtQuick3D' is not
    installed."""
    scene = _Scene(*args)
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)
    self.addCleanup(self._endScene, scene)
    return scene

  def _endScene(self, scene: _Scene) -> None:
    """Closes a scene, whose extensions go with it."""
    scene.view.close()
    scene.remove(scene.view)
    scene.folder.cleanup()

  def _add(self, scene: _Scene, **calls: Callable) -> Any:
    """Puts an item with a Drawing into a scene, and gives the item."""
    item = self.Item(lambda: self.Drawing(**calls))
    self.assertTrue(scene.listed.append(item))
    return item

  def testFunctionsRunAndTheFrameEnds(self) -> None:
    """Qt calls the functions of the program with the data of the frame, and
    what it lent for a call is refused after it."""
    kept, seen = [], []

    def look(drawing: Any, data: Any) -> None:
      """Notes the camera, the nodes and the data."""
      from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
      seen.append(sorted(Helpers.getNodeIdType(one).name
                         for one in data.getLayerNodes(1)))
      self.assertFalse(Helpers.isNull(data.activeCamera()))
      kept.append(data)

    def draw(drawing: Any, data: Any) -> None:
      """Notes the command buffer and the context."""
      context = data.contextInterface().rhiContext()
      self.assertEqual(context.rhi().backendName(), 'Null')
      self.assertEqual(context.mainPassSampleCount(), 1)
      kept.extend((context, context.commandBuffer(),
                   context.mainRenderPassDescriptor()))
    scene = self._createScene()
    self._add(scene, prepareData=look, render=draw)
    scene.draw()
    ran = [*_getHeld().values()][-1].ran
    self.assertEqual(ran[:5], [
        'prepareData', 'prepareRender', 'render', 'resetForFrame',
        'prepareData'])
    self.assertEqual(seen[0], [
        'DirectionalLight', 'Model', 'Model', 'PerspectiveCamera',
        'PerspectiveCamera', 'SceneRoot'])
    for one in kept[:4]:
      with self.assertRaises(RuntimeError) as caught:
        one.uglySide.getAddress()
      self.assertIn('for that call alone', str(caught.exception))

  def testModelsAreDrawnByTheHelpers(self) -> None:
    """Qt's example of an outline: a model drawn twice, once larger and of
    another material."""
    from cutienator.QtGui import QRhiGraphicsPipeline
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGModelHelpers as Models
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers as Help
    from cutienator.QtQuick3DRuntimeRender import (
        QSSGRhiGraphicsPipelineState as State)
    scene, done = self._createScene(), []

    def look(drawing: Any, data: Any) -> bool:
      """Prepares both."""
      camera = data.activeCamera()
      model = Helpers.getNodeId(scene.find('cube'))
      edge = Helpers.getResourceId(scene.find('edge'))
      first = Help.prepareForRender(data, drawing, camera)
      second = Help.prepareForRender(data, drawing, camera, 1)
      plain = Help.createRenderables(
          data, first, [model], Help.CreateFlag.Steal)
      larger = Help.createRenderables(data, second, (model,))
      Models.setModelMaterials(data, larger, model, [edge])
      place = Models.getGlobalTransform(data, model)
      place.scale(1.05)
      Models.setGlobalTransform(data, larger, model, place)
      self.assertEqual(
          Models.getGlobalTransform(data, model, second), place)
      self.assertNotEqual(Models.getGlobalTransform(data, model), place)
      Models.setGlobalOpacity(data, larger, model, 0.5)
      self.assertEqual(Models.getGlobalOpacity(data, model, second), 0.5)
      self.assertEqual(Models.getGlobalOpacity(data, model), 1.0)
      drawing.results = (Help.commit(data, first, plain),
                         Help.commit(data, second, larger))
      return not any(Helpers.isNull(one) for one in drawing.results)

    def prepare(drawing: Any, data: Any) -> None:
      """Makes the pipelines, the second with no depth written."""
      context = data.contextInterface().rhiContext()
      state = data.getPipelineState()
      state.flags |= State.Flag.UsesStencilRef | State.Flag.BlendEnabled
      state.cullMode = QRhiGraphicsPipeline.CullMode.Back
      state.stencilOpFrontState.compareOp = (
          QRhiGraphicsPipeline.CompareOp.NotEqual)
      self.assertIs(state.stencilOpFrontState.compareOp,
                    QRhiGraphicsPipeline.CompareOp.NotEqual)
      for result in drawing.results:
        Help.prepareRenderables(
            data, result, context.mainRenderPassDescriptor(), state)
        state.flags &= ~State.Flag.DepthWriteEnabled

    def draw(drawing: Any, data: Any) -> None:
      """Draws both."""
      for result in drawing.results:
        Help.renderRenderables(data, result)
      done.append(drawing.results)
    self._add(scene, prepareData=look, prepareRender=prepare, render=draw)
    scene.draw()
    self.assertGreaterEqual(len(done), 3)
    self.assertNotEqual(done[0], done[1])

  def testAnIdIsLookedForBeforeQtReadsIt(self) -> None:
    """An id Qt reads as an address: a made up one, one of another sort of
    object, one of another frame and one of a removed object are refused."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGCameraHelpers
    from cutienator.QtQuick3DRuntimeRender import QSSGModelHelpers as Models
    from cutienator.QtQuick3DRuntimeRender import QSSGPrepContextId
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderablesId
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers as Help
    from cutienator.QtQuick3DUtils import QSSGCameraId, QSSGNodeId
    from cutienator.QtQuick3DUtils import QSSGResourceId
    scene, old, looked, edges = self._createScene(), [], [], []

    def look(drawing: Any, data: Any) -> None:
      """Tries the ids that are wrong in every frame."""
      camera = data.activeCamera()
      context = Help.prepareForRender(data, drawing, camera)
      model = Helpers.getNodeId(scene.find('cube'))
      material = Helpers.getResourceId(scene.find('mat'))
      models = Help.createRenderables(data, context, [model])
      wrong = (
          (Help.prepareForRender, data, drawing, QSSGCameraId(0x1230)),
          (Help.prepareForRender, data, drawing, QSSGCameraId(model.value)),
          (Help.createRenderables, data, context, [QSSGNodeId(0x1230)]),
          (Help.createRenderables, data, context,
           [QSSGNodeId(material.value)]),
          (Help.createRenderables, data, QSSGPrepContextId(7), [model]),
          (Help.commit, data, context, QSSGRenderablesId(7)),
          (Models.setModelMaterials, data, models, [QSSGResourceId(64)]),
          (Models.setModelMaterials, data, models,
           [QSSGResourceId(model.value)]),
          (Models.setModelMaterials, data, models,
           [QSSGResourceId.Invalid]),
          (Models.getLocalTransform, data, QSSGNodeId(0x1230)),
          (Helpers.getNodeIdType, QSSGNodeId(0x1230)),
          (data.getLayerNodes, QSSGCameraId(0x1230)),
          (data.getAttachmentCount, QSSGResourceId(0x1230)),
          (QSSGCameraHelpers.getViewProjectionMatrix, QSSGCameraId(0x1230)))
      for call, *args in wrong:
        with self.assertRaises(ValueError):
          call(*args)
      if old:
        with self.assertRaises(ValueError):
          Help.createRenderables(data, old[0], [model])
      if edges:
        with self.assertRaises(ValueError):
          Models.setModelMaterials(data, models, edges)
      self.assertTrue(Helpers.isNull(
          Help.createRenderables(data, context, [])))
      old.append(context)
      looked.append(True)
    self._add(scene, prepareData=look)
    scene.draw(3)
    edge = Helpers.getResourceId(scene.find('edge'))
    self.assertFalse(Helpers.isNull(edge))
    scene.remove(scene.find('edge'))
    edges.append(edge)
    looked.clear()
    scene.draw(2)
    self.assertGreaterEqual(len(looked), 2)

  def testEachCameraHasASlotOfItsOwn(self) -> None:
    """Qt goes on with the first camera of a slot, also after its removal:
    each camera is given another slot."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers as Help
    scene, used = self._createScene(), {}
    names = ['cam']

    def look(drawing: Any, data: Any) -> None:
      """Prepares the cube with the camera of the moment, in slot 3."""
      camera = Helpers.getCameraId(scene.find(names[0]))
      context = Help.prepareForRender(data, drawing, camera, 3)
      used.setdefault(names[0], set()).add(context.value & 0xffff)
      models = Help.createRenderables(
          data, context, [Helpers.getNodeId(scene.find('cube'))])
      self.assertFalse(Helpers.isNull(Help.commit(data, context, models)))
    self._add(scene, prepareData=look)
    scene.draw(2)
    names[0] = 'cam2'
    scene.draw(2)
    names[0] = 'cam'
    scene.draw(2)
    self.assertEqual([len(one) for one in used.values()], [1, 1])
    self.assertNotEqual(used['cam'], used['cam2'])
    names[0] = 'cam2'
    scene.root.setProperty('camera', scene.find('cam2'))
    scene.remove(scene.find('cam'))
    scene.draw(4)

  def testQtOwnsWhatItWasGiven(self) -> None:
    """The program need not keep an extension; it goes as Qt removes it, and
    one that was replaced is not taken again."""
    from cutienator.QtQuick3D import QQuick3DRenderExtension
    scene, made, gone = self._createScene(), [], []
    before = len(_getHeld())

    def make() -> Any:
      """A Drawing whose end is noted."""
      out = self.Drawing()
      weakref.finalize(out, gone.append, True)
      made.append(weakref.ref(out))
      return out
    item = self.Item(make)
    scene.listed.append(item)
    scene.draw()
    gc.collect()
    self.assertEqual((len(made), len(gone)), (1, 0))
    self.assertEqual(len(_getHeld()), before + 1)
    first = made[0]()
    scene.remove(item)
    scene.draw()
    self.assertEqual(len(_getHeld()), before)
    with self.assertRaises(RuntimeError):
      first.hasGraphicsResources()
    del first
    gc.collect()
    self.assertEqual(gone, [True])
    lost = self.Drawing()
    turns = iter((lost, self.Drawing(), lost))

    class Turns(QQuick3DRenderExtension):
      """Gives another one each time."""

      def updateSpatialNode(self, node: Any) -> Any:
        """The next one."""
        return next(turns)
    other = Turns()
    scene.listed.append(other)
    scene.draw(2)
    other.update()
    scene.draw(2)
    other.update()
    with self.assertRaises(ValueError) as caught:
      scene.draw(2)
    self.assertIn('was given before', ' '.join(
        str(caught.exception).split()))

  def testOnlyWhatQtCanDrawIsTaken(self) -> None:
    """'updateSpatialNode' gives an extension, what Qt's own gave, or
    None."""
    from cutienator.QtQuick3D import QQuick3DGeometry
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject
    scene, seen = self._createScene(), []
    item = self.Item(lambda: 'text')
    scene.listed.append(item)
    with self.assertRaises(TypeError):
      scene.draw()
    scene.remove(item)
    Drawing = self.Drawing

    class Shape(QQuick3DGeometry):
      """Gives Qt what 'gives' says."""
      gives = 'own'

      def updateSpatialNode(self, node: Any) -> Any:
        """Qt's own is noted."""
        out = super().updateSpatialNode(node)
        seen.append((node is None, out.type))
        seen.append(out)
        return Drawing() if self.gives == 'extension' else out
    shape = Shape()
    shape.setVertexData(struct.pack('<9f', 0, 9, 0, -9, -9, 0, 9, -9, 0))
    shape.setStride(12)
    shape.addAttribute(
        QQuick3DGeometry.Attribute.Semantic.PositionSemantic, 0,
        QQuick3DGeometry.Attribute.ComponentType.F32Type)
    self.assertTrue(scene.find('ball').setProperty('geometry', shape))
    scene.draw()
    self.assertEqual(
        seen[0], (True, QSSGRenderGraphObject.Type.Geometry))
    with self.assertRaises(RuntimeError):
      seen[1].hasGraphicsResources()
    with self.assertRaises(RuntimeError):
      shape.updateSpatialNode(None)
    shape.gives = 'extension'
    shape.update()
    with self.assertRaises(ValueError):
      scene.draw(2)

  def testRemovedWhileListed(self) -> None:
    """An item leaves the list of its View3D as it goes, the others keep
    their order, and a View3D that was hidden meanwhile draws on."""
    scene = self._createScene()
    before = len(_getHeld())
    items = [self._add(scene) for _ in range(4)]
    scene.draw()
    scene.remove(items[1])
    scene.draw()
    self.assertEqual(scene.listed.count(), 3)
    for place, item in enumerate((items[0], items[2], items[3])):
      self.assertIs(scene.listed.at(place), item)
    scene.root.setProperty('visible', False)
    scene.remove(items[0])
    scene.view.update()
    self.app.processEvents()
    scene.root.setProperty('visible', True)
    scene.draw()
    self.assertEqual(scene.listed.count(), 2)
    self.assertEqual(len(_getHeld()), before + 2)

  def testATextureIsTakenBack(self) -> None:
    """A provider registers what it draws into. Qt goes on reading the
    texture by its address, so removing it takes it back first."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiResource, QRhiTexture
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3D import QQuick3DTextureProviderExtension
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtension
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtensionHelpers
    from cutienator.QtQuick3DRuntimeRender import (
        QSSGRenderTextureProviderExtension)
    from cutienator.QtQuick3DUtils import QSSGExtensionId
    scene, made = self._createScene(), []

    class Provider(QSSGRenderTextureProviderExtension):
      """Registers a texture, and removes it when it is told to."""
      texture, goes = None, False

      def prepareData(self, data: Any) -> bool:
        """Always."""
        return True

      def prepareRender(self, data: Any) -> None:
        """Makes the texture or removes it."""
        if self.goes:
          if self.texture is not None:
            self.texture.deleteLater()
            self.texture = None
        elif self.texture is None:
          rhi = data.contextInterface().rhiContext().rhi()
          self.texture = rhi.newTexture(
              QRhiTexture.Format.RGBA8, QSize(16, 16), 1,
              QRhiTexture.Flag.RenderTarget)
          self.texture.create()
          register = QSSGRenderExtensionHelpers.registerRenderResult
          register(data, Helpers.getExtensionId(item), self.texture)
          try:
            register(data, QSSGExtensionId(0x1230), self.texture)
          except ValueError as error:
            made.append(error)

      def render(self, data: Any) -> None:
        """Nothing."""

      def resetForFrame(self) -> None:
        """Nothing."""

    class Source(QQuick3DTextureProviderExtension):
      """What the Texture of the scene is given."""

      def updateSpatialNode(self, node: Any) -> Any:
        """The provider."""
        return node or Provider()
    item = Source()
    self.assertTrue(scene.find('tex').setProperty('textureProvider', item))
    scene.draw()
    provider = [*_getHeld().values()][-1]
    self.assertIsInstance(provider, Provider)
    self.assertIs(provider.mode(), QSSGRenderExtension.RenderMode.Standalone)
    self.assertEqual(len(made), 1)
    self.assertEqual(len(QRhiResource.__removal_calls__), 1)
    provider.goes = True
    scene.draw()
    self.assertEqual(len(QRhiResource.__removal_calls__), 0)
    provider.goes = False
    scene.draw()
    scene.remove(item)
    scene.draw()

    class Wrong(Provider):
      """Writes what Qt declares final."""

      def mode(self) -> Any:
        """Never called."""
        return QSSGRenderExtension.RenderMode.Main
    with self.assertRaises(TypeError):
      Wrong().hasGraphicsResources()

  def testATypeOfTheProgram(self) -> None:
    """The type of an extension is one Qt knows an extension by, and its
    flags keep what Qt needs."""
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject
    Type, Base, Flags = (
        QSSGRenderGraphObject.Type, QSSGRenderGraphObject.BaseType,
        QSSGRenderGraphObject.Flags)
    own = Flags.HasGraphicsResources
    one = self.Drawing(0x80000005, own)
    self.assertEqual(one.type.value, 0x80080005)
    self.assertTrue(one.isUserType(one.type) and one.isExtension(one.type))
    self.assertFalse(one.isNodeType(one.type))
    self.assertEqual(self.Drawing(Base.User | Base.Extension, own).type
                     .value, 0x80080000)
    for wrong in (Type.Model, Base.Camera, 0x1000, -1, 1 << 40):
      with self.assertRaises(ValueError):
        self.Drawing(wrong, own)
    with self.assertRaises(ValueError):
      self.Drawing(5, Flags.InternallyReserved)
    for wrong in (Flags(0), Flags(0x10001)):
      with self.assertRaises(ValueError):
        one.flags = wrong
    self.assertIs(one.flags, own)

  def testAnotherThreadIsRefused(self) -> None:
    """The data of a frame is good on the thread Qt draws on alone."""
    scene, caught = self._createScene(), []

    def look(drawing: Any, data: Any) -> None:
      """Asks from a thread of its own."""
      def ask() -> None:
        """Notes what is said."""
        try:
          data.activeCamera()
        except RuntimeError as error:
          caught.append(error)
      thread = threading.Thread(target=ask)
      thread.start()
      thread.join()
    self._add(scene, prepareData=look)
    scene.draw(1)
    self.assertTrue(caught)

  def testClassesOfPythonInQml(self) -> None:
    """The classes a program builds on are declared in QML."""
    from cutienator.QtQml import qmlRegisterType
    from cutienator.QtQuick3D import QQuick3DRenderExtension
    from cutienator.QtQuick3D import QQuick3DTextureData
    Drawing, seen = self.Drawing, []

    class Named(QQuick3DRenderExtension):
      """An extension of the program."""

      def updateSpatialNode(self, node: Any) -> Any:
        """Draws nothing much."""
        return node or Drawing()

    class Picture(QQuick3DTextureData):
      """The data of a texture."""

      def updateSpatialNode(self, node: Any) -> Any:
        """Notes the call and has Qt do it."""
        seen.append(node)
        return super().updateSpatialNode(node)
    for one in (Named, Picture):
      qmlRegisterType(one, 'P197', 1, 0, one.__name__)
    scene = self._createScene('''
        extensions: Named { objectName: "named" }
        Model { source: "#Cube"; materials: DefaultMaterial {
          diffuseMap: Texture { textureData: Picture { } } } }''',
                              'import P197 1.0')
    scene.draw()
    self.assertIsInstance(scene.find('named'), Named)
    self.assertIn('render', [*_getHeld().values()][-1].ran)
    self.assertEqual(seen, [None])

  def testValuesAreReadAndWritten(self) -> None:
    """The structs of data members, their copies, and what they refuse."""
    from cutienator.QtGui import QRhiGraphicsPipeline, QVector3D
    from cutienator.QtQuick3DRuntimeRender import QSSGLightmapperOptions
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderPickResult
    from cutienator.QtQuick3DRuntimeRender import (
        QSSGRhiGraphicsPipelineState)
    state = QSSGRhiGraphicsPipelineState()
    self.assertEqual((state.stencilWriteMask, state.samples,
                      state.colorAttachmentCount, state.lineWidth),
                     (255, 1, 1, 1.0))
    state.targetBlend[3].enable = True
    state.viewport.setViewport(1.0, 2.0, 3.0, 4.0)
    state.depthBias = -5
    other = copy.copy(state)
    state.targetBlend = [state.targetBlend[3]]
    self.assertEqual([one.enable for one in state.targetBlend],
                     [True] + [False] * 7)
    self.assertTrue(other.targetBlend[3].enable)
    self.assertEqual(other.viewport.viewport(), (1.0, 2.0, 3.0, 4.0))
    self.assertEqual(other.depthBias, -5)
    Compare = QRhiGraphicsPipeline.CompareOp
    for name, wrong, kind in (
        ('colorAttachmentCount', 9, ValueError),
        ('samples', 0, ValueError), ('stencilRef', -1, ValueError),
        ('depthFunc', Compare(99), ValueError),
        ('depthFunc', 3, TypeError), ('viewport', None, TypeError),
        ('targetBlend', [state.targetBlend[0]] * 9, ValueError)):
      with self.assertRaises(kind):
        setattr(state, name, wrong)
    pick = QSSGRenderPickResult()
    self.assertEqual((pick.m_hitObject, pick.m_instanceIndex), (None, -1))
    drawing = self.Drawing()
    pick.m_hitObject, pick.m_faceNormal = drawing, QVector3D(1, 2, 3)
    pick.m_scenePosition.setX(4.0)
    again = copy.deepcopy(pick)
    self.assertIs(again.m_hitObject, drawing)
    self.assertEqual(again.m_faceNormal.z(), 3.0)
    self.assertEqual(again.m_scenePosition.x(), 4.0)
    light = QSSGLightmapperOptions()
    light.source, light.sigma = 'æ.bin', 3
    light.indirectLightEnabled = False
    light = QSSGLightmapperOptions(light)
    self.assertEqual((light.source, light.sigma), ('æ.bin', 3.0))
    self.assertFalse(light.indirectLightEnabled)
    self.assertEqual(light.indirectLightSamples, 256)

  def testAContextOfTheProgram(self) -> None:
    """A QSSGRhiContext of the program for a QRhi of its own: what it gives
    keeps it, and it keeps the QRhi."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhi, QRhiSampler, QRhiTexture
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderContextInterface
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiSamplerDescription
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    context = QSSGRhiContext(rhi)
    self.assertIsNone(context.commandBuffer())
    says = QSSGRhiSamplerDescription()
    says.minFilter = QRhiSampler.Filter.Linear
    says.magFilter = QRhiSampler.Filter.Nearest
    sampler = context.sampler(says)
    self.assertIs(sampler.minFilter(), QRhiSampler.Filter.Linear)
    batch, none = rhi.nextResourceUpdateBatch(), QRhiTexture.Flag(0)
    self.assertEqual(
        context.dummyTexture(none, batch).pixelSize(), QSize(64, 64))
    for size in (QSize(0, 4), QSize(4, -1), QSize(1 << 30, 4)):
      with self.assertRaises(ValueError):
        context.dummyTexture(none, batch, size)
    batch.release()
    whole = QSSGRenderContextInterface(rhi)
    inner = whole.rhiContext()
    del context, whole, rhi
    gc.collect()
    self.assertTrue(inner.isValid())
    self.assertIs(sampler.minFilter(), QRhiSampler.Filter.Linear)

  def testAnIdIsKeptOnlyWhileItIsUsed(self) -> None:
    """Qt gives new ids at every frame, so their members without a name are
    not kept as those of other enums are."""
    from cutienator.QtQuick3DRuntimeRender import QSSGPrepContextId
    from cutienator.QtQuick3DUtils import QSSGNodeId
    one = QSSGNodeId(0x51230)
    self.assertIs(QSSGNodeId(0x51230), one)
    self.assertNotEqual(one, QSSGPrepContextId(0x51230))
    self.assertIs(QSSGNodeId(0), QSSGNodeId.Invalid)
    del one
    gc.collect()
    self.assertNotIn(0x51230, QSSGNodeId.__nameless_members__)
