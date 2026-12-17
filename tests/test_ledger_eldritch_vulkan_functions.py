"""
TestLedgerEldritchVulkanFunctions tests what was written by hand on
2026-12-17: QVulkanFunctions and QVulkanDeviceFunctions of QtGui, the
functions of Vulkan itself, which 'functions' and 'deviceFunctions' of
QVulkanInstance give, and their base class VulkanCalls. They run against the
real target files. Qt's platform 'offscreen' has no Vulkan, so the checks
each function makes are shown with stand-ins, and four tests run a program
that uses Vulkan on the processor, with no display and no graphics card,
where 'bin/software_vulkan.py' can: the last of them draws a triangle in a
QVulkanWindow.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import ctypes
import gc
import json
import os
import re
import shutil
import subprocess
import sys
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, List, Tuple

#  The two classes: the stem of their files, and how many functions of
#  Vulkan each has.
_CLASSES = {
  'QVulkanFunctions': ('q_vulkan_functions', 26),
  'QVulkanDeviceFunctions': ('q_vulkan_device_functions', 204),
}

#  What the programs of their own begin with: structs of Vulkan as 'ctypes'
#  has them, an instance, a device, and a buffer with its memory.
_START = """
import ctypes, gc, sys, weakref
from cutienator.QtCore import QVersionNumber
from cutienator.QtGui import QGuiApplication, QVulkanInstance
app = QGuiApplication(sys.argv[:1])
U32, U64, INT, PTR = (
    ctypes.c_uint32, ctypes.c_uint64, ctypes.c_int, ctypes.c_void_p)
HEAD = (('sType', INT), ('pNext', PTR))

def said(call):
  try:
    return call()
  except Exception as error:
    return type(error).__name__

def struct(*fields):
  return type('Struct', (ctypes.Structure,), {'_fields_': [*fields]})

QueueInfo = struct(
    *HEAD, ('flags', U32), ('family', U32), ('count', U32),
    ('priorities', ctypes.POINTER(ctypes.c_float)))
DeviceInfo = struct(
    *HEAD, ('flags', U32), ('queues', U32),
    ('pQueues', ctypes.POINTER(QueueInfo)), ('layers', U32),
    ('pLayers', PTR), ('extensions', U32), ('pExtensions', PTR),
    ('features', PTR))
BufferInfo = struct(
    *HEAD, ('flags', U32), ('size', U64), ('usage', U32), ('sharing', INT),
    ('families', U32), ('pFamilies', PTR))
Needs = struct(('size', U64), ('alignment', U64), ('types', U32))
Memories = struct(
    ('types', U32), ('type', struct(('flags', U32), ('heap', U32)) * 32),
    ('heaps', U32), ('heap', struct(('size', U64), ('flags', U32)) * 16))
AllocateInfo = struct(*HEAD, ('size', U64), ('type', U32))
PoolInfo = struct(*HEAD, ('flags', U32), ('family', U32))
CommandsInfo = struct(*HEAD, ('pool', U64), ('level', INT), ('count', U32))
BeginInfo = struct(*HEAD, ('flags', U32), ('inherits', PTR))
Copy = struct(('source', U64), ('target', U64), ('size', U64))
Submit = struct(
    *HEAD, ('waits', U32), ('pWaits', PTR), ('pStages', PTR),
    ('commands', U32), ('pCommands', PTR), ('signals', U32),
    ('pSignals', PTR))
FenceInfo = struct(*HEAD, ('flags', U32))

def makeInstance(version=None):
  instance = QVulkanInstance()
  instance.setApiVersion(version or instance.supportedApiVersion())
  assert instance.create()
  return instance

def cardOf(instance):
  functions, count = instance.functions(), U32()
  asked = functions.vkEnumeratePhysicalDevices
  assert asked(instance.vkInstance(), count, None) == 0
  cards = (PTR * count.value)()
  assert asked(instance.vkInstance(), count, cards) == 0
  return cards[0]

def makeDevice(instance):
  queue = QueueInfo(2, None, 0, 0, 1, (ctypes.c_float * 1)(1.0))
  info = DeviceInfo(3, None, 0, 1, ctypes.pointer(queue))
  result, device = instance.functions().vkCreateDevice(
      cardOf(instance), info, None)
  assert result == 0 and device
  return device

def makeBuffer(instance, device, size, usage):
  work, needs, have = instance.deviceFunctions(device), Needs(), Memories()
  result, buffer = work.vkCreateBuffer(
      device, BufferInfo(12, None, 0, size, usage), None)
  assert result == 0 and buffer
  work.vkGetBufferMemoryRequirements(device, buffer, needs)
  instance.functions().vkGetPhysicalDeviceMemoryProperties(
      cardOf(instance), have)
  kind = [i for i in range(have.types)
          if needs.types >> i & 1 and have.type[i].flags & 6 == 6][0]
  result, memory = work.vkAllocateMemory(
      device, AllocateInfo(5, None, needs.size, kind), None)
  assert result == 0
  assert work.vkBindBufferMemory(device, buffer, memory, 0) == 0
  return buffer, memory
