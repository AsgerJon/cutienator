"""
TestLedgerP203RenderExtensionsMore tests what readers of the code found, on
2026-12-22, in how a program draws into a 3D scene of Qt Quick 3D (the
ledger's P203): textures that outlive the window they are registered in, a
window its extension names, models Qt does not draw, and values Qt has no
name or no room for. The scene and the classes of the program are those of
'test_ledger_p197_render_extensions'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
import tempfile
import threading
import time
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from test_ledger_p197_render_extensions import _createClasses, _getHeld
from test_ledger_p197_render_extensions import _QML, _Scene

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  A program of its own, drawn by Qt's loop with a thread for each window:
#  which loop there is, is settled at the first window of a program.
_THREADED = """
import sys, threading
from test_ledger_p197_render_extensions import _createClasses, _Scene
from cutienator.QtCore import QSize
from cutienator.QtGui import QRhiTexture
from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtensionHelpers
from cutienator.QtWidgets import QApplication
app = QApplication(sys.argv[:1])
QQuickWindow.setSceneGraphBackend('rhi')
QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
Drawing, Item = _createClasses()
textures, threads, goes = {}, set(), []

def look(drawing, data):
  threads.add(threading.get_ident())
  rhi = data.contextInterface().rhiContext().rhi()
  if goes:
    if textures:
      textures.popitem()[1].deleteLater()
      print('removed by the extension')
    return
  if threading.get_ident() not in textures:
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(16, 16), 1,
        QRhiTexture.Flag.RenderTarget)
    texture.create()
    textures[threading.get_ident()] = texture
  QSSGRenderExtensionHelpers.registerRenderResult(
      data, Helpers.getExtensionId(item), textures[threading.get_ident()])

one, two = _Scene(), _Scene()
if one.root is None:
  print('no scene')
  sys.exit()
item = Item(lambda: Drawing(prepareData=look))
one.listed.append(item)
one.draw(2)
first = [*textures.values()][0]
print('threads', len(threads), threading.get_ident() in threads)
try:
  first.deleteLater()
except RuntimeError as error:
  print('refused here:', 'another thread' in str(error))
two.listed.append(item)
try:
  two.draw(2)
except ValueError as error:
  print('refused there:', 'the window its object is in' in str(error))
two.listed.clear()
textures = {1: first}
goes.append(True)
one.draw(2)
for scene in (two, one):
  scene.view.close()
  scene.remove(scene.view)
print('ended well')
"""

#  What some tests have in the scene beside the models there.
_MORE = """
  Node { objectName: "moved"; y: 1000
    PerspectiveCamera { objectName: "high"; z: 300 } }
  Skin { objectName: "skin" }
  Node { objectName: "group"
    Model { objectName: "cone"; source: "#Cone"
      materials: PrincipledMaterial { } } }
