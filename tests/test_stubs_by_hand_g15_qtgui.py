"""
TestStubsByHandG15QtGui tests the functions of QVulkanInstance written by
hand on 2026-12-06 in place of their stubs: 'errorCode', 'vkInstance',
'getInstanceProcAddr', 'surfaceForWindow', 'supportedLayers' and
'supportedExtensions'. They run against the real target files. Where a
check stands on a ritual the target files here do not have yet (one
written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them. Where Qt has no Vulkan (the platform 'offscreen'),
the lists are empty and the handles 0, which is what is checked.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


def _vulkan() -> Any:
  """Gives a new QVulkanInstance; its C++ object is made at the first
  use."""
  from cutienator.QtGui import QVulkanInstance
  return QVulkanInstance()


class TestStubsByHandG15QtGui(BaseTest):
  """The functions of QVulkanInstance written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which 'surfaceForWindow' asks for."""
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

  def test_error_code(self) -> None:
    """VkResult is its number: VK_SUCCESS, 0, before 'create'."""
    vulkan = _vulkan()
    code = self._orSkip(vulkan.errorCode)
    self.assertIsInstance(code, int)
    self.assertEqual(code, 0)

  def test_vk_instance_round_trip(self) -> None:
    """The handle is its whole number, 0 for none; 'setVkInstance' takes
    back what 'vkInstance' gives, the largest number of 64 bits too."""
    vulkan = _vulkan()
    handle = self._orSkip(vulkan.vkInstance)
    self.assertIsInstance(handle, int)
    self.assertEqual(handle, 0)
    for number in (0x12340, 2 ** 64 - 1, 0x10000):
      vulkan.setVkInstance(number)
      self.assertEqual(vulkan.vkInstance(), number)
    vulkan.setVkInstance(None)
    self.assertEqual(vulkan.vkInstance(), 0)

  def test_get_instance_proc_addr(self) -> None:
    """No address before 'create', and none for None; a name with the
    letter of code 0 and a name that is no text are refused in Python."""
    vulkan = _vulkan()
    with self.assertRaises(ValueError):
      vulkan.getInstanceProcAddr('vkCreate\0Device')
    with self.assertRaises(TypeError):
      vulkan.getInstanceProcAddr(5)
    found = self._orSkip(
        lambda: vulkan.getInstanceProcAddr('vkCreateDevice'))
    if not vulkan.isValid():
      self.assertIsNone(found)
    self.assertIsNone(vulkan.getInstanceProcAddr(None))

  def test_supported_layers(self) -> None:
    """A list of Python of cute QVulkanLayer objects, empty without
    Vulkan."""
    from cutienator.QtGui import QVulkanLayer
    vulkan = _vulkan()
    layers = self._orSkip(vulkan.supportedLayers)
    self.assertIsInstance(layers, list)
    for layer in layers:
      self.assertIsInstance(layer, QVulkanLayer)
      self.assertIsInstance(layer.version, int)
    self.assertEqual(len(vulkan.supportedLayers()), len(layers))

  def test_supported_extensions(self) -> None:
    """A list of Python of cute QVulkanExtension objects, empty without
    Vulkan."""
    from cutienator.QtGui import QVulkanExtension
    vulkan = _vulkan()
    extensions = self._orSkip(vulkan.supportedExtensions)
    self.assertIsInstance(extensions, list)
    for extension in extensions:
      self.assertIsInstance(extension, QVulkanExtension)
      self.assertIsInstance(extension.version, int)
    self.assertEqual(len(vulkan.supportedExtensions()), len(extensions))

  def test_surface_for_window(self) -> None:
    """Static as in Qt; 0 for a window without a Vulkan surface; what is
    no window, None too, is refused in Python."""
    from cutienator.QtGui import QVulkanInstance, QWindow
    with self.assertRaises(TypeError):
      QVulkanInstance.surfaceForWindow(None)
    with self.assertRaises(TypeError):
      QVulkanInstance.surfaceForWindow(3)
    window = QWindow()
    surface = self._orSkip(lambda: QVulkanInstance.surfaceForWindow(window))
    self.assertIsInstance(surface, int)
    self.assertEqual(surface, 0)
