"""
TestLedgerP202RenderContexts tests what was mended by hand on 2026-12-22 in
what a program draws into a 3D scene of Qt Quick 3D with (the ledger's P202):
what 'QSSGFrameData' and its results give, and the textures and samplers of
a 'QSSGRhiContext'. They run against the real target files, with a QRhi of
the Null backend, which needs no display and no graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import sys
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from test_ledger_p197_render_extensions import _createClasses, _Scene

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

#  A pass of the program, and what reads the texture it draws into.
_PASS = """
  RenderPass { id: own; objectName: "pass"
    commands: ColorAttachment { target: RenderPassTexture {
      format: RenderPassTexture.RGBA8 } } }
  Model { source: "#Cube"; materials: DefaultMaterial {
    diffuseMap: Texture { textureProvider: RenderOutputProvider {
      textureSource: RenderOutputProvider.UserPassTexture
      renderPass: own } } } }
"""


class TestLedgerP202RenderContexts(BaseTest):
  """What Qt lent ends with its call, and what Qt owns stays Qt's."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the Null
    backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    from cutienator.QtWidgets import QApplication
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    cls.Drawing, cls.Item = _createClasses()

  def _createScene(self, *args: str, **calls: Callable) -> _Scene:
    """Gives a scene with an extension that runs 'calls', or skips where
    Qt's module of QML 'QtQuick3D' is not installed."""
    scene = _Scene(*args)
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)
    self.addCleanup(self._endScene, scene)
    self.assertTrue(scene.listed.append(
        self.Item(lambda: self.Drawing(**calls))))
    return scene

  def _endScene(self, scene: _Scene) -> None:
    """Closes a scene, whose extension goes with it."""
    scene.view.close()
    scene.remove(scene.view)
    scene.folder.cleanup()

  @staticmethod
  def _createRhi() -> Any:
    """Gives a QRhi of the program."""
    from cutienator.QtGui import QRhi
    return QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _createLinear() -> Any:
    """Gives the description of an ordinary sampler."""
    from cutienator.QtGui import QRhiSampler
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiSamplerDescription
    linear = QRhiSampler.Filter.Linear
    clamp = QRhiSampler.AddressMode.ClampToEdge
    return QSSGRhiSamplerDescription(
        linear, linear, linear, clamp, clamp, clamp)

  @staticmethod
  def _runBatch(rhi: Any, batch: Any) -> None:
    """Has Qt run a batch, in a frame of its own."""
    _, buffer = rhi.beginOffscreenFrame()
    buffer.resourceUpdate(batch)
    rhi.endOffscreenFrame()

  def testAResultEndsWithItsCall(self) -> None:
    """However a result of the frame was copied, and wherever its texture was
    put, the texture is good for the call alone. It was given on after the
    call, and its use ended the program once the window was gone."""
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    depth, kept = QSSGFrameData.RenderResult.DepthTexture, {}

    def look(drawing: Any, data: Any) -> None:
      """Asks for the depth of the scene."""
      data.scheduleRenderResults(depth)

    def draw(drawing: Any, data: Any) -> None:
      """Keeps the result in every way there is."""
      if kept:
        return
      given, own = data.getRenderResult(depth), QSSGFrameData.Result()
      own.texture, own.buffer = given.texture, given.buffer
      kept.update(
          given=given, made=QSSGFrameData.Result(given),
          copied=copy.copy(given), deep=copy.deepcopy(given),
          again=QSSGFrameData.Result(copy.copy(given)),
          own=own, ownCopied=copy.copy(own))
      for name, result in kept.items():
        with self.subTest(name=name):
          self.assertEqual(
              result.texture.uglySide.getAddress(),
              given.texture.uglySide.getAddress())
    scene = self._createScene(prepareData=look, render=draw)
    scene.draw(2)
    self.assertEqual(len(kept), 7)
    for name, result in kept.items():
      with self.subTest(name=name):
        with self.assertRaises(RuntimeError) as caught:
          result.texture.pixelSize()
        self.assertIn('for that call alone', str(caught.exception))

  def testAResultOfTheProgram(self) -> None:
    """A Result a program fills gives back the very objects it was handed,
    and so does a copy of it."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiRenderBuffer, QRhiTexture
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    rhi, result = self._createRhi(), QSSGFrameData.Result()
    self.assertEqual((result.texture, result.buffer), (None, None))
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(8, 8))
    buffer = rhi.newRenderBuffer(
        QRhiRenderBuffer.Type.DepthStencil, QSize(8, 8))
    result.texture, result.buffer = texture, buffer
    copied = QSSGFrameData.Result(result)
    result.texture = None
    self.assertIsNone(result.texture)
    self.assertIs(result.buffer, buffer)
    self.assertIs(copied.texture, texture)
    self.assertIs(copy.copy(copied).buffer, buffer)
    with self.assertRaises(TypeError):
      result.texture = buffer
    copied.texture.deleteLater()
    with self.assertRaises(RuntimeError):
      copied.texture.pixelSize()

  def testWhatThePassDrawsInto(self) -> None:
    """What the render target of the scene gives ends with the call too, as
    the target itself does."""
    kept = []

    def draw(drawing: Any, data: Any) -> None:
      """Keeps the descriptor of the target."""
      context = data.contextInterface().rhiContext()
      kept.append(context.renderTarget().renderPassDescriptor())
      self.assertEqual(
          kept[-1].uglySide.getAddress(),
          context.mainRenderPassDescriptor().uglySide.getAddress())
    self._createScene(render=draw).draw(2)
    with self.assertRaises(RuntimeError):
      kept[0].serializedFormat()

  def testAFrameLeavesNothingBehind(self) -> None:
    """What an extension makes once and draws with in every frame does not
    hold the command buffer of each, nor its frame data."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    from cutienator.QtGui import QRhiTextureRenderTargetDescription as Says
    from cutienator.QtGui import QColor, QRhiColorAttachment
    from cutienator.QtGui import QRhiDepthStencilClearValue
    kept, datas = {}, []

    def prepare(drawing: Any, data: Any) -> None:
      """Makes them, and draws a pass of its own into a texture."""
      context = data.contextInterface().rhiContext()
      rhi = context.rhi()
      if not kept:
        kept['bindings'] = rhi.newShaderResourceBindings()
        kept['bindings'].create()
        kept['pipeline'] = rhi.newGraphicsPipeline()
        kept['texture'] = rhi.newTexture(
            QRhiTexture.Format.RGBA8, QSize(8, 8), 1,
            QRhiTexture.Flag.RenderTarget)
        kept['texture'].create()
        kept['target'] = rhi.newTextureRenderTarget(
            Says(QRhiColorAttachment(kept['texture'])))
        kept['pass'] = kept['target'].newCompatibleRenderPassDescriptor()
        kept['target'].setRenderPassDescriptor(kept['pass'])
        kept['target'].create()
      kept['batch'] = rhi.nextResourceUpdateBatch()
      buffer = context.commandBuffer()
      buffer.beginPass(
          kept['target'], QColor(1, 2, 3), QRhiDepthStencilClearValue(),
          kept['batch'])
      buffer.endPass()

    def draw(drawing: Any, data: Any) -> None:
      """Draws with them."""
      buffer = data.contextInterface().rhiContext().commandBuffer()
      buffer.setGraphicsPipeline(kept['pipeline'])
      buffer.setShaderResources(kept['bindings'])
      datas.append(weakref.ref(data))
    self._createScene(prepareRender=prepare, render=draw).draw(12)
    gc.collect()
    self.assertGreaterEqual(len(datas), 12)
    self.assertEqual(sum(one() is not None for one in datas), 0)

  def testLayersAreThoseOfTheTexture(self) -> None:
    """A dummy texture is asked for with layers its sort has. Qt wrote its
    color outside of the others, and ended the program."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QColor, QRhiTexture
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    rhi, Flag = self._createRhi(), QRhiTexture.Flag
    context, size, color = QSSGRhiContext(rhi), QSize(8, 8), QColor(1, 2, 3)
    batch = rhi.nextResourceUpdateBatch()
    for flags, layers in (
        (Flag.TextureArray, 0), (Flag.TextureArray, 1),
        (Flag.TextureArray | Flag.MipMapped, 0),
        (Flag.ThreeDimensional, 2), (Flag.ThreeDimensional, 9),
        (Flag.CubeMap, 7), (Flag.CubeMap | Flag.MipMapped, 9),
        (Flag(0), -1), (Flag(0), 1 << 20)):
      with self.subTest(flags=flags, layers=layers):
        with self.assertRaises(ValueError):
          context.dummyTexture(flags, batch, size, color, layers)
    with self.assertRaises(ValueError):
      context.dummyTexture(Flag.TextureArray, batch)
    for flags, layers in (
        (Flag.TextureArray, 2), (Flag(0), 0), (Flag(0), 1), (Flag(0), 9),
        (Flag.ThreeDimensional, 0), (Flag.CubeMap, 0), (Flag.CubeMap, 6),
        (Flag.OneDimensional, 3)):
      with self.subTest(flags=flags, layers=layers):
        texture = context.dummyTexture(flags, batch, size, color, layers)
        self.assertEqual(texture.arraySize(), layers if layers > 1 else 0)
    self._runBatch(rhi, batch)

  def testRoomIsAskedForEveryLayer(self) -> None:
    """The Null backend keeps a picture of its own for each layer, so room
    for all of them is asked for. The check raises here before Qt is
    called."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QColor, QRhiTexture
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    rhi, asked = self._createRhi(), []
    context, batch = QSSGRhiContext(rhi), rhi.nextResourceUpdateBatch()

    def room(count: int, each: int, function: str) -> int:
      """Notes the bytes, and has none."""
      asked.append(count * each)
      raise MemoryError(function)
    Flag = QRhiTexture.Flag
    with mock.patch.object(QSSGRhiContext, '_roomFor', staticmethod(room)):
      for flags, layers in (
          (Flag(0), 0), (Flag(0), 40), (Flag.CubeMap, 0),
          (Flag.MipMapped, 40)):
        with self.assertRaises(MemoryError):
          context.dummyTexture(
              flags, batch, QSize(100, 50), QColor(1, 2, 3), layers)
    batch.release()
    #  100 by 50, and with it 50 by 25, 25 by 12, 12 by 6, 6 by 3, 3 by 1
    #  and 1 by 1, which 'MipMapped' has too.
    picture, mipped = 5000 * 4, 6644 * 4
    self.assertEqual(asked, [
        picture + picture, picture + 40 * picture, picture + 6 * picture,
        picture + 40 * mipped])

  def testAContextStaysWithItsRhi(self) -> None:
    """What a batch or a binding names goes on being there after the last
    name of the context is gone, until the QRhi goes."""
    from cutienator.QtGui import QRhiTexture
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderContextInterface
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    none, linear = QRhiTexture.Flag(0), self._createLinear()

    def ofInterface(rhi: Any) -> Any:
      """The context of an interface of the program, which owns it."""
      return QSSGRenderContextInterface(rhi).rhiContext()
    for make in (QSSGRhiContext, ofInterface):
      with self.subTest(make=make.__name__):
        rhi, gone = self._createRhi(), []
        rhi.addCleanupCallback(lambda _: gone.append('rhi'))
        batch = rhi.nextResourceUpdateBatch()
        size = make(rhi).dummyTexture(none, batch).pixelSize()
        self.assertEqual(size.width(), 64)
        gc.collect()
        self._runBatch(rhi, batch)
        context = make(rhi)
        self.assertIsNotNone(context.sampler(linear))
        owner = context.__held_inside__ or context
        held = weakref.ref(owner.uglySide)
        del context, owner
        gc.collect()
        self.assertIsNotNone(held())
        idle = weakref.ref(QSSGRhiContext(rhi).uglySide)
        self.assertIsNone(idle())
        self.assertEqual(gone, [])
        del rhi, batch
        self.assertIsNone(held())
        self.assertEqual(gone, ['rhi'])

  def testAContextStaysWithTheRhiOfAWindow(self) -> None:
    """The same for the QRhi of a window, which Qt removes: a context stays
    until then also where the program names neither it nor the QRhi. One
    the program still names is refused from then on."""
    from cutienator.QtGui import QRhiTexture
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderContextInterface
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    left, named, seen, linear = [], [], [], self._createLinear()

    def draw(drawing: Any, data: Any) -> None:
      """Makes one that nothing names afterwards, and keeps two."""
      if named:
        return
      rhi = data.contextInterface().rhiContext().rhi()
      context = QSSGRhiContext(rhi)
      batch = rhi.nextResourceUpdateBatch()
      context.dummyTexture(QRhiTexture.Flag(0), batch)
      batch.release()
      left.append(weakref.ref(context.uglySide))
      rhi.addCleanupCallback(lambda _: seen.append(left[0]() is not None))
      named.extend((
          QSSGRhiContext(rhi), QSSGRenderContextInterface(rhi).rhiContext()))
      for one in named:
        self.assertIsNotNone(one.sampler(linear))
    self._createScene(prepareRender=draw).draw(2)
    gc.collect()
    self.assertIsNotNone(left[0]())
    self.doCleanups()
    gc.collect()
    self.assertIsNone(left[0]())
    #  The cleanup function of the program ran while it was there.
    self.assertEqual(seen, [True])
    for one in named:
      with self.assertRaises(RuntimeError) as caught:
        one.sampler(linear)
      self.assertIn('removed the QRhi', str(caught.exception))

  def testAnEndedObjectIsFoundNoMore(self) -> None:
    """The loan of an object that was emptied before ends as any other: it
    keeps the reason it had, and what C++ makes next at its address is not
    taken for it."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    rhi = self._createRhi()
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(8, 8))
    address = texture.uglySide.getAddress()
    texture.uglySide.setEmptied('it was emptied first')
    texture._endLoan('its call is over')
    with self.assertRaises(RuntimeError) as caught:
      texture.pixelSize()
    self.assertIn('it was emptied first', str(caught.exception))
    there = QRhiTexture._cuteAt(address)
    self.assertIsNot(there, texture)
    self.assertEqual(there.pixelSize(), QSize(8, 8))
    #  Only what a function of QRhi made for the program is its to remove,
    #  and this one stands for the texture by its address alone.
    there.__of_program__ = True
    there.deleteLater()

  def testWhatAContextGaveIsNotRemoved(self) -> None:
    """The context goes on giving the texture and the sampler it gave, and
    removes them itself: a program that removes one is refused. It ended
    the program as the context went."""
    from cutienator.QtGui import QRhiTexture
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    rhi = self._createRhi()
    context, batch = QSSGRhiContext(rhi), rhi.nextResourceUpdateBatch()
    texture = context.dummyTexture(QRhiTexture.Flag(0), batch)
    sampler = context.sampler(self._createLinear())
    for one in (texture, sampler):
      for call in (one.deleteLater, one.destroy):
        with self.assertRaises(RuntimeError) as caught:
          call()
        self.assertIn('never removes', str(caught.exception))
      self.assertGreater(one.globalResourceId(), 0)
    self._runBatch(rhi, batch)
    again = context.sampler(self._createLinear())
    self.assertEqual(again.globalResourceId(), sampler.globalResourceId())
    own = rhi.newTexture(QRhiTexture.Format.RGBA8, texture.pixelSize())
    own.create()
    own.destroy()
    own.deleteLater()
    with self.assertRaises(RuntimeError):
      own.pixelSize()

  def testTheFrameEndsWhateverWasRemoved(self) -> None:
    """In a scene the same is refused, and what the frame data gave ends
    with the call all the same, also where one of them ended before."""
    kept = []

    def draw(drawing: Any, data: Any) -> None:
      """Tries to remove what Qt lent, and ends one of them."""
      context = data.contextInterface().rhiContext()
      sampler = context.sampler(self._createLinear())
      buffer = context.commandBuffer()
      for one in (sampler, buffer, context.mainRenderPassDescriptor()):
        with self.assertRaises(RuntimeError):
          one.deleteLater()
      sampler.uglySide.setEmptied('the test ended it')
      kept.extend((data, context, buffer, context.sampler(
          self._createLinear())))
    self._createScene(render=draw).draw(2)
    self.assertGreaterEqual(len(kept), 8)
    for one in kept:
      with self.assertRaises(RuntimeError) as caught:
        one.uglySide.getAddress()
      self.assertIn('for that call alone', str(caught.exception))

  def testASamplerIsOfNamedValues(self) -> None:
    """A description takes the filters and address modes Qt names, in its
    constructor as in its attributes, and a sampler is made with a filter
    for each of the two places Qt needs one."""
    from cutienator.QtGui import QRhiSampler
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    from cutienator.QtQuick3DRuntimeRender import (
        QSSGRhiSamplerDescription as Says)
    Filter, Mode = QRhiSampler.Filter, QRhiSampler.AddressMode
    names = (
        'minFilter', 'magFilter', 'mipmap', 'hTiling', 'vTiling', 'zTiling')
    good = [Filter.Linear, Filter.Nearest, Filter.NULL,
            Mode.Repeat, Mode.Mirror, Mode.ClampToEdge]
    for place, wrong in enumerate([Filter(7)] * 3 + [Mode(9)] * 3):
      with self.subTest(name=names[place]):
        with self.assertRaises(ValueError) as caught:
          Says(*good[:place], wrong, *good[place + 1:])
        self.assertIn(names[place], str(caught.exception))
        with self.assertRaises(ValueError):
          setattr(Says(*good), names[place], wrong)
    says = Says(*good)
    self.assertEqual([getattr(says, name) for name in names], good)
    rhi = self._createRhi()
    context = QSSGRhiContext(rhi)
    self.assertIs(context.sampler(says).mipmapMode(), Filter.NULL)
    for name in ('minFilter', 'magFilter'):
      with self.subTest(name=name):
        says = Says(*good)
        setattr(says, name, Filter.NULL)
        with self.assertRaises(ValueError) as caught:
          context.sampler(says)
        self.assertIn(name, str(caught.exception))
    with self.assertRaises(ValueError):
      context.sampler(Says())

  def testAPassIsNoOtherResource(self) -> None:
    """The results of a pass are asked for with the id of a 'RenderPass':
    that of a material was taken, and Qt answered nothing."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DUtils import QSSGResourceId
    first = QSSGFrameData.AttachmentSelector.Attachment0
    drawn, looked = [], []

    def look(drawing: Any, data: Any) -> None:
      """Asks with each."""
      for name in ('mat', 'tex'):
        wrong = Helpers.getResourceId(scene.find(name))
        self.assertFalse(Helpers.isNull(wrong))
        with self.assertRaises(ValueError) as caught:
          data.getAttachmentCount(wrong)
        self.assertIn('RenderPass', str(caught.exception))
        with self.assertRaises(ValueError):
          data.getRenderResult(wrong, first)
        looked.append(name)
      with self.assertRaises(ValueError):
        data.getAttachmentCount(QSSGResourceId.Invalid)
      own = Helpers.getResourceId(scene.find('pass'))
      if data.getAttachmentCount(own):
        drawn.append(data.getRenderResult(own, first).texture)
        self.assertIsNotNone(drawn[-1])
    scene = self._createScene(
        _PASS, 'import QtQuick3D.Helpers', prepareData=look)
    scene.draw(4)
    self.assertGreaterEqual(len(looked), 8)
    self.assertTrue(drawn)