"""


#  A scene for the 'importScene' of a View3D: '%s' is what it begins with.
_IMPORTED = """
import QtQuick3D
%s
  Node {
    Model { objectName: "inner"; source: "#Cube"
      materials: PrincipledMaterial { }
      Model { objectName: "below"; source: "#Sphere"
        materials: PrincipledMaterial { } } } }
  Model { objectName: "outer"; source: "#Cone"
    materials: PrincipledMaterial { } }
}
"""


class TestLedgerP203RenderExtensionsMore(BaseTest):
  """What ended a program that draws into a scene, or went on in silence."""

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

  def _createScene(self, head: str = '') -> _Scene:
    """Gives a scene, or skips where Qt's module of QML 'QtQuick3D' is not
    installed."""
    scene = _Scene(head)
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)
    self.addCleanup(self._endScene, scene)
    return scene

  @staticmethod
  def _endScene(scene: _Scene) -> None:
    """Closes a scene, whose extensions go with it. Does nothing for one
    that is closed."""
    if scene.view.uglySide.isGone():
      return
    scene.view.close()
    scene.remove(scene.view)
    scene.folder.cleanup()

  def _add(self, scene: _Scene, *args: Any, **calls: Callable) -> Any:
    """Puts an item with a Drawing into a scene, and gives the item."""
    item = self.Item(lambda: self.Drawing(*args, **calls))
    self.assertTrue(scene.listed.append(item))
    return item

  @staticmethod
  def _newTexture(rhi: Any) -> Any:
    """Gives a texture a program draws into."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(16, 16), 1,
        QRhiTexture.Flag.RenderTarget)
    texture.create()
    return texture

  @staticmethod
  def _countWindows(address: int) -> int:
    """Takes the texture at an address back, and gives how many windows it
    was registered in."""
    from cutienator.occult import Rituals
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_extension_helpers_take_back',
        address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TEXTURES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _registerInTwo(self, *args: Any) -> Tuple[Any, ...]:
    """Lists one item in two windows, whose extension registers a texture in
    each. Gives both scenes, the item, and the textures by the addresses of
    their QRhis."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtensionHelpers
    register = QSSGRenderExtensionHelpers.registerRenderResult
    one, two = self._createScene(), self._createScene()
    textures, threads = {}, set()

    def look(drawing: Any, data: Any) -> None:
      """Registers the texture of the window, and no other's."""
      threads.add(threading.get_ident())
      rhi = data.contextInterface().rhiContext().rhi()
      name = rhi.uglySide.getAddress()
      if name not in textures:
        for other in textures.values():
          with self.assertRaises(ValueError) as caught:
            register(data, Helpers.getExtensionId(item), other)
          self.assertIn('another QRhi', str(caught.exception))
        textures[name] = self._newTexture(rhi)
        register(data, Helpers.getExtensionId(item), textures[name])
    item = self._add(one, *args, prepareData=look)
    one.draw(2)
    if threads != {threading.get_ident()}:
      self.skipTest('Qt draws each window on a thread of its own here')
    self.assertTrue(two.listed.append(item))
    two.draw(2)
    self.assertEqual(len(textures), 2)
    return one, two, item, textures

  def testATextureOutlivesItsWindow(self) -> None:
    """One extension is listed in two windows. The second goes: its texture
    is taken back before, and that of the first stays. Removing either ended
    the program."""
    one, two, item, textures = self._registerInTwo()
    first, second = textures.values()
    #  Asked before the window goes, and its QRhi with it: the texture is
    #  refused every use then but its removal.
    places = [one.uglySide.getAddress() for one in (first, second)]
    self._endScene(two)
    self.assertEqual(self._countWindows(places[1]), 0)
    second.deleteLater()
    self.assertEqual(self._countWindows(places[0]), 1)
    first.deleteLater()
    one.draw(2)
    self._endScene(one)

  def testAnExtensionOutlivesAWindow(self) -> None:
    """As before, and the extension goes after the second window: one of a
    type of the program has what it registered taken back as it goes."""
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject
    one, two, item, textures = self._registerInTwo(
        0x80000001, QSSGRenderGraphObject.Flags.HasGraphicsResources)
    before = len(_getHeld())
    self._endScene(two)
    one.remove(item)
    one.draw(2)
    self.assertEqual(len(_getHeld()), before - 1)
    first = [*textures.values()][0]
    self.assertEqual(self._countWindows(first.uglySide.getAddress()), 0)
    self._endScene(one)

  def testWindowsOfOneQRhi(self) -> None:
    """Two windows drawn with one QRhi, as two QQuickWidgets in a window are:
    what goes with one leaves alone what is registered in the other."""
    from cutienator.QtCore import QSize, QUrl
    from cutienator.QtGui import QRhi, QRhiColorAttachment, QRhiRenderBuffer
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtQml import QQmlListReference
    from cutienator.QtQuick import QQuickGraphicsDevice, QQuickRenderControl
    from cutienator.QtQuick import QQuickRenderTarget, QQuickWindow
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtensionHelpers
    rhi, engine = QRhi.create(QRhi.Implementation.Null, None), QQmlEngine()
    folder, windows, seen = tempfile.TemporaryDirectory(), [], {}
    self.addCleanup(folder.cleanup)
    path = os.path.join(folder.name, 'scene.qml')
    with open(path, 'w', encoding='utf-8') as file:
      file.write(_QML % dict(head='', brings=''))

    def look(drawing: Any, data: Any) -> None:
      """Registers a texture of its own in each, once."""
      name = data.contextInterface().uglySide.getAddress()
      if name not in seen:
        seen[name] = self._newTexture(rhi)
        QSSGRenderExtensionHelpers.registerRenderResult(
            data, Helpers.getExtensionId(item), seen[name])
    item = self.Item(lambda: self.Drawing(prepareData=look))
    for _ in range(2):
      control = QQuickRenderControl()
      window = QQuickWindow(control)
      window.setGraphicsDevice(QQuickGraphicsDevice.fromRhi(rhi))
      component = QQmlComponent(engine, QUrl.fromLocalFile(path))
      root = component.create()
      if root is None:
        self.skipTest('QML has no scene here')
      root.setParentItem(window.contentItem())
      window.setGeometry(0, 0, 200, 150)
      self.assertTrue(control.initialize())
      size = QSize(200, 150)
      texture = self._newTexture(rhi)
      depth = rhi.newRenderBuffer(
          QRhiRenderBuffer.Type.DepthStencil, QSize(16, 16), 1)
      depth.create()
      target = rhi.newTextureRenderTarget(
          QRhiTextureRenderTargetDescription(
              QRhiColorAttachment(texture), depth))
      passes = target.newCompatibleRenderPassDescriptor()
      target.setRenderPassDescriptor(passes)
      target.create()
      window.setRenderTarget(QQuickRenderTarget.fromRhiRenderTarget(target))
      self.assertTrue(QQmlListReference(root, 'extensions').append(item))
      windows.append((control, window, root, size, texture, depth, target,
                      passes))
    for turn in range(4):
      control, window, root = windows[turn % 2][:3]
      root.setProperty('width', 201 + turn)
      control.polishItems()
      control.beginFrame()
      control.sync()
      control.render()
      control.endFrame()
    first, second = seen.values()
    windows[1][0].invalidate()
    self.assertEqual(self._countWindows(second.uglySide.getAddress()), 0)
    self.assertEqual(self._countWindows(first.uglySide.getAddress()), 1)
    windows[0][0].invalidate()

  def testAnotherThreadIsRefused(self) -> None:
    """With a thread for each window, an extension registers in the window
    its object is in alone, and its texture is removed on that thread."""
    here = os.path.dirname(os.path.abspath(__file__))
    paths = [here, *(one for one in sys.path if one)]
    ran = subprocess.run(
        [sys.executable, '-B', '-X', 'faulthandler', '-c', _THREADED],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=100,
        env=dict(os.environ, QSG_RENDER_LOOP='threaded',
                 PYTHONPATH=os.pathsep.join(map(os.path.abspath, paths))))
    said = ran.stdout.decode('utf-8', 'replace')
    if 'no scene' in said:
      self.skipTest('QML has no scene here')
    if 'threads 1 True' in said:
      self.skipTest('Qt draws on the thread of the program here')
    self.assertEqual(
        [line for line in said.split('\n') if line][-5:],
        ['threads 1 False', 'refused here: True', 'refused there: True',
         'removed by the extension', 'ended well'], said[-2000:])
    self.assertEqual(ran.returncode, 0)

  def testOnlyATextureOfTheProgramIsRegistered(self) -> None:
    """Qt goes on reading a texture that is registered, and removes one of
    its own when it sees fit. And an id that stands for no extension is
    refused, where nothing was registered and nothing said."""
    from cutienator.QtGui import QRhi
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtensionHelpers
    from cutienator.QtQuick3DUtils import QSSGExtensionId
    register = QSSGRenderExtensionHelpers.registerRenderResult
    Result = QSSGFrameData.RenderResult
    scene, refused = self._createScene(), []
    other = QRhi.create(QRhi.Implementation.Null, None)
    stranger = self._newTexture(other)

    def look(drawing: Any, data: Any) -> None:
      """Asks for the depth of the scene."""
      data.scheduleRenderResults(Result.DepthTexture)

    def prepare(drawing: Any, data: Any) -> None:
      """Tries each."""
      own = Helpers.getExtensionId(item)
      found = data.getRenderResult(Result.DepthTexture)
      self.assertIsNotNone(found.texture)
      copied = QSSGFrameData.Result(found)
      for name, texture, says in (
          (own, found.texture, 'one Qt made'),
          (own, copied.texture, 'one Qt made'),
          (own, stranger, 'another QRhi'),
          (QSSGExtensionId.Invalid, None, 'no extension of the program')):
        with self.assertRaises(ValueError) as caught:
          register(data, name, texture)
        self.assertIn(says, str(caught.exception))
      register(data, own, None)
      refused.append(True)
    item = self._add(scene, prepareData=look, prepareRender=prepare)
    scene.draw(1)
    self.assertTrue(refused)
    self._endScene(scene)
    stranger.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE END OF AN EXTENSION  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _countStaying(self, make: Callable, declared: bool = False) -> int:
    """Shows five windows one after another, each with an item whose
    extension 'make' makes, given the window. Gives how many of them are
    there after the program let go of all."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject, QUrl
    from cutienator.QtQml import QQmlListReference, qmlRegisterType
    from cutienator.QtQuick import QQuickView
    from cutienator.QtQuick3D import QQuick3DRenderExtension
    from cutienator.occult import Ugly
    there = []

    class Named(QQuick3DRenderExtension):
      """Its extension is made with the latest window."""

      def updateSpatialNode(self, node: Any) -> Any:
        """The one there is, or a new one."""
        return node or make(self, there[-1]())
    qmlRegisterType(Named, 'P203', 1, 0, 'Named')
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    path = os.path.join(folder.name, 'scene.qml')
    head = 'extensions: Named { objectName: "named" }' if declared else ''
    with open(path, 'w', encoding='utf-8') as file:
      file.write(_QML % dict(head=head, brings='import P203 1.0'))

    class Window(QQuickView):
      """A window that names the item."""

      def __init__(self) -> None:
        super().__init__()
        there.append(weakref.ref(self))
        self.setSource(QUrl.fromLocalFile(path))
        if declared:
          self.item = self.rootObject().findChild(QObject, 'named')
        else:
          self.item = Named()
          QQmlListReference(
              self.rootObject(), 'extensions').append(self.item)

    def show() -> None:
      """Shows one until its extension has drawn."""
      window, end = Window(), time.time() + 10
      if window.rootObject() is None:
        self.skipTest('QML has no scene here')
      count = len(_getHeld())
      window.show()
      while time.time() < end and len(_getHeld()) == count:
        QCoreApplication.processEvents()
        time.sleep(0.002)
      self.assertEqual(len(_getHeld()), count + 1)
      gc.collect()
      self.assertIn('render', [*_getHeld().values()][-1].ran)
    for _ in range(5):
      show()
      for _ in range(3):
        gc.collect()
        QCoreApplication.sendPostedEvents(
            None, QEvent.Type.DeferredDelete.value)
        QCoreApplication.processEvents()
    Ugly.releaseGone()
    gc.collect()
    return sum(one() is not None for one in there)

  def testAWindowItsExtensionNames(self) -> None:
    """An extension that names its window, or its item, or whose item is
    declared in QML, stays for as long as Qt draws it, and goes with the
    window: each such window stayed in memory for good."""
    before = len(_getHeld())

    def window(item: Any, window: Any) -> Any:
      """An extension that names its window."""
      out = self.Drawing()
      out.window = window
      return out

    def both(item: Any, window: Any) -> Any:
      """One that names its window and its item."""
      out = self.Drawing()
      out.window, out.item = window, item
      return out
    self.assertEqual(self._countStaying(window), 0)
    self.assertEqual(self._countStaying(both), 0)
    self.assertEqual(self._countStaying(window, declared=True), 0)
    self.assertEqual(len(_getHeld()), before)

  def testAnObjectOfAList(self) -> None:
    """What the program writes into a list of QML is held by the object whose
    list it is, and goes with that: it stayed for good, and by it the window
    its extension names."""
    from cutienator.QtCore import QByteArray, QCoreApplication, QEvent
    from cutienator.QtCore import QObject, QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtQml import QQmlListReference
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(QByteArray(
        b'import QtQml\nQtObject { property list<QtObject> many }'), QUrl())
    owner = component.create()
    if owner is None:
      self.skipTest('QML has no QtQml here')
    listed, made = QQmlListReference(owner, 'many'), []

    class Own(QObject):
      """An object of the program."""

    def fill() -> None:
      """Writes three, one of them in the place of another."""
      three = [Own() for _ in range(3)]
      made.extend(weakref.ref(one) for one in three)
      self.assertTrue(listed.append(three[0]))
      self.assertTrue(listed.append(three[1]))
      self.assertTrue(listed.replace(1, three[2]))
    fill()
    gc.collect()
    self.assertIs(listed.at(0), made[0]())
    self.assertIs(listed.at(1), made[2]())
    self.assertIsInstance(listed.at(1), Own)
    owner.deleteLater()
    del owner
    for _ in range(3):
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete.value)
      gc.collect()
    self.assertEqual([one() for one in made], [None] * 3)

  def testAnEventFilterInAList(self) -> None:
    """An object in a list that is an event filter of the owner of the list
    as well stays in the list once it is that no more."""
    scene = self._createScene()

    def fill() -> None:
      """Leaves the program no name of it."""
      item = self.Item(self.Drawing)
      scene.root.installEventFilter(item)
      self.assertTrue(scene.listed.append(item))
      scene.root.removeEventFilter(item)
    fill()
    gc.collect()
    before = len(_getHeld())
    scene.draw(2)
    self.assertEqual(scene.listed.count(), 1)
    self.assertEqual(len(_getHeld()), before + 1)
    self._endScene(scene)

  def testAnExtensionTheProgramNames(self) -> None:
    """The item goes, and the program keeps the extension: it is there until
    Qt removes it, and every use after that is refused."""
    scene = self._createScene()
    item = self._add(scene)
    scene.draw(2)
    kept = [*_getHeld().values()][-1]
    scene.remove(item)
    del item
    gc.collect()
    self.assertTrue(kept.hasGraphicsResources())
    scene.draw(2)
    with self.assertRaises(RuntimeError):
      kept.hasGraphicsResources()
    self._endScene(scene)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT QT DRAWS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def testAMemberQtHasNoNameFor(self) -> None:
    """'mode' and 'stage' give a member Qt knows: with another one Qt left
    the extension out, or went on as the C++ compiler saw fit."""
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtension
    Mode, Stage = (
        QSSGRenderExtension.RenderMode, QSSGRenderExtension.RenderStage)
    for name, wrong, right in (
        ('mode', Mode(7), Mode.Standalone),
        ('stage', Stage(5), Stage.PreColor)):
      with self.subTest(name=name):
        given = [wrong]

        class Odd(self.Drawing):
          """Gives what is asked of it."""
        setattr(Odd, name, lambda drawing, given=given: given[0])
        scene = self._createScene()
        self.assertTrue(scene.listed.append(self.Item(Odd)))
        with self.assertRaises(ValueError) as caught:
          scene.draw(1)
        self.assertIn("'%s' of 'Odd'" % name, str(caught.exception))
        given[0] = right
        scene.listed.append(self.Item(Odd))
        scene.draw(2)
        self.assertIn('render', [*_getHeld().values()][-1].ran)
        self._endScene(scene)

  def _drawModels(
      self, scene: _Scene, names: List[str], flags: Any = None,
      materials: Any = ()) -> List[Any]:
    """Has an extension draw models of a scene by their names, in every
    frame. Gives the list of what it raised, or of True."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGModelHelpers as Models
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers as Help
    seen = []

    def look(drawing: Any, data: Any) -> bool:
      """Prepares the models."""
      ids = [Helpers.getNodeId(scene.find(name)) for name in names]
      context = Help.prepareForRender(data, drawing, data.activeCamera())
      try:
        models = Help.createRenderables(
            data, context, ids, *([] if flags is None else [flags]))
        for form in materials:
          wanted = [Helpers.getResourceId(scene.find(one)) for one in form]
          Models.setModelMaterials(data, models, wanted)
          Models.setModelMaterials(data, models, ids[0], wanted)
      except ValueError as error:
        seen.append(error)
        return False
      drawing.result = Help.commit(data, context, models)
      seen.append(True)
      return not Helpers.isNull(drawing.result)

    def prepare(drawing: Any, data: Any) -> None:
      """Makes the pipelines."""
      Help.prepareRenderables(
          data, drawing.result,
          data.contextInterface().rhiContext().mainRenderPassDescriptor(),
          data.getPipelineState())

    def draw(drawing: Any, data: Any) -> None:
      """Draws."""
      Help.renderRenderables(data, drawing.result)
    self._add(scene, prepareData=look, prepareRender=prepare, render=draw)
    return seen

  def testAModelQtDoesNotDraw(self) -> None:
    """Of a model that is hidden, below a hidden node, or in no layer of the
    camera Qt has no mesh, and an extension drawing it ended the program. It
    draws the model again once the scene does."""
    scene = self._createScene(_MORE)
    scene.find('cam').setProperty('layers', 1)
    seen = self._drawModels(scene, ['cone'])
    scene.draw(2)
    self.assertEqual(seen, [True] * len(seen))
    for name, key, hidden, shown in (
        ('cone', 'visible', False, True), ('group', 'visible', False, True),
        ('cone', 'layers', 2, 1)):
      with self.subTest(name=name, key=key):
        scene.find(name).setProperty(key, hidden)
        seen.clear()
        scene.draw(3)
        self.assertGreaterEqual(len(seen), 3)
        for one in seen:
          self.assertIn('does not draw', str(one))
        scene.find(name).setProperty(key, shown)
        seen.clear()
        scene.draw(3)
        self.assertEqual(seen, [True] * len(seen))
    scene.find('cone').setProperty('visible', False)
    for own in (-4096.5, 0.5, 0.25):
      with self.subTest(opacity=own):
        scene.find('cone').setProperty('opacity', own)
        seen.clear()
        scene.draw(3)
        self.assertGreaterEqual(len(seen), 3)
        self.assertNotIn(True, seen)
    self._endScene(scene)

  def testAModelOfTheNextWindow(self) -> None:
    """The frames of each window are counted anew, and what Qt draws one with
    may stand where that of the window before stood: a model is looked for in
    the scene drawn now, and not in the one before. Goes on until one stood
    there, about every third."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers as Help
    before = None
    for _ in range(40):
      scene, seen = self._createScene(), []

      def look(
          drawing: Any, data: Any, scene: Any = scene,
          seen: Any = seen) -> bool:
        """Takes the model in the first frame alone."""
        if not seen:
          context = Help.prepareForRender(data, drawing, data.activeCamera())
          seen.append(Help.createRenderables(
              data, context, [Helpers.getNodeId(scene.find('cube'))]))
          seen.append((data.uglySide.getAddress(), context.value))
        return False
      self._add(scene, prepareData=look)
      scene.draw(1)
      self.assertFalse(Helpers.isNull(seen[0]))
      self._endScene(scene)
      gc.collect()
      if seen[1] == before:
        return
      before = seen[1]
    self.skipTest('no window was drawn where the one before it was')

  def testModelsOfAnImportedScene(self) -> None:
    """The models of the 'importScene' of a View3D are drawn as its own are:
    Qt does not list the node it hangs them below. One with no Node above it
    is refused, as Qt does not tell whether it is drawn."""
    from cutienator.QtCore import QByteArray, QObject, QUrl
    from cutienator.QtQml import QQmlComponent
    for head, refused in (
        ('Node {', ()),
        ('Model { objectName: "top"; source: "#Cube"', ('top', 'outer'))):
      with self.subTest(head=head):
        scene = self._createScene()
        component = QQmlComponent(scene.view.engine())
        component.setData(QByteArray((_IMPORTED % head).encode()), QUrl())
        shared = component.create()
        self.assertIsNotNone(shared)
        models = dict(top=shared)
        for name in ('inner', 'below', 'outer'):
          models[name] = shared.findChild(QObject, name)
        scene.find = models.get
        self.assertTrue(scene.root.setProperty('importScene', shared))
        drawn = self._drawModels(
            scene, [one for one in models if one not in ('top', *refused)])
        others = [self._drawModels(scene, [one]) for one in refused]
        scene.draw(3)
        self.assertGreaterEqual(len(drawn), 3)
        self.assertEqual(drawn, [True] * len(drawn))
        for seen in others:
          self.assertIn('importScene', str(seen[0]))
          self.assertNotIn(True, seen)
        drawn.clear()
        models['inner'].setProperty('visible', False)
        scene.draw(3)
        self.assertGreaterEqual(len(drawn), 3)
        self.assertNotIn(True, drawn)
        self._endScene(scene)

  def testModelsTakenFromTheScene(self) -> None:
    """A model another extension has taken from Qt to draw it itself is
    still one of those drawn in the frame; and of the models below a node
    the hidden ones are left out."""
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers as Help
    Flag = Help.CreateFlag
    scene = self._createScene(_MORE)
    both = Flag.Recurse | Flag.Steal
    taken = self._drawModels(scene, ['group'], both)
    again = self._drawModels(scene, ['cone', 'cube'])
    scene.draw(3)
    self.assertGreaterEqual(len(again), 3)
    self.assertEqual({*taken, *again}, {True})
    self._endScene(scene)

  def testASkinIsNoMaterial(self) -> None:
    """Qt's type of a Skin has the bit of a material: Qt drew with one, and
    read memory nobody wrote."""
    scene = self._createScene(_MORE)
    good = self._drawModels(scene, ['cube'], None, [['mat'], ['mat', 'mat']])
    seen = self._drawModels(scene, ['cube'], None, [['mat', 'skin']])
    scene.draw(2)
    self.assertEqual(good, [True] * len(good))
    self.assertGreaterEqual(len(seen), 2)
    for one in seen:
      self.assertIn('takes the id of a material', str(one))
    self._endScene(scene)

  def testTheMatrixOfACameraInAMovedNode(self) -> None:
    """What the docstring says of 'getViewProjectionMatrix': the place of the
    camera in the scene is handed over, and the matrix has a projection once
    something was drawn with the camera."""
    from cutienator.QtGui import QVector3D
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGCameraHelpers
    scene, seen = self._createScene(_MORE), []
    high = scene.find('high')

    def look(drawing: Any, data: Any) -> None:
      """Where a place right before the camera is in the picture."""
      camera = Helpers.getCameraId(high)
      whole = high.property('sceneTransform').value()
      seen.append(QSSGCameraHelpers.getViewProjectionMatrix(
          camera, whole).map(QVector3D(0, 1000, 0)))
    self._add(scene, prepareData=look)
    scene.draw(1)
    self.assertEqual(seen[0], QVector3D(0, 0, -300))
    scene.root.setProperty('camera', high)
    seen.clear()
    scene.draw(1)
    self.assertAlmostEqual(seen[0].x(), 0, 4)
    self.assertAlmostEqual(seen[0].y(), 0, 4)
    self.assertTrue(0 < seen[0].z() < 1)
    self._endScene(scene)

  def testWholeNumbersWithNoRoom(self) -> None:
    """A whole number too large for the 'int' of C++ is refused, where the
    data member held another one."""
    from cutienator.QtQuick3DRuntimeRender import QSSGLightmapperOptions
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderPickResult
    pick, light = QSSGRenderPickResult(), QSSGLightmapperOptions()
    for one, name in (
        (pick, 'm_subset'), (pick, 'm_instanceIndex'),
        (light, 'indirectLightSamples'),
        (light, 'indirectLightWorkgroupSize'),
        (light, 'indirectLightBounces')):
      with self.subTest(name=name):
        for wrong in (2 ** 31, 2 ** 32 - 1, -2 ** 31 - 1):
          with self.assertRaises(ValueError):
            setattr(one, name, wrong)
        with self.assertRaises(TypeError):
          setattr(one, name, True)
        for right in (2 ** 31 - 1, -2 ** 31, 5):
          setattr(one, name, right)
          self.assertEqual(getattr(one, name), right)
