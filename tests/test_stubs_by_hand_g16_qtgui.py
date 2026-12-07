"""
TestStubsByHandG16QtGui tests the functions of QVulkanWindow written by
hand on 2026-12-06 in the place of their stubs: the handles and enums of
Vulkan as numbers, the lists of Qt as lists of Python, and the modifiers
Qt keeps as functions of Python. They run against the real target files.
Where a check stands on a ritual the target files here do not have yet
(one written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them.

No Vulkan device is needed, and none is found: the window is never made
visible, so Qt never calls a modifier itself. The modifiers are checked
two ways: Qt keeping and letting go of them, seen by when Python lets go,
and the functions of C Qt calls, called here as Qt calls them, with
memory as Qt hands it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


def _held() -> Dict[int, Any]:
  """Gives the modifiers Python holds for Qt, by key."""
  from cutienator.QtGui import QVulkanWindow
  module = sys.modules[QVulkanWindow.__module__]
  return vars(module)['__vulkan_window_modifiers__'][0]


def _calls() -> Any:
  """Gives the functions of C Qt calls for the modifiers."""
  from cutienator.QtGui import QVulkanWindow
  module = sys.modules[QVulkanWindow.__module__]
  return vars(module)['__vulkan_window_modifiers__'][1:3]


class TestStubsByHandG16QtGui(BaseTest):
  """The stubs of QVulkanWindow written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QWindow wants."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _window(self) -> Any:
    """A new QVulkanWindow, never shown."""
    from cutienator.QtGui import QVulkanWindow
    return QVulkanWindow()

  def _remove(self, window: Any) -> None:
    """Has Qt remove the window, as 'deleteLater' does."""
    from cutienator.QtCore import QCoreApplication, QEvent
    window.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)

  def test_enums(self) -> None:
    """The enums of Vulkan Qt gives before the device: their numbers."""
    window = self._window()
    self.assertEqual(window.colorFormat(), 44)
    self.assertEqual(window.depthStencilFormat(), 129)
    self.assertEqual(window.sampleCountFlagBits(), 1)
    self.assertIs(type(window.colorFormat()), int)

  def test_handles(self) -> None:
    """The handles of Vulkan Qt gives before the device: all
    VK_NULL_HANDLE, 0, also for an index out of range."""
    window = self._window()
    for name in ('physicalDevice', 'device', 'graphicsQueue',
                 'graphicsCommandPool', 'defaultRenderPass',
                 'currentCommandBuffer', 'currentFramebuffer',
                 'depthStencilImage', 'depthStencilImageView'):
      handle = getattr(window, name)()
      self.assertEqual(handle, 0, name)
      self.assertIs(type(handle), int, name)
    for name in ('swapChainImage', 'swapChainImageView', 'msaaColorImage',
                 'msaaColorImageView'):
      function = getattr(window, name)
      for idx in (0, 2, -1, 2 ** 31 - 1, -2 ** 31):
        self.assertEqual(function(idx), 0, name)
      with self.assertRaises(OverflowError):
        function(2 ** 31)
      with self.assertRaises(OverflowError):
        function(-2 ** 31 - 1)
      with self.assertRaises(Exception):
        function('0')

  def test_lists(self) -> None:
    """Without a QVulkanInstance Qt finds no device, and no extension:
    two empty lists of Python."""
    window = self._window()
    devices = self._orSkip(window.availablePhysicalDevices)
    self.assertEqual(devices, [])
    self.assertIs(type(devices), list)
    extensions = self._orSkip(window.supportedDeviceExtensions)
    self.assertEqual(extensions, [])
    self.assertIs(type(extensions), list)

  def test_preferred_color_formats(self) -> None:
    """Any iterable of whole numbers that fit C's int; anything else
    refused before Qt."""
    window = self._window()
    self._orSkip(lambda: window.setPreferredColorFormats([44, 50]))
    window.setPreferredColorFormats((37,))
    window.setPreferredColorFormats(n for n in (44, 2 ** 31 - 1, -2 ** 31))
    window.setPreferredColorFormats([])
    for bad in (None, 5, [1.5], [True], ['44'], 'a'):
      with self.assertRaises(TypeError):
        window.setPreferredColorFormats(bad)
    for bad in ([2 ** 31], [-2 ** 31 - 1], [44, 2 ** 64]):
      with self.assertRaises(OverflowError):
        window.setPreferredColorFormats(bad)

  def test_modifier_refusals(self) -> None:
    """What C++ refuses is refused before Qt."""
    from worktoy.waitaminute import TypeException
    window = self._window()
    for bad in (None, 5, 'f'):
      with self.assertRaises(TypeException):
        window.setEnabledFeaturesModifier(bad)
    for bad in (5, 'f'):
      with self.assertRaises(TypeException):
        window.setQueueCreateInfoModifier(bad)
    with self.assertRaises(TypeError):
      window.setEnabledFeaturesModifier(lambda: None)
    with self.assertRaises(TypeError):
      window.setEnabledFeaturesModifier(lambda a, b: None)
    with self.assertRaises(TypeError):
      window.setQueueCreateInfoModifier(lambda a: None)
    with self.assertRaises(TypeError):
      window.setQueueCreateInfoModifier(lambda a, b, c, d: None)

  def test_modifiers_kept_and_let_go(self) -> None:
    """Qt keeps one modifier of each form, and lets go of one when it is
    handed the next of its form, or when it removes the window: Python
    holds each exactly as long. The hint 'VkPhysicalDeviceFeatures2'
    makes an EnabledFeatures2Modifier, which Qt keeps beside the other
    form."""
    window = self._window()

    def first(features: 'VkPhysicalDeviceFeatures') -> None:
      """A modifier of the first form."""

    def second(features: VkPhysicalDeviceFeatures2) -> None:  # noqa
      """A modifier of the second form, by a hint naming no class."""

    def queues(families: list, queueCount: int, createInfo: list) -> None:
      """A modifier of the queues."""

    self._orSkip(lambda: window.setEnabledFeaturesModifier(first))
    held = _held()
    kept = lambda: [entry[0] for entry in held.values()]  # noqa: E731
    self.assertIn(first, kept())
    window.setEnabledFeaturesModifier(second)
    self.assertIn(first, kept())
    self.assertIn(second, kept())
    window.setQueueCreateInfoModifier(queues)
    self.assertIn(queues, kept())
    other = lambda features: None  # noqa: E731
    window.setEnabledFeaturesModifier(other)
    self.assertNotIn(first, kept())
    self.assertIn(other, kept())
    self.assertIn(second, kept())
    window.setQueueCreateInfoModifier(None)
    self.assertNotIn(queues, kept())
    window.setQueueCreateInfoModifier(queues)
    self.assertIn(queues, kept())
    self._remove(window)
    for function in (other, second, queues):
      self.assertNotIn(function, kept())

  def test_features_call(self) -> None:
    """The function of C Qt calls for a modifier of the features: the
    bytes of the struct as a memoryview the modifier writes, written back
    when it returns, left as they were when it raises."""
    from cutienator.QtGui import QVulkanWindow
    from cutienator.occult import Rituals
    size = self._orSkip(
        lambda: QVulkanWindow._vulkanSizeOf('VkPhysicalDeviceFeatures'))
    self.assertEqual(size % 4, 0)
    window = self._window()
    seen = []

    def modify(features: memoryview) -> None:
      """Turns on the first and the last VkBool32."""
      seen.append((len(features), features.readonly, bytes(features)))
      flags = features.cast('I')
      flags[0] = 1
      flags[len(flags) - 1] = 1

    window.setEnabledFeaturesModifier(modify)
    key = [k for k, v in _held().items() if v[0] is modify][0]
    struct = ctypes.create_string_buffer(size)
    callFeatures = _calls()[0]
    callFeatures(key, ctypes.addressof(struct))
    self.assertEqual(seen, [(size, False, bytes(size))])
    flags = memoryview(struct.raw).cast('I')
    self.assertEqual(flags[0], 1)
    self.assertEqual(flags[len(flags) - 1], 1)
    self.assertEqual(sum(flags), 2)

    def broken(features: memoryview) -> None:
      """Writes, then raises."""
      features[0] = 7
      raise KeyError('broken modifier')

    window.setEnabledFeaturesModifier(broken)
    key = [k for k, v in _held().items() if v[0] is broken][0]
    before = struct.raw
    callFeatures(key, ctypes.addressof(struct))
    self.assertEqual(struct.raw, before)
    with self.assertRaises(KeyError):
      window.colorFormat()
    self.assertIsNone(Rituals.__kept_exception__)
    self.assertEqual(window.colorFormat(), 44)
    size2 = QVulkanWindow._vulkanSizeOf('VkPhysicalDeviceFeatures2')
    self.assertGreater(size2, size)
    self._remove(window)

  def test_modifiers_wait_while_kept(self) -> None:
    """While an exception is kept, Qt asks no modifier of Python, as
    'Rituals.keepException' says: Qt's struct and list stay as Qt made
    them, and the exception kept is raised where Python was."""
    from cutienator.QtGui import QVulkanWindow
    from cutienator.occult import Rituals
    size = self._orSkip(
        lambda: QVulkanWindow._vulkanSizeOf('VkPhysicalDeviceFeatures'))
    window = self._window()
    called = []

    def features(found: memoryview) -> None:
      """Writes the first VkBool32."""
      called.append('features')
      found.cast('I')[0] = 1

    def queues(found: list, queueCount: int, createInfo: list) -> None:
      """Empties the queues."""
      called.append('queues')
      createInfo.clear()

    window.setEnabledFeaturesModifier(features)
    window.setQueueCreateInfoModifier(queues)
    keys = {v[0]: k for k, v in _held().items()}
    callFeatures, callQueues = _calls()
    struct = ctypes.create_string_buffer(size)
    qtList = ctypes.create_string_buffer(3 * ctypes.sizeof(ctypes.c_void_p))
    Rituals.keepException(LookupError('kept before'))
    callFeatures(keys[features], ctypes.addressof(struct))
    callQueues(keys[queues], None, 0, ctypes.addressof(qtList))
    self.assertEqual(called, [])
    self.assertEqual(struct.raw, bytes(size))
    with self.assertRaises(LookupError):
      window.colorFormat()
    callFeatures(keys[features], ctypes.addressof(struct))
    self.assertEqual(called, ['features'])
    self.assertEqual(memoryview(struct.raw).cast('I')[0], 1)
    self._remove(window)

  def test_queue_call(self) -> None:
    """The function of C Qt calls for a modifier of the queues: the
    families as copies, their count, and the queues to create as a list
    the modifier changes, of which Qt's list is made. Qt's list here is
    an empty QList<VkDeviceQueueCreateInfo> of Qt 6, which is its three
    members all zero (no data, no address, size 0), as Qt makes one."""
    from cutienator.QtGui import QVulkanWindow
    from cutienator.occult import Rituals
    familySize = self._orSkip(
        lambda: QVulkanWindow._vulkanSizeOf('VkQueueFamilyProperties'))
    infoSize = QVulkanWindow._vulkanSizeOf('VkDeviceQueueCreateInfo')
    window = self._window()
    families = ctypes.create_string_buffer(
        b''.join(bytes([n]) * familySize for n in (1, 2)), 2 * familySize)
    qtList = ctypes.create_string_buffer(3 * ctypes.sizeof(ctypes.c_void_p))
    seen = []

    def add(found: list, queueCount: int, createInfo: list) -> None:
      """Adds two queues, of bytes and of a bytearray."""
      seen.append(([bytes(f) for f in found], queueCount, len(createInfo)))
      createInfo.append(bytes([3]) * infoSize)
      createInfo.append(bytearray([4]) * infoSize)

    def change(found: list, queueCount: int, createInfo: list) -> None:
      """Reads the two queues, writes the first, drops the second."""
      seen.append([bytes(info) for info in createInfo])
      createInfo[0][0] = 9
      del createInfo[1]

    def empty(found: list, queueCount: int, createInfo: list) -> None:
      """Reads the queue left, and empties Qt's list."""
      seen.append([bytes(info) for info in createInfo])
      createInfo.clear()

    callQueues = _calls()[1]
    window.setQueueCreateInfoModifier(add)
    key = [k for k, v in _held().items() if v[0] is add][0]
    callQueues(key, ctypes.addressof(families), 2, ctypes.addressof(qtList))
    self.assertEqual(seen.pop(), (
        [bytes([1]) * familySize, bytes([2]) * familySize], 2, 0))
    window.setQueueCreateInfoModifier(change)
    key = [k for k, v in _held().items() if v[0] is change][0]
    callQueues(key, None, 0, ctypes.addressof(qtList))
    self.assertEqual(
        seen.pop(), [bytes([3]) * infoSize, bytes([4]) * infoSize])

    def wrong(found: list, queueCount: int, createInfo: list) -> None:
      """Adds a queue of the wrong size."""
      createInfo.append(b'x')

    window.setQueueCreateInfoModifier(wrong)
    key = [k for k, v in _held().items() if v[0] is wrong][0]
    callQueues(key, None, 0, ctypes.addressof(qtList))
    with self.assertRaises(ValueError):
      window.colorFormat()

    def notBytes(found: list, queueCount: int, createInfo: list) -> None:
      """Adds a queue holding no bytes."""
      createInfo.append(3.5)

    window.setQueueCreateInfoModifier(notBytes)
    key = [k for k, v in _held().items() if v[0] is notBytes][0]
    callQueues(key, None, 0, ctypes.addressof(qtList))
    with self.assertRaises(TypeError):
      window.colorFormat()
    self.assertIsNone(Rituals.__kept_exception__)
    window.setQueueCreateInfoModifier(empty)
    key = [k for k, v in _held().items() if v[0] is empty][0]
    callQueues(key, None, 0, ctypes.addressof(qtList))
    self.assertEqual(seen.pop(), [bytes([9]) + bytes([3]) * (infoSize - 1)])
    callQueues(key, None, 0, ctypes.addressof(qtList))
    self.assertEqual(seen.pop(), [])
    self.assertEqual(qtList.raw[2 * ctypes.sizeof(ctypes.c_void_p):],
                     bytes(ctypes.sizeof(ctypes.c_void_p)))
    self._remove(window)
