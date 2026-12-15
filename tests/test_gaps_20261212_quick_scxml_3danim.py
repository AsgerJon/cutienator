"""
TestGaps20261212QuickScxml3DAnim tests the gap items of group
'quick_scxml_3danim' of tmp/keep/stubs/gap_items_20261212.tsv, covered by
hand on 2026-12-12: going through QAnimationClipData, QChannel and
QChannelComponent by place, forwards and backwards, and by their reverse
iterators, 'rbegin', 'rend', 'crbegin' and 'crend' giving the cute
'const_reverse_iterator' of each; the native interfaces QSGOpenGLTexture
and QSGVulkanTexture made from Python, with the functions Qt leaves open
written by Python; QQuickFramebufferObject, QSGTextNode and
QScxmlTableData made from Python; the functions Qt calls itself that
Python writes now: QSGTextNode's doAddTextLayout and doAddTextDocument,
the seven evaluating functions of QScxmlDataModel and ForeachLoopBody.run,
and QScxmlCompiler.Loader.load; QSGGeometry.Attribute.
createWithAttributeType, QScxmlEvent.setEventType, and
QScxmlTableData.instructions and dataNames. QSGTexture's rhiTexture,
removedFromAtlas and commitTextureOperations and QQuickRhiItemRenderer's
initialize and render, left out then, are taken over since 2026-12-14:
the classes of Qt's rhi/ headers they name are eldritch, and were written
by hand that day on his order.

They run against the real target files. Where a check stands on a
ritual that cannot run here, one written by hand on 2026-12-12, which
the target files here do not have yet, or one of a part of Qt not
installed here, it is skipped, naming the ritual: the four horsemen
build the rituals. Any other NotImplementedError fails the test.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import re
import sys
import types
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List

#  The document of a state machine compiled in the tests, invoking a file
#  a loader of Python gives.
INVOKING = """<?xml version="1.0" encoding="UTF-8"?>
<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0" name="Main"
       datamodel="null" initial="a">
  <state id="a"><invoke src="%s"/></state>
</scxml>"""

#  The document the loader of Python gives for a file it has.
INVOKED = b"""<?xml version="1.0" encoding="UTF-8"?>
<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0"
       datamodel="null"><final id="done"/></scxml>"""

#  A document whose data model names two data items, 'alpha' and 'beta'.
WITH_DATA = b"""<?xml version="1.0" encoding="UTF-8"?>
<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0" name="Data"
       datamodel="null" initial="a">
  <datamodel><data id="alpha" expr="1"/><data id="beta"/></datamodel>
  <state id="a"><onentry><raise event="go"/></onentry>
    <transition event="go" target="b"/></state>
  <final id="b"/>