"""

#  Bytes into one buffer, copied by Vulkan into another, and read back.
_COPY = """
def copyOne(instance, device, data):
  work, size = instance.deviceFunctions(device), len(data)
  one, first = makeBuffer(instance, device, size, 1)
  two, second = makeBuffer(instance, device, size, 2)
  result, address = work.vkMapMemory(device, first, 0, size, 0)
  ctypes.memmove(address, data, size)
  work.vkUnmapMemory(device, first)
  result, pool = work.vkCreateCommandPool(
      device, PoolInfo(39, None, 0, 0), None)
  commands = (PTR * 1)()
  assert work.vkAllocateCommandBuffers(
      device, CommandsInfo(40, None, pool, 0, 1), commands) == 0
  work.vkBeginCommandBuffer(commands[0], BeginInfo(42))
  work.vkCmdCopyBuffer(commands[0], one, two, 1, Copy(0, 0, size))
  assert work.vkEndCommandBuffer(commands[0]) == 0
  result, fence = work.vkCreateFence(device, FenceInfo(8), None)
  queue = work.vkGetDeviceQueue(device, 0, 0)
  submit = Submit(4, commands=1, pCommands=ctypes.addressof(commands))
  assert work.vkQueueSubmit(queue, 1, submit, fence) == 0
  assert work.vkWaitForFences(device, 1, [fence], True, 10 ** 10) == 0
  result, address = work.vkMapMemory(device, second, 0, size, 0)
  back = ctypes.string_at(address, size)
  work.vkUnmapMemory(device, second)
  work.vkDestroyFence(device, fence, None)
  work.vkDestroyCommandPool(device, pool, None)
  for buffer, memory in ((one, first), (two, second)):
    work.vkDestroyBuffer(device, buffer, None)
    work.vkFreeMemory(device, memory, None)
  return back
"""

#  A QVulkanWindow whose renderer draws a triangle.
_WINDOW = r"""
import time
from cutienator.QtGui import QVulkanWindow, QVulkanWindowRenderer
from cutienator.QtGui import QShader, QShaderKey, QShaderVersion
try:
  from cutienator.QtShaderTools import QShaderBaker
  QShaderBaker().errorMessage()
except (ImportError, NotImplementedError, OSError):
  print('no baker')
  sys.exit()
F, Stage = ctypes.c_float, QShader.Stage
VERTEX = b'''#version 440
void main() {
  vec2 at[3] = vec2[](vec2(0.0, -0.8), vec2(-0.8, 0.8), vec2(0.8, 0.8));
  gl_Position = vec4(at[gl_VertexIndex], 0.0, 1.0);
}
'''
FRAGMENT = b'''#version 440
layout(location = 0) out vec4 color;
layout(push_constant) uniform Given { vec4 tint; } given;
void main() { color = given.tint; }
'''
Shader = struct(*HEAD, ('flags', U32), ('stage', U32), ('module', U64),
                ('name', ctypes.c_char_p), ('special', PTR))
Corners = struct(*HEAD, ('flags', U32), ('bindings', U32),
                 ('pBindings', PTR), ('attributes', U32),
                 ('pAttributes', PTR))
Assembly = struct(*HEAD, ('flags', U32), ('topology', INT),
                  ('restart', U32))
Views = struct(*HEAD, ('flags', U32), ('viewports', U32),
               ('pViewports', PTR), ('scissors', U32), ('pScissors', PTR))
Raster = struct(*HEAD, ('flags', U32), ('clamp', U32), ('discard', U32),
                ('polygon', INT), ('cull', U32), ('front', INT),
                ('bias', U32), ('a', F), ('b', F), ('c', F), ('line', F))
Samples = struct(*HEAD, ('flags', U32), ('samples', INT), ('shading', U32),
                 ('least', F), ('mask', PTR), ('alpha', U32), ('one', U32))
Depth = struct(*HEAD, ('flags', U32), ('numbers', U32 * 19), ('low', F),
               ('high', F))
BlendOne = struct(('enable', U32), ('modes', INT * 6), ('mask', U32))
Blend = struct(*HEAD, ('flags', U32), ('logic', U32), ('op', INT),
               ('count', U32), ('pOnes', ctypes.POINTER(BlendOne)),
               ('constants', F * 4))
Dynamic = struct(*HEAD, ('flags', U32), ('count', U32),
                 ('states', ctypes.POINTER(INT)))
