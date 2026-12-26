"""
TestLedgerEldritchBlend tests what was written by hand on 2026-12-14 so
that a program can blend what it draws and use the stencil test: the two
structs Qt writes inside QRhiGraphicsPipeline, 'TargetBlend' and
'StencilOpState', each a class inside the cute QRhiGraphicsPipeline with
Qt's data members as attributes, the seven functions of the pipeline that
give or take them, and 'sampledTextures' and 'textures' of
QRhiShaderResourceBinding, for an array of textures in a shader. They run
against the real target files, on a QRhi of the Null backend, which draws
nothing and needs no graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import json
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The stem of a class file, and the stems of the ritual files whose
#  rituals it names.
_FILES = (
  ('_q_rhi_graphics_pipeline', (
      'q_rhi_graphics_pipeline',
      'q_rhi_graphics_pipeline__target_blend',
      'q_rhi_graphics_pipeline__stencil_op_state')),
  ('_q_rhi_shader_resource_binding', ('q_rhi_shader_resource_binding',)),
)

#  The attributes of the two structs, each with what Qt sets it to, by
#  the name of the enumerating class of the pipeline and of its member;
#  and another value to write.
_BLEND = (
  ('srcColor', 'BlendFactor', 'One', 'SrcAlpha'),
  ('dstColor', 'BlendFactor', 'OneMinusSrcAlpha', 'DstColor'),
  ('opColor', 'BlendOp', 'Add', 'Subtract'),
  ('srcAlpha', 'BlendFactor', 'One', 'Zero'),
  ('dstAlpha', 'BlendFactor', 'OneMinusSrcAlpha', 'ConstantAlpha'),
  ('opAlpha', 'BlendOp', 'Add', 'Max'),
)
_STENCIL = (
  ('failOp', 'StencilOp', 'Keep', 'Replace'),
  ('depthFailOp', 'StencilOp', 'Keep', 'Invert'),
  ('passOp', 'StencilOp', 'Keep', 'IncrementAndWrap'),
  ('compareOp', 'CompareOp', 'Always', 'Less'),
)


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchBlend(BaseTest):
  """A pipeline blends and tests the stencil; textures in an array."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  @staticmethod
  def _createRhi() -> Any:
    """A QRhi of the Null backend, which Python owns."""
    from cutienator.QtGui import QRhi
    return QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _read(struct: Any, table: tuple) -> list:
    """What the attributes of a table hold in a struct."""
    return [getattr(struct, row[0]) for row in table]

  @staticmethod
  def _members(table: tuple, column: int) -> list:
    """The members a column of a table names."""
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    return [getattr(getattr(Pipeline, row[1]), row[column]) for row in table]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_two_structs_are_classes_inside_the_pipeline(self) -> None:
    """A program makes a TargetBlend and a StencilOpState, though it
    cannot make the pipeline they are written in; each goes by Qt's name
    for it."""
    from cutienator.cute import CuteMixin, EldritchError
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    with self.assertRaises(EldritchError):
      Pipeline()
    for name in ('TargetBlend', 'StencilOpState'):
      cls = getattr(Pipeline, name)
      self.assertTrue(issubclass(cls, CuteMixin), name)
      self.assertFalse(issubclass(cls, Pipeline), name)
      self.assertEqual(cls.__qt_class__, 'QRhiGraphicsPipeline::%s' % name)
      self.assertEqual(cls.__qualname__, 'QRhiGraphicsPipeline.%s' % name)
      self.assertIsInstance(cls(), cls, name)
      self.assertIsNot(cls(), cls(), name)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the two class files name is in a sigil file of its
    class, and every sigil there is named by the class file."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    count = 0
    for classStem, ritualStems in _FILES:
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
          own = {one for one in json.load(file)['sigils']
                 if not one.startswith('ritual_meta_type_')}
        self.assertTrue(own, ritualStem)
        self.assertFalse(own & sigils, ritualStem)
        sigils |= own
      self.assertEqual(named, sigils, classStem)
      count += len(named)
    self.assertGreaterEqual(count, 105)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Blending   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_target_blend_holds_what_qt_sets_and_what_it_is_given(
      self) -> None:
    """A TargetBlend just made holds what Qt's declaration sets: all
    four channels written, no blending, the factors of colours multiplied
    by their alpha. Each attribute gives back what it was set to."""
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    blend = Pipeline.TargetBlend()
    channel = Pipeline.ColorMaskComponent
    self.assertEqual(blend.colorWrite.value, 15)
    self.assertTrue(blend.colorWrite == (
        channel.R | channel.G | channel.B | channel.A))
    self.assertIs(blend.enable, False)
    for held, member in zip(
        self._read(blend, _BLEND), self._members(_BLEND, 2)):
      self.assertIs(held, member)
    blend.enable = True
    blend.colorWrite = channel.R | channel.A
    for row, member in zip(_BLEND, self._members(_BLEND, 3)):
      setattr(blend, row[0], member)
    self.assertIs(blend.enable, True)
    self.assertEqual(blend.colorWrite.value, 9)
    self.assertIsInstance(blend.colorWrite, Pipeline.ColorMask)
    for held, member in zip(
        self._read(blend, _BLEND), self._members(_BLEND, 3)):
      self.assertIs(held, member)
    blend.colorWrite = channel.G
    self.assertEqual(blend.colorWrite.value, 2)
    blend.colorWrite = Pipeline.ColorMask(0)
    self.assertEqual(blend.colorWrite.value, 0)

  def test_a_target_blend_refuses_what_is_no_value_of_its_member(
      self) -> None:
    """Writing an attribute of a TargetBlend anything but what the
    member holds raises TypeException and changes nothing: a number, a
    name, None, a member of another enumerating class."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    blend = Pipeline.TargetBlend()
    wrong = (
      ('srcColor', 1), ('srcColor', 'One'), ('srcColor', None),
      ('srcColor', Pipeline.BlendOp.Add), ('opColor', 0),
      ('opAlpha', Pipeline.BlendFactor.One), ('dstAlpha', 7.0),
      ('enable', 1), ('enable', None), ('enable', 'yes'),
      ('colorWrite', 15), ('colorWrite', None),
      ('colorWrite', Pipeline.Flag.UsesScissor),
    )
    for name, value in wrong:
      with self.assertRaises(TypeException, msg='%s %r' % (name, value)):
        setattr(blend, name, value)
    self.assertEqual(blend.colorWrite.value, 15)
    self.assertIs(blend.enable, False)
    for held, member in zip(
        self._read(blend, _BLEND), self._members(_BLEND, 2)):
      self.assertIs(held, member)

  def test_a_target_blend_is_copied_whole(self) -> None:
    """'TargetBlend(other)', 'copy.copy' and 'copy.deepcopy' each give a
    TargetBlend of its own holding what the first holds; a change of one
    is no change of the other. Qt has no '==' for the struct."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    blend = Pipeline.TargetBlend()
    blend.enable = True
    blend.srcColor = Pipeline.BlendFactor.SrcAlpha
    blend.colorWrite = Pipeline.ColorMaskComponent.B
    twins = (
        Pipeline.TargetBlend(blend), copy.copy(blend), copy.deepcopy(blend))
    blend.enable = False
    blend.srcColor = Pipeline.BlendFactor.Zero
    for twin in twins:
      self.assertIsInstance(twin, Pipeline.TargetBlend)
      self.assertIsNot(twin, blend)
      self.assertIs(twin.enable, True)
      self.assertIs(twin.srcColor, Pipeline.BlendFactor.SrcAlpha)
      self.assertEqual(twin.colorWrite.value, 4)
      self.assertIs(twin.dstColor, Pipeline.BlendFactor.OneMinusSrcAlpha)
    self.assertFalse(twins[0] == twins[1])
    self.assertTrue(blend == blend)
    for wrong in (3, None, Pipeline.StencilOpState(), 'blend'):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        Pipeline.TargetBlend(wrong)
    with self.assertRaises(DispatchException):
      Pipeline.TargetBlend(blend, blend)

  def test_a_pipeline_takes_a_list_of_blends_and_gives_copies(self) -> None:
    """A pipeline just made holds no blend. 'setTargetBlends' puts a
    list of Python in the place of those it had, 'targetBlendCount'
    counts them and 'targetBlendAt' gives a copy of each, which Python
    owns."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    rhi = self._createRhi()
    pipeline = rhi.newGraphicsPipeline()
    self.assertEqual(pipeline.targetBlendCount(), 0)
    first, second = Pipeline.TargetBlend(), Pipeline.TargetBlend()
    first.enable = True
    first.srcColor = Pipeline.BlendFactor.SrcAlpha
    first.opAlpha = Pipeline.BlendOp.Max
    first.colorWrite = (
        Pipeline.ColorMaskComponent.R | Pipeline.ColorMaskComponent.A)
    self.assertIsNone(pipeline.setTargetBlends([first, second]))
    self.assertEqual(pipeline.targetBlendCount(), 2)
    held = pipeline.targetBlendAt(0)
    self.assertIsInstance(held, Pipeline.TargetBlend)
    self.assertIsNot(held, first)
    self.assertIsNot(pipeline.targetBlendAt(0), held)
    self.assertIs(held.enable, True)
    self.assertIs(held.srcColor, Pipeline.BlendFactor.SrcAlpha)
    self.assertIs(held.opAlpha, Pipeline.BlendOp.Max)
    self.assertEqual(held.colorWrite.value, 9)
    self.assertIs(pipeline.targetBlendAt(1).enable, False)
    self.assertEqual(pipeline.targetBlendAt(1).colorWrite.value, 15)
    #  The pipeline keeps copies, and gives copies.
    first.enable = False
    held.srcColor = Pipeline.BlendFactor.Zero
    self.assertIs(pipeline.targetBlendAt(0).enable, True)
    self.assertIs(
        pipeline.targetBlendAt(0).srcColor, Pipeline.BlendFactor.SrcAlpha)
    for index in (2, -1, 99):
      with self.assertRaises(IndexError, msg=index):
        pipeline.targetBlendAt(index)
    for wrong in ([first, 3], [None], [Pipeline.StencilOpState()],
                  [[first]]):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        pipeline.setTargetBlends(wrong)
    for wrong in (first, None, 2):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        pipeline.setTargetBlends(wrong)
    with self.assertRaises(DispatchException):
      pipeline.targetBlendAt('first')
    self.assertEqual(pipeline.targetBlendCount(), 2)
    pipeline.setTargetBlends([second])
    self.assertEqual(pipeline.targetBlendCount(), 1)
    self.assertIs(pipeline.targetBlendAt(0).enable, False)
    pipeline.setTargetBlends([])
    self.assertEqual(pipeline.targetBlendCount(), 0)
    with self.assertRaises(IndexError):
      pipeline.targetBlendAt(0)
    #  Eight and more: Qt's list grows as it needs.
    pipeline.setTargetBlends([first] * 9)
    self.assertEqual(pipeline.targetBlendCount(), 9)
    self.assertIs(pipeline.targetBlendAt(8).opAlpha, Pipeline.BlendOp.Max)
    pipeline.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The stencil test   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_stencil_op_state_holds_what_qt_sets_and_what_it_is_given(
      self) -> None:
    """A StencilOpState just made keeps the stencil value in every case
    and always passes. Each attribute gives back what it was set to,
    refuses what is no member of its enumerating class, and is copied
    with the whole."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    state = Pipeline.StencilOpState()
    for held, member in zip(
        self._read(state, _STENCIL), self._members(_STENCIL, 2)):
      self.assertIs(held, member)
    for row, member in zip(_STENCIL, self._members(_STENCIL, 3)):
      setattr(state, row[0], member)
    for held, member in zip(
        self._read(state, _STENCIL), self._members(_STENCIL, 3)):
      self.assertIs(held, member)
    wrong = (
      ('failOp', 2), ('failOp', 'Replace'), ('failOp', None),
      ('failOp', Pipeline.CompareOp.Less),
      ('compareOp', Pipeline.StencilOp.Keep), ('compareOp', 1),
      ('passOp', True), ('depthFailOp', 1.0),
    )
    for name, value in wrong:
      with self.assertRaises(TypeException, msg='%s %r' % (name, value)):
        setattr(state, name, value)
    twins = (
        Pipeline.StencilOpState(state), copy.copy(state),
        copy.deepcopy(state))
    state.failOp = Pipeline.StencilOp.Keep
    for twin in twins:
      self.assertIsInstance(twin, Pipeline.StencilOpState)
      self.assertIsNot(twin, state)
      for held, member in zip(
          self._read(twin, _STENCIL), self._members(_STENCIL, 3)):
        self.assertIs(held, member)
    self.assertFalse(twins[0] == twins[1])
    for wrong in (3, None, Pipeline.TargetBlend()):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        Pipeline.StencilOpState(wrong)

  def test_a_pipeline_takes_and_gives_the_stencil_of_each_side(
      self) -> None:
    """'setStencilFront' and 'setStencilBack' each take a StencilOpState
    for one side, and 'stencilFront' and 'stencilBack' give a copy of
    it; the two sides are apart."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiGraphicsPipeline as Pipeline
    rhi = self._createRhi()
    pipeline = rhi.newGraphicsPipeline()
    first = self._members(_STENCIL, 2)
    other = self._members(_STENCIL, 3)
    for give in (pipeline.stencilFront, pipeline.stencilBack):
      held = give()
      self.assertIsInstance(held, Pipeline.StencilOpState)
      self.assertIsNot(give(), held)
      self.assertEqual(self._read(held, _STENCIL), first)
    state = Pipeline.StencilOpState()
    for row, member in zip(_STENCIL, other):
      setattr(state, row[0], member)
    self.assertIsNone(pipeline.setStencilFront(state))
    self.assertEqual(self._read(pipeline.stencilFront(), _STENCIL), other)
    self.assertEqual(self._read(pipeline.stencilBack(), _STENCIL), first)
    #  The pipeline keeps a copy, and gives a copy.
    state.failOp = Pipeline.StencilOp.DecrementAndClamp
    held = pipeline.stencilFront()
    held.compareOp = Pipeline.CompareOp.Never
    self.assertEqual(self._read(pipeline.stencilFront(), _STENCIL), other)
    self.assertIsNone(pipeline.setStencilBack(state))
    self.assertIs(
        pipeline.stencilBack().failOp, Pipeline.StencilOp.DecrementAndClamp)
    self.assertIs(pipeline.stencilBack().compareOp, Pipeline.CompareOp.Less)
    self.assertIs(pipeline.stencilFront().failOp, Pipeline.StencilOp.Replace)
    pipeline.setStencilFront(Pipeline.StencilOpState())
    self.assertEqual(self._read(pipeline.stencilFront(), _STENCIL), first)
    self.assertIs(pipeline.stencilBack().passOp, other[2])
    for call in (pipeline.setStencilFront, pipeline.setStencilBack):
      for wrong in (None, 3, Pipeline.TargetBlend(),
                    Pipeline.StencilOp.Keep, [state]):
        with self.assertRaises(DispatchException, msg=repr(wrong)):
          call(wrong)
      with self.assertRaises(DispatchException):
        call()
    #  The settings beside them, which were there before.
    pipeline.setStencilTest(True)
    pipeline.setStencilReadMask(15)
    self.assertTrue(pipeline.hasStencilTest())
    self.assertEqual(pipeline.stencilReadMask(), 15)
    self.assertEqual(self._read(pipeline.stencilFront(), _STENCIL), first)
    pipeline.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Textures in an array   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_binding_of_textures_in_an_array(self) -> None:
    """'sampledTextures' takes a list of pairs of a texture and its
    sampler, 'textures' a list of textures; of one element each is what
    'sampledTexture' and 'texture' give, of more it is another layout. A
    QRhiShaderResourceBindings is made of them."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiSampler, QRhiTexture
    from cutienator.QtGui import QRhiShaderResourceBinding as Binding
    rhi = self._createRhi()
    look, edge = QRhiSampler.Filter, QRhiSampler.AddressMode
    stage = Binding.StageFlag.FragmentStage
    first = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(4, 4))
    second = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(8, 8))
    sampler = rhi.newSampler(
        look.Linear, look.Linear, look.NULL, edge.Repeat, edge.Repeat)
    for one in (first, second, sampler):
      self.assertTrue(one.create())
    single = Binding.sampledTexture(1, stage, first, sampler)
    one = Binding.sampledTextures(1, stage, [(first, sampler)])
    two = Binding.sampledTextures(
        1, stage, [(first, sampler), [second, sampler]])
    self.assertIsInstance(one, Binding)
    self.assertTrue(one == single)
    self.assertTrue(one.isLayoutCompatible(single))
    self.assertFalse(two == single)
    self.assertFalse(two.isLayoutCompatible(single))
    self.assertTrue(two == Binding.sampledTextures(
        1, stage, [(first, sampler), (second, sampler)]))
    self.assertFalse(two == Binding.sampledTextures(
        1, stage, [(second, sampler), (first, sampler)]))
    apart = Binding.texture(2, stage, first)
    alone = Binding.textures(2, stage, [first])
    both = Binding.textures(2, stage, [first, second])
    self.assertTrue(alone == apart)
    self.assertFalse(both == apart)
    self.assertFalse(both.isLayoutCompatible(apart))
    self.assertTrue(both == Binding.textures(2, stage, [first, second]))
    self.assertFalse(both == Binding.textures(2, stage, [second, first]))
    full = Binding.textures(3, stage, [first] * 16)
    self.assertIsInstance(full, Binding)
    self.assertIsInstance(Binding.sampledTextures(
        4, stage, [(second, sampler)] * 16), Binding)
    bindings = rhi.newShaderResourceBindings()
    bindings.setBindings([two, both, full])
    self.assertTrue(bindings.create())
    self.assertTrue(bindings.bindingAt(0) == two)
    self.assertTrue(bindings.bindingAt(1) == both)
    #  Four numbers to a binding; the fourth is how many it holds.
    described = [*bindings.serializedLayoutDescription()]
    self.assertEqual(described[3::4], [2, 2, 16])
    pair = (first, sampler)
    for wrong in ([], [pair] * 17):
      with self.assertRaises(ValueError, msg=len(wrong)):
        Binding.sampledTextures(1, stage, wrong)
    for wrong in ([(first, first)], [(sampler, first)], [(first,)],
                  [(first, sampler, sampler)], [first], [None],
                  [pair, (first, None)], [(None, sampler)]):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        Binding.sampledTextures(1, stage, wrong)
    for wrong in ([], [first] * 17):
      with self.assertRaises(ValueError, msg=len(wrong)):
        Binding.textures(2, stage, wrong)
    for wrong in ([sampler], [None], [first, pair], [[first]]):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        Binding.textures(2, stage, wrong)
    for call in (Binding.sampledTextures, Binding.textures):
      for wrong in ((1, stage, first), (1, stage, None), (1, stage),
                    ('1', stage, [first]), (1, None, [first])):
        with self.assertRaises(DispatchException, msg=repr(wrong)):
          call(*wrong)
    for one in (bindings, first, second, sampler):
      one.deleteLater()
