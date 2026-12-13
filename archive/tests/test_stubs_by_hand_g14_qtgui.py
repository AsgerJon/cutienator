"""
TestStubsByHandG14QtGui tests the functions of QPlatformVulkanInstance
written by hand on 2026-12-06 in place of their stubs: 'errorCode',
'vkInstance', 'getInstanceProcAddr', 'supportedLayers',
'supportedExtensions', 'setDebugFilters' and 'setDebugUtilsFilters'. They
run against the real target files, on a QBasicPlatformVulkanInstance made
from Python, Qt's own instance built on QPlatformVulkanInstance. Where a
check stands on a ritual the target files here do not have yet (one
written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


def _instance() -> Any:
  """Gives a new QBasicPlatformVulkanInstance made from Python, of a class
  writing the one abstract method Qt leaves to its platforms."""
  from cutienator.QtGui import QBasicPlatformVulkanInstance

  class Instance(QBasicPlatformVulkanInstance):
    """Qt's QBasicPlatformVulkanInstance, adopting no instance."""

    def createOrAdoptInstance(self) -> None:
      """Adopts nothing: the tests make no Vulkan instance."""

  return Instance()


#  Qt's DebugFilter, as Vulkan's headers declare its parameters.
_FILTER_SHAPE = ctypes.CFUNCTYPE(
    ctypes.c_bool, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint64,
    ctypes.c_size_t, ctypes.c_int32, ctypes.c_char_p, ctypes.c_char_p)