Range = struct(('stages', U32), ('offset', U32), ('size', U32))
Layout = struct(*HEAD, ('flags', U32), ('sets', U32), ('pSets', PTR),
                ('ranges', U32), ('pRanges', ctypes.POINTER(Range)))
Module = struct(*HEAD, ('flags', U32), ('size', ctypes.c_size_t),
                ('code', ctypes.c_char_p))
Pipeline = struct(*HEAD, ('flags', U32), ('count', U32), ('parts', PTR * 10),
                  ('layout', U64), ('renderPass', U64), ('subpass', U32),
                  ('base', U64), ('index', ctypes.c_int32))
Area = struct(('x', INT), ('y', INT), ('width', U32), ('height', U32))
Begin = struct(*HEAD, ('renderPass', U64), ('framebuffer', U64),
               ('area', Area), ('clears', U32), ('pClears', PTR))

def bake(stage, source):
  baker, spirv = QShaderBaker(), QShader.Source.SpirvShader
  baker.setGeneratedShaders([(spirv, 100)])
  baker.setGeneratedShaderVariants([QShader.Variant.StandardShader])
  baker.setSourceString(source, stage)
  done = baker.bake().shader(QShaderKey(spirv, QShaderVersion(100)))
  return bytes(done.shader().data())

class Renderer(QVulkanWindowRenderer):
  def __init__(self, window):
    super().__init__()
    self.window, self.frames, self.log = window, 0, []

  def initResources(self):
    self.log.append('init')
    window, device = self.window, self.window.device()
    self.device = device
    self.work = work = window.vulkanInstance().deviceFunctions(device)
    codes = [bake(Stage.VertexStage, VERTEX),
             bake(Stage.FragmentStage, FRAGMENT)]
    modules = [work.vkCreateShaderModule(
        device, Module(16, None, 0, len(code), code), None)[1]
        for code in codes]
    given = Range(16, 0, 16)
    result, self.layout = work.vkCreatePipelineLayout(
        device, Layout(30, None, 0, 0, None, 1, ctypes.pointer(given)), None)
    one, states = BlendOne(mask=15), (INT * 2)(0, 1)
    parts = [
        (Shader * 2)(*(Shader(18, None, 0, bit, module, b'main', None)
                       for bit, module in zip((1, 16), modules))),
        Corners(19), Assembly(20, None, 0, 3, 0), None,
        Views(22, None, 0, 1, None, 1, None), Raster(23, line=1.0),
        Samples(24, None, 0, 1), Depth(25),
        Blend(26, count=1, pOnes=ctypes.pointer(one)),
        Dynamic(27, None, 0, 2, states)]
    places = (PTR * 10)(*(
        None if part is None else ctypes.addressof(part) for part in parts))
    info = Pipeline(28, None, 0, 2, places, self.layout,
                    window.defaultRenderPass(), 0, 0, -1)
    pipelines = (U64 * 1)()
    print('pipeline', work.vkCreateGraphicsPipelines(
        device, None, 1, info, None, pipelines))
    self.pipeline = pipelines[0]
    for module in modules:
      work.vkDestroyShaderModule(device, module, None)

  def releaseResources(self):
    self.log.append('release')
    self.work.vkDestroyPipeline(self.device, self.pipeline, None)
    self.work.vkDestroyPipelineLayout(self.device, self.layout, None)

  def startNextFrame(self):
    window, work = self.window, self.work
    size = window.swapChainImageSize()
    commands = window.currentCommandBuffer()
    wide, high = size.width(), size.height()
    clears = (F * 12)(0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1)
    work.vkCmdBeginRenderPass(commands, Begin(
        43, None, window.defaultRenderPass(), window.currentFramebuffer(),
        Area(0, 0, wide, high), 2, ctypes.addressof(clears)), 0)
    work.vkCmdBindPipeline(commands, 0, self.pipeline)
    work.vkCmdSetViewport(
        commands, 0, 1, (F * 6)(0, 0, wide, high, 0, 1))
    work.vkCmdSetScissor(commands, 0, 1, Area(0, 0, wide, high))
    work.vkCmdPushConstants(
        commands, self.layout, 16, 0, 16, (F * 4)(1, 0.5, 0, 1))
    work.vkCmdDraw(commands, 3, 1, 0, 0)
    work.vkCmdEndRenderPass(commands)
    self.frames += 1
    window.frameReady()

class Window(QVulkanWindow):
  def createRenderer(self):
    self.mine = Renderer(self)
    return self.mine

def turn(count):
  for _ in range(60):
    app.processEvents()
    if getattr(window, 'mine', None) and window.mine.frames >= count:
      break
    time.sleep(0.02)

instance, window = makeInstance(QVersionNumber(1, 1)), Window()
window.setVulkanInstance(instance)
window.resize(200, 100)
window.show()
turn(1)
image = window.grab()
app.processEvents()
print(image.pixelColor(100, 60).name(), image.pixelColor(5, 5).name())
for y in (20, 50, 80):
  print(''.join('#' if image.pixelColor(x, y).red() > 120 else '.'
                for x in range(5, 200, 10)))
