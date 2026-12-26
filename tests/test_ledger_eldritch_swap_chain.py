"""
TestLedgerEldritchSwapChain tests what was written by hand on 2026-12-15
so that a program can draw into a window: the eldritch classes
QRhiSwapChain and QRhiSwapChainRenderTarget of QtGui, the structs
QRhiSwapChainHdrInfo and QRhiSwapChainProxyData, 'newSwapChain',
'beginFrame', 'endFrame' and 'updateSwapChainProxyData' of QRhi,
'swapChain' of QQuickWindow, and which command buffer runs a batch that
reads back what a window shows. They run against the real target files on
the Null backend, which needs no graphics card: its pictures are 1280 by
720 points whatever the window, it draws nothing, and it reads a window
back as zeros. The windows are those of Qt's 'offscreen' platform.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import copy
import gc
import inspect
import json
import os
import re
import sys
import textwrap
import time
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

#  The class, whether a program makes one, the stem of its class file and
#  of its ritual file, and how many rituals it has.
_CLASSES = (
  ('QRhiSwapChain', False, 'q_rhi_swap_chain', 25),
  ('QRhiSwapChainRenderTarget', False, 'q_rhi_swap_chain_render_target', 1),
  ('QRhiSwapChainHdrInfo', True, 'q_rhi_swap_chain_hdr_info', 13),
  ('QRhiSwapChainProxyData', True, 'q_rhi_swap_chain_proxy_data', 5),
)

#  The rituals added to ritual files that were there: the package, the
#  stem, the rituals.
_ADDED = (
  ('QtGui', 'q_rhi', (
    'ritual_cute_rhi_new_swap_chain',
    'ritual_cute_rhi_begin_frame',
    'ritual_cute_rhi_end_frame',
    'ritual_cute_rhi_update_swap_chain_proxy_data')),
  ('QtQuick', 'q_quick_window', (
    'ritual_cute_quick_window_swap_chain',)),
)

#  The size of every picture of the Null backend.
_WIDE = (1280, 720)

#  A vertex shader as Qt's tool 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) in vec2 position;
#    layout(std140, binding = 0) uniform buf { mat4 mvp; };
#    void main() { gl_Position = mvp * vec4(position, 0.0, 1.0); }
_VERTEX = base64.b64decode("""
AAAEUHicpZNLTxRBFIW/6a7uBkdgxgEGfAwgSxICCRIIwccKFiw0/gCjISaz4JGA
rv0L/ls3BnLunBo7GFfeTdU999Y951R1A7NMogP0uOaKG8bcMuaKS6BQ8c7BP0KH
a77wja+x+8Quh8Dbv3ou+M410DXa7ujxnyEKRXqQn/9pKU/LYrNRqcsMm0b7FNHc
pY715Ozj2fbN7fn23qsd1ecppwMXaKYkF5/HuiPmgFWdowxnurRTqqnLvGZswjVZ
M6YzWkvP6U/npNgrKvfnvPGttbHs6YTEANh4kL9s5dI8cj6gCL4NytCg/TIlNbAO
DEnBV9v7EokZ1xRbzmft6zmJR+4XNrLPPEO1dRKP7Vm1I+dzxsQxb46OOZQvmHOF
FP4baxr53nqe/cQ++p6tfGBM9UXve/Y3tLZcXzHv0OeVr7a0qPdZy38dvhU/3ui8
7l4+pG+fKubmj1P4L4p403dUoWXJ+uTv2N6WjSuXjqfW8IEq+F4YU2RMbypMOt/T
BP+ae1WTZun8SRU13a941CMt0q3vRO8gLa8pI1ffbzocTH6tlL//HPfFsSvd
""")

#  A fragment shader as 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) out vec4 fragColor;
#    void main() { fragColor = vec4(1.0, 0.5, 0.0, 1.0); }
_FRAGMENT = base64.b64decode("""
AAAB83ictZHPSoJBFMV/zozfp35qlqA7MVoa0iJDEExw0cadTyCIIlSC9QA9dptI
zv1mpBfowDD3nnvuufMHqAOBEhXghh0nNuxZcuSVI6ek+I3gH6DRwvYPtfDuLlep
oEY7stc4Exdktr+s1qvxx+d2/Dh5UL2NvxhekdnJtd42h3fxum8Hb1yufoJxg+jf
xeGAW7w5Ke7hyYAh0CdYn3J5DAnUwLTiZzGXp7gRwbQNc/96TnlRjrvkzTj/ntx8
WrFHOtUUP1G186T/kv83jiowx9tM9f1QYVo+aUj3TjgDR/salg==
""")


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchSwapChain(BaseTest):
  """A program draws into a window."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the
    Null backend and on the main thread, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.loop = os.environ.get('QSG_RENDER_LOOP', None)
    os.environ['QSG_RENDER_LOOP'] = 'basic'
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  @classmethod
  def tearDownClass(cls) -> None:
    """The environment as it was."""
    if cls.loop is None:
      del os.environ['QSG_RENDER_LOOP']
    else:
      os.environ['QSG_RENDER_LOOP'] = cls.loop

  def setUp(self) -> None:
    """A QRhi of the Null backend, which Python owns."""
    from cutienator.QtGui import QRhi
    self.rhi = QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _wide(size: Any) -> Tuple[int, int]:
    """The two numbers of a QSize."""
    return size.width(), size.height()

  def _createSwapChain(self) -> Any:
    """A swap chain of a window of its own, with its descriptor, made."""
    from cutienator.QtGui import QWindow
    swapChain = self.rhi.newSwapChain()
    swapChain.setWindow(QWindow())
    swapChain.setRenderPassDescriptor(
        swapChain.newCompatibleRenderPassDescriptor())
    self.assertTrue(swapChain.createOrResize())
    return swapChain

  def _createReading(self, result: Any) -> Any:
    """A batch that reads into 'result' what a window shows."""
    from cutienator.QtGui import QRhiReadbackDescription
    batch = self.rhi.nextResourceUpdateBatch()
    batch.readBackTexture(QRhiReadbackDescription(), result)
    return batch

  @staticmethod
  def _waiting() -> int:
    """How many results cutienator holds for Qt to write into."""
    from cutienator.QtGui import QRhiReadbackResult
    return len(QRhiReadbackResult._cuteReadbacks()[0])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_two_are_made_and_two_are_eldritch(self) -> None:
    """The four classes are in the package of QtGui; a program makes one
    of the two structs by calling the class, and of the others none."""
    from cutienator import QtGui
    from cutienator.cute import EldritchError, MetaCute
    for name, isMade, _, __ in _CLASSES:
      self.assertIn(name, QtGui.__all__)
      cls = getattr(QtGui, name)
      self.assertIsInstance(cls, MetaCute)
      self.assertEqual(cls.__qt_class__, name)
      self.assertIs(MetaCute.isEldritch(cls), not isMade, name)
      if isMade:
        self.assertIsInstance(cls(), cls)
        continue
      with self.assertRaises(EldritchError, msg=name):
        cls()
    self.assertTrue(issubclass(QtGui.QRhiSwapChain, QtGui.QRhiResource))
    self.assertTrue(issubclass(
        QtGui.QRhiSwapChainRenderTarget, QtGui.QRhiRenderTarget))

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the four class files name is in the sigil file of the
    class, and every sigil there is named; the rituals added to QRhi and
    QQuickWindow are written, named and have their sigils; and QRhi no
    longer says it leaves their functions out."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    rituals = os.path.join(package, 'occult', 'rituals')
    for name, _, stem, count in _CLASSES:
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      with open(os.path.join(
          rituals, 'QtGuiRituals', '%s.json' % stem)) as file:
        #  Its QMetaType is asked for by QMetaType.
        sigils = {one for one in json.load(file)['sigils']
                  if not one.startswith('ritual_meta_type_')}
      self.assertEqual(named, sigils, name)
      self.assertEqual(len(named), count, name)
    for part, stem, added in _ADDED:
      with open(os.path.join(package, part, '_%s.py' % stem)) as file:
        text = file.read()
      folder = os.path.join(rituals, '%sRituals' % part)
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = json.load(file)['sigils']
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        cpp = file.read()
      for ritual in added:
        self.assertIn("'%s'" % ritual, text)
        self.assertIn(ritual, sigils)
        self.assertIn('%s(' % ritual, cpp)
    from cutienator.QtGui import QRhi
    exists, _, leftOut = QRhi.__doc__.partition(
        'What is left out, and why')
    for function in ('newSwapChain', 'beginFrame', 'endFrame',
                     'updateSwapChainProxyData'):
      self.assertIn("'%s'" % function, exists)
      self.assertNotIn("'%s'" % function, leftOut)

  def test_the_enumerating_classes(self) -> None:
    """The members have the numbers Qt gives them."""
    from cutienator.QtGui import QRhiSwapChain, QRhiSwapChainHdrInfo
    for cls, members in (
        (QRhiSwapChain.Flag, dict(
            SurfaceHasPreMulAlpha=1, SurfaceHasNonPreMulAlpha=2, sRGB=4,
            UsedAsTransferSource=8, NoVSync=16, MinimalBufferCount=32)),
        (QRhiSwapChain.Format, dict(
            SDR=0, HDRExtendedSrgbLinear=1, HDR10=2,
            HDRExtendedDisplayP3Linear=3)),
        (QRhiSwapChain.StereoTargetBuffer, dict(
            LeftBuffer=0, RightBuffer=1)),
        (QRhiSwapChainHdrInfo.LimitsType, dict(
            LuminanceInNits=0, ColorComponentValue=1)),
        (QRhiSwapChainHdrInfo.LuminanceBehavior, dict(
            SceneReferred=0, DisplayReferred=1))):
      self.assertEqual({one.name: one.value for one in cls}, members)
    self.assertIs(QRhiSwapChain.Flags, QRhiSwapChain.Flag)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The two structs  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_how_bright_a_screen_gets(self) -> None:
    """'hdrInfo' gives what Qt's Null backend says. Of the two pairs in
    'limits' the one 'limitsType' names is there and the other is None,
    though both are the same bytes in C++."""
    info = self.rhi.newSwapChain().hdrInfo()
    kinds, behaviors = info.LimitsType, info.LuminanceBehavior
    self.assertIs(info.limitsType, kinds.LuminanceInNits)
    self.assertIs(info.luminanceBehavior, behaviors.SceneReferred)
    self.assertEqual(info.sdrWhiteLevel, 200.0)
    self.assertEqual(info.limits.luminanceInNits.minLuminance, 0.0)
    self.assertEqual(info.limits.luminanceInNits.maxLuminance, 1000.0)
    self.assertIsNone(info.limits.colorComponentValue)
    info.limitsType = kinds.ColorComponentValue
    self.assertIsNone(info.limits.luminanceInNits)
    value = info.limits.colorComponentValue
    self.assertEqual(value.maxColorComponentValue, 0.0)
    self.assertEqual(value.maxPotentialColorComponentValue, 1000.0)

  def test_the_numbers_of_hdr_info_are_set(self) -> None:
    """One just made holds zeros. Three members are set, and refuse what
    they do not hold; 'limits' is read alone. A copy is its own."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.desc import ReadOnlyError
    from cutienator.QtGui import QRhiSwapChainHdrInfo
    info = QRhiSwapChainHdrInfo()
    self.assertIs(info.limitsType, info.LimitsType.LuminanceInNits)
    self.assertIs(info.luminanceBehavior, info.LuminanceBehavior(0))
    self.assertEqual(info.limits, ((0.0, 0.0), None))
    self.assertEqual(info.sdrWhiteLevel, 0.0)
    info.sdrWhiteLevel = 80
    self.assertEqual(info.sdrWhiteLevel, 80.0)
    info.luminanceBehavior = info.LuminanceBehavior.DisplayReferred
    for name, wrong in (
        ('limitsType', None), ('limitsType', info.luminanceBehavior),
        ('luminanceBehavior', 1), ('luminanceBehavior', info.limitsType),
        ('sdrWhiteLevel', '80'), ('sdrWhiteLevel', None)):
      with self.assertRaises(TypeException, msg=name):
        setattr(info, name, wrong)
    with self.assertRaises(ReadOnlyError):
      info.limits = info.limits
    with self.assertRaises(AttributeError):
      info.limits.luminanceInNits.maxLuminance = 500.0
    for other in (QRhiSwapChainHdrInfo(info), copy.copy(info),
                  copy.deepcopy(info)):
      self.assertEqual(other.sdrWhiteLevel, 80.0)
      self.assertIs(
          other.luminanceBehavior, info.LuminanceBehavior.DisplayReferred)
      other.sdrWhiteLevel = 1.5
      self.assertEqual(info.sdrWhiteLevel, 80.0)

  def test_the_proxy_data(self) -> None:
    """It holds two addresses, none at first, and refuses anything else
    before C++; a copy is its own. Without Metal Qt puts nothing in."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhi, QRhiSwapChainProxyData, QWindow
    data = QRhiSwapChainProxyData()
    self.assertEqual(data.reserved, (None, None))
    top = sys.maxsize * 2 + 1
    data.reserved = [top, 0]
    self.assertEqual(data.reserved, (top, None))
    data.reserved = (5, 6)
    for wrong, error in (
        (None, TypeException), (5, TypeException), ((5, 'x'), TypeException),
        ((5,), ValueError), ((5, 6, 7), ValueError),
        ((5, -1), OverflowError), ((top + 1, 5), OverflowError)):
      with self.assertRaises(error, msg=repr(wrong)):
        data.reserved = wrong
      self.assertEqual(data.reserved, (5, 6))
    for other in (QRhiSwapChainProxyData(data), copy.copy(data),
                  copy.deepcopy(data)):
      self.assertEqual(other.reserved, (5, 6))
      other.reserved = (7, 8)
      self.assertEqual(data.reserved, (5, 6))
    window = QWindow()
    asked = QRhi.updateSwapChainProxyData(self.rhi.backend(), window)
    self.assertIsInstance(asked, QRhiSwapChainProxyData)
    self.assertEqual(asked.reserved, (None, None))
    for wrong in ((self.rhi.backend(), None), (window,), (None, window)):
      with self.assertRaises(DispatchException):
        QRhi.updateSwapChainProxyData(*wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The swap chain # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_swap_chain_before_anything_is_set(self) -> None:
    """A new swap chain has no window, no pictures and nothing set."""
    from cutienator.QtGui import QRhiSwapChain
    swapChain = self.rhi.newSwapChain()
    self.assertIs(type(swapChain), QRhiSwapChain)
    self.assertIs(swapChain.resourceType(), swapChain.Type.SwapChain)
    self.assertIs(swapChain.rhi(), self.rhi)
    for name in ('window', 'depthStencil', 'renderPassDescriptor',
                 'shadingRateMap'):
      self.assertIsNone(getattr(swapChain, name)(), name)
    self.assertIs(swapChain.flags(), QRhiSwapChain.Flag.NULL)
    self.assertIs(swapChain.format(), QRhiSwapChain.Format.SDR)
    self.assertEqual(swapChain.sampleCount(), 1)
    self.assertEqual(swapChain.proxyData().reserved, (None, None))
    self.assertFalse(swapChain.currentPixelSize().isValid())
    self.assertEqual(self._wide(swapChain.surfacePixelSize()), _WIDE)
    self.assertEqual(
        [one.name for one in QRhiSwapChain.Format
         if swapChain.isFormatSupported(one)], ['SDR'])

  def test_what_is_set_is_given_back(self) -> None:
    """Each setter and its getter; an object comes back as the cute object
    it was set with, None takes it out, and None is refused where Qt takes
    a value."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiRenderBuffer, QRhiSwapChain
    from cutienator.QtGui import QRhiSwapChainProxyData, QWindow
    swapChain = self.rhi.newSwapChain()
    depth = self.rhi.newRenderBuffer(
        QRhiRenderBuffer.Type.DepthStencil, QSize(), 1,
        QRhiRenderBuffer.Flag.UsedWithSwapChainOnly)
    descriptor = swapChain.newCompatibleRenderPassDescriptor()
    for name, value in (
        ('Window', QWindow()), ('DepthStencil', depth),
        ('RenderPassDescriptor', descriptor)):
      getter = getattr(swapChain, '%s%s' % (name[0].lower(), name[1:]))
      setter = getattr(swapChain, 'set%s' % name)
      setter(value)
      self.assertIs(getter(), value, name)
      setter(None)
      self.assertIsNone(getter(), name)
    swapChain.setShadingRateMap(None)
    self.assertIsNone(swapChain.shadingRateMap())
    flag = QRhiSwapChain.Flag
    swapChain.setFlags(flag.UsedAsTransferSource | flag.NoVSync)
    self.assertEqual(swapChain.flags().value, 24)
    swapChain.setFormat(QRhiSwapChain.Format.HDR10)
    self.assertIs(swapChain.format(), QRhiSwapChain.HDR10)
    swapChain.setSampleCount(4)
    self.assertEqual(swapChain.sampleCount(), 4)
    data = QRhiSwapChainProxyData()
    data.reserved = (5, 6)
    swapChain.setProxyData(data)
    data.reserved = (7, 8)
    self.assertEqual(swapChain.proxyData().reserved, (5, 6))
    for name in ('setProxyData', 'setFlags', 'setFormat', 'setSampleCount',
                 'isFormatSupported'):
      with self.assertRaises(DispatchException, msg=name):
        getattr(swapChain, name)(None)

  def test_a_frame_of_a_window(self) -> None:
    """Between 'beginFrame' and 'endFrame' the swap chain gives its command
    buffer and its target, the same ones for either eye, and a pass goes
    through; a frame begun inside a frame goes on with that frame."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QColor, QRhi, QRhiCommandBuffer
    from cutienator.QtGui import QRhiDepthStencilClearValue
    from cutienator.QtGui import QRhiSwapChainRenderTarget
    swapChain = self._createSwapChain()
    self.assertEqual(self._wide(swapChain.currentPixelSize()), _WIDE)
    success = QRhi.FrameOpResult.FrameOpSuccess
    for flags in ((), (QRhi.EndFrameFlag.SkipPresent,)):
      begins = () if not flags else (QRhi.BeginFrameFlags(),)
      self.assertIs(self.rhi.beginFrame(swapChain, *begins), success)
      self.assertTrue(self.rhi.isRecordingFrame())
      self.assertIs(self.rhi.beginFrame(swapChain), success)
      cb = swapChain.currentFrameCommandBuffer()
      self.assertIsInstance(cb, QRhiCommandBuffer)
      target = swapChain.currentFrameRenderTarget()
      self.assertIs(type(target), QRhiSwapChainRenderTarget)
      self.assertIs(
          target.resourceType(), target.Type.SwapChainRenderTarget)
      self.assertIs(target.swapChain(), swapChain)
      self.assertEqual(self._wide(target.pixelSize()), _WIDE)
      self.assertIs(
          target.renderPassDescriptor(), swapChain.renderPassDescriptor())
      for eye in swapChain.StereoTargetBuffer:
        self.assertIs(swapChain.currentFrameRenderTarget(eye), target)
      cb.beginPass(target, QColor(0, 0, 0), QRhiDepthStencilClearValue())
      cb.endPass()
      self.assertIs(self.rhi.endFrame(swapChain, *flags), success)
      self.assertFalse(self.rhi.isRecordingFrame())
    for name in ('beginFrame', 'endFrame'):
      for wrong in ((), (None,), (self.rhi,), (swapChain, None)):
        with self.assertRaises(DispatchException, msg=name):
          getattr(self.rhi, name)(*wrong)
    self.assertFalse(self.rhi.isRecordingFrame())

  def test_a_plain_target_gives_way(self) -> None:
    """Where the target stands as a plain QRhiRenderTarget already, as a
    function of Qt declaring it so gives it, the swap chain gives one that
    knows 'swapChain()' all the same."""
    from cutienator.QtGui import QRhiRenderTarget
    from cutienator.QtGui import QRhiSwapChainRenderTarget
    swapChain = self._createSwapChain()
    address = swapChain.uglySide.call(
        'ritual_cute_rhi_swap_chain_render_target')
    plain = QRhiRenderTarget._cuteAt(address)
    self.assertIs(type(plain), QRhiRenderTarget)
    target = swapChain.currentFrameRenderTarget()
    self.assertIs(type(target), QRhiSwapChainRenderTarget)
    self.assertIs(target.swapChain(), swapChain)
    self.assertIs(swapChain.currentFrameRenderTarget(), target)

  def test_what_a_frame_gives_holds_the_swap_chain(self) -> None:
    """The command buffer and the target are part of the swap chain in
    C++: each holds its cute object, and that one holds the cute QRhi. The
    QRhi goes with the last of them."""
    from cutienator.QtGui import QRhi
    other = QRhi.create(QRhi.Implementation.Null, None)
    for name in ('currentFrameCommandBuffer', 'currentFrameRenderTarget',
                 'newCompatibleRenderPassDescriptor'):
      gone = []
      self.setUp()
      self.rhi.addCleanupCallback(lambda rhi: gone.append(name))
      swapChain = self._createSwapChain()
      held = getattr(swapChain, name)()
      told = weakref.ref(swapChain)
      del swapChain
      self.rhi = other
      gc.collect()
      self.assertEqual(gone, [], name)
      if name.startswith('current'):
        self.assertIsNotNone(told(), name)
      self.assertTrue(held.rhi().backendName(), name)
      del held
      gc.collect()
      self.assertIsNone(told(), name)
      self.assertEqual(gone, [name])

  def test_a_swap_chain_goes_and_is_made_again(self) -> None:
    """'destroy()' lets go of the pictures, 'createOrResize()' makes them
    again, and after 'deleteLater()' every call is refused. Inside a frame
    it goes as the frame ends."""
    swapChain = self._createSwapChain()
    swapChain.destroy()
    self.assertTrue(swapChain.createOrResize())
    self.assertEqual(self._wide(swapChain.currentPixelSize()), _WIDE)
    other = self._createSwapChain()
    self.rhi.beginFrame(swapChain)
    other.deleteLater()
    self.rhi.endFrame(swapChain)
    for name in ('window', 'createOrResize', 'currentFrameCommandBuffer'):
      with self.assertRaises(RuntimeError, msg=name):
        getattr(other, name)()
    with self.assertRaises(RuntimeError):
      self.rhi.beginFrame(other)
    self.assertFalse(self.rhi.isRecordingFrame())

  def test_the_lines_of_the_docstrings_run(self) -> None:
    """The examples in the docstrings of the swap chain and of the two
    structs, run as they stand there."""
    from cutienator import QtGui
    names = {name: getattr(QtGui, name) for name in (
        'QColor', 'QRhi', 'QRhiDepthStencilClearValue')}
    names.update(rhi=self.rhi, window=QtGui.QWindow())
    counts = []
    for cls in (QtGui.QRhiSwapChain, QtGui.QRhiSwapChainHdrInfo,
                QtGui.QRhiSwapChainProxyData):
      doc = inspect.cleandoc(cls.__doc__).split('What to expect')[0]
      blocks = [block for block in doc.split('\n\n')
                if block.startswith('  ')]
      counts.append(len(blocks))
      for block in blocks:
        exec(compile(textwrap.dedent(block), 'docstring', 'exec'), names)
    self.assertEqual(counts, [2, 1, 1])
    self.assertIs(names['result'], names['QRhi'].FrameOpSuccess)
    self.assertIs(names['swapChain'].window(), names['window'])
    self.assertEqual(names['brightest'], 1000.0)
    self.assertFalse(self.rhi.isRecordingFrame())

  def test_a_pipeline_is_made_for_a_window_and_draws(self) -> None:
    """Qt makes a pipeline of the descriptor the swap chain made, and a
    pass into the window draws with it."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QColor, QRhiBuffer, QRhiShaderStage
    from cutienator.QtGui import QRhiDepthStencilClearValue, QRhiViewport
    from cutienator.QtGui import QRhiShaderResourceBinding, QShader
    from cutienator.QtGui import QRhiVertexInputAttribute
    from cutienator.QtGui import QRhiVertexInputBinding
    from cutienator.QtGui import QRhiVertexInputLayout
    swapChain = self._createSwapChain()
    usage = QRhiBuffer.UsageFlag
    corners = self.rhi.newBuffer(
        QRhiBuffer.Type.Immutable, usage.VertexBuffer, 24)
    numbers = self.rhi.newBuffer(
        QRhiBuffer.Type.Dynamic, usage.UniformBuffer, 64)
    self.assertTrue(corners.create() and numbers.create())
    bindings = self.rhi.newShaderResourceBindings()
    bindings.setBindings([QRhiShaderResourceBinding.uniformBuffer(
        0, QRhiShaderResourceBinding.StageFlag.VertexStage, numbers)])
    self.assertTrue(bindings.create())
    layout = QRhiVertexInputLayout()
    layout.setBindings([QRhiVertexInputBinding(8)])
    layout.setAttributes([QRhiVertexInputAttribute(
        0, 0, QRhiVertexInputAttribute.Format.Float2, 0)])
    stages = QRhiShaderStage.Type
    pipeline = self.rhi.newGraphicsPipeline()
    pipeline.setShaderStages([
        QRhiShaderStage(
            stages.Vertex, QShader.fromSerialized(QByteArray(_VERTEX))),
        QRhiShaderStage(
            stages.Fragment,
            QShader.fromSerialized(QByteArray(_FRAGMENT)))])
    pipeline.setVertexInputLayout(layout)
    pipeline.setShaderResourceBindings(bindings)
    self.assertFalse(pipeline.create())
    pipeline.setRenderPassDescriptor(swapChain.renderPassDescriptor())
    self.assertTrue(pipeline.create())
    self.rhi.beginFrame(swapChain)
    cb = swapChain.currentFrameCommandBuffer()
    cb.beginPass(
        swapChain.currentFrameRenderTarget(), QColor(0, 0, 0),
        QRhiDepthStencilClearValue())
    cb.setGraphicsPipeline(pipeline)
    cb.setViewport(QRhiViewport(0, 0, *_WIDE))
    cb.setShaderResources()
    cb.setVertexInput(0, [(corners, 0)])
    cb.draw(3)
    cb.endPass()
    self.rhi.endFrame(swapChain)
    self.assertFalse(self.rhi.isRecordingFrame())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What a window shows, read back # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_picture_of_a_window_is_read_back(self) -> None:
    """A description without a texture reads the picture being drawn, whole
    or a part of it, also in a batch filled before the frame began."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor, QRhiDepthStencilClearValue
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    swapChain = self._createSwapChain()
    told = []
    whole, part = QRhiReadbackResult(), QRhiReadbackResult()
    whole.completed = lambda: told.append('whole')
    part.completed = lambda: told.append('part')
    batch = self._createReading(whole)
    self.rhi.beginFrame(swapChain)
    cb = swapChain.currentFrameCommandBuffer()
    cb.beginPass(
        swapChain.currentFrameRenderTarget(), QColor(0, 0, 0),
        QRhiDepthStencilClearValue())
    cb.endPass(batch)
    desc = QRhiReadbackDescription()
    desc.setRect(QRect(10, 20, 4, 3))
    batch = self.rhi.nextResourceUpdateBatch()
    batch.readBackTexture(desc, part)
    cb.resourceUpdate(batch)
    self.rhi.endFrame(swapChain)
    self.assertEqual(told, ['whole', 'part'])
    for result, size in ((whole, _WIDE), (part, (4, 3))):
      self.assertIs(result.format, QRhiTexture.Format.RGBA8)
      self.assertEqual(self._wide(result.pixelSize), size)
      self.assertEqual(
          bytes(result.data.data()), bytes(size[0] * size[1] * 4))
    self.assertEqual(self._waiting(), 0)

  def test_no_other_command_buffer_reads_a_window(self) -> None:
    """Qt would end the program: a command buffer without a window, and
    that of a swap chain outside a frame, refuse a batch that reads a
    window back, in each function that takes a batch. The batch is the
    program's then, and 'release()' lets go of the result."""
    from cutienator.QtGui import QColor, QRhiDepthStencilClearValue
    from cutienator.QtGui import QRhiReadbackResult
    swapChain = self._createSwapChain()
    batch = self._createReading(QRhiReadbackResult())
    with self.assertRaises(ValueError) as raised:
      swapChain.currentFrameCommandBuffer().resourceUpdate(batch)
    self.assertIn('currentFrameCommandBuffer', str(raised.exception))
    target = swapChain.currentFrameRenderTarget()
    _, cb = self.rhi.beginOffscreenFrame()
    for name in ('resourceUpdate', 'endPass', 'beginComputePass',
                 'endComputePass'):
      with self.assertRaises(ValueError, msg=name):
        getattr(cb, name)(batch)
    with self.assertRaises(ValueError):
      cb.beginPass(
          target, QColor(0, 0, 0), QRhiDepthStencilClearValue(), batch)
    self.assertEqual(self._waiting(), 1)
    batch.release()
    self.assertEqual(self._waiting(), 0)
    self.rhi.endOffscreenFrame()

  def test_a_batch_of_qt_reads_no_window(self) -> None:
    """A batch Qt hands to a function of the program is run by Qt, past
    every check of a command buffer: it refuses to read a window back, and
    to take over a batch that does."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    from cutienator.QtGui import QRhiResourceUpdateBatch
    own = self.rhi.nextResourceUpdateBatch()
    given = QRhiResourceUpdateBatch._cuteAnew(own.uglySide.getAddress())
    with self.assertRaises(ValueError) as raised:
      given.readBackTexture(QRhiReadbackDescription(), QRhiReadbackResult())
    self.assertIn('nextResourceUpdateBatch', str(raised.exception))
    self.assertEqual(self._waiting(), 0)
    reading = self._createReading(QRhiReadbackResult())
    with self.assertRaises(ValueError):
      given.merge(reading)
    self.assertEqual(self._waiting(), 1)
    reading.release()
    given.release()
    self.assertEqual(self._waiting(), 0)

  def test_a_batch_used_again_is_taken(self) -> None:
    """What a batch read before its 'release()' or its run counts no more
    once Qt hands it out again; a batch merged into another takes the
    refusal along."""
    from cutienator.QtGui import QRhiReadbackResult
    swapChain = self._createSwapChain()
    batch = self._createReading(QRhiReadbackResult())
    other = self.rhi.nextResourceUpdateBatch()
    other.merge(batch)
    _, cb = self.rhi.beginOffscreenFrame()
    with self.assertRaises(ValueError):
      cb.resourceUpdate(other)
    batch.release()
    other.release()
    self.assertEqual(self._waiting(), 0)
    cb.resourceUpdate(self.rhi.nextResourceUpdateBatch())
    self.rhi.endOffscreenFrame()
    self.rhi.beginFrame(swapChain)
    held = [swapChain.currentFrameCommandBuffer()]
    held[0].resourceUpdate(self._createReading(QRhiReadbackResult()))
    self.rhi.endFrame(swapChain)
    _, cb = self.rhi.beginOffscreenFrame()
    held.extend(self.rhi.nextResourceUpdateBatch() for _ in range(4))
    for one in held[1:]:
      cb.resourceUpdate(one)
    self.rhi.endOffscreenFrame()
    self.assertEqual(self._waiting(), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A window of Qt Quick # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_window_of_qt_quick_has_a_swap_chain(self) -> None:
    """A window that is shown gives the swap chain Qt Quick draws it with,
    and none before. Inside its frame a program reads the picture back
    through the command buffer of that swap chain."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult, QRhiSwapChain
    from cutienator.QtGui import QRhiSwapChainRenderTarget
    from cutienator.QtQuick import QQuickWindow
    window = QQuickWindow()
    window.resize(64, 48)
    self.assertIsNone(window.swapChain())
    seen: List[Any] = []
    result = QRhiReadbackResult()

    def drawn() -> None:
      """Looks at the swap chain within the first frame, and reads."""
      if seen:
        return
      swapChain, rhi = window.swapChain(), window.rhi()
      seen.extend((swapChain, rhi, rhi.isRecordingFrame(),
                   swapChain.currentFrameRenderTarget()))
      batch = rhi.nextResourceUpdateBatch()
      batch.readBackTexture(QRhiReadbackDescription(), result)
      swapChain.currentFrameCommandBuffer().resourceUpdate(batch)

    window.afterRendering.connect(drawn, Qt.ConnectionType.DirectConnection)
    window.show()
    end = time.monotonic() + 20
    while not seen and time.monotonic() < end:
      self.app.processEvents()
    self.assertEqual(len(seen), 4)
    swapChain, rhi, recording, target = seen
    self.assertIs(type(swapChain), QRhiSwapChain)
    self.assertIs(window.swapChain(), swapChain)
    self.assertIs(swapChain.window(), window)
    self.assertIs(swapChain.rhi(), rhi)
    self.assertTrue(recording)
    self.assertIs(type(target), QRhiSwapChainRenderTarget)
    flag = QRhiSwapChain.Flag.UsedAsTransferSource
    self.assertIn(flag, swapChain.flags())
    self.assertEqual(self._wide(result.pixelSize), _WIDE)
    window.close()

  def test_a_window_drawn_by_the_program_has_none(self) -> None:
    """With a QQuickRenderControl the frames have no window, so there is no
    swap chain, and the command buffer reads none back."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    from cutienator.QtQuick import QQuickRenderControl, QQuickWindow
    control = QQuickRenderControl()
    window = QQuickWindow(control)
    self.assertTrue(control.initialize())
    control.polishItems()
    control.beginFrame()
    self.assertIsNone(window.swapChain())
    batch = window.rhi().nextResourceUpdateBatch()
    batch.readBackTexture(QRhiReadbackDescription(), QRhiReadbackResult())
    with self.assertRaises(ValueError):
      control.commandBuffer().resourceUpdate(batch)
    batch.release()
    control.sync()
    control.render()
    control.endFrame()
    self.assertIsNone(window.swapChain())
