"""
TestLedgerEldritchTriangle tests what was written by hand on 2026-12-14
so that a program can draw a shape through Qt's rendering layer: the
value classes QShader, QRhiShaderStage, QRhiVertexInputBinding,
QRhiVertexInputAttribute, QRhiVertexInputLayout and
QRhiShaderResourceBinding, the eldritch classes QRhiSampler,
QRhiShaderResourceBindings, QRhiRenderPassDescriptor and
QRhiGraphicsPipeline of QtGui, and the functions of QRhi,
QRhiRenderTarget, QRhiCommandBuffer and QSGMaterialShader that give or
take them. They run
against the real target files, with Qt Quick drawing through a QRhi of
the Null backend, which draws nothing and needs no graphics card, and
which still makes a pipeline only of valid shaders and all it needs.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import copy
import json
import os
import re
import struct
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The class, the stem of its class file and of its ritual file; for a
#  class with classes written inside it, the stems of their ritual files
#  after it.
_CLASSES = (
  ('QShader', '_q_shader', 'q_shader',
   'q_shader__separate_to_combined_image_sampler_mapping',
   'q_shader__native_shader_info'),
  ('QRhiShaderStage', '_q_rhi_shader_stage', 'q_rhi_shader_stage'),
  ('QRhiVertexInputBinding', '_q_rhi_vertex_input_binding',
   'q_rhi_vertex_input_binding'),
  ('QRhiVertexInputAttribute', '_q_rhi_vertex_input_attribute',
   'q_rhi_vertex_input_attribute'),
  ('QRhiVertexInputLayout', '_q_rhi_vertex_input_layout',
   'q_rhi_vertex_input_layout'),
  ('QRhiSampler', '_q_rhi_sampler', 'q_rhi_sampler'),
  ('QRhiShaderResourceBinding', '_q_rhi_shader_resource_binding',
   'q_rhi_shader_resource_binding'),
  ('QRhiShaderResourceBindings', '_q_rhi_shader_resource_bindings',
   'q_rhi_shader_resource_bindings'),
  ('QRhiRenderPassDescriptor', '_q_rhi_render_pass_descriptor',
   'q_rhi_render_pass_descriptor'),
  ('QRhiGraphicsPipeline', '_q_rhi_graphics_pipeline',
   'q_rhi_graphics_pipeline', 'q_rhi_graphics_pipeline__target_blend',
   'q_rhi_graphics_pipeline__stencil_op_state'),
  ('QRhiRenderTarget', '_q_rhi_render_target', 'q_rhi_render_target'),
  ('QRhi', '_q_rhi', 'q_rhi'),
)

#  The classes of the ten a program makes, and those it does not.
_MADE = (
  'QShader', 'QRhiShaderStage', 'QRhiVertexInputBinding',
  'QRhiVertexInputAttribute', 'QRhiVertexInputLayout',
  'QRhiShaderResourceBinding',
)
_ELDRITCH = (
  'QRhiSampler', 'QRhiShaderResourceBindings', 'QRhiRenderPassDescriptor',
  'QRhiGraphicsPipeline',
)

#  A vertex shader as Qt's tool 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) in vec2 position;
#    layout(std140, binding = 0) uniform buf { mat4 mvp; };
#    void main() { gl_Position = mvp * vec4(position, 0.0, 1.0); }
_VERTEX = base64.b64decode("""
AAAEUHicpZNLTxRBFIW/6a7uBkdgxgEGfAwgSxICCRIIwccKFiw0/gCjISaz4JGA
rv0L/ls3BnLunBo7GFfeTdU999Y951R1A7NMogP0uOaKG8bcMuaKS6BQ8c7BP0KH
a77wja+x+8Quh8Dbv3ou+M410DXa7ujxnyEKRXqQn/9pKU/LYrNRqcsMm0b7FNHc
pY715Ozj2fbN7fn23qsd1ecppwMXaKYkF5/HuiPmgFWdowxnurRTqqnLvGZswjVZ
M6YzWkvP6U/npNgrKvfnvPGttbHs6YTEANh4kL9s5dI8cj6gCL4NytCg/TIlNbAO
DEnBV9v7EokZ1xRbzmft6zmJR+4XNrLPPEO1dRKP7Vm1I+dzxsQxb46OOZQvmHOF
FP4baxr53nqe/cQ++p6tfGBM9UXve/Y3tLZcXzHv0OeVr7a0qPdZy38dvhU/3ui8
7l4+pG+fKubmj1P4L4p403dUoWXJ+uTv2N6WjSuXjqfW8IEq+F4YU2RMbypMOt/T
BP+ae1WTZun8SRU13a941CMt0q3vRO8gLa8pI1ffbzocTH6tlL//HPfFsSvd
""")

#  A fragment shader as 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) out vec4 fragColor;
#    void main() { fragColor = vec4(1.0, 0.5, 0.0, 1.0); }
_FRAGMENT = base64.b64decode("""
AAAB83ictZHPSoJBFMV/zozfp35qlqA7MVoa0iJDEExw0cadTyCIIlSC9QA9dptI
zv1mpBfowDD3nnvuufMHqAOBEhXghh0nNuxZcuSVI6ek+I3gH6DRwvYPtfDuLlep
oEY7stc4Exdktr+s1qvxx+d2/Dh5UL2NvxhekdnJtd42h3fxum8Hb1yufoJxg+jf
xeGAW7w5Ke7hyYAh0CdYn3J5DAnUwLTiZzGXp7gRwbQNc/96TnlRjrvkzTj/ntx8
WrFHOtUUP1G186T/kv83jiowx9tM9f1QYVo+aUj3TjgDR/salg==
""")

#  The three corners of a triangle, two numbers of C's 'float' each.
_CORNERS = struct.pack('6f', 0.0, 0.5, -0.5, -0.5, 0.5, -0.5)

#  A matrix of four by four that changes nothing, as 16 of C's 'float'.
_MATRIX = struct.pack('16f', *(float(i % 5 == 0) for i in range(16)))


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchTriangle(BaseTest):
  """A program draws a shape: shaders, a layout, a pipeline."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the
    Null backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  @staticmethod
  def _createRhi() -> Any:
    """A QRhi of the Null backend, which Python owns."""
    from cutienator.QtGui import QRhi
    return QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _shaders() -> Any:
    """The vertex shader and the fragment shader, each a QShader."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    return (QShader.fromSerialized(QByteArray(_VERTEX)),
            QShader.fromSerialized(QByteArray(_FRAGMENT)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_six_are_made_and_four_are_eldritch(self) -> None:
    """A program makes the six value classes; the four resources are
    built on QRhiResource and refuse to be made."""
    import cutienator.QtGui as QtGui
    from cutienator.cute import EldritchError
    for name in _MADE:
      cls = getattr(QtGui, name)
      self.assertEqual(cls.__qt_class__, name)
      self.assertIsInstance(cls(), cls, name)
    for name in _ELDRITCH:
      cls = getattr(QtGui, name)
      self.assertEqual(cls.__qt_class__, name)
      self.assertTrue(issubclass(cls, QtGui.QRhiResource), name)
      with self.assertRaises(EldritchError, msg=name):
        cls()
    self.assertEqual(QtGui.QRhiSampler.Filter.NULL.value, 0)
    self.assertEqual(QtGui.QRhiGraphicsPipeline.CullMode.NULL.value, 0)
    self.assertEqual(QtGui.QRhiGraphicsPipeline.CullMode.Back.value, 2)
    self.assertEqual(
        QtGui.QRhiShaderResourceBinding.StageFlag.FragmentStage.value, 16)
    self.assertEqual(
        QtGui.QRhiVertexInputAttribute.Format.SShort.value, 26)
    self.assertEqual(QtGui.QShader.Variant.HdrCapableFragmentShader.value, 5)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the class files name is in a sigil file of its
    class, and every sigil there is named by the class file."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    for name, classStem, *ritualStems in _CLASSES:
      path = os.path.join(package, 'QtGui', '%s.py' % classStem)
      with open(path) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      sigils = set()
      for ritualStem in ritualStems:
        path = os.path.join(
            package, 'occult', 'rituals', 'QtGuiRituals',
            '%s.json' % ritualStem)
        with open(path) as file:
          #  Its QMetaType is asked for by QMetaType.
          sigils |= {one for one in json.load(file)['sigils']
                     if not one.startswith('ritual_meta_type_')}
      self.assertTrue(named, name)
      #  Those of a list for Qt's meta-type system are found by the name
      #  of the one making it; see 'CuteContainer.getMetaRitual'.
      sigils = {each for each in sigils if '_list_meta_' not in each}
      self.assertEqual(named, sigils, name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Shaders  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_shader_is_made_of_baked_bytes(self) -> None:
    """'QShader.fromSerialized' makes a valid shader of the bytes of a
    '.qsb' file, of the stage it was baked for; 'serialized' gives the
    bytes it is made of again; bytes that are no shader give one that is
    not valid."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    self.assertFalse(QShader().isValid())
    vertex, fragment = self._shaders()
    self.assertIsInstance(vertex, QShader)
    self.assertTrue(vertex.isValid())
    self.assertTrue(fragment.isValid())
    self.assertIs(vertex.stage(), QShader.Stage.VertexStage)
    self.assertIs(fragment.stage(), QShader.Stage.FragmentStage)
    self.assertFalse(
        QShader.fromSerialized(QByteArray(b'no shader')).isValid())
    again = QShader.fromSerialized(vertex.serialized())
    self.assertTrue(again.isValid())
    self.assertTrue(again == vertex)
    self.assertTrue(vertex != fragment)
    self.assertFalse(vertex == fragment)
    self.assertFalse(vertex == 'a shader')
    older = vertex.serialized(QShader.SerializedFormatVersion.Qt_6_5)
    self.assertTrue(QShader.fromSerialized(older).isValid())
    twin = copy.copy(vertex)
    self.assertIsNot(twin, vertex)
    self.assertTrue(twin == vertex)
    twin.detach()
    twin.setStage(QShader.Stage.GeometryStage)
    self.assertIs(twin.stage(), QShader.Stage.GeometryStage)
    self.assertIs(vertex.stage(), QShader.Stage.VertexStage)
    self.assertTrue(twin != vertex)
    with self.assertRaises(DispatchException):
      QShader.fromSerialized(None)

  def test_a_shader_stage(self) -> None:
    """A QRhiShaderStage holds a type, a shader and a variant, compares
    by them and is copied whole."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiShaderStage, QShader
    vertex, fragment = self._shaders()
    plain = QRhiShaderStage()
    self.assertIs(plain.type(), QRhiShaderStage.Type.Vertex)
    self.assertFalse(plain.shader().isValid())
    self.assertIs(plain.shaderVariant(), QShader.Variant.StandardShader)
    made = QRhiShaderStage(QRhiShaderStage.Type.Fragment, fragment)
    self.assertIs(made.type(), QRhiShaderStage.Type.Fragment)
    self.assertTrue(made.shader() == fragment)
    self.assertIs(made.shaderVariant(), QShader.Variant.StandardShader)
    batched = QRhiShaderStage(
        QRhiShaderStage.Type.Vertex, vertex,
        QShader.Variant.BatchableVertexShader)
    self.assertIs(
        batched.shaderVariant(), QShader.Variant.BatchableVertexShader)
    plain.setType(QRhiShaderStage.Type.Fragment)
    plain.setShader(fragment)
    self.assertTrue(plain == made)
    self.assertTrue(plain != batched)
    plain.setShaderVariant(QShader.Variant.BatchableVertexShader)
    self.assertFalse(plain == made)
    again = copy.copy(batched)
    self.assertIsNot(again, batched)
    self.assertTrue(again == batched)
    self.assertFalse(made == 'a stage')
    with self.assertRaises(DispatchException):
      QRhiShaderStage(QRhiShaderStage.Type.Vertex, None).type()
    with self.assertRaises(DispatchException):
      QRhiShaderStage(vertex).type()

  def test_a_material_shader_takes_a_shader(self) -> None:
    """'QSGMaterialShader.setShader', the one function of Qt's public
    headers outside its rendering layer that takes a QShader, reaches Qt
    with a shader for each stage, and refuses what is none."""
    from worktoy.waitaminute.dispatch import DispatchException
    import cutienator.occult as occult
    from cutienator.QtQuick import QSGMaterialShader
    path = os.path.join(
        os.path.dirname(occult.__file__), 'rituals', 'QtQuickRituals',
        'q_s_g_material_shader.json')
    with open(path) as file:
      self.assertIn(
          'ritual_cute_sg_material_shader_set_shader',
          json.load(file)['sigils'])
    vertex, fragment = self._shaders()
    material = QSGMaterialShader()
    stage = QSGMaterialShader.Stage
    self.assertIsNone(material.setShader(stage.VertexStage, vertex))
    self.assertIsNone(material.setShader(stage.FragmentStage, fragment))
    self.assertTrue(vertex.isValid())
    for wrong in ((stage.VertexStage, None), (vertex,),
                  (stage.VertexStage, b'bytes')):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        material.setShader(*wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The layout of the corners  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_binding_and_an_attribute(self) -> None:
    """A QRhiVertexInputBinding and a QRhiVertexInputAttribute hold
    their numbers, compare by them and are copied whole."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiVertexInputAttribute as Attribute
    from cutienator.QtGui import QRhiVertexInputBinding as Binding
    plain = Binding()
    self.assertEqual(plain.stride(), 0)
    self.assertIs(plain.classification(), Binding.Classification.PerVertex)
    self.assertEqual(plain.instanceStepRate(), 1)
    self.assertEqual(Binding(8).stride(), 8)
    each = Binding(16, Binding.Classification.PerInstance)
    self.assertIs(each.classification(), Binding.Classification.PerInstance)
    third = Binding(16, Binding.Classification.PerInstance, 3)
    self.assertEqual(third.instanceStepRate(), 3)
    self.assertTrue(third != each)
    each.setInstanceStepRate(3)
    self.assertTrue(third == each)
    each.setStride(4)
    each.setClassification(Binding.Classification.PerVertex)
    self.assertEqual(each.stride(), 4)
    self.assertIs(each.classification(), Binding.Classification.PerVertex)
    self.assertTrue(copy.copy(each) == each)
    self.assertFalse(each == 4)
    with self.assertRaises(DispatchException):
      Binding('wide').stride()
    plain = Attribute()
    self.assertEqual(
        (plain.binding(), plain.location(), plain.offset(),
         plain.matrixSlice()), (0, 0, 0, -1))
    self.assertIs(plain.format(), Attribute.Format.Float4)
    made = Attribute(1, 2, Attribute.Format.Float2, 8)
    self.assertEqual(
        (made.binding(), made.location(), made.offset(),
         made.matrixSlice()), (1, 2, 8, -1))
    self.assertIs(made.format(), Attribute.Format.Float2)
    self.assertEqual(
        Attribute(0, 0, Attribute.Format.Float4, 0, 2).matrixSlice(), 2)
    plain.setBinding(1)
    plain.setLocation(2)
    plain.setFormat(Attribute.Format.Float2)
    plain.setOffset(8)
    self.assertTrue(plain == made)
    plain.setMatrixSlice(3)
    self.assertEqual(plain.matrixSlice(), 3)
    self.assertTrue(plain == made)
    plain.setOffset(0)
    self.assertTrue(plain != made)
    self.assertTrue(copy.deepcopy(made) == made)
    with self.assertRaises(DispatchException):
      Attribute(0, 0, None, 0).binding()

  def test_a_layout_holds_bindings_and_attributes(self) -> None:
    """A QRhiVertexInputLayout takes lists of Python, gives copies of
    what it holds by place, and refuses what is of another class."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiVertexInputAttribute as Attribute
    from cutienator.QtGui import QRhiVertexInputBinding as Binding
    from cutienator.QtGui import QRhiVertexInputLayout
    layout = QRhiVertexInputLayout()
    self.assertEqual(layout.bindingCount(), 0)
    self.assertEqual(layout.attributeCount(), 0)
    first, second = Binding(8), Binding(12)
    layout.setBindings([first, second])
    self.assertEqual(layout.bindingCount(), 2)
    self.assertTrue(layout.bindingAt(0) == first)
    self.assertTrue(layout.bindingAt(1) == second)
    self.assertIsNot(layout.bindingAt(0), first)
    #  A copy went in: changing the one handed over changes nothing.
    first.setStride(99)
    self.assertEqual(layout.bindingAt(0).stride(), 8)
    position = Attribute(0, 0, Attribute.Format.Float2, 0)
    layout.setAttributes([position])
    self.assertEqual(layout.attributeCount(), 1)
    self.assertTrue(layout.attributeAt(0) == position)
    twin = copy.copy(layout)
    self.assertTrue(twin == layout)
    twin.setBindings([])
    self.assertEqual(twin.bindingCount(), 0)
    self.assertEqual(layout.bindingCount(), 2)
    self.assertTrue(twin != layout)
    self.assertFalse(layout == [first])
    for index in (2, -1):
      with self.assertRaises(IndexError, msg=index):
        layout.bindingAt(index)
    with self.assertRaises(IndexError):
      layout.attributeAt(1)
    with self.assertRaises(TypeException):
      layout.setBindings([first, position])
    with self.assertRaises(TypeException):
      layout.setAttributes([None])
    with self.assertRaises(DispatchException):
      layout.setBindings(first)
    self.assertEqual(layout.bindingCount(), 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What the shaders read  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_qrhi_makes_a_sampler(self) -> None:
    """'QRhi.newSampler' gives a QRhiSampler of the filters and address
    modes asked for; each can be changed."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiResource, QRhiSampler
    rhi = self._createRhi()
    look, edge = QRhiSampler.Filter, QRhiSampler.AddressMode
    sampler = rhi.newSampler(
        look.Linear, look.Nearest, look.NULL, edge.ClampToEdge, edge.Mirror)
    self.assertIsInstance(sampler, QRhiSampler)
    self.assertEqual(sampler.resourceType(), QRhiResource.Type.Sampler)
    self.assertIs(sampler.__kept_rhi__, rhi)
    self.assertIs(sampler.magFilter(), look.Linear)
    self.assertIs(sampler.minFilter(), look.Nearest)
    self.assertIs(sampler.mipmapMode(), look.NULL)
    self.assertIs(sampler.addressU(), edge.ClampToEdge)
    self.assertIs(sampler.addressV(), edge.Mirror)
    self.assertIs(sampler.addressW(), edge.Repeat)
    self.assertTrue(sampler.create())
    other = rhi.newSampler(
        look.Linear, look.Linear, look.Linear, edge.Repeat, edge.Repeat,
        edge.ClampToEdge)
    self.assertIs(other.addressW(), edge.ClampToEdge)
    other.setMagFilter(look.Nearest)
    other.setMinFilter(look.Nearest)
    other.setMipmapMode(look.Nearest)
    other.setAddressU(edge.Mirror)
    other.setAddressV(edge.ClampToEdge)
    other.setAddressW(edge.Repeat)
    other.setTextureCompareOp(QRhiSampler.CompareOp.Less)
    self.assertEqual(
        [other.magFilter(), other.minFilter(), other.mipmapMode()],
        [look.Nearest] * 3)
    self.assertIs(other.addressU(), edge.Mirror)
    self.assertIs(other.addressV(), edge.ClampToEdge)
    self.assertIs(other.addressW(), edge.Repeat)
    self.assertIs(other.textureCompareOp(), QRhiSampler.CompareOp.Less)
    with self.assertRaises(DispatchException):
      rhi.newSampler(look.Linear, look.Linear, look.Linear, edge.Repeat)
    sampler.deleteLater()
    other.deleteLater()

  def test_bindings_of_every_kind(self) -> None:
    """Each function of QRhiShaderResourceBinding named for what is
    bound gives a binding; a QRhiShaderResourceBindings takes a list of
    them, gives copies by place and is made on the graphics card."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiBuffer, QRhiResource, QRhiSampler
    from cutienator.QtGui import QRhiShaderResourceBinding as Binding
    from cutienator.QtGui import QRhiShaderResourceBindings, QRhiTexture
    rhi = self._createRhi()
    flag, stage = QRhiBuffer.UsageFlag, Binding.StageFlag
    uniform = rhi.newBuffer(QRhiBuffer.Type.Dynamic, flag.UniformBuffer, 64)
    storage = rhi.newBuffer(QRhiBuffer.Type.Static, flag.StorageBuffer, 64)
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(4, 4))
    look, edge = QRhiSampler.Filter, QRhiSampler.AddressMode
    sampler = rhi.newSampler(
        look.Linear, look.Linear, look.NULL, edge.Repeat, edge.Repeat)
    for one in (uniform, storage, texture, sampler):
      self.assertTrue(one.create())
    both = stage.VertexStage | stage.FragmentStage
    made = [
      Binding.uniformBuffer(0, both, uniform),
      Binding.uniformBuffer(1, stage.VertexStage, uniform, 0, 32),
      Binding.uniformBufferWithDynamicOffset(2, both, uniform, 16),
      Binding.sampledTexture(3, stage.FragmentStage, texture, sampler),
      Binding.texture(4, stage.FragmentStage, texture),
      Binding.sampler(5, stage.FragmentStage, sampler),
      Binding.imageLoad(6, stage.ComputeStage, texture, 0),
      Binding.imageStore(7, stage.ComputeStage, texture, 0),
      Binding.imageLoadStore(8, stage.ComputeStage, texture, 0),
      Binding.bufferLoad(9, stage.ComputeStage, storage),
      Binding.bufferLoad(10, stage.ComputeStage, storage, 0, 32),
      Binding.bufferStore(11, stage.ComputeStage, storage),
      Binding.bufferStore(12, stage.ComputeStage, storage, 0, 32),
      Binding.bufferLoadStore(13, stage.ComputeStage, storage),
      Binding.bufferLoadStore(14, stage.ComputeStage, storage, 0, 32),
    ]
    for one in made:
      self.assertIsInstance(one, Binding)
    first = made[0]
    self.assertTrue(first == Binding.uniformBuffer(0, both, uniform))
    self.assertTrue(first != made[1])
    self.assertFalse(first == Binding())
    self.assertFalse(first == 0)
    self.assertTrue(copy.copy(first) == first)
    #  The same layout: the same type at the same place for the same
    #  stages, whatever buffer.
    self.assertTrue(first.isLayoutCompatible(
        Binding.uniformBuffer(0, both, storage)))
    self.assertFalse(first.isLayoutCompatible(made[3]))
    for wrong in ((0, both, None), (0, both, texture), ('0', both, uniform),
                  (0, both)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        Binding.uniformBuffer(*wrong)
    with self.assertRaises(DispatchException):
      Binding.sampledTexture(3, stage.FragmentStage, texture, None)
    bindings = rhi.newShaderResourceBindings()
    self.assertIsInstance(bindings, QRhiShaderResourceBindings)
    self.assertEqual(
        bindings.resourceType(), QRhiResource.Type.ShaderResourceBindings)
    self.assertIs(bindings.__kept_rhi__, rhi)
    self.assertEqual(bindings.bindingCount(), 0)
    bindings.setBindings(made[:6])
    self.assertEqual(bindings.bindingCount(), 6)
    self.assertTrue(bindings.bindingAt(0) == first)
    self.assertTrue(bindings.bindingAt(5) == made[5])
    self.assertIsNot(bindings.bindingAt(0), first)
    self.assertTrue(bindings.create())
    described = bindings.serializedLayoutDescription()
    self.assertGreater(len(described), 0)
    twin = rhi.newShaderResourceBindings()
    twin.setBindings(made[:6])
    self.assertTrue(twin.create())
    self.assertTrue(bindings.isLayoutCompatible(twin))
    self.assertEqual(
        [*twin.serializedLayoutDescription()], [*described])
    twin.setBindings([first])
    self.assertTrue(twin.create())
    self.assertFalse(bindings.isLayoutCompatible(twin))
    self.assertIsNone(bindings.updateResources())
    self.assertIsNone(bindings.updateResources(
        QRhiShaderResourceBindings.UpdateFlag.BindingsAreSorted))
    for index in (6, -1):
      with self.assertRaises(IndexError, msg=index):
        bindings.bindingAt(index)
    with self.assertRaises(TypeException):
      bindings.setBindings([first, uniform])
    with self.assertRaises(DispatchException):
      bindings.setBindings(first)
    with self.assertRaises(DispatchException):
      bindings.isLayoutCompatible(None)
    self.assertEqual(bindings.bindingCount(), 6)
    for one in (bindings, twin, uniform, storage, texture, sampler):
      one.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The triangle   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _createScene(seen: List[Any]) -> Any:
    """A render control with its window and, in the window, an item of
    64 by 48 whose renderer is of a class of Python. The renderer draws
    with the pipeline, the bindings and the buffers the test hands it,
    and notes into 'seen' what happened. Gives the control, the window
    and the list the renderers Qt was given are kept in."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QColor, QRhiDepthStencilClearValue
    from cutienator.QtGui import QRhiViewport
    from cutienator.QtQuick import QQuickRenderControl, QQuickRhiItem
    from cutienator.QtQuick import QQuickRhiItemRenderer, QQuickWindow
    kept = []

    class Renderer(QQuickRhiItemRenderer):
      """Draws a triangle with what it was handed."""

      pipeline = None
      bindings = None
      corners = None
      numbers = None

      def initialize(self, cb: Any) -> None:
        """Nothing to make: the test makes it."""

      def synchronize(self, item: Any) -> None:
        """Nothing to read."""

      def render(self, cb: Any) -> None:
        """One pass: the numbers the shader reads, the pipeline, what
        it reads, where it draws, the corners, and the draw."""
        target = self.renderTarget()
        size = target.pixelSize()
        batch = self.rhi().nextResourceUpdateBatch()
        batch.updateDynamicBuffer(self.numbers, 0, _MATRIX)
        cb.beginPass(
            target, QColor(0, 0, 0), QRhiDepthStencilClearValue(), batch)
        cb.setGraphicsPipeline(self.pipeline)
        cb.setViewport(QRhiViewport(0, 0, size.width(), size.height()))
        cb.setShaderResources()
        cb.setShaderResources(self.bindings)
        cb.setShaderResources(None)
        cb.setShaderResources(self.bindings, [])
        cb.setShaderResources(None, [(0, 0)])
        cb.setShaderResources(self.bindings, [(0, 0), [1, 16]])
        cb.setVertexInput(0, [(self.corners, 0)])
        cb.draw(3)
        refused = []
        for wrong in ((self.bindings, [0]), (None, [(0, 'far')]),
                      (None, [(0, True)]), (None, [(0, 0, 0)])):
          try:
            cb.setShaderResources(*wrong)
          except TypeException:
            refused.append('pair')
        try:
          cb.setShaderResources(None, [(0, -1)])
        except ValueError:
          refused.append('offset')
        for call, wrong in ((cb.setShaderResources, self.pipeline),
                            (cb.setGraphicsPipeline, self.bindings),
                            (cb.setGraphicsPipeline, None)):
          try:
            call(wrong)
          except DispatchException:
            refused.append(call.__name__)
        cb.endPass()
        seen.append(('render', refused))

    class Item(QQuickRhiItem):
      """An item whose renderer is a Renderer."""

      def createRenderer(self) -> Any:
        """A new renderer, kept, as Qt owns it from here on."""
        kept.append(Renderer())
        return kept[-1]

    control = QQuickRenderControl()
    window = QQuickWindow(control)
    window.resize(128, 96)
    item = Item()
    item.setParentItem(window.contentItem())
    item.setWidth(64)
    item.setHeight(48)
    return control, window, item, kept

  @staticmethod
  def _drawFrame(control: Any) -> None:
    """Has the render control draw one frame."""
    control.polishItems()
    control.beginFrame()
    control.sync()
    control.render()
    control.endFrame()

  def test_a_pipeline_is_made_of_all_it_needs_and_draws(self) -> None:
    """Qt makes a pipeline only once it has valid shaders for the vertex
    and the fragment stage, a render pass descriptor and shader resource
    bindings: 'create' turns from False to True as the last of them is
    set. A renderer of a class of Python then draws a triangle with it
    in a pass of Qt Quick."""
    from cutienator.QtGui import QRhiBuffer, QRhiGraphicsPipeline
    from cutienator.QtGui import QRhiRenderPassDescriptor, QRhiResource
    from cutienator.QtGui import QRhiShaderResourceBinding, QRhiShaderStage
    from cutienator.QtGui import QRhiVertexInputAttribute
    from cutienator.QtGui import QRhiVertexInputBinding
    from cutienator.QtGui import QRhiVertexInputLayout
    from cutienator.QtQuick import QQuickRenderTarget
    seen = []
    control, window, item, kept = self._createScene(seen)
    self.assertTrue(control.initialize())
    self._drawFrame(control)
    renderer = kept[0]
    rhi, target = renderer.rhi(), renderer.renderTarget()
    #  What the render target tells a pipeline.
    descriptor = target.renderPassDescriptor()
    self.assertIsInstance(descriptor, QRhiRenderPassDescriptor)
    self.assertIs(target.renderPassDescriptor(), descriptor)
    self.assertEqual(
        descriptor.resourceType(), QRhiResource.Type.RenderPassDescriptor)
    self.assertTrue(descriptor.isCompatible(descriptor))
    own = descriptor.newCompatibleRenderPassDescriptor()
    self.assertIsInstance(own, QRhiRenderPassDescriptor)
    self.assertIsNot(own, descriptor)
    self.assertTrue(own.isCompatible(descriptor))
    self.assertEqual(
        [*own.serializedFormat()], [*descriptor.serializedFormat()])
    target.setRenderPassDescriptor(None)
    self.assertIsNone(target.renderPassDescriptor())
    target.setRenderPassDescriptor(descriptor)
    self.assertIs(target.renderPassDescriptor(), descriptor)
    #  The buffers and what the shaders read.
    flag = QRhiBuffer.UsageFlag
    corners = rhi.newBuffer(
        QRhiBuffer.Type.Immutable, flag.VertexBuffer, len(_CORNERS))
    numbers = rhi.newBuffer(QRhiBuffer.Type.Dynamic, flag.UniformBuffer, 64)
    self.assertTrue(corners.create())
    self.assertTrue(numbers.create())
    batch = rhi.nextResourceUpdateBatch()
    batch.uploadStaticBuffer(corners, _CORNERS)
    batch.release()
    bindings = rhi.newShaderResourceBindings()
    bindings.setBindings([QRhiShaderResourceBinding.uniformBuffer(
        0, QRhiShaderResourceBinding.StageFlag.VertexStage, numbers)])
    self.assertTrue(bindings.create())
    #  The layout: one buffer of two floats to a corner.
    layout = QRhiVertexInputLayout()
    layout.setBindings([QRhiVertexInputBinding(8)])
    layout.setAttributes([QRhiVertexInputAttribute(
        0, 0, QRhiVertexInputAttribute.Format.Float2, 0)])
    #  The pipeline, piece by piece: Qt makes it once it has them all.
    vertex, fragment = self._shaders()
    pipeline = rhi.newGraphicsPipeline()
    self.assertIsInstance(pipeline, QRhiGraphicsPipeline)
    self.assertEqual(
        pipeline.resourceType(), QRhiResource.Type.GraphicsPipeline)
    self.assertIs(pipeline.__kept_rhi__, rhi)
    self.assertFalse(pipeline.create())
    pipeline.setShaderStages(
        [QRhiShaderStage(QRhiShaderStage.Type.Fragment, fragment)])
    self.assertFalse(pipeline.create())
    pipeline.setShaderStages([
        QRhiShaderStage(QRhiShaderStage.Type.Vertex, vertex),
        QRhiShaderStage(QRhiShaderStage.Type.Fragment, fragment)])
    self.assertEqual(pipeline.shaderStageCount(), 2)
    self.assertIs(
        pipeline.shaderStageAt(1).type(), QRhiShaderStage.Type.Fragment)
    self.assertTrue(pipeline.shaderStageAt(0).shader() == vertex)
    pipeline.setVertexInputLayout(layout)
    self.assertTrue(pipeline.vertexInputLayout() == layout)
    self.assertFalse(pipeline.create())
    self.assertIsNone(pipeline.renderPassDescriptor())
    pipeline.setRenderPassDescriptor(descriptor)
    self.assertIs(pipeline.renderPassDescriptor(), descriptor)
    self.assertFalse(pipeline.create())
    self.assertIsNone(pipeline.shaderResourceBindings())
    pipeline.setShaderResourceBindings(bindings)
    self.assertIs(pipeline.shaderResourceBindings(), bindings)
    self.assertTrue(pipeline.create())
    #  A stage with a shader that is not valid: no pipeline.
    pipeline.setShaderStages([
        QRhiShaderStage(), QRhiShaderStage(
            QRhiShaderStage.Type.Fragment, fragment)])
    self.assertFalse(pipeline.create())
    pipeline.setShaderStages([
        QRhiShaderStage(QRhiShaderStage.Type.Vertex, vertex),
        QRhiShaderStage(QRhiShaderStage.Type.Fragment, fragment)])
    self.assertTrue(pipeline.create())
    with self.assertRaises(IndexError):
      pipeline.shaderStageAt(2)
    #  The triangle is blended with what is there, and drawn where the
    #  stencil test passes: Qt makes the pipeline with these as well.
    blend = QRhiGraphicsPipeline.TargetBlend()
    blend.enable = True
    state = QRhiGraphicsPipeline.StencilOpState()
    state.compareOp = QRhiGraphicsPipeline.CompareOp.Equal
    pipeline.setTargetBlends([blend])
    pipeline.setStencilTest(True)
    pipeline.setStencilFront(state)
    pipeline.setStencilBack(state)
    self.assertTrue(pipeline.create())
    self.assertIs(pipeline.targetBlendAt(0).enable, True)
    self.assertIs(
        pipeline.stencilFront().compareOp,
        QRhiGraphicsPipeline.CompareOp.Equal)
    #  The second frame: the renderer draws the triangle.
    renderer.pipeline, renderer.bindings = pipeline, bindings
    renderer.corners, renderer.numbers = corners, numbers
    window.setRenderTarget(QQuickRenderTarget.fromRhiRenderTarget(target))
    self._drawFrame(control)
    self.assertEqual(seen, [('render', [
        'pair', 'pair', 'pair', 'pair', 'offset', 'setShaderResources',
        'setGraphicsPipeline', 'setGraphicsPipeline'])])

  def test_the_settings_of_a_pipeline(self) -> None:
    """Every setting of a QRhiGraphicsPipeline has Qt's value at first
    and gives back what it was set to."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    rhi = self._createRhi()
    pipeline = rhi.newGraphicsPipeline()
    first = [
      pipeline.flags().value, pipeline.topology(), pipeline.cullMode(),
      pipeline.frontFace(), pipeline.hasDepthTest(),
      pipeline.hasDepthWrite(), pipeline.hasDepthClamp(),
      pipeline.depthOp(), pipeline.hasStencilTest(),
      pipeline.stencilReadMask(), pipeline.stencilWriteMask(),
      pipeline.sampleCount(), pipeline.lineWidth(), pipeline.depthBias(),
      pipeline.slopeScaledDepthBias(), pipeline.patchControlPointCount(),
      pipeline.polygonMode(), pipeline.multiViewCount(),
      pipeline.shaderStageCount(),
    ]
    self.assertEqual(first, [
      0, Pipeline.Topology.Triangles, Pipeline.CullMode.NULL,
      Pipeline.FrontFace.CCW, False, False, False, Pipeline.CompareOp.Less,
      False, 255, 255, 1, 1.0, 0, 0.0, 3, Pipeline.PolygonMode.Fill, 0, 0,
    ])
    flag = Pipeline.Flag
    pipeline.setFlags(flag.UsesScissor | flag.UsesStencilRef)
    pipeline.setTopology(Pipeline.Topology.TriangleStrip)
    pipeline.setCullMode(Pipeline.CullMode.Back)
    pipeline.setFrontFace(Pipeline.FrontFace.CW)
    pipeline.setDepthTest(True)
    pipeline.setDepthWrite(True)
    pipeline.setDepthClamp(True)
    pipeline.setDepthOp(Pipeline.CompareOp.LessOrEqual)
    pipeline.setStencilTest(True)
    pipeline.setStencilReadMask(15)
    pipeline.setStencilWriteMask(240)
    pipeline.setSampleCount(4)
    pipeline.setLineWidth(2.5)
    pipeline.setDepthBias(7)
    pipeline.setSlopeScaledDepthBias(0.5)
    pipeline.setPatchControlPointCount(4)
    pipeline.setPolygonMode(Pipeline.PolygonMode.Line)
    pipeline.setMultiViewCount(2)
    second = [
      pipeline.flags().value, pipeline.topology(), pipeline.cullMode(),
      pipeline.frontFace(), pipeline.hasDepthTest(),
      pipeline.hasDepthWrite(), pipeline.hasDepthClamp(),
      pipeline.depthOp(), pipeline.hasStencilTest(),
      pipeline.stencilReadMask(), pipeline.stencilWriteMask(),
      pipeline.sampleCount(), pipeline.lineWidth(), pipeline.depthBias(),
      pipeline.slopeScaledDepthBias(), pipeline.patchControlPointCount(),
      pipeline.polygonMode(), pipeline.multiViewCount(),
    ]
    self.assertEqual(second, [
      6, Pipeline.Topology.TriangleStrip, Pipeline.CullMode.Back,
      Pipeline.FrontFace.CW, True, True, True,
      Pipeline.CompareOp.LessOrEqual, True, 15, 240, 4, 2.5, 7, 0.5, 4,
      Pipeline.PolygonMode.Line, 2,
    ])
    pipeline.setShaderResourceBindings(None)
    pipeline.setRenderPassDescriptor(None)
    self.assertIsNone(pipeline.shaderResourceBindings())
    self.assertIsNone(pipeline.renderPassDescriptor())
    with self.assertRaises(TypeException):
      pipeline.setShaderStages([pipeline])
    for call, wrong in ((pipeline.setShaderStages, None),
                        (pipeline.setVertexInputLayout, None),
                        (pipeline.setDepthTest, 'yes'),
                        (pipeline.setRenderPassDescriptor, pipeline)):
      with self.assertRaises(DispatchException, msg=call.__name__):
        call(wrong)
    pipeline.deleteLater()