before = window.mine.frames
window.hide()
app.processEvents()
print(window.mine.log)
window.show()
turn(before + 1)
print(window.mine.log, window.mine.frames > before)
"""


class _Ugly:
  """In the place of an Ugly: notes what a ritual is handed."""

  def __init__(self) -> None:
    """No call yet."""
    self.calls = []

  @staticmethod
  def getAddress() -> int:
    """Where the stand-in says it is."""
    return 4096

  def call(self, name: str, *args: Any) -> int:
    """Notes the call."""
    self.calls.append((name, args))
    return 0


class TestLedgerEldritchVulkanFunctions(BaseTest):
  """
  TestLedgerEldritchVulkanFunctions covers QVulkanFunctions and
  QVulkanDeviceFunctions, their base class, and how a QVulkanInstance hands
  them out and lets go of them.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QGuiApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QGuiApplication(sys.argv[:1])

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

  @staticmethod
  def _createFunctions(name: str, **values: Any) -> Any:
    """Gives an object of one of the two classes that stands for no C++
    object, with a stand-in for its Ugly and for Vulkan, which has every
    function but 'vkCmdMissing'."""
    from cutienator import QtGui
    cls = getattr(QtGui, name)
    functions = cls.__new__(cls)
    functions.__ugly_side__ = _Ugly()
    functions.asked = []

    def found(asked: str) -> Any:
      """What Vulkan has by a name."""
      functions.asked.append(asked)
      return None if asked == 'vkCmdMissing' else 8

    functions._findVulkan = found
    for key, value in values.items():
      setattr(functions, key, value)
    return functions

  @staticmethod
  def _readPackage(*parts: str) -> str:
    """Gives the text of a file of cutienator."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, '..', 'src', 'cutienator', *parts)
    with open(path, encoding='utf-8') as file:
      return file.read()

  @staticmethod
  def _nameType(node: Any) -> str:
    """Gives a hint as it is written: 'int' or 'Optional[int]'."""
    if isinstance(node, ast.Name):
      return node.id
    inner = node.slice
    return '%s[%s]' % (node.value.id, getattr(inner, 'value', inner).id)

  @classmethod
  def _readFunctions(cls, name: str) -> Iterator[Tuple[str, List, List]]:
    """Gives each function of Vulkan one of the two classes has: its name,
    its arguments with the words of their types, and the names of the
    arguments in C++, in order."""
    stem = _CLASSES[name][0]
    source = cls._readPackage(
        'occult', 'rituals', 'QtGuiRituals', '%s.cpp' % stem)
    declared = {
      one.group(1): re.findall(r'(\w+)(?:,|\) $)', one.group(2))
      for one in re.finditer(
          r'ritual_cute_(vk\w+)\(([^{]*)\{', source)}
    tree = ast.parse(cls._readPackage('QtGui', '_%s.py' % stem))
    body = [node for node in tree.body if isinstance(node, ast.ClassDef)][0]
    seen = []
    for node in body.body:
      if isinstance(node, ast.FunctionDef) and node.name.startswith('vk'):
        assert node.name not in seen, node.name
        seen.append(node.name)
        args = [(arg.arg, cls._nameType(arg.annotation))
                for arg in node.args.args[1:]]
        yield node.name, args, declared[node.name][1:]

  def _runVulkan(self, program: str) -> List[str]:
    """Gives the lines a program prints that uses Vulkan on the processor;
    the test is skipped where that is not here."""
    self._createVulkan()
    here = os.path.dirname(os.path.abspath(__file__))
    tool = os.path.join(here, '..', 'bin', 'software_vulkan.py')
    driver = '/usr/share/vulkan/icd.d/lvp_icd.json'
    if not os.path.isfile(driver) or shutil.which('qmake6') is None:
      self.skipTest("Mesa's Vulkan for the processor is not here")
    done = subprocess.run(
        [sys.executable, '-B', tool, '-c', program],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
    errors = done.stderr.decode()
    if 'does not compile' in errors:
      self.skipTest('the compiler found no headers of Qt or Vulkan')
    self.assertEqual(done.returncode, 0, errors)
    return done.stdout.decode().split('\n')[:-1]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_classes_are_eldritch(self) -> None:
    """Both are in the package of QtGui, and a program cannot make one."""
    from cutienator import QtGui
    from cutienator.cute import EldritchError, MetaCute
    for name in _CLASSES:
      with self.subTest(name=name):
        cls = getattr(QtGui, name)
        self.assertIn(name, QtGui.__all__)
        self.assertEqual(cls.__qt_class__, name)
        self.assertTrue(MetaCute.isEldritch(cls))
        with self.assertRaises(EldritchError):
          cls()

  def test_every_ritual_has_a_sigil_and_a_function(self) -> None:
    """Each function has the ritual of its name, and each ritual its sigil;
    the one ritual more says how large a struct is."""
    for name, (stem, count) in _CLASSES.items():
      with self.subTest(name=name):
        folder = ('occult', 'rituals', 'QtGuiRituals')
        sigils = json.loads(self._readPackage(
            *folder, '%s.json' % stem))['sigils']
        written = re.findall(
            r'\b(ritual_cute_\w+)\(', self._readPackage(
                *folder, '%s.cpp' % stem))
        self.assertEqual(written, [*sigils])
        functions = [one[0] for one in self._readFunctions(name)]
        self.assertEqual(len(functions), count)
        calling = re.findall(
            r"'(ritual_cute_vk\w+)'", self._readPackage(
                'QtGui', '_%s.py' % stem))
        self.assertEqual(
            calling, ['ritual_cute_%s' % one for one in functions])
        self.assertEqual(
            [one for one in sigils if one != 'ritual_cute_vulkan_size_of'],
            calling)

  def test_every_function_is_named(self) -> None:
    """The docstring of each class names every function it has."""
    from cutienator import QtGui
    for name in _CLASSES:
      with self.subTest(name=name):
        told = getattr(QtGui, name).__doc__
        told = told.partition('What exists')[2].partition('What to ex')[0]
        self.assertEqual(
            re.findall(r"'(vk\w+)'", told),
            [one[0] for one in self._readFunctions(name)])

  def test_every_argument_reaches_its_place(self) -> None:
    """Each of the 230 functions hands its ritual as many arguments as its
    sigil has, each in the place C++ has it in. What Vulkan gives through an
    address is no argument: there stands an address of Python's, and what is
    written there comes back."""
    from cutienator.QtGui._vulkan_calls import VulkanCalls
    made = {
      'int': lambda n: 1000 + n, 'Optional[int]': lambda n: 1000 + n,
      'float': lambda n: n + 0.5, 'bool': lambda n: True,
      'str': lambda n: 'name%d' % n, 'Optional[str]': lambda n: 'name%d' % n,
      'object': lambda n: 1000 + n,
    }
    plain = mock.Mock(side_effect=lambda name, memory, *_, **__: (
        memory, None))
    with mock.patch.object(VulkanCalls, '_readFrom', plain), \
        mock.patch.object(VulkanCalls, '_writeTo', plain), \
        mock.patch.object(VulkanCalls, '_countAt', lambda *_: 1):
      for name, (stem, _) in _CLASSES.items():
        sigils = json.loads(self._readPackage(
            'occult', 'rituals', 'QtGuiRituals', '%s.json' % stem))['sigils']
        for function, args, inCpp in self._readFunctions(name):
          with self.subTest(function=function):
            given = {arg: made[type_](n)
                     for n, (arg, type_) in enumerate(args)}
            functions = self._createFunctions(name)
            if 'device' in given and name == 'QVulkanDeviceFunctions':
              functions.__vulkan_device__ = given['device']
            functions.__held_inside__ = mock.Mock()
            result = getattr(functions, function)(*given.values())
            (ritual, handed), = functions.__ugly_side__.calls
            self.assertEqual(ritual, 'ritual_cute_%s' % function)
            self.assertEqual(len(handed), len(sigils[ritual]) - 2)
            self.assertEqual(len(handed), len(inCpp))
            missing = []
            for place, value in zip(inCpp, handed):
              if place not in given:
                missing.append(place)
                self.assertGreater(value, 4096)
                continue
              wanted = given[place]
              if isinstance(wanted, str):
                wanted = wanted.encode()
              self.assertEqual(value, wanted, place)
            self.assertLess(len(missing), 2)
            returned = sigils[ritual][0] != 'nothing'
            if missing and returned:
              self.assertEqual(result, (0, 0))
            elif missing or returned:
              self.assertEqual(result, 0)
            else:
              self.assertIsNone(result)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is looked at first  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_function_the_driver_has_not(self) -> None:
    """It is refused, where C++ calls nothing and the program ends. Vulkan
    is asked for each name once."""
    for name in _CLASSES:
      functions = self._createFunctions(name)
      with self.assertRaises(NotImplementedError) as caught:
        functions._checkCall('vkCmdMissing')
      self.assertIn("'vkCmdMissing'", str(caught.exception))
      for _ in range(3):
        functions._checkCall('vkCmdDraw')
      self.assertEqual(functions.asked, ['vkCmdMissing', 'vkCmdDraw'])

  def test_no_handle_is_refused(self) -> None:
    """0 is 'VK_NULL_HANDLE': taken where Vulkan takes it, as for a buffer to
    be destroyed, with None for the same, and refused elsewhere."""
    functions = self._createFunctions(
        'QVulkanDeviceFunctions', __vulkan_device__=64)
    calls = functions.__ugly_side__.calls
    with self.assertRaises(ValueError) as caught:
      functions.vkCmdDraw(0, 3, 1, 0, 0)
    self.assertIn("'commandBuffer'", str(caught.exception))
    with self.assertRaises(ValueError):
      functions.vkDeviceWaitIdle(0)
    with self.assertRaises(DispatchException):
      functions.vkDeviceWaitIdle(None)
    self.assertEqual(calls, [])
    functions.vkDestroyBuffer(64, 0, None)
    functions.vkDestroyBuffer(64, None, None)
    self.assertEqual([args for _, args in calls], [(64, 0, None)] * 2)

  def test_another_device_is_refused(self) -> None:
    """The functions are those of one device alone, also to destroy it."""
    functions = self._createFunctions(
        'QVulkanDeviceFunctions', __vulkan_device__=64)
    for call in (
        lambda: functions.vkDeviceWaitIdle(72),
        lambda: functions.vkDestroyDevice(72, None)):
      with self.assertRaises(ValueError) as caught:
        call()
      self.assertIn('deviceFunctions(72)', str(caught.exception))
    self.assertEqual(functions.__ugly_side__.calls, [])
    self.assertEqual(functions.vkDeviceWaitIdle(64), 0)

  def test_memory_that_is_read(self) -> None:
    """Bytes, an array, a list of numbers or an address; not None, nor what
    is too short for as many as Vulkan reads."""
    functions = self._createFunctions('QVulkanFunctions')
    read, number = functions._readFrom, ctypes.c_uint64
    address, kept = read('pFences', [5, 6], number, 2)
    self.assertEqual([*(number * 2).from_address(address)], [5, 6])
    self.assertEqual(ctypes.sizeof(kept), 16)
    array = (number * 3)(7, 8, 9)
    self.assertEqual(
        read('pFences', array, number, 3)[0], ctypes.addressof(array))
    self.assertEqual(
        ctypes.string_at(read('pData', b'abcd', 'void', 4)[0], 4), b'abcd')
    self.assertEqual(read('pFences', 4096, number, 99), (4096, None))
    for none in (None, 0):
      self.assertEqual(read('pFences', none, number, 0), (None, None))
      self.assertEqual(read('p', none, number, 1, True), (None, None))
      with self.assertRaises(ValueError) as caught:
        read('pFences', none, number, 2)
      self.assertIn('2 numbers of 64 bits', str(caught.exception))
    for short, what, count in (
        ([5], number, 2), (array, number, 4), (b'abc', 'void', 4),
        ([], number, 1), (b'', 'void', 1), (bytearray(), number, 1)):
      with self.assertRaises(ValueError) as caught:
        read('pShort', short, what, count)
      self.assertIn("'pShort' is too short", str(caught.exception))
    for wrong in ('text', 5.0, object(), ctypes.byref(array), [array]):
      with self.assertRaises(TypeError):
        read('pData', wrong, 'void', 1)
    for wrong in (-8, 2 ** 64):
      with self.assertRaises(OverflowError):
        read('pData', wrong, 'void', 1)

  def test_memory_that_is_written(self) -> None:
    """It has to be one that can be written, and as long as the number says
    that stands at another place."""
    functions = self._createFunctions('QVulkanFunctions')
    write = functions._writeTo
    for wrong in (bytes(8), [1], memoryview(b'abcdefgh')):
      with self.assertRaises(TypeError):
        write('pData', wrong, 'void', 8)
    with self.assertRaises(ValueError) as caught:
      write('pCount', None, ctypes.c_uint32)
    self.assertIn('writes', str(caught.exception))
    room, count = bytearray(8), ctypes.c_uint32(2)
    ctypes.memset(write('pData', room, 'void', 8)[0], 65, 8)
    self.assertEqual(room, b'A' * 8)
    place = write('pCount', count, ctypes.c_uint32)
    self.assertEqual(functions._countAt(place, None), 0)
    self.assertEqual(functions._countAt(place, room), 2)
    functions.vkEnumeratePhysicalDevices(7, count, None)
    functions.vkEnumeratePhysicalDevices(7, count, (ctypes.c_void_p * 2)())
    with self.assertRaises(ValueError) as caught:
      functions.vkEnumeratePhysicalDevices(
          7, count, (ctypes.c_void_p * 1)())
    self.assertIn("'pPhysicalDevices' is too short", str(caught.exception))
    self.assertEqual(len(functions.__ugly_side__.calls), 2)

  def test_the_size_of_a_struct(self) -> None:
    """C++ says how large each struct is that the functions take, and a
    shorter memory is refused."""
    functions = self._createFunctions(
        'QVulkanDeviceFunctions', __vulkan_device__=64)
    try:
      size = functions._sizeOf('VkBufferCreateInfo')
    except NotImplementedError as refused:
      self.skipTest('cutienator has no Vulkan here: %s' % refused)
    self.assertEqual(size, 56 if sys.maxsize > 2 ** 32 else 36)
    text = ''.join(self._readPackage('QtGui', '_%s.py' % stem)
                   for stem, _ in _CLASSES.values())
    asked = re.findall(r"\b(?:_readFrom|_writeTo)\(\s*'\w+',\s*\w+,\s*"
                       r"'(Vk\w+)'", text)
    self.assertGreater(len({*asked}), 100)
    for name in {*asked}:
      with self.subTest(name=name):
        self.assertGreater(functions._sizeOf(name), 3)
    for short in (None, b'', bytes(size - 1)):
      with self.assertRaises(ValueError) as caught:
        functions.vkCreateBuffer(64, short, None)
      self.assertIn('1 VkBufferCreateInfo', str(caught.exception))
    self.assertEqual(
        functions.vkCreateBuffer(64, bytes(size), None), (0, 0))

  def test_a_name_c_would_cut(self) -> None:
    """The letter of code 0 ends a text of C: a name with it is refused."""
    functions = self._createFunctions('QVulkanFunctions')
    with self.assertRaises(ValueError):
      functions.vkGetDeviceProcAddr(64, 'vkCmd' + chr(0))
    with self.assertRaises(DispatchException):
      functions.vkGetDeviceProcAddr(64, None)
    count = ctypes.c_uint32()
    functions.vkEnumerateInstanceExtensionProperties(None, count, None)
    functions.vkEnumerateInstanceExtensionProperties('layer', count, None)
    self.assertEqual(
        [args[0] for _, args in functions.__ugly_side__.calls],
        [None, b'layer'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Who hands them out # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_device_has_one_object(self) -> None:
    """A QVulkanInstance gives the same object for one device as long as it
    is held, and another once Qt has another: what Qt removed refuses each
    use. Shown with addresses of no C++ object."""
    from cutienator.QtGui import QVulkanDeviceFunctions
    instance = self._createVulkan()
    give = lambda address, device: instance._cuteFunctions(
        QVulkanDeviceFunctions, address, device)
    self.assertIsNone(give(None, 64))
    first, second = give(4096, 64), give(8192, 72)
    self.assertIs(give(4096, 64), first)
    self.assertIsNot(first, second)
    self.assertEqual(first.__vulkan_device__, 64)
    self.assertIs(first.__held_inside__, instance)
    #  Another at another address for the same device.
    third = give(12288, 64)
    self.assertIsNot(third, first)
    #  Another device's at the address of one that was held.
    fourth = give(8192, 80)
    for gone in (first, second):
      with self.assertRaises(RuntimeError) as caught:
        gone.vkDeviceWaitIdle(gone.__vulkan_device__)
      self.assertIn('Qt has removed these', str(caught.exception))
    instance._endFunctions(64)
    self.assertTrue(third.__ugly_side__.isEmptied())
    self.assertFalse(fourth.__ugly_side__.isEmptied())
    instance._endFunctions()
    self.assertTrue(fourth.__ugly_side__.isEmptied())
    self.assertEqual(instance.__function_sides__, {})

  def test_nothing_is_held_for_good(self) -> None:
    """The QVulkanInstance does not hold the functions it gave."""
    from cutienator.QtGui import QVulkanFunctions
    instance = self._createVulkan()
    functions = instance._cuteFunctions(QVulkanFunctions, 4096, 0)
    seen, held = weakref.ref(functions), weakref.ref(instance)
    del functions
    gc.collect()
    self.assertIsNone(seen())
    functions = instance._cuteFunctions(QVulkanFunctions, 4096, 0)
    del instance
    gc.collect()
    self.assertIsNotNone(held())
    del functions
    gc.collect()
    self.assertIsNone(held())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  With Vulkan on the processor # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_bytes_go_through_vulkan(self) -> None:
    """A device is made, bytes are put into a buffer, copied by Vulkan into
    another and read back. After 'vkDestroyDevice' the functions refuse, and
    another device has its own."""
    lines = self._runVulkan(_START + _COPY + """
