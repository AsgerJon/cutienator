"""
TestLedgerEldritchVulkanInstance tests what was written by hand on
2026-12-15 for what Qt's platform has behind a QVulkanInstance: the eldritch
class QPlatformVulkanInstance of QtGui and 'handle' of QVulkanInstance; and
with it, in QVulkanInstance, filters that are functions of Python and the
refusals of what ended the program. They run against the real target files.
Qt's platform 'offscreen' has no Vulkan, so most tests show what stands
before it, and three run a program that uses Vulkan on the processor, with
no display and no graphics card, where 'bin/software_vulkan.py' can.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The rituals added to 'q_vulkan_instance.cpp'.
_ADDED = (
  'ritual_cute_vulkan_handle', 'ritual_cute_vulkan_set_filter_functions',
  'ritual_cute_vulkan_filter_ask', 'ritual_cute_vulkan_filter_drop',
  'ritual_cute_vulkan_install_filter', 'ritual_cute_vulkan_read_message',
)


class _Data(ctypes.Structure):
  """Vulkan's VkDebugUtilsMessengerCallbackDataEXT."""

  _fields_ = [
    ('sType', ctypes.c_int), ('pNext', ctypes.c_void_p),
    ('flags', ctypes.c_uint), ('pMessageIdName', ctypes.c_char_p),
    ('messageIdNumber', ctypes.c_int32), ('pMessage', ctypes.c_char_p),
    ('queueLabelCount', ctypes.c_uint), ('pQueueLabels', ctypes.c_void_p),
    ('cmdBufLabelCount', ctypes.c_uint), ('pCmdBufLabels', ctypes.c_void_p),
    ('objectCount', ctypes.c_uint), ('pObjects', ctypes.c_void_p)]


class _Thing(ctypes.Structure):
  """Vulkan's VkDebugUtilsObjectNameInfoEXT."""

  _fields_ = [
    ('sType', ctypes.c_int), ('pNext', ctypes.c_void_p),
    ('objectType', ctypes.c_int), ('objectHandle', ctypes.c_uint64),
    ('pObjectName', ctypes.c_char_p)]


#  What the programs of their own begin with: 'send' has Vulkan say a
#  warning, by its own function for that.
_START = """
import ctypes, gc, sys
from cutienator.QtGui import QGuiApplication, QSurface, QVulkanInstance
from cutienator.QtGui import QPlatformVulkanInstance, QWindow
app = QGuiApplication(sys.argv[:1])

def said(call):
  try:
    return call()
  except Exception as error:
    return type(error).__name__

class Data(ctypes.Structure):
  _fields_ = [
      ('sType', ctypes.c_int), ('pNext', ctypes.c_void_p),
      ('flags', ctypes.c_uint), ('name', ctypes.c_char_p),
      ('number', ctypes.c_int32), ('text', ctypes.c_char_p),
      ('rest', ctypes.c_uint64 * 6)]

def send(instance, text=b'hello'):
  data = Data(sType=1000128003, name=b'ident', number=42, text=text)
  ctypes.CFUNCTYPE(
      None, ctypes.c_void_p, ctypes.c_int, ctypes.c_uint, ctypes.c_void_p)(
      instance.getInstanceProcAddr('vkSubmitDebugUtilsMessageEXT'))(
      instance.vkInstance(), 0x100, 1, ctypes.addressof(data))

instance = QVulkanInstance()
"""

#  What a program does with the object behind a QVulkanInstance.
_USES = _START + """
print(instance.handle(), instance.supportedApiVersion().isNull())
side = instance.handle()
print(type(side) is QPlatformVulkanInstance, side is instance.handle())
window = QWindow()
print(side.isValid(), side.vkInstance(), side.supportsPresent(7, 0, window),
      instance.supportsPresent(7, 0, window))
print(instance.create(), side is instance.handle(), side.isValid(),
      side.vkInstance() == instance.vkInstance() != 0, side.errorCode())
print(len(side.supportedLayers()) == len(instance.supportedLayers()),
      'VK_KHR_surface' in [
          one.name.data().decode() for one in side.supportedExtensions()],
      side.supportedApiVersion() == instance.supportedApiVersion(),
      len(side.enabledLayers()),
      b'VK_KHR_surface' in [one.data() for one in side.enabledExtensions()])
name = 'vkCreateDevice'
print(side.getInstanceProcAddr(name) == instance.getInstanceProcAddr(name),
      side.getInstanceProcAddr('vkNothing'))
cards = (ctypes.c_void_p * 4)()
count = ctypes.c_uint(4)
ctypes.CFUNCTYPE(ctypes.c_int, *3 * (ctypes.c_void_p,))(
    side.getInstanceProcAddr('vkEnumeratePhysicalDevices'))(
    side.vkInstance(), ctypes.addressof(count), ctypes.addressof(cards))
for asked in (side, instance):
  print(said(lambda: asked.supportsPresent(cards[0], 0, window)))
window.setSurfaceType(QSurface.SurfaceType.VulkanSurface)
window.setVulkanInstance(instance)
window.create()
for asked in (side, instance):
  print(asked.supportsPresent(cards[0], 0, window),
        said(lambda: asked.supportsPresent(0, 0, window)))
print([getattr(side, name)(window) for name in (
    'presentAboutToBeQueued', 'presentQueued', 'beginFrame', 'endFrame')])
instance.destroy()
print(instance.handle(), said(side.isValid), said(instance.isValid))
side = QVulkanInstance()
side.create()
side = side.handle()
gc.collect()
print(side.isValid(), side.vkInstance() != 0)
"""

