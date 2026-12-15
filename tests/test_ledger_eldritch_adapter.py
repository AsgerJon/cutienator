"""
TestLedgerEldritchAdapter tests what was written by hand on 2026-12-15 so
that a program picks the graphics card to draw with: the eldritch class
QRhiAdapter of QtGui, 'enumerateAdapters' of QRhi and the form of 'create'
that takes one, and 'fromRhiAdapter' of QQuickGraphicsDevice. They run
against the real target files. Vulkan and Direct 3D alone give a card, so
one test runs a program that draws by Vulkan on the processor, with no
display and no graphics card, where 'bin/software_vulkan.py' can: there
Vulkan gives one, the processor.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The rituals added to ritual files that were there: the package, the stem
#  of the file, and the rituals.
_ADDED = (
  ('QtGui', 'q_rhi', (
    'ritual_cute_rhi_enumerate_adapters', 'ritual_cute_rhi_adapters_count',
    'ritual_cute_rhi_adapters_at', 'ritual_cute_rhi_adapters_drop')),
  ('QtQuick', 'q_quick_graphics_device', (
    'ritual_cute_quick_graphics_device_from_rhi_adapter',)),
)

#  What a program of its own runs, drawing by Vulkan on the processor.
_PICKS = """
import gc, sys, weakref
from cutienator.QtGui import QColor, QGuiApplication, QRhi, QRhiAdapter
from cutienator.QtGui import QRhiVulkanInitParams, QRhiVulkanNativeHandles
from cutienator.QtGui import QVulkanInstance
app = QGuiApplication(sys.argv[:1])
VK = QRhi.Implementation.Vulkan

def ask(handles=None):
  params = QRhiVulkanInitParams()
  params.inst = QVulkanInstance()
  assert params.inst.create()
  return params, QRhi.enumerateAdapters(VK, params, handles)

params, cards = ask()
print(len(cards), type(cards[0]) is QRhiAdapter)
info = cards[0].info()
print(info.deviceType is info.DeviceType.CpuDevice)
rhi = QRhi.create(VK, params, QRhi.Flag.NULL, None, cards[0])
name = info.deviceName.data()
print(rhi.driverInfo().deviceName.data() == name != b'')
handles = QRhiVulkanNativeHandles()
handles.physDev = rhi.nativeHandles().physDev
print(len(QRhi.enumerateAdapters(VK, params, handles)))
handles.physDev = 12345
print(len(QRhi.enumerateAdapters(VK, params, handles)))
other, _ = ask()
try:
  QRhi.create(VK, other, QRhi.Flag.NULL, None, cards[0])
except ValueError as valueError:
  print('QVulkanInstance' in str(valueError))