instance = makeInstance()
device = makeDevice(instance)
work = instance.deviceFunctions(device)
print(copyOne(instance, device, b'bytes through Vulkan'))
print(work is instance.deviceFunctions(device),
      instance.functions() is instance.functions())
other = makeDevice(instance)
print(said(lambda: work.vkDeviceWaitIdle(other)),
      instance.deviceFunctions(other).vkDeviceWaitIdle(other))
work.vkDestroyDevice(device, None)
print(said(lambda: work.vkDeviceWaitIdle(device)))
print(copyOne(instance, other, b'and once more'))
instance.deviceFunctions(other).vkDestroyDevice(other, None)
""")
    self.assertEqual(lines, [
      "b'bytes through Vulkan'", 'True True', 'ValueError 0',
      'RuntimeError', "b'and once more'"])

  def test_when_qt_removes_them(self) -> None:
    """'resetDeviceFunctions', 'destroy' and another 'create' end the
    objects, and a device that is none is refused. The functions hold the
    QVulkanInstance."""
    lines = self._runVulkan(_START + """
instance = makeInstance()
device = makeDevice(instance)
work, ask = instance.deviceFunctions(device), instance.functions()
instance.resetDeviceFunctions(device)
count = U32()
asked = lambda functions: said(lambda: functions.vkEnumeratePhysicalDevices(
    instance.vkInstance(), count, None))
