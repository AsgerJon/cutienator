"""
TestVulkanWindow has a program draw by Vulkan in a QVulkanWindow: a renderer
of its own that Qt calls for each frame, what Qt chose of the graphics card,
and the picture that comes out. By hand, as it needs a screen and a driver
of Vulkan; it is skipped where there is none.

Where there is a driver, named by VK_ICD_FILENAMES, and nothing that finds
it, Qt is told of a small file of C++ that asks the driver, made here. That
one can also say that the graphics card is lost, which none does by itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from typing import Any, List, Optional

from cutienator.QtCore import QByteArray, QEvent, QSize, QVersionNumber
from cutienator.QtCore import qInstallMessageHandler
from cutienator.QtGui import QColor, QExposeEvent, QGuiApplication, QImage
from cutienator.QtGui import QResizeEvent, QVulkanInstance, QVulkanWindow
from cutienator.QtGui import QVulkanWindowRenderer

from tests.kept_test import KeptTest

U32, U64 = ctypes.c_uint32, ctypes.c_uint64
#  What finds the functions of Vulkan for Qt in the one driver there is. Told
#  to 'lose' the card it answers VK_ERROR_DEVICE_LOST, -4: with 1 where a
#  device is made, with 2 where the next picture is asked for.
FINDER = r"""
#include <cstring>
#include <dlfcn.h>
typedef void (*Any)();
typedef Any (*Find)(void *, const char *);
typedef unsigned long long Thing;
typedef int (*Create)(void *, const void *, const void *, void **);
typedef int (*Next)(void *, Thing, Thing, Thing, Thing, unsigned int *);
static int losing = 0;
static Create create = nullptr;
static Next next = nullptr;
static Find ofDevice = nullptr;
extern "C" void lose(int what) { losing = what; }
static int noLayers(unsigned int *count, void *) { *count = 0; return 0; }
static int created(void *card, const void *info, const void *how,
                   void **made) {
  return losing == 1 ? -4 : create(card, info, how, made);
}
static int nextOne(void *device, Thing chain, Thing time, Thing one,
                   Thing other, unsigned int *index) {
  return losing == 2 ? -4 : next(device, chain, time, one, other, index);
}
static Any foundOf(void *device, const char *name) {
  Any found = ofDevice(device, name);
  if (!found || std::strcmp(name, "vkAcquireNextImageKHR")) return found;
  next = (Next) found;
  return (Any) nextOne;
}
extern "C" Any vkGetInstanceProcAddr(void *instance, const char *name) {
  static Find find = nullptr;
  if (!find) {
    void *driver = dlopen(DRIVER, RTLD_NOW);
    if (!driver) return nullptr;
    unsigned int version = 5;
    if (void *agree = dlsym(
            driver, "vk_icdNegotiateLoaderICDInterfaceVersion"))
      ((int (*)(unsigned int *)) agree)(&version);
    find = (Find) dlsym(driver, "vk_icdGetInstanceProcAddr");
    if (!find) return nullptr;
  }
  if (!std::strcmp(name, "vkEnumerateInstanceLayerProperties"))
    return (Any) noLayers;
  if (!std::strcmp(name, "vkGetInstanceProcAddr"))
    return (Any) vkGetInstanceProcAddr;
  Any found = find(instance, name);
  if (found && !std::strcmp(name, "vkCreateDevice")) {
    create = (Create) found;
    return (Any) created;
  }
  if (found && !std::strcmp(name, "vkGetDeviceProcAddr")) {
    ofDevice = (Find) found;
    return (Any) foundOf;
  }
  return found;
}
"""
CardOf = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p, ctypes.c_char_p)


class Pass(ctypes.Structure):
  """Vulkan's VkRenderPassBeginInfo."""

  _fields_ = [
      ('sort', U32), ('more', ctypes.c_void_p), ('renderPass', U64),
      ('frame', U64), ('place', ctypes.c_int32 * 2), ('size', U32 * 2),
      ('count', U32), ('colours', ctypes.POINTER(ctypes.c_float))]


