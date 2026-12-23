"""
TestLedgerP214RhiLifetimes tests what was mended by hand on 2026-12-22 in
QRhi and what belongs to it (the ledger's P214): a cute object ends with the
C++ object it names, also where Qt removes that, what a class was handed is
what it gives back, and a number Qt has no name for is refused. They run
against the real target files, with a QRhi of the Null backend, which needs
no display and no graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import subprocess
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from test_ledger_p197_render_extensions import _createClasses, _Scene

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  A program whose windows Qt draws on a thread of their own, and which ends
#  with one of them still open.
_THREADED = """
import sys, time
from cutienator.QtCore import QCoreApplication, QEvent, QSize, QUrl
from cutienator.QtGui import QRhiTexture
from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
from cutienator.QtWidgets import QApplication
app = QApplication(sys.argv[:1])
QQuickWindow.setSceneGraphBackend('rhi')
QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

def tell(name, call):
  try:
    print(name, call(), flush=True)
  except RuntimeError as error:
    print(name, 'removed the QRhi' in str(error), flush=True)

def show():
  window, frames = QQuickWindow(), []
  window.resize(60, 40)
  window.frameSwapped.connect(lambda: frames.append(1))
  window.show()
  end = time.time() + 10
  while time.time() < end and not frames:
    app.processEvents()
    time.sleep(0.001)
  return window

window, left = show(), show()
rhi = window.rhi()
for _ in range(5):
  assert window.rhi() is rhi
print('same thread', rhi.thread() is app.thread(), flush=True)
chain = window.swapChain()
tell('before', rhi.backendName)
window.close()
window.deleteLater()
QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
for name, call in (('rhi', rhi.backendName),
                   ('chain', chain.currentPixelSize)):
  tell(name, call)