print(said(lambda: work.vkDeviceWaitIdle(device)), asked(ask))
print(said(lambda: instance.deviceFunctions(None)),
      said(lambda: instance.deviceFunctions(0)))
work = instance.deviceFunctions(device)
print(work.vkDeviceWaitIdle(device), work.vkDestroyDevice(device, None))
instance.destroy()
print(instance.functions(), asked(ask),
      said(lambda: instance.deviceFunctions(device)))
print(instance.create(), asked(ask), asked(instance.functions()))
ask = instance.functions()
print(instance.create(), asked(ask), asked(instance.functions()))
ask = makeInstance().functions()
gc.collect()
held = weakref.ref(ask.__held_inside__)
print(ask.vkEnumeratePhysicalDevices(held().vkInstance(), count, None))
del ask
gc.collect()
print(held())
""")
    self.assertEqual(lines, [
      'RuntimeError 0', 'ValueError ValueError', '0 None',
      'None RuntimeError RuntimeError', 'True RuntimeError 0',
      'True RuntimeError 0', '0', 'None'])

  def test_an_older_vulkan(self) -> None:
    """With version 1.0 asked for, the driver has none of the later
    functions: each is refused, and the program goes on. Numbers, text and
    memory come back as Vulkan gives them."""
    lines = self._runVulkan(_START + _COPY + """