class Memory(ctypes.Structure):
  """Vulkan's VkPhysicalDeviceMemoryProperties: of each sort of memory what
  it can do and which heap it is of, and the heaps."""

  _fields_ = [('count', U32), ('sorts', (U32 * 2) * 32), ('heaps', U32),
              ('heap', (U64 * 2) * 16)]


class Family(ctypes.Structure):
  """Vulkan's VkQueueFamilyProperties."""

  _fields_ = [('flags', U32), ('count', U32), ('bits', U32),
              ('least', U32 * 3)]


class Renderer(QVulkanWindowRenderer):
  """Paints all of the window in one colour, and notes what Qt calls."""

  def __init__(self, window: QVulkanWindow) -> None:
    """Notes the window."""
    super().__init__()
    self.window, self.noted, self.frames = window, [], []

  def preInitResources(self) -> None:
    """Is called before there is a device."""
    self.noted.append(('preInitResources', bool(self.window.device())))
    super().preInitResources()

  def initResources(self) -> None:
    """Is called once there is a device."""
    self.noted.append(('initResources', bool(self.window.device())))
    super().initResources()

  def initSwapChainResources(self) -> None:
    """Is called for each size of the window."""
    self.noted.append(
        ('initSwapChainResources', self.window.swapChainImageSize()))
    super().initSwapChainResources()

  def releaseSwapChainResources(self) -> None:
    """Is called as the size goes."""
    self.noted.append(('releaseSwapChainResources', True))
    super().releaseSwapChainResources()

  def releaseResources(self) -> None:
    """Is called as the device goes."""
    self.noted.append(('releaseResources', bool(self.window.device())))
    super().releaseResources()

  def physicalDeviceLost(self) -> None:
    """Is called where the graphics card is gone."""
    self.noted.append(('physicalDeviceLost', True))
    super().physicalDeviceLost()

  def logicalDeviceLost(self) -> None:
    """Is called where the device does no more."""
    self.noted.append(('logicalDeviceLost', True))
    super().logicalDeviceLost()

  def startNextFrame(self) -> None:
    """Draws one frame: one pass that fills the window."""
    one = self.window
    self.frames.append(
        (one.currentFrame(), one.currentSwapChainImageIndex()))
    size = one.swapChainImageSize()
    #  The colour, the depth, and the colour of the several samples.
    held = (0.0, 0.2, 0.4, 1.0)
    colours = (ctypes.c_float * 12)(*held, 1.0, 0.0, 0.0, 0.0, *held)
    count = 3 if one.sampleCountFlagBits() > 1 else 2
    given = Pass(43, None, one.defaultRenderPass(), one.currentFramebuffer(),
                 (0, 0), (size.width(), size.height()), count, colours)
    work = one.vulkanInstance().deviceFunctions(one.device())
    work.vkCmdBeginRenderPass(one.currentCommandBuffer(), given, 0)
    work.vkCmdEndRenderPass(one.currentCommandBuffer())
    one.frameReady()


class Window(QVulkanWindow):
  """Makes a renderer, and notes the events it hands on."""

  def __init__(self, instance: QVulkanInstance) -> None:
    """Has no renderer yet."""
    super().__init__()
    self.renderer, self.base, self.noted = None, [], []
    self.setVulkanInstance(instance)

  def createRenderer(self) -> Optional[QVulkanWindowRenderer]:
    """Gives one of the program: Qt has none of its own."""
    self.base.append(super().createRenderer())
    self.renderer = Renderer(self)
    return self.renderer

  def exposeEvent(self, event: QExposeEvent) -> None:
    """Notes it."""
    self.noted.append(('exposeEvent', self.isExposed()))
    super().exposeEvent(event)

  def resizeEvent(self, event: Optional[QResizeEvent]) -> None:
    """Notes it."""
    self.noted.append(('resizeEvent', event.size()))
    super().resizeEvent(event)

  def event(self, event: QEvent) -> bool:
    """Notes it."""
    self.noted.append(('event', event.type()))
    return super().event(event)