#  What a program does with filters.
_FILTERS = _START + """
heard = []

def three(severity, kind, message):
  flags = QVulkanInstance.DebugMessageSeverityFlag
  heard.append((severity == flags.WarningSeverity,
                Data.from_address(message).text))
  return True

def seven(flags, objectType, object, location, code, prefix, message):
  heard.append((flags, objectType, object, location, code, prefix, message))
  return True

instance.installDebugOutputFilter(three)
instance.create()
send(instance)
instance.removeDebugOutputFilter(three)
instance.installDebugOutputFilter(seven)
send(instance)
print(heard)
heard.clear()
instance.destroy()
instance.create()
send(instance)
print(heard)
instance.clearDebugOutputFilters()
send(instance, b'written by Qt')
heard.clear()
side = instance.handle()
side.setDebugFilters([seven])
send(instance)
side.setDebugFilters([])
side.setDebugUtilsFilters([three])
send(instance)
print(heard)

def wrong(severity, kind, message):
  raise KeyError('from a filter')

side.setDebugUtilsFilters([wrong])
send(instance, b'written as well')
print(said(instance.isValid), instance.isValid())
kept = QVulkanInstance._cuteFilters()[0]
print(len(kept))
del side, instance
gc.collect()
print(len(kept))
left = QVulkanInstance()
left.create()
left.installDebugOutputFilter(three)
left.handle().setDebugFilters([seven])
"""

#  What a program does where no library of Vulkan can be loaded.
_MISSING = _START + """
print(len(instance.supportedLayers()),
      instance.supportedApiVersion().isNull())
side = instance.handle()
print(side.isValid(), side.supportedExtensions())
print(side.getInstanceProcAddr('vkCreateDevice'),
      instance.getInstanceProcAddr('vkCreateDevice'))
print(instance.create(), instance.handle(), said(side.isValid))
"""


