"""
TestLedgerEldritchPlatform tests what was written by hand on 2026-12-15 so
that a program makes a QRhi that draws by Vulkan, Direct 3D or Metal: the
thirteen structs of QtGui for it, the parameters a QRhi is made with and
the handles it draws with, 'create', 'probe', 'nativeHandles' and
'setQueueSubmitParams' of QRhi, and 'nativeHandles' of QRhiCommandBuffer
and QRhiRenderPassDescriptor. They run against the real target files. Qt
has Direct 3D on Windows alone and Metal on Apple's systems alone, and the
structs of Vulkan are there where the computer had Vulkan's headers when
cutienator was summoned: each is tested where it is. No QRhi of any of them
is made here: none of Qt's platforms for a machine without a display has
Vulkan, and where there is a display it is never used. Handles a QRhi gives
are shown on structs put inside a QRhi of the Null backend by hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import inspect
import json
import os
import re
import subprocess
import sys
import textwrap
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.desc import ReadOnlyError
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The kinds of members: what one just made holds, what a member takes, and
#  what it refuses with which exception.
_HANDLE = (
  0, (1, 2 ** 64 - 1, 0),
  ((-1, OverflowError), (2 ** 64, OverflowError), (None, TypeException),
   (True, TypeException), (1.0, TypeException)))
_ADDRESS = (
  None, (1, 2 ** 64 - 1, None),
  ((-1, OverflowError), (2 ** 64, OverflowError), ('1', TypeException),
   (True, TypeException)))
_UNSIGNED = (
  0, (1, 2 ** 32 - 1, 0),
  ((-1, OverflowError), (2 ** 32, OverflowError), (None, TypeException),
   (False, TypeException)))
_SIGNED = (
  0, (1, -2 ** 31, 2 ** 31 - 1, 0),
  ((2 ** 31, OverflowError), (-2 ** 31 - 1, OverflowError),
   (None, TypeException), (True, TypeException)))
_BOOL = (
  False, (True, False), ((1, TypeException), (None, TypeException)))

#  Each class: the class it is built on, the stem of its ritual file, how
#  many rituals it has, and its members that are numbers or addresses. The
#  system comes first: where Qt has it.
_CLASSES = (
  ('vulkan', 'QRhiVulkanInitParams', 'QRhiInitParams',
   'q_rhi_vulkan_init_params', 11, ()),
  ('vulkan', 'QRhiVulkanNativeHandles', 'QRhiNativeHandles',
   'q_rhi_vulkan_native_handles', 17, (
     ('physDev', _HANDLE), ('dev', _HANDLE),
     ('gfxQueueFamilyIdx', _UNSIGNED), ('gfxQueueIdx', _UNSIGNED),
     ('vmemAllocator', _ADDRESS), ('gfxQueue', _HANDLE))),
  ('vulkan', 'QRhiVulkanCommandBufferNativeHandles', 'QRhiNativeHandles',
   'q_rhi_vulkan_command_buffer_native_handles', 5, (
     ('commandBuffer', _HANDLE),)),
  ('vulkan', 'QRhiVulkanRenderPassNativeHandles', 'QRhiNativeHandles',
   'q_rhi_vulkan_render_pass_native_handles', 5, (
     ('renderPass', _HANDLE),)),
  ('vulkan', 'QRhiVulkanQueueSubmitParams', 'QRhiNativeHandles',
   'q_rhi_vulkan_queue_submit_params', 12, ()),
  ('win32', 'QRhiD3D11InitParams', 'QRhiInitParams',
   'q_rhi_d3_d11_init_params', 5, (('enableDebugLayer', _BOOL),)),
  ('win32', 'QRhiD3D11NativeHandles', 'QRhiNativeHandles',
   'q_rhi_d3_d11_native_handles', 13, (
     ('dev', _ADDRESS), ('context', _ADDRESS), ('featureLevel', _SIGNED),
     ('adapterLuidLow', _UNSIGNED), ('adapterLuidHigh', _SIGNED))),
  ('win32', 'QRhiD3D12InitParams', 'QRhiInitParams',
   'q_rhi_d3_d12_init_params', 5, (('enableDebugLayer', _BOOL),)),
  ('win32', 'QRhiD3D12NativeHandles', 'QRhiNativeHandles',
   'q_rhi_d3_d12_native_handles', 13, (
     ('dev', _ADDRESS), ('minimumFeatureLevel', _SIGNED),
     ('adapterLuidLow', _UNSIGNED), ('adapterLuidHigh', _SIGNED),
     ('commandQueue', _ADDRESS))),
  ('win32', 'QRhiD3D12CommandBufferNativeHandles', 'QRhiNativeHandles',
   'q_rhi_d3_d12_command_buffer_native_handles', 5, (
     ('commandList', _ADDRESS),)),
  ('darwin', 'QRhiMetalInitParams', 'QRhiInitParams',
   'q_rhi_metal_init_params', 3, ()),
  ('darwin', 'QRhiMetalNativeHandles', 'QRhiNativeHandles',
   'q_rhi_metal_native_handles', 7, (
     ('dev', _ADDRESS), ('cmdQueue', _ADDRESS))),
  ('darwin', 'QRhiMetalCommandBufferNativeHandles', 'QRhiNativeHandles',
   'q_rhi_metal_command_buffer_native_handles', 7, (
     ('commandBuffer', _ADDRESS), ('encoder', _ADDRESS))),
)

#  The three classes of each backend, by the name of the backend.
_BACKENDS = (
  ('Null', 'QRhiNullInitParams', 'QRhiNullNativeHandles', None),
  ('Vulkan', 'QRhiVulkanInitParams', 'QRhiVulkanNativeHandles',
   'QRhiVulkanCommandBufferNativeHandles'),
  ('OpenGLES2', 'QRhiGles2InitParams', 'QRhiGles2NativeHandles', None),
  ('D3D11', 'QRhiD3D11InitParams', 'QRhiD3D11NativeHandles', None),
  ('Metal', 'QRhiMetalInitParams', 'QRhiMetalNativeHandles',
   'QRhiMetalCommandBufferNativeHandles'),
  ('D3D12', 'QRhiD3D12InitParams', 'QRhiD3D12NativeHandles',
   'QRhiD3D12CommandBufferNativeHandles'),
)

#  What a program of its own runs, where no display is to be found.
_NO_DISPLAY = """
import sys
from cutienator.QtGui import QGuiApplication, QRhi, QRhiVulkanInitParams
from cutienator.QtGui import QVulkanInstance
app = QGuiApplication(sys.argv[:1])
rhi = None
%s
print(instance.isValid(), rhi)
params = QRhiVulkanInitParams()
params.inst = instance
print(QRhi.create(QRhi.Implementation.Vulkan, params))
print(QRhi.probe(QRhi.Implementation.Vulkan, params))
print(len(QRhi._cuteRhiKept()[0]))
"""


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


def _countKept() -> int:
  """How many QRhi are there that 'QRhi.create' keeps something for."""
  from cutienator.QtGui import QRhi
  return len(QRhi._cuteRhiKept()[0])


class TestLedgerEldritchPlatform(BaseTest):
  """A program makes a QRhi that draws by Vulkan, Direct 3D or Metal."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and whether the structs of Vulkan are here."""
    from cutienator.QtGui import QRhiVulkanInitParams
    cls.app = _app()
    try:
      QRhiVulkanInitParams()
    except NotImplementedError:
      cls.vulkan = False
    else:
      cls.vulkan = True

  def setUp(self) -> None:
    """Nothing of an earlier test is left."""
    gc.collect()

  def _isHere(self, system: str) -> bool:
    """Whether Qt has the structs of a graphics API on this computer."""
    if system == 'vulkan':
      return self.vulkan
    return True if sys.platform == system else False

  def _wantVulkan(self) -> None:
    """Skips a test where the structs of Vulkan are not here."""
    if not self.vulkan:
      self.skipTest('this Qt has no Vulkan, or Summon found no headers')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_class_is_there_on_its_system(self) -> None:
    """The thirteen classes are in the package of QtGui, each built on the
    cute class of Qt's base. A program makes one, and copies it, where Qt
    has it; elsewhere making one raises NotImplementedError at once."""
    from cutienator import QtGui
    from cutienator.cute import MetaCute
    for system, name, base, _, __, ___ in _CLASSES:
      self.assertIn(name, QtGui.__all__)
      cls = getattr(QtGui, name)
      self.assertEqual(cls.__qt_class__, name)
      self.assertFalse(MetaCute.isEldritch(cls), name)
      self.assertEqual(cls.__mro__[1].__name__, base)
      if not self._isHere(system):
        with self.assertRaises(NotImplementedError, msg=name):
          cls()
        continue
      made = cls()
      for other in (cls(made), copy.copy(made), copy.deepcopy(made)):
        self.assertIs(type(other), cls)
        self.assertNotEqual(
            other.uglySide.getAddress(), made.uglySide.getAddress())
      with self.assertRaises(TypeError, msg=name):
        cls(getattr(QtGui, base)())

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the thirteen class files name is in the sigil file of
    the class, every sigil there is named and written once, and all of a
    ritual file is behind Qt's own test for the graphics API."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    tests = dict(
        vulkan='QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)',
        win32='defined(Q_OS_WIN)', darwin='QT_CONFIG(metal)')
    for system, name, _, stem, count, __ in _CLASSES:
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = set(json.load(file)['sigils'])
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        written = file.read()
      self.assertEqual(named, sigils, name)
      self.assertEqual(len(named), count, name)
      for ritual in sigils:
        self.assertEqual(written.count('%s(' % ritual), 1, ritual)
      first, _, rest = written.partition('\n#if %s\n' % tests[system])
      self.assertNotIn('extern "C"', first, name)
      self.assertTrue(
          rest.endswith('\n#endif  // %s\n' % tests[system]), name)

  def test_the_numbers_of_every_struct(self) -> None:
    """Every member that is a number or an address holds nothing in a new
    struct, gives back what it is set to, goes along into a copy, and
    refuses what does not fit, which changes nothing."""
    from cutienator import QtGui
    seen = 0
    for system, name, _, __, ___, members in _CLASSES:
      if not self._isHere(system):
        continue
      one = getattr(QtGui, name)()
      for member, (first, taken, refused) in members:
        self.assertEqual(getattr(one, member), first, member)
        for value in taken:
          setattr(one, member, value)
          self.assertEqual(getattr(one, member), value, member)
          self.assertEqual(getattr(copy.copy(one), member), value, member)
        last = getattr(one, member)
        for value, exception in refused:
          with self.assertRaises(exception, msg=member):
            setattr(one, member, value)
        self.assertEqual(getattr(one, member), last, member)
        seen += 1
        if first is None:
          #  An address of 0 is no address.
          setattr(one, member, 0)
          self.assertIsNone(getattr(one, member), member)
      #  Each member is one of its own: set apart, none touches another.
      for number, (member, (_, taken, __)) in enumerate(members):
        setattr(one, member, taken[0])
        for later, (rest, (first, _, __)) in enumerate(members):
          if later > number:
            self.assertFalse(getattr(one, rest), rest)
    if self.vulkan:
      self.assertGreaterEqual(seen, 8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhiVulkanInitParams # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_parameters_of_vulkan(self) -> None:
    """New ones name nothing; the instance and the window come back as the
    very cute objects that were set, and the parameters hold them, as a
    copy does, until they go."""
    self._wantVulkan()
    from cutienator.QtGui import QRhiVulkanInitParams, QVulkanInstance
    from cutienator.QtGui import QWindow
    params = QRhiVulkanInitParams()
    self.assertIsNone(params.inst)
    self.assertIsNone(params.window)
    self.assertEqual(len(params.deviceExtensions), 0)
    params.inst, params.window = QVulkanInstance(), QWindow()
    inst, window = weakref.ref(params.inst), weakref.ref(params.window)
    gc.collect()
    self.assertIsInstance(inst(), QVulkanInstance)
    self.assertIsInstance(window(), QWindow)
    other = copy.copy(params)
    self.assertIs(other.inst, inst())
    self.assertIs(other.window, window())
    for name, wrong in (
        ('inst', window()), ('inst', 3), ('window', inst()),
        ('deviceExtensions', None), ('deviceExtensions', 'VK_one')):
      with self.assertRaises(TypeException, msg=name):
        setattr(params, name, wrong)
    self.assertIs(params.inst, inst())
    del params
    gc.collect()
    self.assertIsNot(inst(), None)
    other.inst = None
    gc.collect()
    self.assertIsNone(other.inst)
    self.assertIsNone(inst())

  def test_the_extensions_are_read_in_place(self) -> None:
    """A list of Python is taken, a change made through 'deviceExtensions'
    changes the parameters, and a copy has a list of its own."""
    self._wantVulkan()
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QRhiVulkanInitParams
    params = QRhiVulkanInitParams()
    params.deviceExtensions = [QByteArray('VK_one')]
    params.deviceExtensions.append(QByteArray('VK_two'))
    self.assertEqual(
        [one.data() for one in params.deviceExtensions],
        [b'VK_one', b'VK_two'])
    other = QRhiVulkanInitParams(params)
    params.deviceExtensions = ()
    self.assertEqual(len(params.deviceExtensions), 0)
    self.assertEqual(len(other.deviceExtensions), 2)
    with self.assertRaises(TypeError):
      params.deviceExtensions = ['VK_one']

  def test_what_a_qrhi_would_like(self) -> None:
    """Both static functions give the names of extensions of Vulkan, which
    'setExtensions' of a QVulkanInstance takes as they are."""
    self._wantVulkan()
    from cutienator.QtGui import QRhiVulkanInitParams, QVulkanInstance
    wanted = QRhiVulkanInitParams.preferredInstanceExtensions()
    self.assertIn(
        b'VK_KHR_get_physical_device_properties2',
        [one.data() for one in wanted])
    inst = QVulkanInstance()
    inst.setExtensions(wanted)
    self.assertEqual(len(inst.extensions()), len(wanted))
    device = QRhiVulkanInitParams.preferredExtensionsForImportedDevice()
    self.assertIn(b'VK_KHR_swapchain', [one.data() for one in device])

  def test_with_no_vulkan_there_is_no_qrhi(self) -> None:
    """The example in the docstring, in a program that finds no display:
    Qt makes no instance, and no QRhi, and nothing is kept for one."""
    self._wantVulkan()
    from cutienator.QtGui import QRhiVulkanInitParams
    doc = inspect.cleandoc(QRhiVulkanInitParams.__doc__)
    block, = [one for one in doc.split('What exists')[0].split('\n\n')
              if one.startswith('  ')]
    here = os.path.dirname(os.path.abspath(__file__))
    env = {key: value for key, value in os.environ.items()
           if key not in ('DISPLAY', 'WAYLAND_DISPLAY')}
    env['QT_QPA_PLATFORM'] = 'offscreen'
    env['PYTHONPATH'] = os.pathsep.join(
        (os.path.join(here, '..', 'src'), env.get('PYTHONPATH', '')))
    done = subprocess.run(
        [sys.executable, '-B', '-c', _NO_DISPLAY % textwrap.dedent(block)],
        env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode())
    self.assertEqual(done.stdout.decode().split('\n')[:4], [
      'False None', 'None', 'False', '0'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhi.create and QRhi.probe # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_classes_of_each_backend(self) -> None:
    """Each of the six backends has its parameters and its handles, and
    three of them have handles of a command buffer."""
    from cutienator import QtGui
    from cutienator.QtGui import QRhi
    self.assertEqual(len([*QRhi.Implementation]), len(_BACKENDS))
    for name, *classes in _BACKENDS:
      impl = getattr(QRhi.Implementation, name)
      self.assertEqual(QRhi._structsOf(impl), (*(
          None if one is None else getattr(QtGui, one)
          for one in classes),))

  def test_create_wants_the_parameters_of_its_backend(self) -> None:
    """'create' and 'probe' refuse None and the parameters of another
    backend before Qt reads them. Metal alone takes None beside the Null
    backend; where Qt has no Metal there is no QRhi."""
    from cutienator.QtGui import QRhi, QRhiInitParams, QRhiNullInitParams
    before = _countKept()
    for name in ('Vulkan', 'D3D11', 'D3D12', 'Metal'):
      impl = getattr(QRhi.Implementation, name)
      for function in (QRhi.create, QRhi.probe):
        for params in (None, QRhiInitParams(), QRhiNullInitParams()):
          if params is None and name == 'Metal':
            continue
          with self.assertRaises(TypeException, msg=name) as caught:
            function(impl, params)
          self.assertIn("'params'", str(caught.exception))
    if sys.platform != 'darwin':
      self.assertIsNone(QRhi.create(QRhi.Implementation.Metal, None))
      self.assertIs(QRhi.probe(QRhi.Implementation.Metal, None), False)
    self.assertEqual(_countKept(), before)

  def test_create_wants_an_instance_of_vulkan(self) -> None:
    """With no 'inst' Qt would end the program where it can make none
    itself: ValueError. With an instance that was never created there is no
    QRhi. Handles of another backend are refused, its own taken."""
    self._wantVulkan()
    from cutienator.QtGui import QRhi, QRhiNullNativeHandles
    from cutienator.QtGui import QRhiVulkanInitParams
    from cutienator.QtGui import QRhiVulkanNativeHandles, QVulkanInstance
    vulkan, before = QRhi.Implementation.Vulkan, _countKept()
    params = QRhiVulkanInitParams()
    for function in (QRhi.create, QRhi.probe):
      with self.assertRaises(ValueError) as caught:
        function(vulkan, params)
      self.assertIn("'inst'", str(caught.exception))
    params.inst = QVulkanInstance()
    self.assertIsNone(QRhi.create(vulkan, params))
    self.assertIs(QRhi.probe(vulkan, params), False)
    none = QRhi.Flag.NULL
    self.assertIsNone(
        QRhi.create(vulkan, params, none, QRhiVulkanNativeHandles()))
    with self.assertRaises(TypeException) as caught:
      QRhi.create(vulkan, params, none, QRhiNullNativeHandles())
    self.assertIn("'importDevice'", str(caught.exception))
    self.assertEqual(_countKept(), before)

  def test_create_wants_a_window_that_is_there(self) -> None:
    """A window Qt has removed is refused with RuntimeError."""
    self._wantVulkan()
    from cutienator.QtCore import QCoreApplication, QEvent
    from cutienator.QtGui import QRhi, QRhiVulkanInitParams
    from cutienator.QtGui import QVulkanInstance, QWindow
    params = QRhiVulkanInitParams()
    params.inst, params.window = QVulkanInstance(), QWindow()
    params.window.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    for function in (QRhi.create, QRhi.probe):
      with self.assertRaises(RuntimeError):
        function(QRhi.Implementation.Vulkan, params)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The handles  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_handles_inside_a_qrhi_are_for_reading(self) -> None:
    """The handles a QRhi gives are inside it: they keep it alive, every
    member is read there and none can be set, and a copy is the program's
    own. 'inst' gives the cute object of the instance."""
    self._wantVulkan()
    from cutienator.QtGui import QRhi, QRhiVulkanNativeHandles
    from cutienator.QtGui import QVulkanInstance
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    own = QRhiVulkanNativeHandles()
    own.physDev, own.gfxQueue, own.inst = 11, 12, QVulkanInstance()
    inside = QRhiVulkanNativeHandles._cuteInside(
        own.uglySide.getAddress(), rhi)
    self.assertEqual((inside.physDev, inside.gfxQueue), (11, 12))
    self.assertIs(inside.inst, own.inst)
    for name, value in (
        ('physDev', 1), ('dev', 1), ('gfxQueueFamilyIdx', 1),
        ('gfxQueueIdx', 1), ('vmemAllocator', 1), ('vmemAllocator', None),
        ('vmemAllocator', 'x'), ('gfxQueue', 1), ('inst', None),
        ('inst', QVulkanInstance())):
      with self.assertRaises(ReadOnlyError, msg=name):
        setattr(inside, name, value)
    self.assertEqual((inside.physDev, inside.dev), (11, 0))
    other = copy.copy(inside)
    other.physDev = 13
    self.assertEqual((other.physDev, inside.physDev), (13, 11))
    self.assertIs(other.inst, own.inst)
    seen = weakref.ref(rhi)
    del rhi
    gc.collect()
    self.assertIsNot(seen(), None)
    del inside
    gc.collect()
    self.assertIsNone(seen())

  def test_handles_of_a_frame(self) -> None:
    """'nativeHandles' of a command buffer gives the class of its graphics
    API, and that of a render pass descriptor the one of Vulkan. Shown with
    a QRhi of the Null backend that is made to answer as one of Vulkan
    would, as none is here."""
    self._wantVulkan()
    from cutienator.occult import Ugly
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhi, QRhiColorAttachment, QRhiTexture
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    from cutienator.QtGui import QRhiVulkanCommandBufferNativeHandles
    from cutienator.QtGui import QRhiVulkanRenderPassNativeHandles
    commands = QRhiVulkanCommandBufferNativeHandles()
    commands.commandBuffer = 21
    renderPass = QRhiVulkanRenderPassNativeHandles()
    renderPass.renderPass = 22
    answers = {
      'ritual_cute_rhi_command_buffer_native_handles':
          commands.uglySide.getAddress(),
      'ritual_cute_rhi_render_pass_native_handles':
          renderPass.uglySide.getAddress(),
      'ritual_cute_rhi_backend': QRhi.Implementation.Vulkan.value,
    }
    call = Ugly.call

    def answered(ugly: Any, ritual: str, *args: Any) -> Any:
      """Answers as Vulkan would, and runs every other ritual."""
      if ritual in answers:
        return answers[ritual]
      return call(ugly, ritual, *args)

    rhi = QRhi.create(QRhi.Implementation.Null, None)
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(4, 4), 1,
        QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    target = rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture)))
    descriptor = target.newCompatibleRenderPassDescriptor()
    _, cb = rhi.beginOffscreenFrame()
    with mock.patch.object(Ugly, 'call', answered):
      ofFrame, ofPass = cb.nativeHandles(), descriptor.nativeHandles()
    self.assertIs(type(ofFrame), QRhiVulkanCommandBufferNativeHandles)
    self.assertIs(ofFrame.__held_inside__, cb)
    self.assertEqual(ofFrame.commandBuffer, 21)
    self.assertIs(type(ofPass), QRhiVulkanRenderPassNativeHandles)
    self.assertIs(ofPass.__held_inside__, descriptor)
    self.assertEqual(ofPass.renderPass, 22)
    for one, name in ((ofFrame, 'commandBuffer'), (ofPass, 'renderPass')):
      with self.assertRaises(ReadOnlyError):
        setattr(one, name, 1)
    self.assertIsNone(cb.nativeHandles())
    self.assertIsNone(descriptor.nativeHandles())
    rhi.endOffscreenFrame()
    for one in (descriptor, target, texture):
      one.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhiVulkanQueueSubmitParams  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_semaphores(self) -> None:
    """A list or tuple of whole numbers is set, the count follows, a tuple
    is read, and a copy goes on naming what it named."""
    self._wantVulkan()
    from cutienator.QtGui import QRhiVulkanQueueSubmitParams
    for name in ('wait', 'signal', 'presentWait'):
      semaphores, count = '%sSemaphores' % name, '%sSemaphoreCount' % name
      params = QRhiVulkanQueueSubmitParams()
      self.assertEqual(getattr(params, semaphores), ())
      self.assertEqual(getattr(params, count), 0)
      setattr(params, semaphores, [1, 2 ** 64 - 1])
      other = copy.copy(params)
      setattr(params, semaphores, (3,))
      self.assertEqual(getattr(params, semaphores), (3,))
      self.assertEqual(getattr(params, count), 1)
      rest = {'wait', 'signal', 'presentWait'} - {name}
      for one in rest:
        self.assertEqual(getattr(params, '%sSemaphores' % one), ())
      del params
      gc.collect()
      self.assertEqual(getattr(other, semaphores), (1, 2 ** 64 - 1))
      self.assertEqual(getattr(other, count), 2)
      setattr(other, semaphores, [])
      self.assertEqual(getattr(other, semaphores), ())
      self.assertEqual(getattr(other, count), 0)

  def test_what_is_no_semaphore_is_refused(self) -> None:
    """A semaphore of 0, a number no handle can be, and what is no list of
    whole numbers are refused, and nothing is written; the count cannot be
    set."""
    self._wantVulkan()
    from cutienator.QtGui import QRhiVulkanQueueSubmitParams
    params = QRhiVulkanQueueSubmitParams()
    params.waitSemaphores = [5]
    for wrong, exception in (
        ([7, 0], ValueError), ([7, -1], OverflowError),
        ([2 ** 64], OverflowError), ([7, None], TypeException),
        ([True], TypeException), (None, TypeException), (7, TypeException),
        (b'ab', TypeException), ({7}, TypeException)):
      with self.assertRaises(exception):
        params.waitSemaphores = wrong
      self.assertEqual(params.waitSemaphores, (5,))
    with self.assertRaises(ReadOnlyError):
      params.waitSemaphoreCount = 2
    self.assertEqual(params.waitSemaphoreCount, 1)

  def test_a_qrhi_takes_the_semaphores(self) -> None:
    """'setQueueSubmitParams' takes them and None, and nothing else: Qt
    would read it as semaphores all the same. Every backend but Vulkan does
    nothing with them."""
    self._wantVulkan()
    from cutienator.QtGui import QRhi, QRhiNativeHandles
    from cutienator.QtGui import QRhiNullNativeHandles
    from cutienator.QtGui import QRhiVulkanNativeHandles
    from cutienator.QtGui import QRhiVulkanQueueSubmitParams
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    params = QRhiVulkanQueueSubmitParams()
    params.signalSemaphores = [5]
    self.assertIsNone(rhi.setQueueSubmitParams(params))
    self.assertIsNone(rhi.setQueueSubmitParams(None))
    for wrong in (
        QRhiNativeHandles(), QRhiNullNativeHandles(),
        QRhiVulkanNativeHandles(), [5]):
      with self.assertRaises(DispatchException):
        rhi.setQueueSubmitParams(wrong)
    self.assertEqual(params.signalSemaphores, (5,))
    self.assertIs(rhi.finish(), QRhi.FrameOpResult.FrameOpSuccess)
