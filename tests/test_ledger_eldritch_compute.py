"""
TestLedgerEldritchCompute tests what was written by hand on 2026-12-15 so
that a program has the graphics card calculate without drawing, and asks
Qt about the graphics card: the eldritch class QRhiComputePipeline of
QtGui, the structs QRhiDriverInfo and QRhiStats, 'newComputePipeline',
'driverInfo' and 'statistics' of QRhi, and 'setComputePipeline' of
QRhiCommandBuffer. They run against the real target files on the Null
backend, which needs no graphics card. It takes every call, calculates
nothing and knows no numbers of a graphics card, so what is seen here is
that the calls reach Qt in their order, and not that a shader ran. What
'create' refuses was tried on 2026-12-15 on an OpenGL that calculates by
the processor, where Qt ended the program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import contextlib
import copy
import gc
import inspect
import io
import json
import os
import re
import struct
import sys
import textwrap
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The class, whether a program makes one, the stem of its class file and
#  of its ritual file, and how many rituals it has.
_CLASSES = (
  ('QRhiComputePipeline', False, 'q_rhi_compute_pipeline', 7),
  ('QRhiDriverInfo', True, 'q_rhi_driver_info', 11),
  ('QRhiStats', True, 'q_rhi_stats', 15),
)

#  The rituals added to ritual files that were there: the class, the stem,
#  the rituals, the functions of the class that are no longer left out.
_ADDED = (
  ('QRhi', 'q_rhi', (
    'ritual_cute_rhi_new_compute_pipeline',
    'ritual_cute_rhi_get_driver_info',
    'ritual_cute_rhi_statistics'), (
    'newComputePipeline', 'driverInfo', 'statistics')),
  ('QRhiCommandBuffer', 'q_rhi_command_buffer', (
    'ritual_cute_rhi_command_buffer_set_compute_pipeline',), (
    'setComputePipeline',)),
)

#  The numbers of QRhiStats: the attribute, the lowest number and the
#  highest one it holds.
_NUMBERS = (
  ('totalPipelineCreationTime', -2 ** 63, 2 ** 63 - 1),
  ('blockCount', 0, 2 ** 32 - 1),
  ('allocCount', 0, 2 ** 32 - 1),
  ('usedBytes', 0, 2 ** 64 - 1),
  ('unusedBytes', 0, 2 ** 64 - 1),
  ('totalUsageBytes', 0, 2 ** 64 - 1),
)

#  A compute shader as Qt's tool 'qsb' baked it, with
#  '--glsl "310 es,430" --hlsl 50 --msl 12', of this source:
#    #version 440
#    layout(local_size_x = 4) in;
#    layout(std430, binding = 0) buffer Numbers { uint numbers[]; };
#    void main() { numbers[gl_GlobalInvocationID.x] *= 2u; }
_DOUBLE = base64.b64decode("""
AAAJVXic3VZdaxtHFL36TDpO7DhxmqZxym0NRXKEurLVUKLK4DSgGkwIUUke1GVZ7U7k
IbuzYmfWxC5+688p/T+FPvc39KW43NGsvJWiFPrYBVl7zz33zP0aYQD4CABqsPyUAGAd
nkMGMYyBQwpqJUsusG4vMJae6nvs0ipyQWgbALYKWJ54eAWVf6mUd64RfQ2uw0OLbkLZ
CKxB3XwPjofHbaXDdvdrh/zrUJkfsgF1I0xJxb6QhG8AwC2oG2xzIeEBVOEaANQtPoAK
XAcwit9DzbzTs2O/ic8A4PMF+4uCTeet2YLJ3rb2fQC4A2Uom/iKOYPe70LVnI9W4yFU
5jl9ZvMhG6FqJk4xhPWszQo6a1aHantk7RtW9x5U4abVrVi9dcu9afXI3ijEE/eWjSf+
pvXVC/4tez7579r3ov9T29vcfmA1WlA3525bzgP7eQw1o5EvGuX6J5TNXA+hZnK4PZ8r
QN/q3rH4IdRNHh/b3tywvpx3z/p+hpqxP7HYViH2/kLsAVQMRty/oATfzNa9anesBFB6
XLgDv++c8lSJROJ+x0GuWOSfJZluREngR54S59x7h33strCAnGEfO/9AzglpopA9liuM
hQyFnGAfnRYqHXb3nSaOszdveIrPs3jMU8V+YoiImZAa5QwauT12gV7H6TF2mogQKe9G
0zK9jtPOiZPIG0TJ2I+O5GkS+Fok8uhZ+52Lu33cy3rsgrGFun8t3Onf5nV3953/a9G0
m3uF37Y/lPa1CDBIpNImg32cRN7rJH07SJNsOhTnHPszR6ObtbBjPs0eYy9fPz3T/DAM
U67U01lBXsfBJ5jyiVCap43MIaI9Yi6+nG6PKZ1mgcbhi6OXr7zv0kQp70hOM11ozYpY
fILDV94zoaa+Dk5+OEm5H5LiRd65IImn3lL7hjpJeWNF83AXu/iIBkbU48QP/43ZxF3c
o7ZcMDaSWaxNHqrRbdGGdJpuYYpLRaLS/oR7gt7zHN9fa79Iba/oJYUXiqacChtQLfyq
0gb8uCNkEGUhx29jrmmRdRiJ8QG7wpWIw6/oT/vkgLFM0TpLP+Zq6gccTZQZsxnhB3a6
Q0vdY8wsmy9X7ttoFPtnY+5lMlM8dN0VC/iWp5JHOG+s0wj5qQh4nsKXZh1Ho9llazhN
1219cJNGo9nYvGmiBGGekN4kFaHr/vebVzOp2au3cP2u/u+4vLy8XB7Okj/HFnnm+Rvx
bNJG
""")


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchCompute(BaseTest):
  """A program has the graphics card calculate."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  def setUp(self) -> None:
    """A QRhi of the Null backend, which Python owns."""
    from cutienator.QtGui import QRhi
    self.rhi = QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _shader() -> Any:
    """The baked compute shader, a QShader."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    return QShader.fromSerialized(QByteArray(_DOUBLE))

  def _createBuffer(self, size: int) -> Any:
    """A buffer a compute shader reads and writes, made."""
    from cutienator.QtGui import QRhiBuffer
    buffer = self.rhi.newBuffer(
        QRhiBuffer.Type.Static, QRhiBuffer.UsageFlag.StorageBuffer, size)
    self.assertTrue(buffer.create())
    return buffer

  def _createBindings(self, buffer: Any) -> Any:
    """Bindings with that buffer at 0, for the compute stage, made."""
    from cutienator.QtGui import QRhiShaderResourceBinding
    bindings = self.rhi.newShaderResourceBindings()
    bindings.setBindings([QRhiShaderResourceBinding.bufferLoadStore(
        0, QRhiShaderResourceBinding.StageFlag.ComputeStage, buffer)])
    self.assertTrue(bindings.create())
    return bindings

  def _createPipeline(self, bindings: Any) -> Any:
    """A compute pipeline with the shader and those bindings, made."""
    from cutienator.QtGui import QRhiShaderStage
    pipeline = self.rhi.newComputePipeline()
    pipeline.setShaderStage(
        QRhiShaderStage(QRhiShaderStage.Type.Compute, self._shader()))
    pipeline.setShaderResourceBindings(bindings)
    self.assertTrue(pipeline.create())
    return pipeline

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_two_are_made_and_one_is_eldritch(self) -> None:
    """The three classes are in the package of QtGui; a program makes one
    of the two structs by calling the class, and no pipeline."""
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
    self.assertTrue(issubclass(
        QtGui.QRhiComputePipeline, QtGui.QRhiResource))

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the three class files name is in the sigil file of the
    class, and every sigil there is named; the rituals added to QRhi and
    QRhiCommandBuffer are written, named and have their sigils; and the two
    no longer say they leave those functions out."""
    from cutienator import QtGui
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    for name, _, stem, count in _CLASSES:
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        #  Its QMetaType is asked for by QMetaType.
        sigils = {one for one in json.load(file)['sigils']
                  if not one.startswith('ritual_meta_type_')}
      self.assertEqual(named, sigils, name)
      self.assertEqual(len(named), count, name)
    for name, stem, added, functions in _ADDED:
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        text = file.read()
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = json.load(file)['sigils']
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        cpp = file.read()
      for ritual in added:
        self.assertIn("'%s'" % ritual, text)
        self.assertIn(ritual, sigils)
        self.assertIn('%s(' % ritual, cpp)
      doc = getattr(QtGui, name).__doc__
      #  A class that leaves nothing out has no such section.
      exists, _, leftOut = doc.partition('What is left out, and why')
      for function in functions:
        self.assertIn("'%s'" % function, exists)
        self.assertNotIn("'%s'" % function, leftOut)

  def test_the_enumerating_classes(self) -> None:
    """The members have the numbers Qt gives them."""
    from cutienator.QtGui import QRhiComputePipeline, QRhiDriverInfo
    for cls, members in (
        (QRhiComputePipeline.Flag, dict(CompileShadersWithDebugInfo=1)),
        (QRhiDriverInfo.DeviceType, dict(
            UnknownDevice=0, IntegratedDevice=1, DiscreteDevice=2,
            ExternalDevice=3, VirtualDevice=4, CpuDevice=5))):
      self.assertEqual({one.name: one.value for one in cls}, members)
    self.assertIs(QRhiComputePipeline.Flags, QRhiComputePipeline.Flag)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The two structs  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_which_graphics_card(self) -> None:
    """'driverInfo()' gives what the Null backend says of itself, a new
    object each time, and one just made holds nothing."""
    from cutienator.QtGui import QRhiDriverInfo
    info = self.rhi.driverInfo()
    self.assertIsInstance(info, QRhiDriverInfo)
    self.assertIsNot(info, self.rhi.driverInfo())
    self.assertEqual(info.deviceName.data(), b'Null')
    for one in (info, QRhiDriverInfo()):
      self.assertEqual((one.deviceId, one.vendorId), (0, 0))
      self.assertIs(one.deviceType, QRhiDriverInfo.DeviceType.UnknownDevice)
    self.assertEqual(QRhiDriverInfo().deviceName.data(), b'')

  def test_the_members_of_a_driver_info(self) -> None:
    """Each member is written and read back; the name stands for the member
    itself and outlives the cute object; a copy is apart."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QRhiDriverInfo
    info = QRhiDriverInfo()
    info.deviceName = QByteArray(b'a card')
    info.deviceId = 2 ** 64 - 1
    info.vendorId = 0x10de
    info.deviceType = info.DeviceType.DiscreteDevice
    copies = (
      QRhiDriverInfo(info), copy.copy(info), copy.deepcopy(info))
    info.deviceName.append(b'!')
    info.vendorId = 0
    self.assertEqual(info.deviceName.data(), b'a card!')
    for one in copies:
      self.assertEqual(one.deviceName.data(), b'a card')
      self.assertEqual((one.deviceId, one.vendorId), (2 ** 64 - 1, 0x10de))
      self.assertIs(one.deviceType, one.DeviceType.DiscreteDevice)
      self.assertNotEqual(one, info)
    name = info.deviceName
    del info
    gc.collect()
    self.assertEqual(name.data(), b'a card!')

  def test_what_a_driver_info_refuses(self) -> None:
    """Anything but what the member holds is refused, and the member keeps
    what it held."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiDriverInfo
    info = QRhiDriverInfo()
    info.deviceId, info.vendorId = 5, 6
    for name, values in (
        ('deviceName', (3, 'text', None)),
        ('deviceId', (1.5, '1', None)),
        ('vendorId', (1.5, '1', None)),
        ('deviceType', (1, 'CpuDevice', None))):
      for value in values:
        with self.assertRaises(TypeException, msg=(name, value)):
          setattr(info, name, value)
    for value in (-1, 2 ** 64):
      for name in ('deviceId', 'vendorId'):
        with self.assertRaises(OverflowError, msg=(name, value)):
          setattr(info, name, value)
    self.assertEqual((info.deviceId, info.vendorId), (5, 6))
    self.assertEqual(info.deviceName.data(), b'')
    self.assertIs(info.deviceType, info.DeviceType.UnknownDevice)

  def test_how_much_memory(self) -> None:
    """'statistics()' gives a new object each time, with the six numbers,
    all 0 on the Null backend, also with a buffer and a pipeline there."""
    from cutienator.QtGui import QRhiStats
    buffer = self._createBuffer(1024)
    self._createPipeline(self._createBindings(buffer))
    stats = self.rhi.statistics()
    self.assertIsInstance(stats, QRhiStats)
    self.assertIsNot(stats, self.rhi.statistics())
    for one in (stats, QRhiStats()):
      self.assertEqual(
          [getattr(one, name) for name, _, __ in _NUMBERS], [0] * 6)

  def test_the_numbers_of_the_statistics(self) -> None:
    """Each number holds its lowest and its highest and no other member
    changes with it; what is no whole number is refused, and so is one C++
    has no place for."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiStats
    for name, lowest, highest in _NUMBERS:
      stats = QRhiStats()
      for value in (lowest, highest):
        setattr(stats, name, value)
        for other, _, __ in _NUMBERS:
          self.assertEqual(
              getattr(stats, other), value if other == name else 0)
      for value in (1.0, '1', None):
        with self.assertRaises(TypeException, msg=(name, value)):
          setattr(stats, name, value)
      with self.assertRaises(OverflowError, msg=name):
        setattr(stats, name, lowest - 1)
      self.assertEqual(getattr(stats, name), highest)
    first = QRhiStats()
    first.usedBytes, first.allocCount = 4096, 3
    copies = (QRhiStats(first), copy.copy(first), copy.deepcopy(first))
    first.usedBytes = 0
    for one in copies:
      self.assertEqual((one.usedBytes, one.allocCount), (4096, 3))
      self.assertNotEqual(one, first)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The pipeline # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_a_pipeline_holds(self) -> None:
    """One just made holds nothing; each setter is read back; the stage is
    a copy and the bindings are the object itself."""
    from cutienator.QtGui import QRhiResource, QRhiShaderStage
    pipeline = self.rhi.newComputePipeline()
    self.assertIs(
        pipeline.resourceType(), QRhiResource.Type.ComputePipeline)
    self.assertIs(pipeline.rhi(), self.rhi)
    self.assertIs(pipeline.flags(), pipeline.Flag.NULL)
    self.assertIs(pipeline.shaderResourceBindings(), None)
    self.assertFalse(pipeline.shaderStage().shader().isValid())
    pipeline.setFlags(pipeline.Flag.CompileShadersWithDebugInfo)
    self.assertIs(
        pipeline.flags(), pipeline.Flag.CompileShadersWithDebugInfo)
    shader = self._shader()
    self.assertTrue(shader.isValid())
    self.assertIs(shader.stage(), shader.Stage.ComputeStage)
    stage = QRhiShaderStage(QRhiShaderStage.Type.Compute, shader)
    pipeline.setShaderStage(stage)
    stage.setType(QRhiShaderStage.Type.Vertex)
    held = pipeline.shaderStage()
    self.assertIs(held.type(), QRhiShaderStage.Type.Compute)
    self.assertEqual(held.shader(), shader)
    held.setType(QRhiShaderStage.Type.Fragment)
    self.assertIs(
        pipeline.shaderStage().type(), QRhiShaderStage.Type.Compute)
    bindings = self.rhi.newShaderResourceBindings()
    pipeline.setShaderResourceBindings(bindings)
    self.assertIs(pipeline.shaderResourceBindings(), bindings)
    pipeline.setShaderResourceBindings(None)
    self.assertIs(pipeline.shaderResourceBindings(), None)

  def test_what_is_refused(self) -> None:
    """None is refused where Qt reads without looking, and a pipeline of
    the one sort where the other belongs."""
    from worktoy.waitaminute.dispatch import DispatchException
    pipeline = self.rhi.newComputePipeline()
    for function in (pipeline.setFlags, pipeline.setShaderStage):
      with self.assertRaises(DispatchException):
        function(None)
    _, cb = self.rhi.beginOffscreenFrame()
    cb.beginComputePass()
    for wrong in (None, self.rhi.newGraphicsPipeline()):
      with self.assertRaises(DispatchException):
        cb.setComputePipeline(wrong)
    with self.assertRaises(DispatchException):
      cb.setGraphicsPipeline(pipeline)
    cb.endComputePass()
    self.rhi.endOffscreenFrame()

  def test_create_wants_a_shader_and_bindings(self) -> None:
    """'create' refuses a pipeline with no compute shader and one with no
    bindings, says which, and makes it once both are there."""
    from cutienator.QtGui import QRhiShaderStage
    bindings = self._createBindings(self._createBuffer(16))
    pipeline = self.rhi.newComputePipeline()
    pipeline.setShaderResourceBindings(bindings)
    for kind in (None, QRhiShaderStage.Type.Fragment):
      if kind is not None:
        pipeline.setShaderStage(QRhiShaderStage(kind, self._shader()))
      name = 'Vertex' if kind is None else kind.name
      with self.assertRaisesRegex(ValueError, "type '%s'" % name):
        pipeline.create()
    pipeline.setShaderStage(
        QRhiShaderStage(QRhiShaderStage.Type.Compute, self._shader()))
    self.assertTrue(pipeline.create())
    pipeline.setShaderResourceBindings(None)
    with self.assertRaisesRegex(ValueError, 'no bindings'):
      pipeline.create()
    pipeline.setShaderResourceBindings(bindings)
    self.assertTrue(pipeline.create())

  def test_the_lines_of_the_docstrings_run(self) -> None:
    """The examples in the docstrings of the three classes, run as they
    stand there. The Null backend calculates nothing, so the numbers come
    back as they went."""
    from cutienator import QtGui
    names = {name: getattr(QtGui, name) for name in (
        'QRhi', 'QRhiBuffer', 'QRhiReadbackResult',
        'QRhiShaderResourceBinding', 'QRhiShaderStage')}
    names.update(rhi=self.rhi, shader=self._shader())
    printed, counts = io.StringIO(), []
    with contextlib.redirect_stdout(printed):
      for cls in (QtGui.QRhiComputePipeline, QtGui.QRhiDriverInfo,
                  QtGui.QRhiStats):
        doc = inspect.cleandoc(cls.__doc__).split('What to expect')[0]
        blocks = [block for block in doc.split('\n\n')
                  if block.startswith('  ')]
        counts.append(len(blocks))
        for block in blocks:
          code = compile(textwrap.dedent(block), 'docstring', 'exec')
          exec(code, names)
    self.assertEqual(counts, [2, 1, 1])
    self.assertIs(names['answer'], names['QRhi'].FrameOpSuccess)
    self.assertEqual(names['doubled'], bytes(range(64)))
    self.assertEqual(
        printed.getvalue(), 'Null\n0 bytes in 0 pieces\n')
    self.assertFalse(self.rhi.isRecordingFrame())

  def test_two_pipelines_in_one_pass(self) -> None:
    """A pass runs one pipeline after another, the second with bindings
    handed to the pass, and what was uploaded before it is read after."""
    from cutienator.QtGui import QRhi, QRhiReadbackResult
    self.assertTrue(self.rhi.isFeatureSupported(QRhi.Feature.Compute))
    buffers = [self._createBuffer(16) for _ in range(3)]
    bindings = [self._createBindings(one) for one in buffers]
    pipelines = [self._createPipeline(one) for one in bindings[:2]]
    given = [struct.pack('4I', *range(n, n + 4)) for n in (1, 5, 9)]
    before = self.rhi.nextResourceUpdateBatch()
    after = self.rhi.nextResourceUpdateBatch()
    results = [QRhiReadbackResult() for _ in buffers]
    for buffer, numbers, result in zip(buffers, given, results):
      before.uploadStaticBuffer(buffer, numbers)
      after.readBackBuffer(buffer, 0, 16, result)
    answer, cb = self.rhi.beginOffscreenFrame()
    self.assertIs(answer, QRhi.FrameOpResult.FrameOpSuccess)
    cb.beginComputePass(before)
    cb.setComputePipeline(pipelines[0])
    cb.setShaderResources()
    cb.dispatch(1, 1, 1)
    cb.setComputePipeline(pipelines[1])
    cb.setShaderResources(bindings[2])
    cb.dispatch(1, 1, 1)
    cb.endComputePass(after)
    self.rhi.endOffscreenFrame()
    self.assertIs(self.rhi.finish(), QRhi.FrameOpResult.FrameOpSuccess)
    self.assertEqual([one.data.data() for one in results], given)

  def test_a_pipeline_is_destroyed_and_created_anew(self) -> None:
    """'destroy' takes what it has off the graphics card and leaves what it
    holds, so 'create' makes it again."""
    bindings = self._createBindings(self._createBuffer(16))
    pipeline = self._createPipeline(bindings)
    pipeline.destroy()
    self.assertIs(pipeline.shaderResourceBindings(), bindings)
    self.assertTrue(pipeline.shaderStage().shader().isValid())
    self.assertTrue(pipeline.create())

  def test_a_qrhi_outlives_its_pipeline(self) -> None:
    """A compute pipeline holds the cute QRhi that made it, until the
    program lets go of it."""
    pipeline = self.rhi.newComputePipeline()
    seen = weakref.ref(self.rhi)
    self.rhi = None
    gc.collect()
    self.assertIsNot(seen(), None)
    self.assertIs(pipeline.rhi(), seen())
    pipeline.deleteLater()
    del pipeline
    gc.collect()
    self.assertIs(seen(), None)