</scxml>"""

#  What 'Rituals' says when a ritual is not built here yet: its target
#  file is older than its ritual file, its part is not installed here,
#  its target file was not built here, or it stands between Qt's own
#  '#if' lines that do not hold here.
NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
    "between Qt's own '#if' lines",
)

#  VkImageLayout's VK_IMAGE_LAYOUT_PRESENT_SRC_KHR, the largest number of
#  the enum a texture is commonly in.
VK_IMAGE_LAYOUT_PRESENT_SRC_KHR = 1000001002


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none is made yet. The scene graph classes want a QGuiApplication, which
  it is, and the tests of widgets run after these in the same process
  want a QApplication."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _writeEvery(base: type, name: str, written: Dict[str, Any]) -> type:
  """Gives a class of Python built on 'base' that writes every abstract
  method 'base' leaves open, each doing nothing, and the functions of
  'written' as they are."""
  missing = type.__getattribute__(base, '__missing_implementations__')
  names = {one.partition('(')[0] for one in missing}

  def body(space: Any) -> None:
    """Writes the functions into the body of the class."""
    for one in sorted(names - set(written)):

      def nothing(self: Any, *args: Any) -> None:
        """Does nothing."""

      nothing.__name__ = one
      space[one] = nothing
    for one, function in written.items():
      space[one] = function

  return types.new_class(name, (base,), exec_body=body)


class TestGaps20261212QuickScxml3DAnim(BaseTest):
  """The gap items of group 'quick_scxml_3danim', by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test, naming the ritual,
    where Rituals says the ritual is not built here yet: its target file
    is older than its ritual file, its part is not installed here, its
    target file was not built here, or it stands between Qt's own '#if'
    lines that do not hold here; see NOT_BUILT. Any other
    NotImplementedError, as that of a stub, of a function left out, or
    of a ritual no sigil file lists, fails the test."""
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      named = re.search(r"ritual '(ritual_\w+)'", said)
      if named is None or not any(words in said for words in NOT_BUILT):
        raise
      self.skipTest('%s cannot run here: %s' % (named.group(1), said[:160]))

  @staticmethod
  def _call(partName: str, ritualName: str, *args: Any) -> Any:
    """Runs a ritual, as Qt calls the function of a C++ object."""
    from cutienator.occult import Rituals
    return Rituals.callFrom(partName, ritualName, *args)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt3DAnimation  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _animation() -> Any:
    """The namespace Qt3DAnimation."""
    from cutienator import Qt3DAnimation
    return Qt3DAnimation

  def test_reverse_iterator_classes(self) -> None:
    """Each of the three classes has its 'const_reverse_iterator', a cute
    class whose C++ objects Python owns, removed by the ritual
    RitualGenerator wrote; 'rbegin', 'rend', 'crbegin' and 'crend' are
    functions, no stubs; and the sigil files of Qt3DAnimation list every
    ritual the iterator stands on."""
    from cutienator.cute import CuteMixin
    from cutienator.occult import Rituals
    space = self._animation()
    for owner, prefix in (
        (space.QAnimationClipData,
         'ritual_cute_animation_clip_data_reverse_iterator'),
        (space.QChannel, 'ritual_cute_channel_reverse_iterator'),
        (space.QChannelComponent,
         'ritual_cute_channel_component_reverse_iterator')):
      iterator = vars(owner)['const_reverse_iterator']
      self.assertTrue(issubclass(iterator, CuteMixin))
      self.assertNotIn('__qt_class__', vars(iterator))
      self.assertEqual(
          iterator.__delete_ritual__,
          'ritual_drop_Qt3DAnimation_%s__Qt3DAnimation_%s_const_reverse_'
          'iterator' % (owner.__name__, owner.__name__))
      for name in ('rbegin', 'rend', 'crbegin', 'crend'):
        function = vars(owner)[name]
        self.assertIsInstance(function, types.FunctionType)
        self.assertNotIn('has no cute function', function.__doc__)
      for name in ('__getitem__', '__iter__', '__reversed__'):
        self.assertIn(name, vars(owner))
      for name in (iterator.__delete_ritual__, *(
          '%s_%s' % (prefix, one)
          for one in ('at', 'minus', 'equal', 'step', 'plus'))):
        self.assertEqual(tuple(Rituals.getPartsOf(name)), ('Qt3DAnimation',))

  def _assertWalkedBackwards(
      self,
      owner: Any,
      read: Callable,
      held: List[Any],
  ) -> None:
    """Walks 'owner', which holds three elements reading as 'held' in
    'read', by its reverse iterators and C++'s operators on them. The
    rituals of the operators, written by hand on 2026-12-12, stand in one
    ritual file: where the first is not built yet, the test skips."""
    first = self._orSkip(owner.rbegin)
    self.assertIsInstance(first, type(owner).const_reverse_iterator)
    backwards = held[::-1]
    self.assertEqual(read(self._orSkip(lambda: first[0])), backwards[0])
    self.assertEqual(read(first[2]), backwards[2])
    self.assertEqual([read(one) for one in first], backwards)
    self.assertEqual([read(one) for one in owner.crbegin()], backwards)
    end = owner.rend()
    self.assertEqual(end - first, 3)
    self.assertEqual(owner.crend() - owner.crbegin(), 3)
    self.assertEqual(list(end), [])
    self.assertTrue(end == owner.crend())
    self.assertFalse(end != owner.crend())
    second = first + 1
    self.assertEqual(read(second[0]), backwards[1])
    self.assertEqual(read((1 + first)[0]), backwards[1])
    self.assertEqual(read((second - 1)[0]), backwards[0])
    self.assertEqual([read(one) for one in second], backwards[1:])
    self.assertEqual((second - first, first - second), (1, -1))
    self.assertTrue(first < second)
    self.assertTrue(second > first)
    self.assertTrue(first <= first)
    self.assertTrue(end >= second)
    self.assertFalse(first == second)
    walking = owner.rbegin()
    walking += 1
    self.assertTrue(walking == second)
    walking -= 1
    self.assertTrue(walking == first)
    self.assertIn(owner, first.__stands_on__)
    self.assertIn(owner, second.__stands_on__)
    self.assertFalse(first == 'first')

  def test_clip_data_walked_backwards(self) -> None:
    """The channels of the data of a clip, by its reverse iterators."""
    space = self._animation()
    clip = space.QAnimationClipData()
    self._orSkip(clip.channelCount)
    for name in ('one', 'two', 'three'):
      clip.appendChannel(space.QChannel(name))
    self._assertWalkedBackwards(
        clip, lambda one: one.name(), ['one', 'two', 'three'])
    empty = space.QAnimationClipData()
    self.assertEqual(empty.crend() - empty.crbegin(), 0)
    self.assertEqual(list(empty.rbegin()), [])

  def test_channel_walked_backwards(self) -> None:
    """The channel components of a channel, by its reverse iterators."""
    space = self._animation()
    channel = space.QChannel('position')
    self._orSkip(channel.channelComponentCount)
    for name in ('x', 'y', 'z'):
      channel.appendChannelComponent(space.QChannelComponent(name))
    self._assertWalkedBackwards(
        channel, lambda one: one.name(), ['x', 'y', 'z'])

  def test_channel_component_walked_backwards(self) -> None:
    """The key frames of a channel component, by its reverse
    iterators."""
    component = self._animation().QChannelComponent('x')
    self._orSkip(component.keyFrameCount)
    for x in (1.0, 2.0, 3.0):
      component.appendKeyFrame(self._keyFrame(x))
    self._assertWalkedBackwards(
        component, lambda one: one.coordinates().x(), [1.0, 2.0, 3.0])

  def test_place_refused_before_cpp(self) -> None:
    """A place that is no int is refused with TypeException, before any
    C++ object is made or asked."""
    space = self._animation()
    for owner in (space.QAnimationClipData, space.QChannel,
                  space.QChannelComponent):
      held = owner()
      for wrong in ('0', 0.0, None, True, (0,)):
        with self.assertRaises(TypeException):
          held[wrong]

  def _keyFrame(self, x: float) -> Any:
    """A key frame at (x, 2x)."""
    from cutienator.QtGui import QVector2D
    return self._animation().QKeyFrame(QVector2D(x, 2 * x))

  def test_channel_component_key_frames_by_place(self) -> None:
    """The key frames of a channel component, by place, forwards and
    backwards: copies of what it holds."""
    component = self._animation().QChannelComponent('x')
    self._orSkip(lambda: component.keyFrameCount())
    for x in (1.0, 2.0, 3.0):
      component.appendKeyFrame(self._keyFrame(x))
    first = self._orSkip(lambda: component[0])
    self.assertEqual(first.coordinates().x(), 1.0)
    self.assertEqual(component[-1].coordinates().x(), 3.0)
    self.assertEqual(
        [one.coordinates().x() for one in component], [1.0, 2.0, 3.0])
    self.assertEqual(
        [one.coordinates().x() for one in reversed(component)],
        [3.0, 2.0, 1.0])
    for wrong in (3, -4, 2 ** 40):
      with self.assertRaises(IndexError):
        component[wrong]
    self.assertEqual(list(self._animation().QChannelComponent()), [])

  def test_channel_components_by_place(self) -> None:
    """The channel components of a channel, by place, forwards and
    backwards."""
    space = self._animation()
    channel = space.QChannel('position')
    self._orSkip(lambda: channel.channelComponentCount())
    for name in ('x', 'y', 'z'):
      channel.appendChannelComponent(space.QChannelComponent(name))
    self.assertEqual(self._orSkip(lambda: channel[1]).name(), 'y')
    self.assertEqual([one.name() for one in channel], ['x', 'y', 'z'])
    self.assertEqual(
        [one.name() for one in reversed(channel)], ['z', 'y', 'x'])
    self.assertEqual(channel[-3].name(), 'x')
    with self.assertRaises(IndexError):
      channel[3]

  def test_clip_data_channels_by_place(self) -> None:
    """The channels of the data of a clip, by place, forwards and
    backwards; a copy changed leaves the clip as it is."""
    space = self._animation()
    clip = space.QAnimationClipData()
    self._orSkip(lambda: clip.channelCount())
    for name in ('one', 'two'):
      clip.appendChannel(space.QChannel(name))
    first = self._orSkip(lambda: clip[0])
    first.setName('changed')
    self.assertEqual(clip[0].name(), 'one')
    self.assertEqual([one.name() for one in clip], ['one', 'two'])
    self.assertEqual(
        [one.name() for one in reversed(clip)], ['two', 'one'])
    with self.assertRaises(IndexError):
      clip[-3]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QNativeInterface.QSGOpenGLTexture and QSGVulkanTexture # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_opengl_texture_tables(self) -> None:
    """'nativeTexture' is handed over, a GLuint; nothing is left out."""
    from cutienator.QtQuick import QNativeInterface
    space = vars(QNativeInterface.QSGOpenGLTexture)
    self.assertNotIn('__virtual_left_out__', space)
    self.assertEqual(
        space['__take_ritual__'],
        'ritual_take_QNativeInterface_QSGOpenGLTexture')
    self.assertEqual(
        space['__virtual_functions__']['nativeTexture'],
        (('_ZNK16QNativeInterface16QSGOpenGLTexture13nativeTextureEv',
          ('unsigned int', 'number', ''), ()),))

  def test_opengl_texture_made_by_python(self) -> None:
    """A class of Python built on QSGOpenGLTexture is made, and Qt's
    'nativeTexture()' gives what its 'nativeTexture' gives; the cute one
    refuses on it, Qt having none of its own; a number a GLuint cannot
    hold is refused."""
    from cutienator.QtQuick import QNativeInterface
    OpenGL = QNativeInterface.QSGOpenGLTexture
    ritual = (
        'ritual_ZNK16QNativeInterface16QSGOpenGLTexture13nativeTextureEv')
    given = [42]  # type: List[Any]

    class Mine(OpenGL):
      """Gives what 'given' holds."""

      def nativeTexture(self) -> int:
        """The name of the texture."""
        return given[0]

    mine = Mine()
    address = self._orSkip(lambda: mine.uglySide.getAddress())
    self.assertEqual(self._call('QtQuick', ritual, address), 42)
    given[0] = 2 ** 32 - 1
    self.assertEqual(self._call('QtQuick', ritual, address), 2 ** 32 - 1)
    given[0] = -1
    with self.assertRaises(OverflowError):
      self._call('QtQuick', ritual, address)
    given[0] = 'seven'
    with self.assertRaises(TypeError):
      self._call('QtQuick', ritual, address)
    with self.assertRaises(NotImplementedError) as caught:
      OpenGL.nativeTexture(mine)
    self.assertIn('abstract method', str(caught.exception))

    class Plain(OpenGL):
      """Writes nothing."""

    plain = Plain()
    self.assertEqual(
        self._call('QtQuick', ritual, plain.uglySide.getAddress()), 0)

  def test_vulkan_texture_tables(self) -> None:
    """'nativeImage' and 'nativeImageLayout' are handed over, 64 bits
    without a sign and a C 'int'; nothing is left out."""
    from cutienator.QtQuick import QNativeInterface
    space = vars(QNativeInterface.QSGVulkanTexture)
    self.assertNotIn('__virtual_left_out__', space)
    self.assertEqual(
        space['__take_ritual__'],
        'ritual_take_QNativeInterface_QSGVulkanTexture')
    table = space['__virtual_functions__']
    self.assertEqual(
        table['nativeImage'][0][1], ('unsigned long long', 'number', ''))
    self.assertEqual(table['nativeImageLayout'][0][1], ('int', 'number', ''))

  def _readVulkan(self, address: int) -> tuple:
    """What Qt's 'nativeImage()' and 'nativeImageLayout()' give for the
    native interface at 'address', each read from the copy its ritual
    makes, which is removed after."""
    rituals = (
        ('ritual_ZNK16QNativeInterface16QSGVulkanTexture11nativeImageEv',
         'ritual_drop_QNativeInterface_QSGVulkanTexture__VkImage',
         ctypes.c_uint64),
        ('ritual_ZNK16QNativeInterface16QSGVulkanTexture17nativeImageLayou'
         'tEv',
         'ritual_drop_QNativeInterface_QSGVulkanTexture__VkImageLayout',
         ctypes.c_int32),
    )
    found = []
    for ritual, drop, kind in rituals:
      held = self._call('QtQuick', ritual, address)
      try:
        found.append(kind.from_address(held).value)
      finally:
        self._call('QtQuick', drop, held)
    return (*found,)

  def test_vulkan_texture_made_by_python(self) -> None:
    """A class of Python built on QSGVulkanTexture is made, and Qt's two
    functions give what it writes; the cute ones refuse on it, and a
    class that writes neither answers Qt VK_NULL_HANDLE and
    VK_IMAGE_LAYOUT_UNDEFINED."""
    from cutienator.QtQuick import QNativeInterface
    Vulkan = QNativeInterface.QSGVulkanTexture

    class Mine(Vulkan):
      """The largest handle there is, presented."""

      def nativeImage(self) -> int:
        """The handle."""
        return 2 ** 64 - 1

      def nativeImageLayout(self) -> int:
        """VK_IMAGE_LAYOUT_PRESENT_SRC_KHR."""
        return VK_IMAGE_LAYOUT_PRESENT_SRC_KHR

    mine = Mine()
    address = self._orSkip(lambda: mine.uglySide.getAddress())
    self.assertEqual(
        self._readVulkan(address),
        (2 ** 64 - 1, VK_IMAGE_LAYOUT_PRESENT_SRC_KHR))
    for name in ('nativeImage', 'nativeImageLayout'):
      with self.assertRaises(NotImplementedError) as caught:
        getattr(Vulkan, name)(mine)
      self.assertIn('abstract method', str(caught.exception))

    class Plain(Vulkan):
      """Writes nothing."""

    plain = Plain()
    self.assertEqual(self._readVulkan(plain.uglySide.getAddress()), (0, 0))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QQuickFramebufferObject  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_framebuffer_object_made_by_python(self) -> None:
    """A class of Python built on QQuickFramebufferObject is made, Qt's
    'createRenderer()' gives the renderer its 'createRenderer' gives, and
    a function of QQuickItem it writes is called by Qt as well."""
    from cutienator.QtCore import QRectF
    from cutienator.QtQuick import QQuickFramebufferObject
    self.assertEqual(
        vars(QQuickFramebufferObject)['__take_ritual__'],
        'ritual_take_QQuickFramebufferObject')
    seen = []  # type: List[Any]

    class Renderer(QQuickFramebufferObject.Renderer):
      """Draws nothing."""

      def render(self) -> None:
        """Nothing to draw."""

    renderer = Renderer()

    class Item(QQuickFramebufferObject):
      """Gives 'renderer', and notes the rectangle asked for."""

      def createRenderer(self) -> Any:
        """The renderer of the item."""
        seen.append('createRenderer')
        return renderer

      def boundingRect(self) -> QRectF:
        """A rectangle of its own."""
        seen.append('boundingRect')
        return QRectF(1, 2, 3, 4)

    item = self._orSkip(Item)
    address = item.uglySide.getAddress()
    given = self._call(
        'QtQuick', 'ritual_ZNK23QQuickFramebufferObject14createRendererEv',
        address)
    self.assertEqual(given, renderer.uglySide.getAddress())
    rect = QRectF._cuteOwning(self._call(
        'QtQuick', 'ritual_ZNK10QQuickItem12boundingRectEv', address))
    self.assertEqual(
        (rect.x(), rect.y(), rect.width(), rect.height()), (1, 2, 3, 4))
    self.assertEqual(seen, ['createRenderer', 'boundingRect'])
    self.assertFalse(item.mirrorVertically())

  def test_framebuffer_object_needs_create_renderer(self) -> None:
    """A class leaving 'createRenderer' unwritten is refused, as C++
    refuses it."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtQuick import QQuickFramebufferObject

    class Item(QQuickFramebufferObject):
      """Writes nothing."""

    with self.assertRaises(MissingImplementation):
      Item()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSGGeometry.Attribute  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_attribute_with_attribute_type(self) -> None:
    """Qt's 'createWithAttributeType' fills in every member, a position
    attribute being a vertex coordinate; a member's name or number is
    cast to it, as worktoy's dispatch casts for every enum, and what
    names none is refused before C++."""
    from cutienator.QtQuick import QSGGeometry
    create = QSGGeometry.Attribute.createWithAttributeType
    kinds = QSGGeometry.AttributeType
    #  GL_FLOAT, as 'QSGGeometry.Type.FloatType' has it.
    floats = 0x1406
    made = create(2, 3, floats, kinds.TexCoordAttribute)
    self.assertIsInstance(made, QSGGeometry.Attribute)
    self.assertEqual(
        (made.position, made.tupleSize, made.type, made.isVertexCoordinate),
        (2, 3, floats, 0))
    self.assertEqual(self._call(
        'QtQuick', 'ritual_get_11QSGGeometry9Attribute13attributeType',
        made.uglySide.getAddress()), kinds.TexCoordAttribute.value)
    position = create(0, 2, floats, kinds.PositionAttribute)
    self.assertEqual(position.isVertexCoordinate, 1)
    for given in ('TexCoordAttribute', 'texcoordattribute', 3):
      cast = create(2, 3, floats, given)
      self.assertEqual(self._call(
          'QtQuick', 'ritual_get_11QSGGeometry9Attribute13attributeType',
          cast.uglySide.getAddress()), kinds.TexCoordAttribute.value)
    self.assertEqual(
        create(0, 2, floats, 'PositionAttribute').isVertexCoordinate, 1)
    for wrong in (True, 99, -1, None, 'NoAttribute', 1.0,
                  QSGGeometry.Type.FloatType):
      with self.assertRaises(TypeException):
        create(0, 2, floats, wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSGTextNode  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_text_node_tables(self) -> None:
    """The two functions Qt keeps private are handed over; nothing is
    left out."""
    from cutienator.QtQuick import QSGTextNode
    space = vars(QSGTextNode)
    self.assertNotIn('__virtual_left_out__', space)
    table = space['__virtual_functions__']
    self.assertEqual(
        table['doAddTextLayout'][0][0],
        '_ZN11QSGTextNode15doAddTextLayoutE7QPointFP11QTextLayoutiiii')
    self.assertEqual(
        table['doAddTextDocument'][0][0],
        '_ZN11QSGTextNode17doAddTextDocumentE7QPointFP13QTextDocumentii')

  def test_text_node_made_and_text_added_through_python(self) -> None:
    """A class of Python built on QSGTextNode is made, and Qt's
    'addTextLayout' and 'addTextDocument' hand every argument to the
    'doAddTextLayout' and 'doAddTextDocument' it writes, Qt's defaults
    filled in."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGui import QTextDocument, QTextLayout
    from cutienator.QtQuick import QSGTextNode
    seen = []  # type: List[Any]

    def doAddTextLayout(self: Any, position: Any, layout: Any,
                        *numbers: Any) -> None:
      """Notes what it is handed."""
      seen.append((position.x(), position.y(), layout, *numbers))

    def doAddTextDocument(self: Any, position: Any, document: Any,
                          *numbers: Any) -> None:
      """Notes what it is handed."""
      seen.append((position.x(), position.y(), document, *numbers))

    Node = _writeEvery(QSGTextNode, 'Node', {
        'doAddTextLayout': doAddTextLayout,
        'doAddTextDocument': doAddTextDocument,
    })
    node = Node()
    self._orSkip(lambda: node.uglySide.getAddress())
    layout = QTextLayout('cute')
    document = QTextDocument()
    node.addTextLayout(QPointF(1.5, 2.5), layout)
    node.addTextLayout(QPointF(3, 4), None, 1, 2, 3, 4)
    node.addTextDocument(QPointF(5, 6), document, 7)
    self.assertEqual(seen, [
        (1.5, 2.5, layout, -1, -1, 0, -1),
        (3.0, 4.0, None, 1, 2, 3, 4),
        (5.0, 6.0, document, 7, -1),
    ])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QQuickRhiItemRenderer  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_rhi_item_renderer_taken_over(self) -> None:
    """'initialize' and 'render' are taken over since 2026-12-14: each
    takes a QRhiCommandBuffer, an eldritch class, written by hand that
    day on his order. Both are abstract, as 'synchronize' is and as in
    Qt, so a class writing one of the three alone is not made."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtQuick import QQuickRhiItemRenderer
    space = vars(QQuickRhiItemRenderer)
    self.assertEqual(space['__virtual_left_out__'], {})
    for name in ('initialize', 'render'):
      self.assertIn(name, space['__virtual_functions__'])

    class Renderer(QQuickRhiItemRenderer):
      """Writes two of the three."""

      def synchronize(self, item: Any) -> None:
        """Nothing to read."""

      def render(self, cb: Any) -> None:
        """Nothing to draw."""

    with self.assertRaises(MissingImplementation) as caught:
      Renderer()
    self.assertIn('initialize', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSGTexture # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createTexture(self, seen: List[Any]) -> Any:
    """A texture of a class of Python writing what Qt leaves open and the
    three functions naming classes of Qt's rhi/ headers, each noting what
    it is handed into 'seen'. A QObject's C++ object is made with it, so
    making one is refused."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QSGTexture

    class Texture(QSGTexture):
      """A texture of 4 by 4 standing on the QRhiTexture at 0x1230."""

      def comparisonKey(self) -> int:
        """One key for every texture of this class."""
        return 7

      def textureSize(self) -> QSize:
        """The size of the texture."""
        return QSize(4, 4)

      def hasAlphaChannel(self) -> bool:
        """It has none."""
        return False

      def hasMipmaps(self) -> bool:
        """It has none."""
        return False

      def rhiTexture(self) -> Any:
        """The address of a QRhiTexture."""
        seen.append('rhiTexture')
        return 0x1230

      def removedFromAtlas(self, resourceUpdates: Any) -> Any:
        """Itself, as no atlas holds it."""
        seen.append(('removedFromAtlas', resourceUpdates))
        return self

      def commitTextureOperations(self, rhi: Any, updates: Any) -> None:
        """Notes the two addresses."""
        seen.append(('commitTextureOperations', rhi, updates))

    return Texture()

  def test_texture_rhi_functions_taken_over(self) -> None:
    """'rhiTexture', 'removedFromAtlas' and 'commitTextureOperations' are
    left out no longer: the classes of Qt's rhi/ headers they name are
    eldritch classes, which Qt hands out, written by hand on 2026-12-14
    on his order of that day. Until then this test held them left out,
    by his ruling of 2026-12-08. A class of Python writing them is made,
    and each has its ritual; `test_ledger_eldritch_sg_texture.py` runs
    them."""
    from cutienator.occult import Rituals
    from cutienator.QtQuick import QSGTexture
    names = ['commitTextureOperations', 'removedFromAtlas', 'rhiTexture']
    space = vars(QSGTexture)
    self.assertEqual(space['__virtual_left_out__'], {})
    for name in names:
      self.assertIn(name, space['__virtual_functions__'])
      self.assertIn(name, space)
    for one in ('rhi_texture', 'removed_from_atlas',
                'commit_texture_operations'):
      self.assertEqual(
          tuple(Rituals.getPartsOf('ritual_cute_sg_texture_' + one)),
          ('QtQuick',))
    seen = []  # type: List[Any]
    texture = self._createTexture(seen)
    self.assertIsInstance(texture, QSGTexture)
    self.assertEqual(seen, [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QScxmlEvent  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_event_type_set(self) -> None:
    """'setEventType' sets each of the three types, as 'eventType' reads
    them back; worktoy casts a member's name or number to the member, as
    for every enum, and refuses what names none."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtScxml import QScxmlEvent
    event = QScxmlEvent()
    self.assertIs(event.eventType(), QScxmlEvent.EventType.ExternalEvent)
    for kind in QScxmlEvent.EventType:
      event.setEventType(kind)
      self.assertIs(event.eventType(), kind)
    event.setEventType('InternalEvent')
    self.assertIs(event.eventType(), QScxmlEvent.EventType.InternalEvent)
    event.setEventType(0)
    self.assertIs(event.eventType(), QScxmlEvent.EventType.PlatformEvent)
    for wrong in ('NoEvent', None, 1.5, 7):
      with self.assertRaises(DispatchException):
        event.setEventType(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QScxmlDataModel  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_data_model_tables(self) -> None:
    """Nothing of QScxmlDataModel nor of its ForeachLoopBody is left
    out, and the class docstring says it is made from Python, with no
    stub left."""
    from cutienator.QtScxml import QScxmlDataModel
    self.assertNotIn('__virtual_left_out__', vars(QScxmlDataModel))
    self.assertNotIn(
        '__virtual_left_out__', vars(QScxmlDataModel.ForeachLoopBody))
    doc = ' '.join(vars(QScxmlDataModel)['__doc__'].split())
    self.assertIn('It can be made from Python, in 1 way', doc)
    self.assertNotIn('None can be made', doc)
    self.assertNotIn('has no cute function yet', doc)

  def test_foreach_body_needs_run(self) -> None:
    """A loop body is abstract, as in C++: neither a plain
    QScxmlDataModel.ForeachLoopBody nor one of a class leaving 'run'
    unwritten is made; one of a class writing it is."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtScxml import QScxmlDataModel
    Body = QScxmlDataModel.ForeachLoopBody

    class Empty(Body):
      """Writes nothing."""

    for cls in (Body, Empty):
      with self.assertRaises(MissingImplementation) as caught:
        cls()
      self.assertIn("'run'", str(caught.exception))

    class Written(Body):
      """Ok for every run."""

      def run(self) -> bool:
        """Ok."""
        return True

    self.assertIsInstance(Written(), Body)

  def _createModel(self, log: List[Any]) -> Any:
    """A data model of Python writing every evaluating function, each
    noting into 'log' what it is handed."""
    from cutienator.QtCore import QVariant
    from cutienator.QtScxml import QScxmlDataModel

    def evaluateToBool(self: Any, id: int) -> tuple:
      """True for 7; ok for any id but 0."""
      return id == 7, id != 0

    def evaluateToString(self: Any, id: int) -> tuple:
      """Text naming the id."""
      return 'id %d' % id, True

    def evaluateToVariant(self: Any, id: int) -> tuple:
      """Twice the id, not ok."""
      return QVariant(2 * id), False

    def evaluateToVoid(self: Any, id: int) -> bool:
      """Ok for an id above 0."""
      log.append(('void', id))
      return id > 0

    def evaluateAssignment(self: Any, id: int) -> bool:
      """Never ok."""
      return False

    def evaluateInitialization(self: Any, id: int) -> bool:
      """Always ok."""
      return True

    def evaluateForeach(self: Any, id: int, body: Any) -> bool:
      """Runs the body three times, ok when every run was."""
      log.append(('foreach', id))
      return all([body.run() for _ in range(3)])

    Model = _writeEvery(QScxmlDataModel, 'Model', {
        'evaluateToBool': evaluateToBool,
        'evaluateToString': evaluateToString,
        'evaluateToVariant': evaluateToVariant,
        'evaluateToVoid': evaluateToVoid,
        'evaluateAssignment': evaluateAssignment,
        'evaluateInitialization': evaluateInitialization,
        'evaluateForeach': evaluateForeach,
    })
    return Model()

  def test_data_model_evaluators_written_by_python(self) -> None:
    """Qt's evaluating functions of a data model of Python give what it
    gives first, and write 'ok' where Qt hands a place for it, nowhere
    where Qt hands none."""
    from cutienator.QtCore import QVariant
    log = []  # type: List[Any]
    model = self._createModel(log)
    address = self._orSkip(lambda: model.uglySide.getAddress())
    ok = ctypes.c_bool(False)
    place = ctypes.addressof(ok)
    head = 'ritual_ZN15QScxmlDataModel'
    self.assertIs(self._call(
        'QtScxml', head + '14evaluateToBoolEiPb', address, 7, place), True)
    self.assertTrue(ok.value)
    self.assertIs(self._call(
        'QtScxml', head + '14evaluateToBoolEiPb', address, 0, place), False)
    self.assertFalse(ok.value)
    self.assertIs(self._call(
        'QtScxml', head + '14evaluateToBoolEiPb', address, 7, None), True)
    self.assertEqual(self._call(
        'QtScxml', head + '16evaluateToStringEiPb', address, 4, place),
        'id 4')
    self.assertTrue(ok.value)
    variant = QVariant._cuteOwning(self._call(
        'QtScxml', head + '17evaluateToVariantEiPb', address, 21, place))
    self.assertEqual(variant.toInt()[0], 42)
    self.assertFalse(ok.value)
    self._call('QtScxml', head + '14evaluateToVoidEiPb', address, 3, place)
    self.assertTrue(ok.value)
    self._call(
        'QtScxml', head + '18evaluateAssignmentEiPb', address, 3, place)
    self.assertFalse(ok.value)
    self._call(
        'QtScxml', head + '22evaluateInitializationEiPb', address, 3, place)
    self.assertTrue(ok.value)
    self.assertEqual(log, [('void', 3)])

  def test_foreach_runs_a_body_of_python(self) -> None:
    """Qt's 'evaluateForeach' of a data model of Python hands it the
    body, whose 'run' a class of Python writes and Qt calls; 'ok' is
    what the runs gave."""
    from cutienator.QtScxml import QScxmlDataModel
    log = []  # type: List[Any]
    model = self._createModel(log)
    address = self._orSkip(lambda: model.uglySide.getAddress())

    class Body(QScxmlDataModel.ForeachLoopBody):
      """Ok for its first two runs."""

      def run(self) -> bool:
        """Notes the run."""
        log.append('run')
        return log.count('run') < 3

    body = Body()
    ok = ctypes.c_bool(True)
    self._call(
        'QtScxml',
        'ritual_ZN15QScxmlDataModel15evaluateForeachEiPbPNS_15ForeachLoop'
        'BodyE',
        address, 9, ctypes.addressof(ok), body.uglySide.getAddress())
    self.assertFalse(ok.value)
    self.assertEqual(log, [('foreach', 9), 'run', 'run', 'run'])
    ok.value = False
    log[:] = []
    self._call(
        'QtScxml', 'ritual_ZN15QScxmlDataModel15ForeachLoopBody3runEPb',
        body.uglySide.getAddress(), ctypes.addressof(ok))
    self.assertTrue(ok.value)
    with self.assertRaises(NotImplementedError) as caught:
      QScxmlDataModel.ForeachLoopBody.run(body)
    self.assertIn('abstract method', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QScxmlCompiler.Loader  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_loader_loads_what_a_document_invokes(self) -> None:
    """A loader of Python gives the compiler the document an '<invoke>'
    names; what it appends to the list of errors Qt hands it is reported
    by the compiler, and the file counts as not loaded."""
    from cutienator.QtCore import QByteArray, QXmlStreamReader
    from cutienator.QtScxml import QScxmlCompiler
    seen = []  # type: List[Any]

    class Loader(QScxmlCompiler.Loader):
      """Has 'child.scxml' alone."""

      def load(self, name: str, baseDir: str, errors: Any) -> Any:
        """The invoked document, or an error."""
        seen.append((name, baseDir, type(errors).__name__, errors.size()))
        if name != 'child.scxml':
          errors.append('no file named %s' % name)
          return QByteArray()
        return QByteArray(INVOKED)

    loader = Loader()
    found = {}  # type: Dict[str, List[str]]
    for name in ('child.scxml', 'missing.scxml'):
      compiler = QScxmlCompiler(QXmlStreamReader(INVOKING % name))
      compiler.setFileName('/some/where/main.scxml')
      compiler.setLoader(loader)
      self.assertIsNotNone(self._orSkip(compiler.compile))
      found[name] = [error.description() for error in compiler.errors()]
    self.assertEqual(found['child.scxml'], [])
    self.assertEqual(found['missing.scxml'], [
        'no file named missing.scxml', 'failed to load external dependency'])
    self.assertEqual(seen, [
        ('child.scxml', '/some/where', 'QStringList', 0),
        ('missing.scxml', '/some/where', 'QStringList', 0)])

  def test_loader_gives_back_wrong(self) -> None:
    """What 'load' gives other than a QByteArray is raised where Python
    called Qt."""
    from cutienator.QtCore import QXmlStreamReader
    from cutienator.QtScxml import QScxmlCompiler

    class Loader(QScxmlCompiler.Loader):
      """Gives a text, no QByteArray."""

      def load(self, name: str, baseDir: str, errors: Any) -> Any:
        """The invoked document, as text."""
        return INVOKED.decode()

    loader = Loader()
    compiler = QScxmlCompiler(QXmlStreamReader(INVOKING % 'child.scxml'))
    compiler.setLoader(loader)
    with self.assertRaises(TypeError) as caught:
      self._orSkip(compiler.compile)
    self.assertIn("'load' has to give 'QByteArray'", str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QScxmlTableData  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _machine(self, document: bytes) -> Any:
    """A state machine Qt compiles from a document."""
    from cutienator.QtCore import QBuffer, QByteArray, QIODevice
    from cutienator.QtScxml import QScxmlStateMachine
    buffer = QBuffer()
    buffer.setData(QByteArray(document))
    buffer.open(QIODevice.OpenModeFlag.ReadOnly)
    machine = QScxmlStateMachine.fromData(buffer)
    self.assertEqual(list(machine.parseErrors()), [])
    return machine

  def test_table_data_of_qt(self) -> None:
    """The table data Qt compiles a document into gives its data names,
    two string ids reading 'alpha' and 'beta', and the address of its
    instructions."""
    machine = self._machine(WITH_DATA)
    table = machine.tableData()
    address, count = self._orSkip(table.dataNames)
    self.assertEqual(count, 2)
    ids = (ctypes.c_int32 * count).from_address(address)[:]
    names = [self._call(
        'QtScxml', 'ritual_ZNK15QScxmlTableData6stringEi',
        table.uglySide.getAddress(), one) for one in ids]
    self.assertEqual(names, ['alpha', 'beta'])
    instructions = table.instructions()
    self.assertIsInstance(instructions, int)
    self.assertGreater(instructions, 0)
    self.assertEqual(self._machine(INVOKED).tableData().dataNames()[1], 0)

  def test_table_data_written_by_python(self) -> None:
    """A table data of Python is made, and Qt's 'instructions()' and
    'dataNames()' give the addresses of the memory it keeps, the count
    written where Qt says; the cute ones refuse on it."""
    from cutienator.QtScxml import QScxmlTableData
    names = (ctypes.c_int32 * 3)(4, 5, 6)
    code = (ctypes.c_int32 * 2)(-1, -1)

    def instructions(self: Any) -> int:
      """The address of 'code'."""
      return ctypes.addressof(code)

    def dataNames(self: Any) -> tuple:
      """The address of 'names', and its count."""
      return ctypes.addressof(names), 3

    Table = _writeEvery(QScxmlTableData, 'Table', {
        'instructions': instructions, 'dataNames': dataNames})
    table = Table()
    address = self._orSkip(lambda: table.uglySide.getAddress())
    self.assertEqual(self._call(
        'QtScxml', 'ritual_ZNK15QScxmlTableData12instructionsEv', address),
        ctypes.addressof(code))
    count = ctypes.c_int(0)
    self.assertEqual(self._call(
        'QtScxml', 'ritual_ZNK15QScxmlTableData9dataNamesEPi', address,
        ctypes.addressof(count)), ctypes.addressof(names))
    self.assertEqual(count.value, 3)
    for name in ('instructions', 'dataNames'):
      with self.assertRaises(NotImplementedError) as caught:
        getattr(QScxmlTableData, name)(table)
      self.assertIn('abstract method', str(caught.exception))

  def test_table_data_refused_without_instructions(self) -> None:
    """A table data of Python leaving 'instructions' or 'dataNames'
    unwritten is refused before C++: Qt reads through the addresses they
    give."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtScxml import QScxmlTableData

    def dataNames(self: Any) -> tuple:
      """No names."""
      return None, 0

    Table = _writeEvery(QScxmlTableData, 'NoCode', {'dataNames': dataNames})
    with self.assertRaises(MissingImplementation) as caught:
      Table()
    self.assertIn("'instructions'", str(caught.exception))
    self.assertNotIn("'dataNames'", str(caught.exception))