class TestLedgerEldritchVulkanInstance(BaseTest):
  """What Qt's platform has behind a QVulkanInstance."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  def _createVulkan(self) -> Any:
    """A new QVulkanInstance; the test is skipped where this Qt has no
    Vulkan."""
    from cutienator.QtGui import QVulkanInstance
    instance = QVulkanInstance()
    try:
      instance.handle()
    except NotImplementedError:
      self.skipTest('this Qt has no Vulkan, or Summon found no headers')
    return instance

  def _createSide(self, instance: Any) -> Any:
    """A cute object that stands for nothing of C++, as 'offscreen' has no
    Vulkan: what is refused in Python never asks for it."""
    from cutienator.QtGui import QPlatformVulkanInstance
    side = QPlatformVulkanInstance.__new__(QPlatformVulkanInstance)
    side.__held_inside__ = instance
    return side

  @staticmethod
  def _keptBy() -> dict:
    """The functions of Python cutienator keeps for C++."""
    from cutienator.QtGui import QVulkanInstance
    return QVulkanInstance._cuteFilters()[0]

  def _runSoftly(self, program: str, **environment) -> List[str]:
    """Gives the lines a program prints that uses Vulkan on the
    processor; the test is skipped where that is not here."""
    self._createVulkan()
    here = os.path.dirname(os.path.abspath(__file__))
    tool = os.path.join(here, '..', 'bin', 'software_vulkan.py')
    driver = '/usr/share/vulkan/icd.d/lvp_icd.json'
    if not os.path.isfile(driver) or shutil.which('qmake6') is None:
      self.skipTest("Mesa's Vulkan for the processor is not here")
    done = subprocess.run(
        [sys.executable, '-B', tool, '-c', program],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300,
        env=dict(os.environ, **environment))
    self.errors = done.stderr.decode()
    if 'does not compile' in self.errors:
      self.skipTest('the compiler found no headers of Qt or Vulkan')
    self.assertEqual(done.returncode, 0, self.errors)
    return done.stdout.decode().split('\n')[:-1]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """QPlatformVulkanInstance is in the package of QtGui, and a program
    cannot make one."""
    from cutienator import QtGui
    from cutienator.cute import EldritchError, MetaCute
    side = QtGui.QPlatformVulkanInstance
    self.assertIn('QPlatformVulkanInstance', QtGui.__all__)
    self.assertEqual(side.__qt_class__, 'QPlatformVulkanInstance')
    self.assertTrue(MetaCute.isEldritch(side))
    with self.assertRaises(EldritchError):
      side()

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """The rituals of the class and those added to QVulkanInstance are
    written once, have their sigils, and a class file names each."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    named = ''
    for stem in ('q_vulkan_instance', 'q_platform_vulkan_instance'):
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        named += file.read()
    for stem, names in (
        ('q_vulkan_instance', _ADDED), ('q_platform_vulkan_instance', None)):
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = json.load(file)['sigils']
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        written = file.read()
      if names is None:
        names = re.findall(r'(ritual_cute_\w+)\(', written)
        self.assertEqual(len(names), 23)
        self.assertEqual(set(names), set(sigils))
      for name in names:
        self.assertIn(name, sigils)
        self.assertEqual(written.count('%s(' % name), 1, name)
        #  Those of a list are named by what it is a list of.
        stemmed = re.sub('layer|extension', '%s', name)
        stemmed = re.sub('(drop_)?%ss?(_at|_count)?$', '%s', stemmed)
        self.assertTrue(name in named or stemmed in named, name)

  def test_every_function_is_named(self) -> None:
    """The docstring names the functions the class has, 17 in all."""
    from cutienator.QtGui import QPlatformVulkanInstance as Side
    told = Side.__doc__.split('What exists')[1].split('What to expect')[0]
    names = set(re.findall(r"'(\w+)'", told))
    self.assertEqual(len(names), 17)
    self.assertEqual(names, {
      name for name in vars(Side) if not name.startswith('_')})

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Before there is Vulkan # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_nothing_is_behind_it_yet(self) -> None:
    """'handle' gives None before Qt was asked anything, and where the
    platform has no Vulkan."""
    instance = self._createVulkan()
    self.assertIsNone(instance.handle())
    if not instance.create():
      self.assertIsNone(instance.handle())

  def test_before_create(self) -> None:
    """Nothing can be shown, and no function of a device is looked up: Qt
    would look it up through nothing, and end the program."""
    from cutienator.QtGui import QWindow
    instance = self._createVulkan()
    self.assertIs(instance.supportsPresent(7, 0, QWindow()), False)
    self.assertIsNone(instance.functions())
    for device in (None, 0, 0x50000):
      with self.assertRaises(RuntimeError) as caught:
        instance.deviceFunctions(device)
      self.assertIn("'create'", str(caught.exception))
      self.assertIsNone(instance.resetDeviceFunctions(device))

  def test_no_window_is_refused(self) -> None:
    """The platforms of Qt read the window without a check: None reaches
    none of them, from neither class."""
    from cutienator.QtGui import QWindow
    instance = self._createVulkan()
    side = self._createSide(instance)
    for asked in (instance, side):
      for name in ('presentAboutToBeQueued', 'presentQueued'):
        with self.assertRaises(DispatchException):
          getattr(asked, name)(None)
      with self.assertRaises(DispatchException):
        asked.supportsPresent(7, 0, None)
      with self.assertRaises(DispatchException):
        asked.supportsPresent(None, 0, QWindow())
    for name in ('beginFrame', 'endFrame'):
      with self.assertRaises(DispatchException):
        getattr(side, name)(None)
    with self.assertRaises(ValueError):
      side.getInstanceProcAddr('vk\0')
    with self.assertRaises(DispatchException):
      side.getInstanceProcAddr(None)

  def test_a_card_and_a_surface_are_wanted(self) -> None:
    """Once there is a VkInstance, a card of number 0 and a window with no
    surface of Vulkan are refused: each ended the program. Shown with the
    check alone, and a window 'offscreen' gives no surface."""
    from cutienator.QtGui import QVulkanInstance, QWindow
    self._createVulkan()
    window = QWindow()
    with self.assertRaises(ValueError) as caught:
      QVulkanInstance._checkPresent(0, window)
    self.assertIn('VK_NULL_HANDLE', str(caught.exception))
    with self.assertRaises(ValueError) as caught:
      QVulkanInstance._checkPresent(7, window)
    self.assertIn('surface', str(caught.exception))
    with mock.patch.object(
        QVulkanInstance, 'surfaceForWindow', staticmethod(lambda _: 9)):
      self.assertIsNone(QVulkanInstance._checkPresent(7, window))

  def test_a_window_is_lent(self) -> None:
    """A window told of goes when the program lets go of it: Qt reads it
    for the call alone."""
    from cutienator.QtCore import QCoreApplication, QEvent
    from cutienator.QtGui import QWindow
    instance = self._createVulkan()
    gone = []
    names = ('presentQueued', 'presentAboutToBeQueued', 'surfaceForWindow')
    for name in names:
      window = QWindow()
      window.destroyed.connect(lambda *_, name=name: gone.append(name))
      getattr(instance, name)(window)
      del window
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(gone, [*names])

  def test_one_qt_removed_is_refused(self) -> None:
    """The cute object asks its QVulkanInstance whether it still has this
    one. Shown with a stand-in for what 'handle' gives."""
    from cutienator.QtGui import QPlatformVulkanInstance
    instance = self._createVulkan()
    self.assertIsNone(QPlatformVulkanInstance._cuteOf(None, instance))
    place = ctypes.create_string_buffer(64)
    side = QPlatformVulkanInstance._cuteOf(
        ctypes.addressof(place), instance)
    self.assertIs(side, QPlatformVulkanInstance._cuteOf(
        ctypes.addressof(place), instance))
    self.assertIsNot(side, QPlatformVulkanInstance._cuteOf(
        ctypes.addressof(place) + 8, instance))
    with self.assertRaises(RuntimeError) as caught:
      side.isValid()
    self.assertIn("'handle()'", str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Filters  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_is_no_filter(self) -> None:
    """A filter is a function of Python taking three arguments or seven, or
    an address that is not 0."""
    instance = self._createVulkan()
    made = ctypes.CFUNCTYPE(ctypes.c_bool, ctypes.c_int)(bool)
    for wrong, error in (
        (0, ValueError), (None, TypeException), ('a', TypeException),
        (lambda a: True, TypeError), (made, TypeError)):
      with self.assertRaises(error):
        instance.installDebugOutputFilter(wrong)
    with self.assertRaises(TypeException):
      instance.removeDebugOutputFilter('a')
    side = self._createSide(instance)
    with self.assertRaises(TypeException):
      side.setDebugFilters([3])
    with self.assertRaises(TypeError):
      side.setDebugFilters([lambda a, b, c: True])
    with self.assertRaises(TypeError):
      side.setDebugUtilsFilters([lambda a: True])
    with self.assertRaises(DispatchException):
      side.setDebugUtilsFilters(None)

  def test_how_many_arguments(self) -> None:
    """One that takes both forms is handed three arguments."""
    from cutienator.QtGui import QVulkanInstance
    count = QVulkanInstance._countOf
    self.assertEqual(count(lambda *args: True, 3, 7), 3)
    self.assertEqual(count(lambda a, b, c: True, 3, 7), 3)
    self.assertEqual(count(lambda a, b, c, d, e, f, g: True, 3, 7), 7)
    self.assertEqual(count(lambda *args: True, 7), 7)
    with self.assertRaises(TypeError) as caught:
      count(lambda: True, 3, 7)
    self.assertIn('3 or 7', str(caught.exception))

  def test_a_filter_is_kept_as_long_as_qt_has_it(self) -> None:
    """A function is kept until it is taken out, until all are, or until
    the QVulkanInstance is gone, and 'destroy' leaves it."""
    kept = self._keptBy()
    self.assertEqual(len(kept), 0)

    class Holder:
      """Has a filter that is a method."""

      def seen(self, *_) -> bool:
        """Takes both forms."""
        return True

    holder, instance = Holder(), self._createVulkan()
    other = self._createVulkan()
    for _ in range(2):
      instance.installDebugOutputFilter(holder.seen)
    other.installDebugOutputFilter(holder.seen)
    instance.destroy()
    self.assertEqual(len(kept), 3)
    for left in (2, 1, 1):
      instance.removeDebugOutputFilter(holder.seen)
      self.assertEqual(len(kept), left)
    other.clearDebugOutputFilters()
    self.assertEqual(len(kept), 0)
    instance.installDebugOutputFilter(holder.seen)
    held = weakref.ref(holder)
    del holder
    gc.collect()
    self.assertIsNotNone(held())
    del instance
    gc.collect()
    self.assertEqual(len(kept), 0)
    self.assertIsNone(held())

  def test_how_a_filter_is_asked(self) -> None:
    """What C++ asks with a message of Vulkan: three arguments, or the
    seven of Qt's older form; what a filter raises comes back to Python, and
    nothing is asked as Python is over. Shown by the function of C++ Qt is
    handed, as 'offscreen' has no Vulkan."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QVulkanInstance
    instance = self._createVulkan()
    kept, address, _, __ = QVulkanInstance._cuteFilters()
    ask = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_void_p, ctypes.c_int, ctypes.c_int,
        ctypes.c_void_p)(address)
    thing = _Thing(objectHandle=77)
    data = _Data(messageIdNumber=-3, pMessage='grün'.encode())
    heard = []

    def seven(a: int, b: int, c: int, d: int, e: int, f: str,
              g: str) -> int:
      """The older form."""
      heard.append((a, b, c, d, e, f, g))
      return 1

    def three(*args) -> bool:
      """The newer form."""
      heard.append(args)
      return False

    def wrong(severity: int, kind: int, message: int) -> bool:
      """Raises in C++."""
      raise KeyError('from a filter')

    def number() -> int:
      """The number of the filter installed last."""
      return max(kept)

    instance.installDebugOutputFilter(seven)
    place = ctypes.addressof(data)
    self.assertIs(ask(number(), 4, 1, place), True)
    data.objectCount, data.pObjects = 1, ctypes.addressof(thing)
    data.pMessage = None
    self.assertIs(ask(number(), 4, 1, place), True)
    self.assertEqual(heard, [
      (0, 0, 0, 0, -3, '', 'grün'), (0, 0, 77, 0, -3, '', None)])
    heard.clear()
    instance.installDebugOutputFilter(three)
    self.assertIs(ask(number(), 12, 6, place), False)
    severity, kind, message = heard[0]
    Severity = QVulkanInstance.DebugMessageSeverityFlag
    Kind = QVulkanInstance.DebugMessageTypeFlag
    self.assertEqual(
        severity, Severity.WarningSeverity | Severity.ErrorSeverity)
    self.assertEqual(kind, Kind.ValidationMessage | Kind.PerformanceMessage)
    self.assertEqual(message, place)
    self.assertIs(ask(number() + 1, 4, 1, place), False)
    instance.installDebugOutputFilter(wrong)
    self.assertIs(ask(number(), 4, 1, place), False)
    with self.assertRaises(KeyError):
      instance.isValid()
    functions = [
      ctypes.cast(one, ctypes.c_void_p).value
      for one in sys.modules[QVulkanInstance.__module__].__dict__[
          '__filter_functions__']]
    ritual = 'ritual_cute_vulkan_set_filter_functions'
    last = number()
    Rituals.callFrom('QtGui', ritual, None, None)
    try:
      self.assertIs(ask(last, 4, 1, place), False)
      self.assertFalse(Rituals.hasKeptException())
    finally:
      Rituals.callFrom('QtGui', ritual, *functions)
    instance.clearDebugOutputFilters()
    self.assertEqual(len(kept), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  With Vulkan on the processor # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_program_gets_at_it(self) -> None:
    """Vulkan on the processor: what is behind a QVulkanInstance says what
    that says, holds it, and is refused once Qt has removed it."""
    self.assertEqual(self._runSoftly(_USES), [
      'None False', 'True True', 'False 0 False False',
      'True True True True 0', 'True True True 0 True', 'True None',
      'ValueError', 'ValueError', 'True ValueError', 'True ValueError',
      '[None, None, None, None]', 'None RuntimeError False', 'True True'])

  def test_a_program_hears_vulkan(self) -> None:
    """A warning of Vulkan is heard by a function of Python, in both forms,
    through both classes; one no filter keeps is written by Qt; one left set
    as Python ends does no harm."""
    seven = (0, 0, 0, 0, 42, '', 'hello')
    self.assertEqual(self._runSoftly(_FILTERS), [
      str([(True, b'hello'), seven]), str([seven]),
      str([seven, (True, b'hello')]), 'KeyError True', '1', '0'])
    self.assertIn('written by Qt', self.errors)
    self.assertIn('written as well', self.errors)
    self.assertNotIn('hello', self.errors)

  def test_a_machine_without_vulkan(self) -> None:
    """Where the library of Vulkan cannot be loaded, shown by files of its
    name that are none, no function is found: Qt called nothing, and the
    program ended."""
    with tempfile.TemporaryDirectory() as folder:
      for name in ('libvulkan.so', 'libvulkan.so.1'):
        with open(os.path.join(folder, name), 'w') as file:
          file.write('no library')
      self.assertEqual(self._runSoftly(_MISSING, LD_LIBRARY_PATH=folder), [
        '0 True', 'False []', 'None None', 'False None RuntimeError'])