instance = makeInstance(QVersionNumber(1, 0))
device = makeDevice(instance)
work, ask = instance.deviceFunctions(device), instance.functions()
print(ask.vkGetDeviceProcAddr(device, 'vkCmdBeginRendering'),
      said(lambda: work.vkCmdBeginRendering(7, bytes(100))))
print(copyOne(instance, device, b'with Vulkan 1.0'))
count, card = U32(), cardOf(instance)
print(ask.vkEnumerateDeviceExtensionProperties(card, None, count, None),
      count.value > 2)
count.value, room = 2, bytearray(2 * 260)
print(ask.vkEnumerateDeviceExtensionProperties(card, None, count, room),
      count.value, room[:3].decode())
about = bytearray(824)
ask.vkGetPhysicalDeviceProperties(card, about)
print(b'llvmpipe' in about)
cache = work.vkCreatePipelineCache(
    device, struct(*HEAD, ('flags', U32), ('size', U64), ('data', PTR))(17),
    None)[1]
size = ctypes.c_size_t()
print(work.vkGetPipelineCacheData(device, cache, size, None), size.value > 8,
      said(lambda: work.vkGetPipelineCacheData(
          device, cache, size, bytearray(8))))
work.vkDestroyPipelineCache(device, cache, None)
fences = [work.vkCreateFence(device, FenceInfo(8, None, flags), None)[1]
          for flags in (1, 0)]
print(work.vkWaitForFences(device, 1, fences, True, 0),
      work.vkWaitForFences(device, 2, fences, True, 1000),
      [work.vkGetFenceStatus(device, fence) for fence in fences])
for fence in fences:
  work.vkDestroyFence(device, fence, None)
work.vkDestroyDevice(device, None)
""")
    self.assertEqual(lines, [
      'None NotImplementedError', "b'with Vulkan 1.0'", '0 True',
      '5 2 VK_', 'True', '0 True ValueError', '0 2 [0, 1]'])

  def test_a_triangle_in_a_window(self) -> None:
    """A QVulkanWindow whose renderer makes a pipeline and draws with these
    functions shows an orange triangle on blue, and once more after it was
    hidden, when Qt makes another device."""
    lines = self._runVulkan(_START + _WINDOW)
    if lines == ['no baker']:
      self.skipTest('cutienator has no QShaderBaker here')
    self.assertEqual(lines, [
      'pipeline 0', '#ff8000 #0000ff',
      '.........##.........', '......########......', '...##############...',
      "['init', 'release']", 'pipeline 0',
      "['init', 'release', 'init'] True"])
