"""
TestVulkanInAWindow has a program draw a window by Vulkan: its renderer
fills each picture with one color, the window gives a copy of what it shows,
and says what it draws with. By hand: Charon leaves what works on the
graphics card to it. Without Vulkan, or without a screen, all is skipped.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import Any, List

from cutienator.QtCore import QSize, QVersionNumber
from cutienator.QtGui import QColor, QGuiApplication, QImage, QMatrix4x4
from cutienator.QtGui import QVector3D, QVulkanInstance, QVulkanWindow
from cutienator.QtGui import QVulkanWindowRenderer

from tests.kept_test import KeptTest


class Pass(ctypes.Structure):
  """Vulkan's VkRenderPassBeginInfo."""

  _fields_ = [
      ('kind', ctypes.c_uint32), ('next', ctypes.c_void_p),
      ('render', ctypes.c_uint64), ('frame', ctypes.c_uint64),
      ('area', ctypes.c_uint32 * 4), ('count', ctypes.c_uint32),
      ('values', ctypes.c_void_p)]


class Message(ctypes.Structure):
  """Vulkan's VkDebugUtilsMessengerCallbackDataEXT."""

  _fields_ = [
      ('kind', ctypes.c_uint32), ('next', ctypes.c_void_p),
      ('flags', ctypes.c_uint32), ('name', ctypes.c_char_p),
      ('number', ctypes.c_int32), ('text', ctypes.c_char_p),
      ('rest', ctypes.c_uint64 * 6)]


class Filling(QVulkanWindowRenderer):
  """Fills the window, and notes what it is told."""

  def __init__(self, window: Filled) -> None:
    """It has the window."""
    super().__init__()
    self.window, self.taken = window, []  # type: Any

  def preInitResources(self) -> None:
    """Hands it on."""
    self.taken.append('preInitResources')
    super().preInitResources()

  def initResources(self) -> None:
    """Hands it on."""
    self.taken.append('initResources')
    super().initResources()

  def initSwapChainResources(self) -> None:
    """Hands it on."""
    self.taken.append('initSwapChainResources')
    super().initSwapChainResources()

  def releaseSwapChainResources(self) -> None:
    """Hands it on."""
    self.taken.append('releaseSwapChainResources')
    super().releaseSwapChainResources()

  def releaseResources(self) -> None:
    """Hands it on."""
    self.taken.append('releaseResources')
    super().releaseResources()

  def physicalDeviceLost(self) -> None:
    """Hands it on."""
    self.taken.append('physicalDeviceLost')
    super().physicalDeviceLost()

  def logicalDeviceLost(self) -> None:
    """Hands it on."""
    self.taken.append('logicalDeviceLost')
    super().logicalDeviceLost()

  def startNextFrame(self) -> None:
    """Fills one picture with the color of the window."""
    self.taken.append('startNextFrame')
    one, size = self.window, self.window.swapChainImageSize()
    one.frames.append((one.currentFrame(), one.currentSwapChainImageIndex()))
    color = one.color
    values = (ctypes.c_float * 12)(
        color.redF(), color.greenF(), color.blueF(), 1.0, 1.0, *([0.0] * 7))
    begin = Pass(
        43, None, one.defaultRenderPass(), one.currentFramebuffer(),
        (0, 0, size.width(), size.height()),
        3 if one.sampleCountFlagBits() > 1 else 2, ctypes.addressof(values))
    if one.sampleCountFlagBits() > 1:
      #  The third is what the dots with several samples are cleared to.
      values[8:12] = values[0:4]
    table = one.vulkanInstance().deviceFunctions(one.device())
    table.vkCmdBeginRenderPass(one.currentCommandBuffer(), begin, 0)
    table.vkCmdEndRenderPass(one.currentCommandBuffer())
    one.frameReady()


class Filled(QVulkanWindow):
  """A window in one color, which hands on what Qt asks."""

  def __init__(self) -> None:
    """Red at first."""
    super().__init__()
    self.color, self.taken = QColor(255, 0, 0), []  # type: Any
    self.frames, self.renderer = [], None  # type: Any

  def createRenderer(self) -> QVulkanWindowRenderer:
    """Makes its own, where Qt has none."""
    self.taken.append(('createRenderer', super().createRenderer()))
    self.renderer = Filling(self)
    return self.renderer

  def exposeEvent(self, event: Any) -> None:
    """Hands it on."""
    self.taken.append('exposeEvent')
    super().exposeEvent(event)

  def resizeEvent(self, event: Any) -> None:
    """Hands it on."""
    self.taken.append('resizeEvent')
    super().resizeEvent(event)

  def event(self, event: Any) -> bool:
    """Hands it on."""
    self.taken.append(event.type())
    return super().event(event)