other = left.rhi()
other.addCleanupCallback(lambda given: None)
tell('left', other.backendName)
print('ended well', flush=True)
"""


class TestLedgerP214RhiLifetimes(BaseTest):
  """Nothing names a C++ object of a QRhi that is gone."""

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

  def _createScene(self, **calls: Callable) -> _Scene:
    """Gives a scene with an extension that runs 'calls', or skips where
    Qt's module of QML 'QtQuick3D' is not installed."""
    scene = _Scene()
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)
    self.addCleanup(scene.folder.cleanup)
    self.addCleanup(self._endScene, scene)
    self.assertTrue(scene.listed.append(
        self.Item(lambda: self.Drawing(**calls))))
    return scene

  @staticmethod
  def _endScene(scene: _Scene) -> None:
    """Closes the window of a scene, whose QRhi goes with it. Again it does
    nothing."""
    view, scene.view = scene.view, None
    if view is not None:
      view.close()
      scene.remove(view)

  def _createWindow(self) -> Tuple[Any, Any, Callable]:
    """Gives a window drawn by a render control, its QRhi, which is Qt's,
    and a function that has Qt remove that."""
    from cutienator.QtQuick import QQuickRenderControl, QQuickWindow
    control = QQuickRenderControl()
    window = QQuickWindow(control)
    window.resize(64, 48)
    self.assertTrue(control.initialize())

    def end() -> None:
      """Has Qt remove both, and the QRhi with them."""
      for one in (control, window):
        if not one.uglySide.isGone():
          _Scene.remove(one)
    self.addCleanup(end)
    return window, window.rhi(), end

  @staticmethod
  def _createRhi() -> Any:
    """Gives a QRhi of the program."""
    from cutienator.QtGui import QRhi
    return QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _createTexture(rhi: Any, *flags: Any) -> Any:
    """Gives a small texture of a QRhi, which was made."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(8, 8), 1, *flags)
    texture.create()
    return texture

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
  def _createImage() -> Any:
    """Gives a small image of one color."""
    from cutienator.QtGui import QImage
    image = QImage(8, 8, QImage.Format.Format_RGBA8888)
    image.fill(0)
    return image

  def _assertEnded(self, calls: List[Callable], word: str) -> None:
    """Asserts that each call is refused, saying why."""
    for index, call in enumerate(calls):
      with self.subTest(index=index):
        with self.assertRaises(RuntimeError) as caught:
          call()
        self.assertIn(word, str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE END OF A QRHI  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def testWhatAQRhiOfQtGaveEndsWithIt(self) -> None:
    """The QRhi of a window, and all that was asked of it, is refused once
    the window is gone. Every one of these ended the program."""
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderContextInterface
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    window, rhi, end = self._createWindow()
    context, unasked = QSSGRhiContext(rhi), QSSGRhiContext(rhi)
    interface = QSSGRenderContextInterface(rhi)
    inner = interface.rhiContext()
    linear = self._createLinear()
    sampler = context.sampler(linear)
    handles, batch = rhi.nativeHandles(), rhi.nextResourceUpdateBatch()
    _, buffer = rhi.beginOffscreenFrame()
    rhi.endOffscreenFrame()
    texture = self._createTexture(rhi)
    calls = [
        rhi.backendName, lambda: unasked.sampler(linear), unasked.rhi,
        lambda: context.sampler(linear), sampler.minFilter,
        interface.rhiContext, inner.isValid, texture.pixelSize, texture.rhi,
        batch.hasOptimalCapacity, buffer.name, handles.uglySide.getAddress]
    for call in calls:
      call()
    end()
    self._assertEnded(calls, 'removed the QRhi')

  def testTheEndComesAfterTheProgram(self) -> None:
    """The cleanup functions of the program, those with a key too, find the
    QRhi and a context of their own whole, and are handed the very cute
    object. What each of them asks for first ends with the QRhi as well."""
    from cutienator.QtQuick3DRuntimeRender import QSSGRhiContext
    window, rhi, end = self._createWindow()
    linear, seen, made = self._createLinear(), [], []

    def look(given: Any) -> None:
      """Uses the QRhi, and a new context for it."""
      made.append(QSSGRhiContext(given))
      sampler = made[-1].sampler(linear)
      seen.append((given is rhi, given.backendName(), sampler.magFilter()))
    rhi.addCleanupCallback(look)
    for key in range(1, 20):
      rhi.addCleanupCallback(key, look)
    end()
    self.assertEqual(
        seen, [(True, 'Null', linear.magFilter)] * 20)
    self._assertEnded([one.isValid for one in made], 'removed the QRhi')

  def testWhatIsNotNamedIsNotHeld(self) -> None:
    """A QRhi of Qt's own is watched, and holds nothing for it: neither its
    cute object nor that of a texture stays for that."""
    window, rhi, end = self._createWindow()
    held = [weakref.ref(rhi), weakref.ref(rhi.nativeHandles())]
    for _ in range(300):
      rhi.nativeHandles()
    self.assertLess(len(rhi.__members_read__), 130)
    del rhi
    gc.collect()
    self.assertEqual([one() for one in held], [None, None])
    again = window.rhi()
    self.assertEqual(again.backendName(), 'Null')
    end()
    self._assertEnded([again.backendName], 'removed the QRhi')

  def testATextureIsRemovedAfterItsQRhi(self) -> None:
    """In C++ 'deleteLater()' of a texture whose QRhi is gone removes it, and
    a program does so as it tidies up."""
    window, rhi, end = self._createWindow()
    texture, unmade = self._createTexture(rhi), rhi.newComputePipeline()
    end()
    self._assertEnded([texture.create, unmade.create], 'removed the QRhi')
    texture.destroy()
    texture.deleteLater()
    #  Qt goes on naming the QRhi in one that was never made.
    self._assertEnded(
        [texture.deleteLater, unmade.deleteLater, unmade.destroy],
        'removed the QRhi')

  def testAWindowOnAThreadOfItsOwn(self) -> None:
    """Asked for in the main thread, the QRhi of a window Qt draws on another
    one ends with it as well, and a window may be open as Python ends."""
    paths = [one for one in sys.path if one]
    ran = subprocess.run(
        [sys.executable, '-B', '-X', 'faulthandler', '-c', _THREADED],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=100,
        env=dict(os.environ, QSG_RENDER_LOOP='threaded',
                 PYTHONPATH=os.pathsep.join(map(os.path.abspath, paths))))
    said = ran.stdout.decode('utf-8', 'replace')
    lines = [line for line in said.split('\n') if line]
    if 'same thread True' in lines:
      self.skipTest('Qt draws on the thread of the program here')
    self.assertEqual(ran.returncode, 0, said[-2000:])
    self.assertEqual(lines[-6:], [
        'same thread False', 'before Null', 'rhi True', 'chain True',
        'left Null', 'ended well'], said[-2000:])

  def testCleanupFunctionsAreWalked(self) -> None:
    """A cleanup function that adds another one, or takes one out, is refused
    where Qt walks the list it would change: that ended the program. One
    without a key may add one with a key, which runs."""
    rhi, seen = self._createRhi(), []

    def attempt(name: str, call: Callable) -> None:
      """Notes whether a call was refused."""
      try:
        call()
      except RuntimeError as error:
        self.assertIn('while Qt calls the cleanup functions', str(error))
        seen.append((name, 'refused'))
      else:
        seen.append((name, 'taken'))

    def plain(given: Any) -> None:
      """Runs without a key."""
      for _ in range(20):
        attempt('plain adds', lambda: given.addCleanupCallback(print))
      attempt('plain adds keyed', lambda: given.addCleanupCallback(
          2, lambda _: seen.append('ran')))
      attempt('plain takes', lambda: given.removeCleanupCallback(3))

    def keyed(given: Any) -> None:
      """Runs with a key."""
      for key in range(20):
        attempt('keyed adds', lambda: given.addCleanupCallback(key, print))
      attempt('keyed adds plain', lambda: given.addCleanupCallback(print))
      attempt('keyed takes', lambda: given.removeCleanupCallback(1))
    rhi.addCleanupCallback(plain)
    rhi.addCleanupCallback(1, keyed)
    rhi.addCleanupCallback(3, lambda _: seen.append('taken out'))
    before = len(rhi._cuteRhiCleanup()[0])
    del rhi
    gc.collect()
    self.assertEqual(seen[:22], [
        *([('plain adds', 'refused')] * 20), ('plain adds keyed', 'taken'),
        ('plain takes', 'taken')])
    self.assertEqual(sorted(map(str, seen[22:])), sorted(map(str, [
        *([('keyed adds', 'refused')] * 20), ('keyed adds plain', 'refused'),
        ('keyed takes', 'refused'), 'ran'])))
    from cutienator.QtGui import QRhi
    self.assertEqual(len(QRhi._cuteRhiCleanup()[0]), before - 3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IS GIVEN BACK   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def testAPieceIsGivenBackAsItIs(self) -> None:
    """What a class of QRhi was handed is what it gives back, also after the
    last name of it is gone, and through a copy. Once removed it is refused:
    a new cute object around its address ended the program."""
    from cutienator.QtCore import QRect, QSize
    from cutienator.QtGui import QPlatformTextureList, QRhiColorAttachment
    from cutienator.QtGui import QRhiReadbackDescription, QRhiRenderBuffer
    from cutienator.QtGui import QRhiTextureRenderTargetDescription as Says
    from cutienator.QtQuick import QQuickRenderTarget
    rhi = self._createRhi()
    texture, other = self._createTexture(rhi), self._createTexture(rhi)
    buffer = rhi.newRenderBuffer(
        QRhiRenderBuffer.Type.DepthStencil, QSize(8, 8))
    buffer.create()
    color = QRhiColorAttachment()
    color.setTexture(texture)
    color.setResolveTexture(other)
    says = Says(color, buffer)
    depth = QQuickRenderTarget()
    depth.setDepthTexture(texture)
    read = QRhiReadbackDescription()
    read.setTexture(texture)
    shown = QPlatformTextureList()
    shown.appendTexture(None, other, QRect(0, 0, 8, 8))
    shown.appendTexture(None, texture, other, QRect(0, 0, 8, 8))
    lists = Says()
    lists.setColorAttachments([color, QRhiColorAttachment(other)])
    lists.setDepthTexture(texture)
    target = rhi.newTextureRenderTarget(says)
    calls = [
        color.texture, copy.copy(color).texture,
        read.texture, copy.copy(read).texture,
        depth.depthTexture, copy.copy(depth).depthTexture,
        lists.depthTexture, lists.colorAttachmentAt(0).texture,
        lambda: shown.texture(1),
        says.colorAttachmentAt(0).texture,
        copy.copy(says).colorAttachmentAt(0).texture,
        target.description().colorAttachmentAt(0).texture]
    for index, call in enumerate(calls):
      with self.subTest(index=index):
        self.assertIs(call(), texture)
    self.assertIs(target.description().depthStencilBuffer(), buffer)
    self.assertIs(copy.copy(color).resolveTexture(), other)
    self.assertIs(lists.colorAttachmentAt(1).texture(), other)
    self.assertIs(shown.texture(0), other)
    self.assertIs(shown.textureExtra(1), other)
    self.assertIsNone(QRhiColorAttachment(other).resolveTexture())
    texture.deleteLater()
    del texture
    gc.collect()
    self._assertEnded(
        [lambda: call().pixelSize() for call in calls], 'deleteLater')
    color.setTexture(other)
    self.assertIs(color.texture(), other)
    color.setTexture(None)
    self.assertIsNone(color.texture())

  def testAPipelineGivesBackWhatItWasHanded(self) -> None:
    """The same for the pipelines, the render targets and a swap chain, whose
    parts end with it."""
    from cutienator.QtGui import QRhiColorAttachment, QWindow
    from cutienator.QtGui import QRhiTexture
    from cutienator.QtGui import QRhiTextureRenderTargetDescription as Says
    rhi = self._createRhi()
    texture = self._createTexture(rhi, QRhiTexture.Flag.RenderTarget)
    target = rhi.newTextureRenderTarget(Says(QRhiColorAttachment(texture)))
    descriptor = target.newCompatibleRenderPassDescriptor()
    bindings = rhi.newShaderResourceBindings()
    window = QWindow()
    self.addCleanup(_Scene.remove, window)
    window.resize(32, 32)
    window.create()
    pipeline, chain = rhi.newGraphicsPipeline(), rhi.newSwapChain()
    compute = rhi.newComputePipeline()
    for one in (target, pipeline):
      self.assertIsNone(one.renderPassDescriptor())
      one.setRenderPassDescriptor(descriptor)
      self.assertIs(one.renderPassDescriptor(), descriptor)
    for one in (pipeline, compute):
      one.setShaderResourceBindings(bindings)
      self.assertIs(one.shaderResourceBindings(), bindings)
    chain.setWindow(window)
    own = chain.newCompatibleRenderPassDescriptor()
    chain.setRenderPassDescriptor(own)
    self.assertIs(chain.renderPassDescriptor(), own)
    self.assertTrue(chain.createOrResize())
    rhi.beginFrame(chain)
    parts = [chain.currentFrameCommandBuffer(),
             chain.currentFrameRenderTarget()]
    rhi.endFrame(chain)
    chain.deleteLater()
    self._assertEnded([one.name for one in parts], 'deleteLater')
    descriptor.deleteLater()
    bindings.deleteLater()
    self._assertEnded([
        lambda: pipeline.renderPassDescriptor().serializedFormat(),
        lambda: target.renderPassDescriptor().serializedFormat(),
        lambda: compute.shaderResourceBindings().name()], 'deleteLater')
    #  Qt reads each as it makes the pipeline, without looking.
    self._assertEnded(
        [pipeline.create, target.create], 'deleteLater')

  def testTheDescriptorOfASwapChain(self) -> None:
    """Qt gives the target of a swap chain the descriptor the chain was made
    with: the target gives back that very object, whatever it was handed
    itself before. Removed, it ended the program there."""
    from cutienator.QtGui import QWindow
    held, rhi, end = self._createWindow()
    window = QWindow()
    self.addCleanup(_Scene.remove, window)
    window.create()
    chain = rhi.newSwapChain()
    chain.setWindow(window)
    first, second = (
        chain.newCompatibleRenderPassDescriptor() for _ in range(2))
    chain.setRenderPassDescriptor(first)
    self.assertTrue(chain.createOrResize())
    target = chain.currentFrameRenderTarget()
    self.assertIs(target.renderPassDescriptor(), first)
    target.setRenderPassDescriptor(first)
    chain.setRenderPassDescriptor(second)
    self.assertIs(target.renderPassDescriptor(), first)
    self.assertTrue(chain.createOrResize())
    self.assertIs(target.renderPassDescriptor(), second)
    second.deleteLater()
    self._assertEnded([
        lambda: target.renderPassDescriptor().serializedFormat(),
        target.pixelSize, chain.createOrResize], 'deleteLater')
    #  Qt no longer tells a chain that was destroyed and made again for the
    #  same window that the QRhi is gone, and removing it would read that.
    other = rhi.newSwapChain()
    for one in (chain, other):
      one.setRenderPassDescriptor(first)
      one.setWindow(window)
      self.assertTrue(one.createOrResize())
    chain.destroy()
    self.assertTrue(chain.createOrResize())
    end()
    self._assertEnded([chain.deleteLater], 'removed the QRhi')
    other.deleteLater()

  def testWhatIsBoundIsThere(self) -> None:
    """Bindings of a buffer, a texture or a sampler that was removed, and a
    pass into a removed texture, are refused: Qt reads each by its address,
    and a draw ended the program with Vulkan."""
    from cutienator.QtGui import QColor, QRhiBuffer, QRhiColorAttachment
    from cutienator.QtGui import QRhiDepthStencilClearValue, QRhiSampler
    from cutienator.QtGui import QRhiShaderResourceBinding as Binding
    from cutienator.QtGui import QRhiTextureRenderTargetDescription as Says
    rhi, stage = self._createRhi(), Binding.StageFlag.FragmentStage
    linear, wrap = QRhiSampler.Filter.Linear, QRhiSampler.AddressMode.Repeat

    def create() -> Tuple[Any, Any, Any]:
      """Gives a buffer, a texture and a sampler, each made."""
      buffer = rhi.newBuffer(QRhiBuffer.Type.Dynamic,
                             QRhiBuffer.UsageFlag.UniformBuffer, 64)
      sampler = rhi.newSampler(linear, linear, linear, wrap, wrap)
      for one in (buffer, sampler):
        self.assertTrue(one.create())
      return buffer, self._createTexture(rhi), sampler
    roads = [
        (0, lambda b, t, s: Binding.uniformBuffer(0, stage, b, 0, 32)),
        (1, lambda b, t, s: Binding.sampledTexture(0, stage, t, s)),
        (2, lambda b, t, s: Binding.sampledTextures(0, stage, [(t, s)] * 2)),
        (1, lambda b, t, s: Binding.textures(0, stage, [t, t])),
        (1, lambda b, t, s: copy.copy(Binding.imageLoad(0, stage, t, 0)))]
    _, commands = rhi.beginOffscreenFrame()
    self.addCleanup(rhi.endOffscreenFrame)
    for index, (gone, bind) in enumerate(roads):
      with self.subTest(index=index):
        pieces = create()
        bindings, again = (rhi.newShaderResourceBindings() for _ in range(2))
        bindings.setBindings([Binding(), bind(*pieces)])
        again.setBindings([bindings.bindingAt(1)])
        for one in (bindings, again):
          self.assertTrue(one.create())
          commands.setShaderResources(one)
        pieces[gone].deleteLater()
        self._assertEnded([
            again.create, bindings.create, bindings.updateResources,
            lambda: commands.setShaderResources(again)], 'deleteLater')
    texture = self._createTexture(rhi)
    target = rhi.newTextureRenderTarget(Says(QRhiColorAttachment(texture)))
    descriptor = target.newCompatibleRenderPassDescriptor()
    target.setRenderPassDescriptor(descriptor)
    self.assertTrue(target.create())
    texture.deleteLater()
    self._assertEnded([
        target.pixelSize, lambda: commands.beginPass(
            target, QColor(0, 0, 0), QRhiDepthStencilClearValue(1.0, 0))],
        'deleteLater')

  def testATargetOfARemovedTexture(self) -> None:
    """A render target is made of textures that are there: Qt reads each."""
    from cutienator.QtGui import QRhiColorAttachment
    from cutienator.QtGui import QRhiTextureRenderTargetDescription as Says
    rhi = self._createRhi()
    texture = self._createTexture(rhi)
    says = Says(QRhiColorAttachment(texture))
    target = rhi.newTextureRenderTarget(says)
    texture.deleteLater()
    self._assertEnded([
        target.create, target.newCompatibleRenderPassDescriptor,
        lambda: target.setDescription(says),
        lambda: rhi.newTextureRenderTarget(says)], 'deleteLater')

  def testWhatAFrameLentIsGivenBackEnded(self) -> None:
    """A texture and a descriptor of a scene are good for their call, also
    where a class of QRhi gives them back. A name of the scene's texture used
    after the window was gone ended the program."""
    from cutienator.QtGui import QRhiColorAttachment, QRhiReadbackDescription
    from cutienator.QtGui import QRhiTextureRenderTargetDescription as Says
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    depth, kept = QSSGFrameData.RenderResult.DepthTexture, {}

    def look(drawing: Any, data: Any) -> None:
      """Asks for the depth of the scene, and for a result with no name."""
      data.scheduleRenderResults(depth)
      with self.assertRaises(ValueError):
        data.scheduleRenderResults(QSSGFrameData.RenderResult(0x100))

    def draw(drawing: Any, data: Any) -> None:
      """Hands both to classes of QRhi, and keeps those."""
      if kept:
        return
      context = data.contextInterface().rhiContext()
      texture = data.getRenderResult(depth).texture
      color = QRhiColorAttachment(texture)
      pipeline = context.rhi().newGraphicsPipeline()
      pipeline.setRenderPassDescriptor(context.mainRenderPassDescriptor())
      kept.update(
          color=color.texture, read=QRhiReadbackDescription(texture).texture,
          says=Says(color).colorAttachmentAt(0).texture,
          depth=Says(color, texture).depthTexture)
      kept['pipeline'] = pipeline.renderPassDescriptor
      for call in kept.values():
        self.assertGreater(call().globalResourceId(), 0)
    scene = self._createScene(prepareData=look, render=draw)
    scene.draw(2)
    self.assertEqual(len(kept), 5)
    self._assertEnded([
        lambda: call().globalResourceId() for call in kept.values()],
        'for that call alone')
    self._endScene(scene)
    self._assertEnded([
        lambda: kept[name]().destroy()
        for name in ('color', 'read', 'says', 'depth')],
        'for that call alone')
    self._assertEnded([kept['pipeline']], 'removed the QRhi')

  def testATextureOfQtIsNotRegistered(self) -> None:
    """An extension registers a texture the program had made, and none Qt
    removes when it sees fit: Qt would read it after that."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderExtensionHelpers
    register = QSSGRenderExtensionHelpers.registerRenderResult
    Result, refused = QSSGFrameData.RenderResult, []

    def look(drawing: Any, data: Any) -> None:
      """Asks for the depth of the scene."""
      data.scheduleRenderResults(Result.DepthTexture)

    def draw(drawing: Any, data: Any) -> None:
      """Tries each road to a texture of Qt's."""
      if refused:
        return
      rhi = data.contextInterface().rhiContext().rhi()
      shared = scene.view.createTextureFromRhiTexture(
          self._createTexture(rhi))
      image = scene.view.createTextureFromImage(self._createImage())
      batch = rhi.nextResourceUpdateBatch()
      image.commitTextureOperations(rhi, batch)
      batch.release()
      found = QSSGFrameData.Result(data.getRenderResult(Result.DepthTexture))
      for texture in (shared.rhiTexture(), image.rhiTexture(),
                      found.texture):
        self.assertGreater(texture.globalResourceId(), 0)
        with self.assertRaises(ValueError) as caught:
          register(data, Helpers.getExtensionId(item), texture)
        refused.append('one Qt made' in str(caught.exception))
      own = self._createTexture(rhi)
      register(data, Helpers.getExtensionId(item), own)
      own.deleteLater()
      for one in (shared, image):
        scene.remove(one)
    scene = self._createScene()
    item = self.Item(lambda: self.Drawing(
        prepareData=look, prepareRender=draw))
    self.assertTrue(scene.listed.append(item))
    scene.draw(2)
    self.assertEqual(refused, [True, True, True])

  def testATextureGoesWithItsQSGTexture(self) -> None:
    """A texture handed to 'createTextureFromRhiTexture' is Qt's from then
    on, and ends with the QSGTexture. Removed by the program as well, or
    handed over once more, it was removed twice."""
    window, rhi, _ = self._createWindow()
    texture = self._createTexture(rhi)
    shown = window.createTextureFromRhiTexture(texture)
    self.assertIs(shown.rhiTexture(), texture)
    with self.assertRaises(RuntimeError) as caught:
      texture.deleteLater()
    self.assertIn('never removes', str(caught.exception))
    self._assertEnded([
        lambda: window.createTextureFromRhiTexture(texture)],
        'never removes')
    self.assertEqual(texture.pixelSize().width(), 8)
    _Scene.remove(shown)
    self._assertEnded([texture.pixelSize], 'the object it was given to')

  def testATextureOfAQSGTextureIsItsOwn(self) -> None:
    """The texture 'QSGTexture.rhiTexture()' gives goes with the QSGTexture,
    and Qt removes it: a program that did so too, or gave it to another
    QSGTexture, ended as the first went."""
    from cutienator.QtGui import QRhiResource
    window, rhi, _ = self._createWindow()
    image = window.createTextureFromImage(self._createImage())
    batch = rhi.nextResourceUpdateBatch()
    image.commitTextureOperations(rhi, batch)
    batch.release()
    texture = image.rhiTexture()
    self._assertEnded([
        texture.deleteLater, texture.destroy,
        lambda: window.createTextureFromRhiTexture(texture)],
        'never removes')
    self.assertEqual(texture.pixelSize().width(), 8)
    #  Qt is asked to tell of the end once, however often it is asked for.
    place = image.uglySide.getAddress()
    for _ in range(20):
      image.rhiTexture()
    self.assertEqual(len(QRhiResource.__given_away__[place]), 1)
    _Scene.remove(image)
    self.assertNotIn(place, QRhiResource.__given_away__)
    self._assertEnded([texture.pixelSize], 'the object it was given to')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT QT HAS A NAME FOR   # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def testANumberWithoutANameIsRefused(self) -> None:
    """Qt does something undefined with a member it has no name for, as a
    format of 999, whose 'create()' ended the program."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhi, QRhiBuffer, QRhiGraphicsPipeline
    from cutienator.QtGui import QRhiRenderBuffer, QRhiSampler
    from cutienator.QtGui import QRhiShaderResourceBinding, QRhiShaderStage
    from cutienator.QtGui import QRhiTexture, QRhiVertexInputAttribute
    from cutienator.QtGui import QRhiVertexInputBinding, QShader, QShaderKey
    from cutienator.QtGui import QShaderVersion
    rhi, size = self._createRhi(), QSize(8, 8)
    Format, Flag = QRhiTexture.Format, QRhiTexture.Flag
    Filter, Mode = QRhiSampler.Filter, QRhiSampler.AddressMode
    Pipeline, Buffer = QRhiGraphicsPipeline, QRhiBuffer
    linear, wrap = Filter.Linear, Mode.Repeat
    sampler = rhi.newSampler(linear, linear, Filter.NULL, wrap, wrap)
    texture, pipeline = self._createTexture(rhi), rhi.newGraphicsPipeline()
    uniform = rhi.newBuffer(
        Buffer.Type.Dynamic, Buffer.UsageFlag.UniformBuffer, 64)
    blend = Pipeline.TargetBlend()
    calls = [
        lambda: rhi.newTexture(Format(999), size),
        lambda: rhi.newTexture(Format(999), 8, 8, 8),
        lambda: rhi.newTextureArray(Format(-1), 2, size),
        lambda: rhi.newTexture(Format.RGBA8, size, 1, Flag(0x10000)),
        lambda: rhi.isTextureFormatSupported(Format(999)),
        lambda: rhi.newSampler(Filter(7), linear, linear, wrap, wrap),
        lambda: rhi.newSampler(linear, Filter.NULL, linear, wrap, wrap),
        lambda: rhi.newSampler(Filter.NULL, linear, linear, wrap, wrap),
        lambda: rhi.newSampler(linear, linear, linear, wrap, Mode(9)),
        lambda: rhi.newBuffer(Buffer.Type(9), Buffer.UsageFlag(0), 8),
        lambda: rhi.newRenderBuffer(QRhiRenderBuffer.Type(9), size),
        lambda: rhi.isFeatureSupported(QRhi.Feature(999)),
        lambda: rhi.resourceLimit(QRhi.ResourceLimit(999)),
        lambda: QRhi.backendName(QRhi.Implementation(9)),
        lambda: rhi.beginOffscreenFrame(QRhi.BeginFrameFlag(1)),
        lambda: sampler.setMinFilter(Filter(7)),
        lambda: sampler.setMagFilter(Filter.NULL),
        lambda: sampler.setMipmapMode(Filter(7)),
        lambda: sampler.setAddressU(Mode(9)),
        lambda: sampler.setAddressV(Mode(9)),
        lambda: sampler.setAddressW(Mode(9)),
        lambda: sampler.setTextureCompareOp(QRhiSampler.CompareOp(99)),
        lambda: texture.setFormat(Format(999)),
        lambda: texture.setFlags(Flag(0x10000)),
        lambda: pipeline.setTopology(Pipeline.Topology(99)),
        lambda: pipeline.setCullMode(Pipeline.CullMode(99)),
        lambda: pipeline.setDepthOp(Pipeline.CompareOp(99)),
        lambda: setattr(blend, 'srcColor', Pipeline.BlendFactor(99)),
        lambda: QRhiShaderStage(QRhiShaderStage.Type(99), QShader()),
        lambda: QRhiVertexInputAttribute(
            0, 0, QRhiVertexInputAttribute.Format(99), 0),
        lambda: QRhiVertexInputBinding(
            8, QRhiVertexInputBinding.Classification(9)),
        lambda: QRhiShaderResourceBinding.uniformBuffer(
            0, QRhiShaderResourceBinding.StageFlag(0x8000), uniform),
        lambda: QShaderKey(QShader.Source(99), QShaderVersion(100)),
        lambda: QShaderVersion(100, QShaderVersion.Flag(0x8000))]
    for index, call in enumerate(calls):
      with self.subTest(index=index):
        with self.assertRaises(ValueError):
          call()
    self.assertIs(sampler.minFilter(), linear)
    self.assertIs(texture.format(), Format.RGBA8)
    #  What Qt has names for is taken, joined too.
    sampler.setMipmapMode(Filter.NULL)
    texture.setFlags(Flag.RenderTarget | Flag.UsedAsTransferSource)
    pipeline.setFlags(
        Pipeline.Flag.UsesBlendConstants | Pipeline.Flag.UsesScissor)
    blend.colorWrite = Pipeline.ColorMask.R | Pipeline.ColorMask.A
    rhi.newBuffer(Buffer.Type.Static, Buffer.UsageFlag(0), 8)

  def testATextureOfNoLayersIsNotMade(self) -> None:
    """The Null backend makes an array of no layers, and one of no format:
    each ended the program."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    rhi, size = self._createRhi(), QSize(8, 8)
    Format, Array = QRhiTexture.Format, QRhiTexture.Flag.TextureArray
    texture = rhi.newTexture(Format.RGBA8, size, 1, Array)
    none = rhi.newTexture(Format.UnknownFormat, size)
    for one in (texture, rhi.newTextureArray(Format.RGBA8, 0, size),
                rhi.newTextureArray(Format.RGBA8, -3, size), none):
      with self.assertRaises(ValueError):
        one.create()
      with self.assertRaises(ValueError):
        one.createFrom(QRhiTexture.NativeTexture())
    texture.setArraySize(2)
    self.assertTrue(texture.create())
    none.setFormat(Format.R8)
    self.assertTrue(none.create())

  def testABatchWritesWhereThereIsSomething(self) -> None:
    """A batch writes and reads layers and levels a texture has, of textures
    and buffers that are there and were made, by the time it is run. Each of
    the others ended the program."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiBuffer, QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    from cutienator.QtGui import QRhiTextureCopyDescription
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    rhi, image = self._createRhi(), self._createImage()
    Flag = QRhiTexture.Flag
    part = QRhiTextureSubresourceUploadDescription(image)

    def write(texture: Any, *places: Tuple[int, int]) -> None:
      """Runs a batch that writes a layer and a level, or several."""
      batch = rhi.nextResourceUpdateBatch()
      batch.uploadTexture(texture, QRhiTextureUploadDescription([
          QRhiTextureUploadEntry(*place, part) for place in places]))
      run(batch)

    def run(batch: Any) -> None:
      """Runs a batch in a frame of its own."""
      _, buffer = rhi.beginOffscreenFrame()
      try:
        buffer.resourceUpdate(batch)
      finally:
        rhi.endOffscreenFrame()
    plain = self._createTexture(rhi)
    cube = self._createTexture(rhi, Flag.CubeMap | Flag.MipMapped)
    array = rhi.newTextureArray(
        QRhiTexture.Format.RGBA8, 3, QSize(8, 8))
    array.create()
    write(plain, (0, 0))
    write(cube, (0, 0), (5, 0), (5, 3))
    write(array, (2, 0))
    for texture, place in (
        (plain, (1, 0)), (plain, (0, 1)), (cube, (6, 0)), (cube, (0, 4)),
        (array, (3, 0)), (array, (-1, 0))):
      with self.subTest(place=place):
        with self.assertRaises(IndexError):
          write(texture, place)
    batch = rhi.nextResourceUpdateBatch()
    wrong = QRhiTextureCopyDescription()
    wrong.setDestinationLayer(4)
    with self.assertRaises(IndexError):
      batch.copyTexture(plain, array, wrong)
    read = QRhiReadbackDescription(plain)
    read.setLayer(2)
    with self.assertRaises(IndexError):
      batch.readBackTexture(read, QRhiReadbackResult())
    #  Made, or gone, between the call and the run.
    late = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(8, 8))
    batch.uploadTexture(late, image)
    with self.assertRaises(ValueError) as caught:
      run(batch)
    self.assertIn("'create()'", str(caught.exception))
    late.create()
    run(batch)
    batch, other = (rhi.nextResourceUpdateBatch() for _ in range(2))
    buffer = rhi.newBuffer(
        QRhiBuffer.Type.Dynamic, QRhiBuffer.UsageFlag.UniformBuffer, 64)
    buffer.create()
    other.updateDynamicBuffer(buffer, 0, b'1234')
    batch.merge(other)
    other.release()
    buffer.deleteLater()
    self._assertEnded([lambda: run(batch)], 'deleteLater')
    batch.release()

  def testABatchGoesByWhatWasMade(self) -> None:
    """A setter counts from the next 'create()' on, and Qt goes by what was
    set as it runs a batch: each of these wrote or read outside of what is
    there, or ended the program."""
    from cutienator.QtCore import QByteArray, QRect, QSize
    from cutienator.QtGui import QRhiBuffer, QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    rhi, Flag = self._createRhi(), QRhiTexture.Flag
    Format, image = QRhiTexture.Format, self._createImage()

    def write(texture: Any, layer: int = 0) -> Any:
      """Gives a batch that writes a layer."""
      batch = rhi.nextResourceUpdateBatch()
      batch.uploadTexture(texture, QRhiTextureUploadDescription([
          QRhiTextureUploadEntry(
              layer, 0, QRhiTextureSubresourceUploadDescription(image))]))
      return batch

    def run(batch: Any) -> None:
      """Runs a batch in a frame of its own."""
      _, buffer = rhi.beginOffscreenFrame()
      try:
        buffer.resourceUpdate(batch)
      finally:
        rhi.endOffscreenFrame()
    changes = [
        lambda one: one.setFlags(Flag.CubeMap),
        lambda one: one.setFormat(Format.R8),
        lambda one: one.setPixelSize(QSize(64, 64))]
    for index, change in enumerate(changes):
      with self.subTest(index=index):
        texture = self._createTexture(rhi)
        change(texture)
        batch = write(texture)
        with self.assertRaises(ValueError) as caught:
          run(batch)
        self.assertIn("since its 'create()'", str(caught.exception))
        texture.create()
        run(batch)
    #  Made anew between the call and the run, with less.
    array = rhi.newTextureArray(Format.RGBA8, 9, QSize(8, 8))
    array.create()
    batch = write(array, 8)
    array.setArraySize(2)
    array.create()
    with self.assertRaises(IndexError):
      run(batch)
    batch.release()
    texture, result = self._createTexture(rhi), QRhiReadbackResult()
    whole = QRhiReadbackDescription(texture)
    whole.setRect(QRect(0, 0, 8, 8))
    batch = rhi.nextResourceUpdateBatch()
    batch.readBackTexture(whole, result)
    whole.setRect(QRect(0, 0, 32, 32))
    texture.setPixelSize(QSize(32, 32))
    texture.create()
    with self.assertRaises(ValueError):
      run(batch)
    batch.release()
    #  Qt's Null backend has no picture of one it was handed.
    foreign = rhi.newTexture(Format.RGBA8, QSize(8, 8))
    self.assertTrue(foreign.createFrom(QRhiTexture.NativeTexture()))
    batch = write(foreign)
    with self.assertRaises(ValueError):
      run(batch)
    foreign.create()
    run(batch)
    #  One row is made of a texture of one dimension.
    line = rhi.newTexture(Format.RGBA8, QSize(8, 8), 1, Flag.OneDimensional)
    with self.assertRaises(ValueError):
      line.create()
    line.setPixelSize(QSize(8, 0))
    self.assertTrue(line.create())
    #  The bytes of a buffer, for a batch and without one.
    buffer = rhi.newBuffer(
        QRhiBuffer.Type.Dynamic, QRhiBuffer.UsageFlag.UniformBuffer, 64)
    ways = [
        lambda: buffer.fullDynamicBufferUpdateForCurrentFrame(b'x' * 64),
        buffer.beginFullDynamicBufferUpdateForCurrentFrame]
    for way in ways:
      with self.assertRaises(ValueError):
        way()
    buffer.create()
    for way in ways:
      way()
    batch = rhi.nextResourceUpdateBatch()
    batch.updateDynamicBuffer(buffer, 32, QByteArray(b'x' * 32))
    buffer.setSize(1 << 20)
    for way in (*ways, lambda: run(batch)):
      with self.assertRaises(ValueError):
        way()
    buffer.setSize(48)
    buffer.create()
    with self.assertRaises(ValueError):
      run(batch)

  def testABatchStaysInsideABuffer(self) -> None:
    """Every form of 'updateDynamicBuffer' and 'uploadStaticBuffer' looks
    whether the buffer has the bytes: Qt wrote past its end, into other
    memory or into none."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QRhiBuffer, QRhiReadbackResult
    rhi = self._createRhi()
    buffer = rhi.newBuffer(
        QRhiBuffer.Type.Static, QRhiBuffer.UsageFlag.UniformBuffer, 64)
    buffer.create()
    batch = rhi.nextResourceUpdateBatch()
    data = bytes(range(16))
    for name in ('updateDynamicBuffer', 'uploadStaticBuffer'):
      call = getattr(batch, name)
      forms = [
          lambda offset: call(buffer, offset, data),
          lambda offset: call(buffer, offset, QByteArray(data)),
          lambda offset: call(buffer, offset, 16, data + data)]
      for index, form in enumerate(forms):
        with self.subTest(name=name, index=index):
          for offset in (49, 1 << 20, -1):
            with self.assertRaises(ValueError):
              form(offset)
          form(48)
      call(buffer, 1 << 20, QByteArray())
    result = QRhiReadbackResult()
    batch.readBackBuffer(buffer, 48, 16, result)
    _, commands = rhi.beginOffscreenFrame()
    commands.resourceUpdate(batch)
    rhi.endOffscreenFrame()
    self.assertEqual(bytes(result.data), data)

  def testAnUploadStartsInsideTheTexture(self) -> None:
    """Bytes for a place left of a texture or above it were written before
    its first pixel, which ended the program."""
    from cutienator.QtCore import QByteArray, QPoint, QSize
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    rhi = self._createRhi()
    texture, batch = self._createTexture(rhi), rhi.nextResourceUpdateBatch()
    part = QRhiTextureSubresourceUploadDescription(QByteArray(b'x' * 64))
    part.setSourceSize(QSize(4, 4))
    for x, y, taken in ((-1, 0, False), (0, -3, False), (4, 4, True)):
      with self.subTest(x=x, y=y):
        part.setDestinationTopLeft(QPoint(x, y))
        says = QRhiTextureUploadDescription(
            [QRhiTextureUploadEntry(0, 0, part)])
        if taken:
          batch.uploadTexture(texture, says)
        else:
          with self.assertRaises(ValueError):
            batch.uploadTexture(texture, says)
    _, commands = rhi.beginOffscreenFrame()
    commands.resourceUpdate(batch)
    rhi.endOffscreenFrame()