class TestVulkanWindow(KeptTest):
  """A window that is drawn by Vulkan, and what stands behind it."""

  @classmethod
  def setUpClass(cls) -> None:
    """Looks whether there is a driver, and a card that can show."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    cls.instance, cls.folder = QVulkanInstance(), None
    if not cls.instance.create():
      cls.find()
      cls.instance = QVulkanInstance()
      if not cls.instance.create():
        cls.tearDownClass()
        raise unittest.SkipTest('there is no Vulkan here')
    window = QVulkanWindow()
    window.setVulkanInstance(cls.instance)
    count = len(window.availablePhysicalDevices())
    window.show()
    end = [100]
    while end[0] and not window.isExposed():
      cls.app.processEvents()
      end[0] -= 1
    isThere = count and QVulkanInstance.surfaceForWindow(window)
    window.destroy()
    if not isThere:
      cls.tearDownClass()
      raise unittest.SkipTest('no window can be drawn by Vulkan here')

  @classmethod
  def find(cls) -> None:
    """Tells Qt of what finds the driver the system names, where nothing else
    does and a compiler is here."""
    named = os.environ.get('VK_ICD_FILENAMES', '').split(os.pathsep)[0]
    compiler = shutil.which('clang++') or shutil.which('g++')
    if not os.path.isfile(named) or compiler is None:
      return
    with open(named, encoding='utf-8') as file:
      driver = json.load(file)['ICD']['library_path']
    if os.path.dirname(driver):
      driver = os.path.normpath(os.path.join(os.path.dirname(named), driver))
    cls.folder = tempfile.TemporaryDirectory(prefix='cutie_finder_')
    text = os.path.join(cls.folder.name, 'finder.cpp')
    library = os.path.join(cls.folder.name, 'libfinder.so')
    with open(text, 'w', encoding='utf-8') as file:
      file.write(FINDER)
    ran = subprocess.run(
        [compiler, '-std=c++17', '-shared', '-fPIC', '-w',
         '-DDRIVER="%s"' % driver, text, '-o', library, '-ldl'],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if ran.returncode:
      raise AssertionError(ran.stdout.decode('utf-8', 'replace'))
    os.environ['QT_VULKAN_LIB'] = library

  @classmethod
  def tearDownClass(cls) -> None:
    """Lets the instance go, and what found the driver."""
    cls.instance.destroy()
    if cls.folder is not None:
      os.environ.pop('QT_VULKAN_LIB', None)
      cls.folder.cleanup()
    super().tearDownClass()

  def shown(self) -> Window:
    """Gives a window that has drawn a frame."""
    one = Window(self.instance)
    self.addCleanup(self.leave, one)
    one.resize(QSize(90, 60))
    #  Dots whose parts are plain, blue or red first: else the driver may
    #  choose ones that are brighter than what is drawn.
    one.setPreferredColorFormats([44, 37])
    return one

  def show(self, one: Window) -> None:
    """Shows a window, and waits for its first frame."""
    one.show()
    self.until(lambda: one.renderer and one.renderer.frames)
    self.until(one.isValid)

  @staticmethod
  def leave(one: Window) -> None:
    """Lets a window go, and what it has of the driver before it."""
    one.destroy()

  def cards(self) -> List[int]:
    """Gives the graphics cards, as Vulkan counts them."""
    asked = self.instance.functions().vkEnumeratePhysicalDevices
    count = U32()
    self.assertEqual(asked(self.instance.vkInstance(), count, None), 0)
    cards = (ctypes.c_void_p * count.value)()
    self.assertEqual(asked(self.instance.vkInstance(), count, cards), 0)
    return [*cards]

  def test_a_renderer_of_a_program(self) -> None:
    """Has Qt call the renderer, in its order, and looks at the picture."""
    one = self.shown()
    self.assertFalse(one.isValid())
    self.assertTrue(one.grab().isNull())
    self.show(one)
    self.assertEqual(one.base, [None])
    size = one.swapChainImageSize()
    ratio = one.devicePixelRatio()
    self.assertEqual(size, QSize(
        int(one.width() * ratio), int(one.height() * ratio)))
    noted = one.renderer.noted
    self.assertEqual(noted[:3], [
        ('preInitResources', False), ('initResources', True),
        ('initSwapChainResources', noted[2][1])])
    self.assertIn(('exposeEvent', True), one.noted)
    self.assertIn(('resizeEvent', one.size()), one.noted)
    self.assertIn(('event', QEvent.Type.Expose), one.noted)
    #  Qt takes one frame after the other, so many at once and no more.
    count = one.concurrentFrameCount()
    self.assertGreaterEqual(count, 1)
    before = len(one.renderer.frames)
    self.assertTrue(one.supportsGrab())
    grabbed = []
    one.frameGrabbed.connect(grabbed.append)
    pictures = [one.grab() for _ in range(3)]
    self.assertEqual(len(one.renderer.frames), before + 3)
    self.assertEqual([each.size() for each in grabbed], [size] * 3)
    for picture in pictures:
      self.assertIsInstance(picture, QImage)
      self.assertEqual(picture.size(), size)
      self.assertEqual(
          [picture.pixelColor(*place) for place in (
              (0, 0), (size.width() - 1, size.height() - 1))],
          [QColor(0, 51, 102)] * 2)
    #  A frame that is grabbed is not shown, and the next one is drawn in its
    #  place; of those that are shown each has the next place.
    numbers = [frame for frame, _ in one.renderer.frames[before:]]
    self.assertEqual({*numbers}, {numbers[0]})
    before = len(one.renderer.frames)
    one.requestUpdate()
    self.until(lambda: len(one.renderer.frames) > before)
    one.requestUpdate()
    self.until(lambda: len(one.renderer.frames) > before + 1)
    numbers = [frame for frame, _ in one.renderer.frames[before:]]
    self.assertEqual(numbers[:2], [numbers[0], (numbers[0] + 1) % count])
    images = one.swapChainImageCount()
    self.assertGreaterEqual(images, 2)
    self.assertLess(max(at for _, at in one.renderer.frames), images)
    #  A new size, for which all that hangs on it is made anew.
    del noted[:]
    one.resize(QSize(120, 80))
    self.until(lambda: one.swapChainImageSize() != size)
    self.assertEqual([name for name, _ in noted[:2]], [
        'releaseSwapChainResources', 'initSwapChainResources'])
    self.assertEqual(noted[-1][1], one.swapChainImageSize())
    del noted[:]
    renderer = one.renderer
    one.destroy()
    self.assertEqual(noted, [('releaseSwapChainResources', True),
                             ('releaseResources', True)])
    self.assertFalse(one.isValid())
    del renderer

  def test_a_card_that_is_lost(self) -> None:
    """Has the driver say that the card is lost, before there is a device
    and with one: the renderer is told, and draws again once it is back."""
    if self.folder is None:
      self.skipTest('the driver here loses no card')
    library = ctypes.CDLL(os.environ['QT_VULKAN_LIB'])
    self.addCleanup(library.lose, 0)
    one = self.shown()
    library.lose(1)
    one.show()
    self.until(lambda: one.renderer and len(one.renderer.noted) > 1)
    noted = one.renderer.noted
    #  It tries again as the window is told that it is seen, and is once more
    #  told so.
    lost = [('preInitResources', False), ('physicalDeviceLost', True)]
    self.assertEqual(noted, lost * (len(noted) // 2))
    self.assertFalse(one.isValid())
    self.assertEqual(one.renderer.frames, [])
    library.lose(0)
    #  Else Qt tries again after two seconds.
    self.until(lambda: one.renderer.frames)
    self.assertEqual([name for name, _ in noted[-3:]], [
        'preInitResources', 'initResources', 'initSwapChainResources'])
    del noted[:]
    library.lose(2)
    one.requestUpdate()
    self.until(lambda: noted)
    library.lose(0)
    count = len(one.renderer.frames)
    self.until(lambda: len(one.renderer.frames) > count)
    self.assertEqual([name for name, _ in noted[:6]], [
        'logicalDeviceLost', 'releaseSwapChainResources', 'releaseResources',
        'preInitResources', 'initResources', 'initSwapChainResources'])
    self.assertEqual(len(one.base), 1)
    self.assertEqual(one.grab().pixelColor(5, 5), QColor(0, 51, 102))

  def test_what_qt_chose(self) -> None:
    """Compares what Qt chose of the card with what Vulkan says of it."""
    one = self.shown()
    self.assertIsNone(one.physicalDeviceProperties())
    self.show(one)
    card, functions = one.physicalDevice(), self.instance.functions()
    self.assertIn(card, self.cards())
    about = bytes(one.availablePhysicalDevices()[self.cards().index(card)])
    #  From None ctypes would read what its memory held before.
    place = one.physicalDeviceProperties()
    self.assertIsInstance(place, int)
    self.assertGreater(len(about), 0)
    self.assertEqual(ctypes.string_at(place, len(about)), about)
    count = U32()
    functions.vkGetPhysicalDeviceQueueFamilyProperties(card, count, None)
    families = (Family * count.value)()
    functions.vkGetPhysicalDeviceQueueFamilyProperties(card, count, families)
    family = one.graphicsQueueFamilyIndex()
    self.assertLess(family, count.value)
    self.assertEqual(families[family].flags & 1, 1)
    self.assertTrue(self.instance.supportsPresent(card, family, one))
    self.assertFalse(QVulkanInstance().supportsPresent(card, family, one))
    memory = Memory()
    functions.vkGetPhysicalDeviceMemoryProperties(card, memory)
    #  Memory of the card itself, and memory a program can write to.
    self.assertEqual(memory.sorts[one.deviceLocalMemoryIndex()][0] & 1, 1)
    self.assertEqual(memory.sorts[one.hostVisibleMemoryIndex()][0] & 6, 6)
    self.assertIs(self.instance.deviceFunctions(one.device()),
                  self.instance.deviceFunctions(one.device()))

  def told(self, call: Any, *args: Any) -> List[str]:
    """Calls a function, and gives what Qt warns of."""
    said = []
    before = qInstallMessageHandler(
        lambda kind, context, text: said.append(text))
    try:
      call(*args)
    finally:
      qInstallMessageHandler(before)
    return said

  def test_chosen_before(self) -> None:
    """Chooses the card, how many samples there are of a dot, and what more
    of Vulkan is wanted; once it is shown it is too late."""
    one = self.shown()
    count = len(self.cards())
    self.assertEqual(self.told(one.setPhysicalDeviceIndex, count), [
        'QVulkanWindow: Invalid physical device index %d (total physical '
        'devices: %d)' % (count, count)])
    self.assertEqual(self.told(one.setPhysicalDeviceIndex, count - 1), [])
    counts = [*one.supportedSampleCounts()]
    self.assertEqual(counts[0], 1)
    self.assertEqual(counts, sorted({*counts} & {1, 2, 4, 8, 16, 32, 64}))
    for samples in counts:
      one.setSampleCount(samples)
      self.assertEqual(one.sampleCountFlagBits(), samples)
    self.assertEqual(self.told(one.setSampleCount, 3), [
        'QVulkanWindow: Attempted to set unsupported sample count 3'])
    self.assertEqual(one.sampleCountFlagBits(), counts[-1])
    wanted, function = 'VK_KHR_push_descriptor', b'vkCmdPushDescriptorSetKHR'
    names = [each.name if hasattr(each, 'name') else each
             for each in one.supportedDeviceExtensions()]
    hasIt = any(wanted in str(name) for name in names)
    one.setDeviceExtensions([QByteArray(wanted.encode())])
    self.show(one)
    self.assertEqual(one.physicalDevice(), self.cards()[-1])
    self.assertEqual(one.grab().pixelColor(5, 5), QColor(0, 51, 102))
    find = CardOf(self.instance.getInstanceProcAddr('vkGetDeviceProcAddr'))
    self.assertEqual(bool(find(one.device(), function)), hasIt)
    late = 'when already initialized'
    for call, given in ((one.setPhysicalDeviceIndex, 0),
                        (one.setSampleCount, 1),
                        (one.setDeviceExtensions, [])):
      said = self.told(call, given)
      self.assertEqual([each.endswith(late) for each in said], [True])
    other = self.shown()
    self.show(other)
    self.assertFalse(find(other.device(), function))

  def test_the_version_there_is(self) -> None:
    """Says the newest version there is, as Vulkan itself does."""
    asked = self.instance.getInstanceProcAddr('vkEnumerateInstanceVersion')
    number = U32()
    ctypes.CFUNCTYPE(ctypes.c_int32, ctypes.POINTER(U32))(asked)(
        ctypes.byref(number))
    held = number.value
    self.assertEqual(self.instance.supportedApiVersion(), QVersionNumber(
        held >> 22 & 0x7F, held >> 12 & 0x3FF, held & 0xFFF))

  def test_a_filter_of_c(self) -> None:
    """Has a function of C asked about each message of Vulkan, and takes it
    out again, and only it."""
    instance = QVulkanInstance()
    self.assertTrue(instance.create())
    self.addCleanup(instance.destroy)
    asked = instance.getInstanceProcAddr('vkSubmitDebugUtilsMessageEXT')
    if not asked:
      self.skipTest('this Vulkan sends no message of a program')
    sort = ctypes.CFUNCTYPE(
        ctypes.c_bool, U32, ctypes.c_int, U64, ctypes.c_size_t,
        ctypes.c_int32, ctypes.c_char_p, ctypes.c_char_p)
    heard = []

    def hear(name: str) -> Any:
      """Gives a function of C that notes what it is asked."""

      def filter_(flags: int, kind: int, thing: int, place: int, code: int,
                  layer: bytes, text: bytes) -> bool:
        """Notes it, and has the message not written."""
        heard.append((name, code, layer, text))
        return name == 'last'

      return sort(filter_)

    first, last = hear('first'), hear('last')
    #  Vulkan's VkDebugUtilsMessengerCallbackDataEXT, with no objects.
    held = (U64 * 12)()
    held[0] = 1000011003
    text = ctypes.create_string_buffer(b'by the test')
    ctypes.c_int32.from_buffer(held, 32).value = -17
    held[5] = ctypes.addressof(text)
    send = ctypes.CFUNCTYPE(None, ctypes.c_void_p, U32, U32,
                            ctypes.c_void_p)(asked)

    def sent() -> List[str]:
      """Sends a warning, and says who heard of it."""
      del heard[:]
      send(instance.vkInstance(), 0x100, 1, ctypes.addressof(held))
      self.assertEqual({row[1:] for row in heard} or {
          (-17, b'', b'by the test')}, {(-17, b'', b'by the test')})
      return [row[0] for row in heard]

    addresses = [ctypes.cast(each, ctypes.c_void_p).value
                 for each in (first, last)]
    for address in (*addresses, addresses[0]):
      instance.installDebugOutputFilter(address)
    whom = []
    #  Qt writes a message where no filter answers that it is to be left out,
    #  and asks none behind the one that does.
    said = self.told(lambda: whom.extend(sent()))
    self.assertEqual((whom, said), (['first', 'last'], []))
    instance.removeDebugOutputFilter(addresses[1])
    said = self.told(lambda: whom.extend(sent()))
    self.assertEqual((whom[2:], said), (['first'], ['vkDebug: by the test']))
    instance.installDebugOutputFilter(addresses[1])
    instance.removeDebugOutputFilter(addresses[0])
    said = self.told(lambda: whom.extend(sent()))
    self.assertEqual((whom[3:], said), (['last'], []))
    instance.removeDebugOutputFilter(addresses[1])
    said = self.told(lambda: whom.extend(sent()))
    self.assertEqual((whom[4:], said), ([], ['vkDebug: by the test']))