class TestVulkanInAWindow(KeptTest):
  """QVulkanInstance, QVulkanWindow and QVulkanWindowRenderer."""

  @classmethod
  def setUpClass(cls) -> None:
    """Windows need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def instance(self) -> QVulkanInstance:
    """Gives a Vulkan that works."""
    if QGuiApplication.platformName() == 'offscreen':
      self.skipTest('there is no Vulkan without a screen')
    one = QVulkanInstance()
    if not one.create():
      self.skipTest('this machine has no Vulkan')
    return one

  def shown(self, *changes: Any) -> Filled:
    """Gives a window that has drawn itself, after what was to be changed
    before."""
    self.vulkan, one = self.instance(), Filled()
    one.setVulkanInstance(self.vulkan)
    if not one.availablePhysicalDevices():
      self.skipTest('this machine has nothing that draws by Vulkan')
    for change in changes:
      change(one)
    one.resize(90, 60)
    one.show()
    self.addCleanup(self.gone, one)
    self.until(lambda: one.renderer and 'startNextFrame' in (
        one.renderer.taken))
    return one

  def copied(self, one: Filled) -> QImage:
    """Gives a copy of what the window shows. Qt puts the parts of a color
    into the order of the image for one format of Vulkan alone: that of 44,
    and not for its sister of 50, which has blue first as well."""
    image = one.grab()
    self.assertEqual(image.format(), QImage.Format.Format_RGBA8888)
    self.assertEqual(image.size(), one.swapChainImageSize())
    return image.rgbSwapped() if one.colorFormat() == 50 else image

  def gone(self, one: Filled) -> None:
    """Has the window let go of all it drew with."""
    one.hide()
    one.destroy()

  def test_drawn(self) -> None:
    """The window shows the color, and the next one after it."""
    one = self.shown()
    self.assertTrue(one.isValid())
    self.assertIn(('createRenderer', None), one.taken)
    self.assertIn('exposeEvent', one.taken)
    self.assertIn('resizeEvent', one.taken)
    self.assertEqual(one.renderer.taken[:4], [
        'preInitResources', 'initResources', 'initSwapChainResources',
        'startNextFrame'])
    if not one.supportsGrab():
      self.skipTest('this Vulkan gives no copy of what it shows')
    for color in (QColor(255, 0, 0), QColor(0, 0, 255)):
      one.color = color
      image = self.copied(one)
      self.assertEqual(image.pixelColor(5, 5), color)
      self.assertEqual(
          image.pixelColor(image.width() - 1, image.height() - 1), color)

  def test_let_go(self) -> None:
    """A window that is hidden has its renderer let go of what it made for
    it, first the pictures, then the rest."""
    one = self.shown()
    renderer = one.renderer
    del renderer.taken[:]
    self.gone(one)
    self.until(lambda: 'releaseResources' in renderer.taken)
    self.assertEqual(
        [name for name in renderer.taken if name.startswith('release')],
        ['releaseSwapChainResources', 'releaseResources'])
    self.assertFalse(one.isValid())
    #  No card is lost here: what Qt's own says to that is nothing.
    self.assertIsNone(renderer.physicalDeviceLost())
    self.assertIsNone(renderer.logicalDeviceLost())

  def test_drawn_with(self) -> None:
    """What the window says of the card, checked with Vulkan itself."""
    one = self.shown(lambda window: window.setPhysicalDeviceIndex(0))
    given = ctypes.string_at(one.physicalDeviceProperties(), 276)
    self.assertEqual(given, bytes(one.availablePhysicalDevices()[0])[:276])
    self.assertNotEqual(given[20:].split(b'\0')[0], b'')
    room = (ctypes.c_uint32 * 130)()
    asked = self.vulkan.functions()
    asked.vkGetPhysicalDeviceMemoryProperties(one.physicalDevice(), room)
    kinds = [room[1 + 2 * at] for at in range(room[0])]
    self.assertTrue(kinds[one.deviceLocalMemoryIndex()] & 1)
    self.assertTrue(kinds[one.hostVisibleMemoryIndex()] & 2)
    count = (ctypes.c_uint32 * 1)(8)
    queues = (ctypes.c_uint32 * (6 * 8))()
    asked.vkGetPhysicalDeviceQueueFamilyProperties(
        one.physicalDevice(), count, queues)
    family = one.graphicsQueueFamilyIndex()
    self.assertLess(family, count[0])
    self.assertTrue(queues[6 * family] & 1)
    self.assertTrue(
        self.vulkan.supportsPresent(one.physicalDevice(), family, one))
    self.assertEqual(one.swapChainImageSize(), QSize(
        round(one.width() * one.devicePixelRatio()),
        round(one.height() * one.devicePixelRatio())))
    self.assertGreaterEqual(one.swapChainImageCount(), 2)
    self.assertGreaterEqual(one.concurrentFrameCount(), 1)
    one.grab()
    for frame, image in one.frames:
      self.assertIn(frame, range(one.concurrentFrameCount()))
      self.assertIn(image, range(one.swapChainImageCount()))

  def test_more_functions(self) -> None:
    """A device has the functions of an extension that the window asked
    for, and no others; an extension nobody has is left out."""
    word, found = b'VK_KHR_push_descriptor', []

    def change(window: Filled) -> None:
      """Asks for one there is, and one there is not."""
      names = [bytes(each.name) for each in (
          window.supportedDeviceExtensions())]
      if word not in names:
        self.skipTest('this Vulkan has other extensions')
      window.setDeviceExtensions([word, b'VK_NO_such_extension'])

    for changes in ((change,), ()):
      one = self.shown(*changes)
      ask = ctypes.CFUNCTYPE(
          ctypes.c_void_p, ctypes.c_void_p, ctypes.c_char_p)(
              self.vulkan.getInstanceProcAddr('vkGetDeviceProcAddr'))
      self.assertTrue(ask(one.device(), b'vkCmdBeginRenderPass'))
      found.append(bool(ask(one.device(), b'vkCmdPushDescriptorSetKHR')))
      self.gone(one)
    self.assertEqual(found, [True, False])

  def test_samples(self) -> None:
    """Each dot made of several, where the card can do that."""
    counts = []

    def change(window: Filled) -> None:
      """Takes the most there are, up to four."""
      counts.extend(window.supportedSampleCounts())
      window.setSampleCount([each for each in counts if each <= 4][-1])

    one = self.shown(change)
    self.assertEqual(counts[0], 1)
    self.assertEqual(counts, sorted(counts))
    most = [each for each in counts if each <= 4][-1]
    self.assertEqual(one.sampleCountFlagBits(), most)
    if one.supportsGrab():
      self.assertEqual(self.copied(one).pixelColor(4, 4), QColor(255, 0, 0))

  def test_settings(self) -> None:
    """What is asked of Vulkan before there is one."""
    one, flag = QVulkanInstance(), QVulkanInstance.Flag
    self.assertFalse(one.flags() & flag.NoDebugOutputRedirect)
    one.setFlags(QVulkanInstance.Flags(flag.NoDebugOutputRedirect))
    self.assertTrue(one.flags() & flag.NoDebugOutputRedirect)
    one.setApiVersion(QVersionNumber(1, 1))
    self.assertEqual(one.apiVersion(), QVersionNumber(1, 1))
    one.setLayers([b'VK_LAYER_no_such', b'VK_LAYER_nor_this'])
    self.assertEqual([bytes(each) for each in one.layers()],
                     [b'VK_LAYER_no_such', b'VK_LAYER_nor_this'])
    self.instance()
    self.assertGreaterEqual(
        one.supportedApiVersion(), QVersionNumber(1, 0))
    self.assertTrue(one.create())
    #  A layer that is not there is left out, and named no longer.
    self.assertEqual([*one.layers()], [])
    self.assertEqual(one.apiVersion(), QVersionNumber(1, 1))

  def test_places(self) -> None:
    """The way of OpenGL to count upwards, turned into that of Vulkan."""
    one = QVulkanWindow().clipCorrectionMatrix()
    self.assertEqual(one, QMatrix4x4(
        1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 0.0,
        0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 0.0, 1.0))
    self.assertEqual(
        one.map(QVector3D(1.0, 1.0, -1.0)), QVector3D(1.0, -1.0, 0.0))

  def test_messages(self) -> None:
    """A function of C is asked about each message of Vulkan, until it is
    taken away."""
    one, heard = self.instance(), []  # type: Any
    where = one.getInstanceProcAddr('vkSubmitDebugUtilsMessageEXT')
    if not where:
      self.skipTest('this Vulkan says nothing')

    def take(flags: int, kind: int, thing: int, place: int, code: int,
             prefix: bytes, text: bytes) -> bool:
      """Keeps the message from being written."""
      heard.append((code, text))
      return True

    size = ctypes.c_uint64
    call = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_uint32, ctypes.c_int, size, size,
        ctypes.c_int32, ctypes.c_char_p, ctypes.c_char_p)(take)
    other = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_uint32, ctypes.c_int, size, size,
        ctypes.c_int32, ctypes.c_char_p, ctypes.c_char_p)(
            lambda *args: True)
    first, second = (ctypes.cast(each, ctypes.c_void_p).value
                     for each in (call, other))
    send = ctypes.CFUNCTYPE(
        None, ctypes.c_void_p, ctypes.c_int, ctypes.c_uint32,
        ctypes.c_void_p)(where)
    message = Message(kind=1000128003, name=b'ident', number=42,
                      text=b'needle')

    def say() -> List[Any]:
      """Has Vulkan say it, and gives what was heard."""
      del heard[:]
      send(one.vkInstance(), 0x100, 1, ctypes.addressof(message))
      return [*heard]

    one.installDebugOutputFilter(first)
    self.assertEqual(say(), [(42, b'needle')])
    #  The second keeps the message from being written on the screen.
    one.installDebugOutputFilter(second)
    one.removeDebugOutputFilter(first)
    self.assertEqual(say(), [])
    one.removeDebugOutputFilter(second)