class TestStubsByHandG14QtGui(BaseTest):
  """The functions of QPlatformVulkanInstance written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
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

  def _heldFilters(self, instance: Any) -> List[Any]:
    """Gives the functions of C Qt holds as the debug filters of the
    instance, read from a copy of its list, which is removed after. The
    copy is a QList: its address of the elements and their count stand
    after the address of its data block, as Qt 6 lays a QList out."""
    from cutienator.occult import Rituals
    if ctypes.sizeof(ctypes.c_void_p) != 8:
      self.skipTest('reads a QList as it is laid out on 64 bits')
    copy = Rituals.callFrom(
        'QtGui', 'ritual_ZNK28QBasicPlatformVulkanInstance12debugFiltersEv',
        instance.uglySide.getAddress())
    try:
      ptr = ctypes.c_void_p.from_address(copy + 8).value
      size = ctypes.c_longlong.from_address(copy + 16).value
      return [_FILTER_SHAPE(ctypes.c_void_p.from_address(ptr + 8 * i).value)
              for i in range(size)]
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QBasicPlatformVulkanInstance__QList_QVulkanInstance_'
          'DebugFilter', copy)

  def test_vulkan_numbers(self) -> None:
    """errorCode, vkInstance and getInstanceProcAddr of an instance with no
    Vulkan instance; the address of a function where this machine has a
    library of Vulkan."""
    instance = _instance()
    self.assertEqual(instance.errorCode(), 0)
    self.assertIsNone(instance.vkInstance())
    instance.loadVulkanLibrary('vulkan', 1)
    if not instance.m_vkGetInstanceProcAddr:
      self.skipTest('this machine has no library of Vulkan')
    self.assertIsInstance(
        instance.getInstanceProcAddr('vkCreateInstance'), int)
    self.assertIsNone(instance.getInstanceProcAddr('vkNoSuchFunction'))
    self.assertIsNone(instance.getInstanceProcAddr(None))

  def test_vulkan_lists(self) -> None:
    """supportedLayers and supportedExtensions, empty before the library
    is loaded; of cute objects where this machine has a library."""
    from cutienator.QtGui import QVulkanExtension, QVulkanLayer
    instance = _instance()
    self.assertEqual(self._orSkip(instance.supportedLayers), [])
    self.assertEqual(self._orSkip(instance.supportedExtensions), [])
    instance.loadVulkanLibrary('vulkan', 1)
    if not instance.m_vkGetInstanceProcAddr:
      self.skipTest('this machine has no library of Vulkan')
    extensions = instance.supportedExtensions()
    self.assertIsInstance(extensions, list)
    for extension in extensions:
      self.assertIsInstance(extension, QVulkanExtension)
      self.assertTrue(bytes(extension.name))
    for layer in instance.supportedLayers():
      self.assertIsInstance(layer, QVulkanLayer)

  def test_debug_filters(self) -> None:
    """Qt holds a function of C for each function of Python; calling it
    calls the function, with the texts as str; what it raises, and an
    answer that is no bool, are raised at the next ritual."""
    from cutienator.occult import Rituals
    instance = _instance()
    seen = []

    def first(flags: int, objectType: int, handle: int, location: int,
              code: int, prefix: Any, message: Any) -> bool:
      """Filters the message of code 7."""
      seen.append((flags, objectType, handle, location, code, prefix,
                   message))
      return code == 7

    def second(*args: Any) -> bool:
      """Raises."""
      raise ValueError('from the filter')

    self._orSkip(lambda: instance.setDebugFilters(
        function for function in (first, second)))
    held = self._heldFilters(instance)
    self.assertEqual(len(held), 2)
    self.assertTrue(held[0](4, 2, 2 ** 64 - 1, 9, 7, b'pre',
                            'h\xe6'.encode()))
    self.assertFalse(held[0](0, 0, 0, 0, 1, None, b''))
    self.assertEqual(seen, [(4, 2, 2 ** 64 - 1, 9, 7, 'pre', 'h\xe6'),
                            (0, 0, 0, 0, 1, None, '')])
    self.assertFalse(held[1](0, 0, 0, 0, 0, b'', b'x'))
    self.assertTrue(Rituals.hasKeptException())
    with self.assertRaises(ValueError):
      instance.errorCode()
    self.assertFalse(Rituals.hasKeptException())
    instance.setDebugFilters([lambda *args: 1])
    held = self._heldFilters(instance)
    self.assertFalse(held[0](0, 0, 0, 0, 0, b'', b''))
    with self.assertRaises(TypeError):
      instance.errorCode()
    instance.setDebugFilters([])
    self.assertEqual(self._heldFilters(instance), [])

  def test_debug_utils_filters(self) -> None:
    """Python holds each function exactly as long as a copy of its
    functor lives in Qt."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import _q_platform_vulkan_instance as module
    instance = _instance()
    self._orSkip(lambda: instance.setDebugUtilsFilters(
        [lambda severity, kind, message: True,
         lambda severity, kind, message: False]))
    waiting = module.__dict__['__vulkan_debug_utils_filters__'][0]
    self.assertEqual(len(waiting), 2)
    copy = Rituals.callFrom(
        'QtGui',
        'ritual_ZNK28QBasicPlatformVulkanInstance17debugUtilsFiltersEv',
        instance.uglySide.getAddress())
    instance.setDebugUtilsFilters([lambda severity, kind, message: True])
    self.assertEqual(len(waiting), 3)
    Rituals.callFrom(
        'QtGui',
        'ritual_drop_QBasicPlatformVulkanInstance__QList_QVulkanInstance_'
        'DebugUtilsFilter', copy)
    self.assertEqual(len(waiting), 1)
    instance.setDebugUtilsFilters(())
    self.assertEqual(len(waiting), 0)

  def test_debug_utils_call(self) -> None:
    """The function of C every functor of setDebugUtilsFilters calls with
    its key: the flags reach the function as QVulkanInstance's flags, the
    message as a ctypes.c_void_p; what it raises, and an answer that is no
    bool, are raised at the next ritual, and Qt is told False."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QVulkanInstance
    from cutienator.QtGui import _q_platform_vulkan_instance as module
    instance = _instance()
    seen = []

    def kept(severity: Any, kind: Any, message: Any) -> Any:
      """Gives what the message at 1 says to give."""
      seen.append((severity, kind, message.value))
      if message.value == 2:
        raise KeyError('from the filter')
      return {1: True, 3: 'no bool'}.get(message.value, False)

    self._orSkip(lambda: instance.setDebugUtilsFilters([kept]))
    waiting, call = module.__dict__['__vulkan_debug_utils_filters__'][:2]
    key = max(waiting)
    shape = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_void_p, ctypes.c_int, ctypes.c_int,
        ctypes.c_void_p)
    callForQt = shape(ctypes.cast(call, ctypes.c_void_p).value)
    self.assertTrue(callForQt(key, 0x5, 0x2, 1))
    self.assertFalse(callForQt(key, 0x8, 0x0, 4))
    severity, kind, message = seen[0]
    self.assertEqual(severity, QVulkanInstance.DebugMessageSeverityFlags(5))
    self.assertIsInstance(severity, QVulkanInstance.DebugMessageSeverityFlag)
    self.assertEqual(kind, QVulkanInstance.DebugMessageTypeFlags(2))
    self.assertEqual(message, 1)
    self.assertEqual(seen[1][1], QVulkanInstance.DebugMessageTypeFlags(0))
    self.assertFalse(callForQt(key, 0x1, 0x1, 2))
    self.assertTrue(Rituals.hasKeptException())
    #  While one waits, no filter is called.
    self.assertFalse(callForQt(key, 0x1, 0x1, 1))
    self.assertEqual(len(seen), 3)
    with self.assertRaises(KeyError):
      instance.errorCode()
    self.assertFalse(callForQt(key, 0x1, 0x1, 3))
    with self.assertRaises(TypeError):
      instance.errorCode()
    instance.setDebugUtilsFilters([])
    self.assertNotIn(key, waiting)

  def test_refused_before_cpp(self) -> None:
    """What C++ refuses is refused in Python, before any ritual."""
    instance = _instance()
    for name in ('setDebugFilters', 'setDebugUtilsFilters'):
      function = getattr(instance, name)
      with self.assertRaises(TypeException):
        function(5)
      with self.assertRaises(TypeException):
        function([print, 'no function'])
      with self.assertRaises(TypeError):
        function([lambda a, b: True])
    with self.assertRaises(TypeError):
      instance.setDebugUtilsFilters([lambda a, b, c, d: True])
    with self.assertRaises(DispatchException):
      instance.getInstanceProcAddr(5)
    with self.assertRaises(ValueError):
      instance.getInstanceProcAddr('vkCreateInstance\0more')