instance, card = weakref.ref(params.inst), cards[0]
del params, cards, rhi, handles
gc.collect()
print(instance() is not None, card.info().deviceName.data() == name)
del card
gc.collect()
print(instance())
"""


class TestLedgerEldritchAdapter(BaseTest):
  """A program picks the graphics card to draw with."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  def _createVulkan(self) -> Any:
    """New parameters of Vulkan; the test is skipped where this Qt has
    none."""
    from cutienator.QtGui import QRhiVulkanInitParams
    try:
      return QRhiVulkanInitParams()
    except NotImplementedError:
      self.skipTest('this Qt has no Vulkan, or Summon found no headers')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """QRhiAdapter is in the package of QtGui, and a program cannot make
    one."""
    from cutienator import QtGui
    from cutienator.cute import EldritchError, MetaCute
    self.assertIn('QRhiAdapter', QtGui.__all__)
    self.assertEqual(QtGui.QRhiAdapter.__qt_class__, 'QRhiAdapter')
    self.assertTrue(MetaCute.isEldritch(QtGui.QRhiAdapter))
    with self.assertRaises(EldritchError):
      QtGui.QRhiAdapter()

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """The rituals the class names and those 'enumerateAdapters' and
    'fromRhiAdapter' name are written once and have their sigils."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    rituals = os.path.join(package, 'occult', 'rituals')
    added = (*_ADDED, ('QtGui', 'q_rhi_adapter', (
      'ritual_cute_rhi_adapter_info', 'ritual_cute_rhi_adapter_drop')))
    for part, stem, names in added:
      with open(os.path.join(package, part, '_%s.py' % stem)) as file:
        text = file.read()
      path = os.path.join(rituals, '%sRituals' % part, stem)
      with open('%s.json' % path) as file:
        sigils = json.load(file)['sigils']
      with open('%s.cpp' % path) as file:
        written = file.read()
      for name in names:
        self.assertIn("'%s'" % name, text)
        self.assertIn(name, sigils)
        self.assertEqual(written.count('%s(' % name), 1, name)
      if stem == 'q_rhi_adapter':
        self.assertEqual(set(sigils), set(
            re.findall(r'(ritual_cute_\w+)\(', written)))

  def test_a_qrhi_leaves_nothing_out(self) -> None:
    """The docstring of QRhi names what it has, and no section says that
    something is left out."""
    from cutienator.QtGui import QRhi
    self.assertIn("'enumerateAdapters'", QRhi.__doc__)
    self.assertNotIn('What is left out', QRhi.__doc__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhi.enumerateAdapters # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_who_has_no_cards(self) -> None:
    """OpenGL and the Null backend give an empty list, whatever their
    parameters name, and so does Metal, which takes None."""
    from cutienator.QtGui import QRhi, QRhiGles2InitParams
    from cutienator.QtGui import QRhiNullInitParams, QRhiNullNativeHandles
    impl = QRhi.Implementation
    for given in (
        (impl.Null, None), (impl.Null, QRhiNullInitParams()),
        (impl.Null, None, None),
        (impl.Null, None, QRhiNullNativeHandles()),
        (impl.OpenGLES2, QRhiGles2InitParams()),
        (impl.OpenGLES2, QRhiGles2InitParams(), None),
        (impl.Metal, None)):
      self.assertEqual(QRhi.enumerateAdapters(*given), [])

  def test_it_wants_the_structs_of_its_backend(self) -> None:
    """Parameters and handles of another backend are refused before Qt
    reads them."""
    from cutienator.QtGui import QRhi, QRhiGles2InitParams
    from cutienator.QtGui import QRhiGles2NativeHandles, QRhiNullInitParams
    impl = QRhi.Implementation
    for backend, params in (
        (impl.Vulkan, None), (impl.Vulkan, QRhiNullInitParams()),
        (impl.OpenGLES2, None), (impl.D3D11, None), (impl.D3D12, None),
        (impl.Null, QRhiGles2InitParams())):
      with self.assertRaises(TypeException) as caught:
        QRhi.enumerateAdapters(backend, params)
      self.assertIn("'params'", str(caught.exception))
    with self.assertRaises(TypeException) as caught:
      QRhi.enumerateAdapters(impl.Null, None, QRhiGles2NativeHandles())
    self.assertIn("'nativeHandles'", str(caught.exception))

  def test_vulkan_wants_an_instance_that_is_there(self) -> None:
    """With no instance, or one that was never created, Qt would end the
    program: ValueError."""
    from cutienator.QtGui import QRhi, QVulkanInstance
    params = self._createVulkan()
    for inst in (None, QVulkanInstance()):
      params.inst = inst
      with self.assertRaises(ValueError) as caught:
        QRhi.enumerateAdapters(QRhi.Implementation.Vulkan, params)
      self.assertIn("'inst'", str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhi.create and Qt Quick # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_create_wants_a_card_of_its_backend(self) -> None:
    """'create' takes None for the card in each of its forms, and refuses
    what is no card, and a card asked of another backend. Shown with a cute
    object that stands for no card, as it is refused before Qt is asked."""
    from cutienator.QtGui import QRhi, QRhiAdapter, QRhiNullInitParams
    from cutienator.QtGui import QRhiNullNativeHandles
    null, none = QRhi.Implementation.Null, QRhi.Flag.NULL
    for params in (None, QRhiNullInitParams()):
      for handles in (None, QRhiNullNativeHandles()):
        rhi = QRhi.create(null, params, none, handles, None)
        self.assertIsInstance(rhi, QRhi)
    with self.assertRaises(DispatchException):
      QRhi.create(null, None, none, None, 3)
    with self.assertRaises(TypeException):
      QRhi.create(null, None, adapter=3)
    card = QRhiAdapter.__new__(QRhiAdapter)
    card.__asked_backend__ = QRhi.Implementation.D3D12
    with self.assertRaises(ValueError) as caught:
      QRhi.create(null, None, none, None, card)
    self.assertIn("'D3D12'", str(caught.exception))
    self.assertIn("'Null'", str(caught.exception))

  def test_qt_quick_takes_a_card(self) -> None:
    """'QQuickGraphicsDevice.fromRhiAdapter' takes None, which leaves the
    choice to Qt, and nothing but a card."""
    from cutienator.QtQuick import QQuickGraphicsDevice
    device = QQuickGraphicsDevice.fromRhiAdapter(None)
    self.assertIsInstance(device, QQuickGraphicsDevice)
    self.assertFalse(device.isNull())
    with self.assertRaises(DispatchException):
      QQuickGraphicsDevice.fromRhiAdapter(7)

  def test_a_program_picks_a_card(self) -> None:
    """Vulkan on the processor gives one card, which says what it is, a
    QRhi draws with it, handles ask for it alone, another QVulkanInstance
    is refused, and it holds its instance until it goes."""
    self._createVulkan()
    here = os.path.dirname(os.path.abspath(__file__))
    tool = os.path.join(here, '..', 'bin', 'software_vulkan.py')
    driver = '/usr/share/vulkan/icd.d/lvp_icd.json'
    if not os.path.isfile(driver) or shutil.which('qmake6') is None:
      self.skipTest("Mesa's Vulkan for the processor is not here")
    done = subprocess.run(
        [sys.executable, '-B', tool, '-c', _PICKS],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
    errors = done.stderr.decode()
    if 'does not compile' in errors:
      self.skipTest("the compiler found no headers of Qt or Vulkan")
    self.assertEqual(done.returncode, 0, errors)
    self.assertEqual(done.stdout.decode().split('\n')[:-1], [
      '1 True', 'True', 'True', '1', '0', 'True', 'True True', 'None'])
