"""
TestFunctionTemplatesRhiRanges tests the templates of Qt's rhi classes
that take a pair of iterators, written by hand on 2026-12-06: the pair is
one iterable of Python, as 'setShaderStages(first, last)' is
'setShaderStages([vertexStage, fragmentStage])', and the list in braces of
C++ is called the same way. They run against the real target files, with
QRhi's Null backend where a QRhi is wanted, so no GPU is needed. What is
refused is refused before C++ and is checked everywhere. Where a check
stands on a ritual written by hand on 2026-12-06 that the target files
here do not have yet, it is skipped, saying so: the four horsemen build
them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesRhiRanges(BaseTest):
  """A pair of C++ iterators, as one iterable of Python."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QRhi wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _refusals(self, setter: Callable, right: Any, count: Callable) -> None:
    """What is no iterable, or holds anything but the class Qt takes, is
    refused with TypeException before C++: nothing is set."""
    wrongs = (5, None, 2.5, right, [right, 7], [None], 'ab', [[right]],
              (right, object()))
    for wrong in wrongs:
      with self.assertRaises(TypeException):
        setter(wrong)
    with self.assertRaises(TypeError):
      setter()
    with self.assertRaises(TypeError):
      setter([right], [right])
    self.assertEqual(count(), 0)

  def _nullRhi(self) -> Any:
    """Gives a QRhi of the Null backend, which draws nothing."""
    from cutienator.QtGui import QRhi, QRhiNullInitParams
    rhi = QRhi.create(QRhi.Implementation.Null, QRhiNullInitParams())
    self.assertIsNotNone(rhi)
    return rhi

  @staticmethod
  def _attachments(layers: Any) -> List[Any]:
    """Gives a QRhiColorAttachment of each layer."""
    from cutienator.QtGui import QRhiColorAttachment
    made = []
    for layer in layers:
      attachment = QRhiColorAttachment()
      attachment.setLayer(layer)
      made.append(attachment)
    return made

  @staticmethod
  def _stages(*stageTypes: Any) -> List[Any]:
    """Gives a QRhiShaderStage of each type."""
    from cutienator.QtGui import QRhiShaderStage
    made = []
    for stageType in stageTypes:
      stage = QRhiShaderStage()
      stage.setType(stageType)
      made.append(stage)
    return made

  def test_refused_before_cpp(self) -> None:
    """Each of the seven refuses what Qt does not take, with or without
    the rituals written by hand."""
    from cutienator.QtGui import (
      QRhiColorAttachment, QRhiGraphicsPipeline, QRhiShaderResourceBinding,
      QRhiShaderStage, QRhiTextureRenderTargetDescription,
      QRhiTextureUploadDescription, QRhiTextureUploadEntry,
      QRhiVertexInputAttribute, QRhiVertexInputBinding,
      QRhiVertexInputLayout)
    layout = QRhiVertexInputLayout()
    self._refusals(layout.setBindings, QRhiVertexInputBinding(4),
                   layout.bindingCount)
    self._refusals(layout.setAttributes, QRhiVertexInputAttribute(),
                   layout.attributeCount)
    with self.assertRaises(TypeException):
      layout.setBindings([QRhiVertexInputAttribute()])
    upload = QRhiTextureUploadDescription()
    self._refusals(upload.setEntries, QRhiTextureUploadEntry(),
                   upload.entryCount)
    target = QRhiTextureRenderTargetDescription()
    self._refusals(target.setColorAttachments, QRhiColorAttachment(),
                   target.colorAttachmentCount)
    rhi = self._nullRhi()
    pipeline = rhi.newGraphicsPipeline()
    self._refusals(pipeline.setShaderStages, QRhiShaderStage(),
                   pipeline.shaderStageCount)
    self._refusals(pipeline.setTargetBlends,
                   QRhiGraphicsPipeline.TargetBlend(),
                   pipeline.targetBlendCount)
    with self.assertRaises(TypeException):
      pipeline.setTargetBlends([QRhiShaderStage()])
    bindings = rhi.newShaderResourceBindings()
    self._refusals(bindings.setBindings, QRhiShaderResourceBinding(),
                   bindings.bindingCount)

  def test_refusal_names_the_place(self) -> None:
    """The refusal says which object of the iterable is wrong."""
    from cutienator.QtGui import QRhiVertexInputBinding
    from cutienator.QtGui import QRhiVertexInputLayout
    layout = QRhiVertexInputLayout()
    with self.assertRaises(TypeException) as caught:
      layout.setBindings([QRhiVertexInputBinding(4), 'no'])
    self.assertIn('list[1]', str(caught.exception))
    self.assertIn('QRhiVertexInputBinding', str(caught.exception))

  def test_vertex_input_layout(self) -> None:
    """QRhiVertexInputLayout.setBindings and setAttributes: a list, a
    tuple, a generator, many, none; Qt keeps copies."""
    from cutienator.QtGui import (QRhiVertexInputAttribute,
                                  QRhiVertexInputBinding,
                                  QRhiVertexInputLayout)
    layout = QRhiVertexInputLayout()
    first, second = QRhiVertexInputBinding(8), QRhiVertexInputBinding(12)
    self.assertIsNone(self._orSkip(
        lambda: layout.setBindings([first, second])))
    strides = lambda: [layout.bindingAt(i).stride()
                       for i in range(layout.bindingCount())]
    self.assertEqual(strides(), [8, 12])
    first.setStride(99)
    self.assertEqual(strides(), [8, 12])
    layout.setBindings((second,))
    self.assertEqual(strides(), [12])
    layout.setBindings(QRhiVertexInputBinding(n) for n in range(1, 41))
    self.assertEqual(strides(), [*range(1, 41)])
    with self.assertRaises(TypeException):
      layout.setBindings([second, 7])
    self.assertEqual(layout.bindingCount(), 40)
    layout.setBindings([])
    self.assertEqual(layout.bindingCount(), 0)
    Format = QRhiVertexInputAttribute.Format
    attributes = [QRhiVertexInputAttribute(0, 0, Format.Float3, 0),
                  QRhiVertexInputAttribute(0, 1, Format.Float2, 12)]
    self._orSkip(lambda: layout.setAttributes(attributes))
    got = [layout.attributeAt(i) for i in range(layout.attributeCount())]
    self.assertEqual([(a.location(), a.offset()) for a in got],
                     [(0, 0), (1, 12)])
    self.assertEqual(got[1].format(), Format.Float2)
    layout.setAttributes(iter(attributes[1:]))
    self.assertEqual(layout.attributeCount(), 1)
    self.assertEqual(layout.attributeAt(0).offset(), 12)
    layout.setAttributes(())
    self.assertEqual(layout.attributeCount(), 0)

  def test_texture_upload_description(self) -> None:
    """QRhiTextureUploadDescription.setEntries."""
    from cutienator.QtGui import (QRhiTextureSubresourceUploadDescription,
                                  QRhiTextureUploadDescription,
                                  QRhiTextureUploadEntry)
    upload = QRhiTextureUploadDescription()
    part = QRhiTextureSubresourceUploadDescription()
    entries = [QRhiTextureUploadEntry(n, n + 1, part) for n in range(3)]
    self.assertIsNone(self._orSkip(lambda: upload.setEntries(entries)))
    got = [upload.entryAt(i) for i in range(upload.entryCount())]
    self.assertEqual([(e.layer(), e.level()) for e in got],
                     [(0, 1), (1, 2), (2, 3)])
    upload.setEntries(entry for entry in entries[1:])
    self.assertEqual(upload.entryCount(), 2)
    self.assertEqual(upload.entryAt(0).layer(), 1)
    with self.assertRaises(TypeException):
      upload.setEntries([part])
    self.assertEqual(upload.entryCount(), 2)
    upload.setEntries(())
    self.assertEqual(upload.entryCount(), 0)

  def test_texture_render_target_description(self) -> None:
    """QRhiTextureRenderTargetDescription.setColorAttachments."""
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    target = QRhiTextureRenderTargetDescription()
    attachments = self._attachments((3, 1, 2))
    self.assertIsNone(self._orSkip(
        lambda: target.setColorAttachments(tuple(attachments))))
    layers = lambda: [target.colorAttachmentAt(i).layer()
                      for i in range(target.colorAttachmentCount())]
    self.assertEqual(layers(), [3, 1, 2])
    attachments[0].setLayer(77)
    self.assertEqual(layers(), [3, 1, 2])
    target.setColorAttachments(self._attachments(range(20)))
    self.assertEqual(layers(), [*range(20)])
    with self.assertRaises(TypeException):
      target.setColorAttachments(None)
    self.assertEqual(target.colorAttachmentCount(), 20)
    target.setColorAttachments([])
    self.assertEqual(target.colorAttachmentCount(), 0)

  def test_graphics_pipeline(self) -> None:
    """QRhiGraphicsPipeline.setShaderStages and setTargetBlends, on a
    pipeline of QRhi's Null backend."""
    from cutienator.QtGui import QRhiGraphicsPipeline, QRhiShaderStage
    pipeline = self._nullRhi().newGraphicsPipeline()
    Type = QRhiShaderStage.Type
    stages = []
    for stageType in (Type.Vertex, Type.Fragment):
      stage = QRhiShaderStage()
      stage.setType(stageType)
      stages.append(stage)
    self.assertIsNone(self._orSkip(
        lambda: pipeline.setShaderStages(stages)))
    types = lambda: [pipeline.shaderStageAt(i).type()
                     for i in range(pipeline.shaderStageCount())]
    self.assertEqual(types(), [Type.Vertex, Type.Fragment])
    pipeline.setShaderStages(reversed(stages))
    self.assertEqual(types(), [Type.Fragment, Type.Vertex])
    with self.assertRaises(TypeException):
      pipeline.setShaderStages([stages[0], 'x'])
    self.assertEqual(pipeline.shaderStageCount(), 2)
    pipeline.setShaderStages([])
    self.assertEqual(pipeline.shaderStageCount(), 0)
    blends = []
    for enable in (True, False, True):
      blend = QRhiGraphicsPipeline.TargetBlend()
      blend.enable = enable
      blends.append(blend)
    self.assertIsNone(self._orSkip(
        lambda: pipeline.setTargetBlends(blends)))
    enabled = lambda: [pipeline.targetBlendAt(i).enable
                       for i in range(pipeline.targetBlendCount())]
    self.assertEqual(enabled(), [True, False, True])
    blends[1].enable = True
    self.assertEqual(enabled(), [True, False, True])
    pipeline.setTargetBlends((blends[1],))
    self.assertEqual(enabled(), [True])
    pipeline.setTargetBlends(iter(()))
    self.assertEqual(pipeline.targetBlendCount(), 0)

  def test_shader_resource_bindings(self) -> None:
    """QRhiShaderResourceBindings.setBindings, on an object of QRhi's
    Null backend."""
    from cutienator.QtGui import QRhiBuffer, QRhiShaderResourceBinding
    rhi = self._nullRhi()
    bindings = rhi.newShaderResourceBindings()
    usage = QRhiBuffer.UsageFlags(QRhiBuffer.UsageFlag.UniformBuffer)
    buffer = rhi.newBuffer(QRhiBuffer.Type.Dynamic, usage, 64)
    Flags = QRhiShaderResourceBinding.StageFlags
    Flag = QRhiShaderResourceBinding.StageFlag
    one = QRhiShaderResourceBinding.uniformBuffer(
        0, Flags(Flag.VertexStage), buffer)
    two = QRhiShaderResourceBinding.uniformBuffer(
        1, Flags(Flag.FragmentStage), buffer)
    self.assertIsNone(self._orSkip(
        lambda: bindings.setBindings([one, two])))
    self.assertEqual(bindings.bindingCount(), 2)
    self.assertTrue(bindings.bindingAt(0).isLayoutCompatible(one))
    self.assertTrue(bindings.bindingAt(1).isLayoutCompatible(two))
    self.assertFalse(bindings.bindingAt(0).isLayoutCompatible(two))
    bindings.setBindings(binding for binding in (two,))
    self.assertEqual(bindings.bindingCount(), 1)
    self.assertTrue(bindings.bindingAt(0).isLayoutCompatible(two))
    with self.assertRaises(TypeException):
      bindings.setBindings([one, buffer])
    self.assertEqual(bindings.bindingCount(), 1)
    bindings.setBindings([])
    self.assertEqual(bindings.bindingCount(), 0)

  def test_objects_the_container_holds(self) -> None:
    """Objects living in the very container that is set, as 'bindingAt'
    gives them, are read before Qt's template empties it."""
    from cutienator.QtGui import (QRhiShaderStage, QRhiVertexInputBinding,
                                  QRhiVertexInputLayout)
    layout = QRhiVertexInputLayout()
    self._orSkip(lambda: layout.setBindings(
        QRhiVertexInputBinding(n) for n in (4, 8, 12)))
    layout.setBindings([layout.bindingAt(2), layout.bindingAt(0)])
    self.assertEqual(layout.bindingCount(), 2)
    self.assertEqual([layout.bindingAt(i).stride() for i in range(2)],
                     [12, 4])
    pipeline = self._nullRhi().newGraphicsPipeline()
    Type = QRhiShaderStage.Type
    stages = self._stages(Type.Vertex, Type.Fragment, Type.Compute)
    self._orSkip(lambda: pipeline.setShaderStages(stages))
    pipeline.setShaderStages(pipeline.shaderStageAt(i) for i in (2, 0, 2))
    self.assertEqual(pipeline.shaderStageCount(), 3)
    self.assertEqual([pipeline.shaderStageAt(i).type() for i in range(3)],
                     [Type.Compute, Type.Vertex, Type.Compute])

  def test_cute_list_of_shader_stages(self) -> None:
    """A cute QList of the objects is an iterable as any other."""
    from cutienator.QtCore import QList
    from cutienator.QtGui import QRhiShaderStage
    pipeline = self._nullRhi().newGraphicsPipeline()
    Type = QRhiShaderStage.Type
    with self.assertRaises(TypeException):
      pipeline.setShaderStages(QList[int]([1, 2]))
    stages = QList[QRhiShaderStage](
        self._stages(Type.Fragment, Type.Vertex))
    self.assertIsNone(self._orSkip(
        lambda: pipeline.setShaderStages(stages)))
    self.assertEqual(pipeline.shaderStageCount(), 2)
    self.assertEqual([pipeline.shaderStageAt(i).type() for i in range(2)],
                     [Type.Fragment, Type.Vertex])
    pipeline.setShaderStages(QList[QRhiShaderStage]())
    self.assertEqual(pipeline.shaderStageCount(), 0)
