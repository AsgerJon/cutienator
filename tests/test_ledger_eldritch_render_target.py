"""
TestLedgerEldritchRenderTarget tests what was written by hand on 2026-12-15
so that a program can draw into a texture with no window: the value classes
QRhiColorAttachment and QRhiTextureRenderTargetDescription of QtGui, the
eldritch classes QRhiRenderBuffer, QRhiShadingRateMap and
QRhiTextureRenderTarget, the functions of QRhi that make them and that
begin and end a frame without a window, and 'msaaColorBuffer' and
'depthStencilBuffer' of QRhiWidget and QQuickRhiItemRenderer. They run
against the real target files on the Null backend, which needs no graphics
card, and which clears and draws nothing: the pixels seen here are uploaded
within the pass. It makes no QRhiShadingRateMap, so none is seen here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import copy
import gc
import inspect
import json
import os
import re
import sys
import textwrap
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

#  The class, whether a program makes one, the stem of its class file, the
#  stems of its ritual files (that of a struct inside it after its own) and
#  how many rituals they have in all.
_CLASSES = (
  ('QRhiColorAttachment', True, '_q_rhi_color_attachment',
   ('q_rhi_color_attachment',), 21),
  ('QRhiTextureRenderTargetDescription', True,
   '_q_rhi_texture_render_target_description',
   ('q_rhi_texture_render_target_description',), 19),
  ('QRhiRenderBuffer', False, '_q_rhi_render_buffer',
   ('q_rhi_render_buffer', 'q_rhi_render_buffer__native_render_buffer'),
   16),
  ('QRhiShadingRateMap', False, '_q_rhi_shading_rate_map',
   ('q_rhi_shading_rate_map',
    'q_rhi_shading_rate_map__native_shading_rate_map'), 7),
  ('QRhiTextureRenderTarget', False, '_q_rhi_texture_render_target',
   ('q_rhi_texture_render_target',), 6),
)

#  The two rituals of a color attachment the class file of the description
#  asks, to see whether the attachment holds anything.
_ASKED = {
  'ritual_cute_rhi_color_attachment_texture',
  'ritual_cute_rhi_color_attachment_render_buffer',
}

#  The rituals added to ritual files that were there: the package, the
#  stem, the rituals.
_ADDED = (
  ('QtGui', 'q_rhi', (
    'ritual_cute_rhi_new_render_buffer',
    'ritual_cute_rhi_new_shading_rate_map',
    'ritual_cute_rhi_new_texture_render_target',
    'ritual_cute_rhi_begin_offscreen_frame',
    'ritual_cute_rhi_end_offscreen_frame')),
  ('QtWidgets', 'q_rhi_widget', (
    'ritual_cute_rhi_widget_msaa_color_buffer',
    'ritual_cute_rhi_widget_depth_stencil_buffer')),
  ('QtQuick', 'q_quick_rhi_item_renderer', (
    'ritual_cute_quick_rhi_item_renderer_msaa_color_buffer',
    'ritual_cute_quick_rhi_item_renderer_depth_stencil_buffer')),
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


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchRenderTarget(BaseTest):
  """A program draws into a texture with no window."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the
    Null backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  def setUp(self) -> None:
    """A QRhi of the Null backend, which Python owns."""
    from cutienator.QtGui import QRhi
    self.rhi = QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _wide(size: Any) -> Tuple[int, int]:
    """The two numbers of a QSize."""
    return size.width(), size.height()

  def _createTexture(self, width: int, height: int) -> Any:
    """A texture of the format RGBA8 that a pass draws into."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    texture = self.rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(width, height), 1,
        QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    return texture

  def _createBuffer(self, width: int, height: int, *args) -> Any:
    """A render buffer for depth and stencil."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiRenderBuffer
    buffer = self.rhi.newRenderBuffer(
        QRhiRenderBuffer.Type.DepthStencil, QSize(width, height), *args)
    self.assertTrue(buffer.create())
    return buffer

  def _createTarget(self, texture: Any, *args) -> Any:
    """A target that draws into a texture, with its descriptor, made."""
    from cutienator.QtGui import QRhiColorAttachment
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    target = self.rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(
            QRhiColorAttachment(texture), *args))
    target.setRenderPassDescriptor(
        target.newCompatibleRenderPassDescriptor())
    self.assertTrue(target.create())
    return target

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_two_are_made_and_three_are_eldritch(self) -> None:
    """The five classes are in the package of QtGui; a program makes one
    of the first two by calling the class, and of the others none."""
    from cutienator import QtGui
    from cutienator.cute import EldritchError, MetaCute
    for name, isMade, _, __, ___ in _CLASSES:
      self.assertIn(name, QtGui.__all__)
      cls = getattr(QtGui, name)
      self.assertIsInstance(cls, MetaCute)
      self.assertEqual(cls.__qt_class__, name)
      self.assertIs(MetaCute.isEldritch(cls), not isMade, name)
      if isMade:
        self.assertIsInstance(cls(), cls)
        self.assertTrue(cls.__delete_ritual__.endswith('_drop'))
        continue
      with self.assertRaises(EldritchError, msg=name):
        cls()
    self.assertTrue(
        issubclass(QtGui.QRhiTextureRenderTarget, QtGui.QRhiRenderTarget))
    for cls in (QtGui.QRhiRenderBuffer, QtGui.QRhiShadingRateMap):
      self.assertTrue(issubclass(cls, QtGui.QRhiResource))

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the five class files name is in the sigil files of the
    class, and every sigil there is named; the rituals added to QRhi,
    QRhiWidget and QQuickRhiItemRenderer are written, named and have their
    sigils; and QRhi no longer says it leaves their functions out."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    rituals = os.path.join(package, 'occult', 'rituals')
    for name, _, classStem, stems, count in _CLASSES:
      with open(os.path.join(package, 'QtGui', '%s.py' % classStem)) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      sigils = set()
      for stem in stems:
        path = os.path.join(rituals, 'QtGuiRituals', '%s.json' % stem)
        with open(path) as file:
          sigils |= set(json.load(file)['sigils'])
      if name.endswith('Description'):
        self.assertTrue(_ASKED <= named)
        named -= _ASKED
      self.assertEqual(named, sigils, name)
      self.assertEqual(len(named), count, name)
    for part, stem, added in _ADDED:
      with open(os.path.join(package, part, '_%s.py' % stem)) as file:
        text = file.read()
      folder = os.path.join(rituals, '%sRituals' % part)
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = json.load(file)['sigils']
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        cpp = file.read()
      for ritual in added:
        self.assertIn("'%s'" % ritual, text)
        self.assertIn(ritual, sigils)
        self.assertIn('%s(' % ritual, cpp)
    from cutienator.QtGui import QRhi
    exists, _, leftOut = QRhi.__doc__.partition(
        'What is left out, and why')
    for function in ('newRenderBuffer', 'newShadingRateMap',
                     'newTextureRenderTarget', 'beginOffscreenFrame',
                     'endOffscreenFrame', 'BeginFrameFlag'):
      self.assertIn("'%s'" % function, exists)
      self.assertNotIn("'%s'" % function, leftOut)

  def test_the_enumerating_classes(self) -> None:
    """The members have the numbers Qt gives them; the flags Qt gives no
    name in have the value that is no flag, and nothing else."""
    from cutienator.QtGui import QRhi, QRhiRenderBuffer
    from cutienator.QtGui import QRhiTextureRenderTarget
    for cls, members in (
        (QRhiRenderBuffer.Type, dict(DepthStencil=0, Color=1)),
        (QRhiRenderBuffer.Flag, dict(UsedWithSwapChainOnly=1)),
        (QRhiTextureRenderTarget.Flag, dict(
            PreserveColorContents=1, PreserveDepthStencilContents=2,
            DoNotStoreDepthStencilContents=4))):
      self.assertEqual({one.name: one.value for one in cls}, members)
    self.assertIs(QRhiRenderBuffer.Flags, QRhiRenderBuffer.Flag)
    self.assertIs(
        QRhiTextureRenderTarget.Flags, QRhiTextureRenderTarget.Flag)
    self.assertIs(QRhi.BeginFrameFlags, QRhi.BeginFrameFlag)
    self.assertEqual(len(QRhi.BeginFrameFlag), 0)
    self.assertIs(QRhi.BeginFrameFlags(), QRhi.BeginFrameFlag.NULL)
    self.assertEqual(QRhi.BeginFrameFlag.NULL.value, 0)

  def test_the_two_structs(self) -> None:
    """Each holds one number of C++'s 'quint64', 0 at first, refuses
    anything else before C++, and is copied whole."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiRenderBuffer, QRhiShadingRateMap
    for cls in (QRhiRenderBuffer.NativeRenderBuffer,
                QRhiShadingRateMap.NativeShadingRateMap):
      native = cls()
      self.assertEqual(native.object, 0)
      native.object = 2 ** 64 - 1
      for other in (copy.copy(native), copy.deepcopy(native), cls(native)):
        self.assertIsNot(other, native)
        self.assertEqual(other.object, 2 ** 64 - 1)
        other.object = 7
        self.assertEqual(native.object, 2 ** 64 - 1)
      for wrong in ('7', None, 1.5):
        with self.assertRaises(TypeException, msg=repr(wrong)):
          native.object = wrong
      for wrong in (-1, 2 ** 64):
        with self.assertRaises(OverflowError, msg=repr(wrong)):
          native.object = wrong
      self.assertEqual(native.object, 2 ** 64 - 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A render buffer  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_qrhi_makes_a_render_buffer(self) -> None:
    """It is of the type, size, number of samples and flags it was asked
    with, each left out as in Qt, and holds the cute QRhi; what a program
    sets is what it reads."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiRenderBuffer, QRhiResource, QRhiTexture
    kinds, flags = QRhiRenderBuffer.Type, QRhiRenderBuffer.Flags
    only = QRhiRenderBuffer.Flag.UsedWithSwapChainOnly
    size, rgba = QSize(8, 4), QRhiTexture.Format.RGBA8
    for more, samples, flag in (
        ((), 1, flags()), ((4,), 4, flags()), ((4, only), 4, only),
        ((1, only, rgba), 1, only)):
      buffer = self.rhi.newRenderBuffer(kinds.Color, size, *more)
      self.assertIsInstance(buffer, QRhiRenderBuffer)
      self.assertIs(buffer.resourceType(), QRhiResource.Type.RenderBuffer)
      self.assertIs(buffer.__kept_rhi__, self.rhi)
      self.assertIs(buffer.rhi(), self.rhi)
      self.assertIs(buffer.type(), kinds.Color)
      self.assertEqual(self._wide(buffer.pixelSize()), (8, 4))
      self.assertEqual(buffer.sampleCount(), samples)
      self.assertIs(buffer.flags(), flag)
      self.assertIs(buffer.backingFormat(), rgba)
      self.assertTrue(buffer.create())
      buffer.deleteLater()
    buffer = self.rhi.newRenderBuffer(kinds.Color, size)
    buffer.setType(kinds.DepthStencil)
    buffer.setPixelSize(QSize(16, 9))
    buffer.setSampleCount(2)
    buffer.setFlags(only)
    self.assertIs(buffer.type(), kinds.DepthStencil)
    self.assertEqual(self._wide(buffer.pixelSize()), (16, 9))
    self.assertEqual(buffer.sampleCount(), 2)
    self.assertIs(buffer.flags(), only)
    self.assertIs(
        buffer.backingFormat(), QRhiTexture.Format.UnknownFormat)
    for wrong in ((None, size), (kinds.Color, None),
                  (kinds.Color, size, 1.5), (kinds.Color, size, 1, rgba)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        self.rhi.newRenderBuffer(*wrong)
    buffer.deleteLater()

  def test_a_render_buffer_of_another_library(self) -> None:
    """Only OpenGL takes one: the Null backend answers False, and what is
    no NativeRenderBuffer is refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiRenderBuffer
    buffer = self._createBuffer(8, 4)
    native = QRhiRenderBuffer.NativeRenderBuffer()
    native.object = 3
    self.assertIs(buffer.createFrom(native), False)
    for wrong in (3, None, buffer):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        buffer.createFrom(wrong)
    buffer.deleteLater()

  def test_the_null_backend_has_no_shading_rate_map(self) -> None:
    """Qt gives none there, which comes back as None."""
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    self.assertIsNone(self.rhi.newShadingRateMap())
    desc = QRhiTextureRenderTargetDescription()
    desc.setShadingRateMap(None)
    self.assertIsNone(desc.shadingRateMap())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is drawn into # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_color_attachment(self) -> None:
    """It holds a texture or a render buffer by its address, and the
    numbers a program sets; a copy is one of its own."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiColorAttachment
    texture, buffer = self._createTexture(8, 4), self._createBuffer(8, 4)
    numbers = ('layer', 'level', 'resolveLayer', 'resolveLevel',
               'multiViewCount')
    empty = QRhiColorAttachment()
    self.assertIsNone(empty.texture())
    self.assertIsNone(empty.renderBuffer())
    self.assertIsNone(empty.resolveTexture())
    for name in numbers:
      self.assertEqual(getattr(empty, name)(), 0, name)
    self.assertIs(QRhiColorAttachment(texture).texture(), texture)
    self.assertIsNone(QRhiColorAttachment(texture).renderBuffer())
    item = QRhiColorAttachment(buffer)
    self.assertIs(item.renderBuffer(), buffer)
    self.assertIsNone(item.texture())
    item.setResolveTexture(texture)
    for index, name in enumerate(numbers):
      setter = getattr(item, 'set%s%s' % (name[0].upper(), name[1:]))
      setter(index + 1)
      self.assertEqual(getattr(item, name)(), index + 1, name)
      with self.assertRaises(DispatchException, msg=name):
        setter('a')
    for other in (copy.copy(item), copy.deepcopy(item),
                  QRhiColorAttachment(item)):
      self.assertIs(other.renderBuffer(), buffer)
      self.assertIs(other.resolveTexture(), texture)
      self.assertEqual(
          [getattr(other, name)() for name in numbers], [1, 2, 3, 4, 5])
      other.setLayer(9)
      self.assertEqual(item.layer(), 1)
      self.assertFalse(other == item)
    item.setRenderBuffer(None)
    item.setTexture(texture)
    item.setResolveTexture(None)
    self.assertIsNone(item.renderBuffer())
    self.assertIs(item.texture(), texture)
    self.assertIsNone(item.resolveTexture())
    item.setTexture(None)
    self.assertIsNone(item.texture())
    item.setRenderBuffer(buffer)
    self.assertIs(item.renderBuffer(), buffer)
    for name, wrong in (('setTexture', buffer), ('setRenderBuffer', texture),
                        ('setResolveTexture', buffer)):
      with self.assertRaises(DispatchException, msg=name):
        getattr(item, name)(wrong)
    for wrong in (None, self.rhi, 3):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QRhiColorAttachment(wrong)

  def test_a_description_is_made_in_five_ways(self) -> None:
    """Of nothing, of an attachment, of one with a render buffer or a
    texture for depth, and of another description; each function that
    sets is answered by the one that reads."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiColorAttachment
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    made = QRhiTextureRenderTargetDescription
    texture, depth = self._createTexture(8, 4), self._createTexture(8, 4)
    buffer, item = self._createBuffer(8, 4), QRhiColorAttachment(texture)
    empty = made()
    self.assertEqual(empty.colorAttachmentCount(), 0)
    self.assertEqual(empty.depthLayer(), -1)
    for name in ('depthStencilBuffer', 'depthTexture',
                 'depthResolveTexture', 'shadingRateMap'):
      self.assertIsNone(getattr(empty, name)(), name)
    plain = made(item)
    self.assertEqual(plain.colorAttachmentCount(), 1)
    self.assertIs(plain.colorAttachmentAt(0).texture(), texture)
    self.assertIsNone(plain.depthStencilBuffer())
    self.assertIs(made(item, buffer).depthStencilBuffer(), buffer)
    self.assertIsNone(made(item, buffer).depthTexture())
    full = made(item, depth)
    self.assertIs(full.depthTexture(), depth)
    self.assertIsNone(full.depthStencilBuffer())
    full.setDepthLayer(2)
    full.setDepthResolveTexture(texture)
    for other in (copy.copy(full), copy.deepcopy(full), made(full)):
      self.assertIs(other.depthTexture(), depth)
      self.assertIs(other.depthResolveTexture(), texture)
      self.assertEqual(other.depthLayer(), 2)
      self.assertEqual(other.colorAttachmentCount(), 1)
      other.setDepthLayer(5)
      self.assertEqual(full.depthLayer(), 2)
      self.assertFalse(other == full)
    full.setDepthTexture(None)
    full.setDepthResolveTexture(None)
    full.setDepthStencilBuffer(buffer)
    self.assertIsNone(full.depthTexture())
    self.assertIsNone(full.depthResolveTexture())
    self.assertIs(full.depthStencilBuffer(), buffer)
    full.setDepthStencilBuffer(None)
    self.assertIsNone(full.depthStencilBuffer())
    #  A texture is an attachment by itself, as in C++ (P198).
    self.assertIs(made(texture).colorAttachmentAt(0).texture(), texture)
    for wrong in ((None,), (item, None), (item, item)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        made(*wrong)
    for name, wrong in (('setDepthTexture', buffer),
                        ('setDepthStencilBuffer', depth),
                        ('setDepthResolveTexture', buffer),
                        ('setShadingRateMap', depth)):
      with self.assertRaises(DispatchException, msg=name):
        getattr(full, name)(wrong)

  def test_a_description_takes_a_list(self) -> None:
    """The attachments of a list take the place of those there were; each
    is copied in and copied out; an index that is not there and an element
    that is no attachment are refused."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiColorAttachment
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    textures = [self._createTexture(8, 4) for _ in range(3)]
    items = [QRhiColorAttachment(texture) for texture in textures]
    desc = QRhiTextureRenderTargetDescription(items[2])
    desc.setColorAttachments(items)
    self.assertEqual(desc.colorAttachmentCount(), 3)
    for index, texture in enumerate(textures):
      self.assertIs(desc.colorAttachmentAt(index).texture(), texture)
    items[0].setLevel(4)
    desc.colorAttachmentAt(0).setLevel(5)
    self.assertEqual(desc.colorAttachmentAt(0).level(), 0)
    with self.assertRaises(TypeException):
      desc.setColorAttachments([items[0], textures[1]])
    self.assertEqual(desc.colorAttachmentCount(), 3)
    for index in (-1, 3):
      with self.assertRaises(IndexError, msg=index):
        desc.colorAttachmentAt(index)
    desc.setColorAttachments([])
    self.assertEqual(desc.colorAttachmentCount(), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The target # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_target_of_a_texture(self) -> None:
    """It gives back a copy of its description, its flags and the
    descriptor it was handed, has the size of its texture, and takes a
    texture made anew in another size by itself."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiRenderPassDescriptor, QRhiResource
    from cutienator.QtGui import QRhiTextureRenderTarget
    flag = QRhiTextureRenderTarget.Flag
    texture, buffer = self._createTexture(8, 4), self._createBuffer(8, 4)
    target = self._createTarget(texture, buffer)
    self.assertIsInstance(target, QRhiTextureRenderTarget)
    self.assertIs(
        target.resourceType(), QRhiResource.Type.TextureRenderTarget)
    self.assertIs(target.__kept_rhi__, self.rhi)
    desc = target.description()
    self.assertIs(desc.colorAttachmentAt(0).texture(), texture)
    self.assertIs(desc.depthStencilBuffer(), buffer)
    desc.setDepthStencilBuffer(None)
    self.assertIs(target.description().depthStencilBuffer(), buffer)
    target.setDescription(desc)
    self.assertIsNone(target.description().depthStencilBuffer())
    self.assertIs(target.flags(), flag.NULL)
    both = flag.PreserveColorContents | flag.PreserveDepthStencilContents
    target.setFlags(both)
    self.assertIs(target.flags(), both)
    flagged = self.rhi.newTextureRenderTarget(
        desc, flag.DoNotStoreDepthStencilContents)
    self.assertIs(flagged.flags(), flag.DoNotStoreDepthStencilContents)
    descriptor = target.newCompatibleRenderPassDescriptor()
    self.assertIsInstance(descriptor, QRhiRenderPassDescriptor)
    self.assertIsNot(descriptor, target.renderPassDescriptor())
    self.assertTrue(descriptor.isCompatible(target.renderPassDescriptor()))
    self.assertIs(descriptor.__kept_rhi__, self.rhi)
    self.assertIs(
        descriptor.newCompatibleRenderPassDescriptor().__kept_rhi__,
        self.rhi)
    target.setRenderPassDescriptor(descriptor)
    self.assertIs(target.renderPassDescriptor(), descriptor)
    self.assertTrue(target.create())
    self.assertEqual(self._wide(target.pixelSize()), (8, 4))
    self.assertEqual(target.sampleCount(), 1)
    self.assertEqual(target.devicePixelRatio(), 1.0)
    texture.setPixelSize(QSize(32, 16))
    self.assertEqual(self._wide(target.pixelSize()), (8, 4))
    self.assertTrue(texture.create())
    self.assertEqual(self._wide(target.pixelSize()), (32, 16))

  def test_the_size_of_a_level_and_of_depth_alone(self) -> None:
    """A target of a smaller mip level is as large as that level, and one
    with no color attachment as its render buffer or texture for depth."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiColorAttachment, QRhiTexture
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    flag = QRhiTexture.Flag
    texture = self.rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(32, 16), 1,
        flag.RenderTarget | flag.MipMapped)
    self.assertTrue(texture.create())
    item = QRhiColorAttachment(texture)
    item.setLevel(2)
    depth = QRhiTextureRenderTargetDescription()
    depth.setDepthStencilBuffer(self._createBuffer(7, 5))
    shadow = QRhiTextureRenderTargetDescription()
    shadow.setDepthTexture(self._createTexture(6, 3))
    for desc, size in (
        (QRhiTextureRenderTargetDescription(item), (8, 4)),
        (depth, (7, 5)), (shadow, (6, 3))):
      target = self.rhi.newTextureRenderTarget(desc)
      self.assertTrue(target.create())
      self.assertEqual(self._wide(target.pixelSize()), size)
      target.deleteLater()

  def test_an_attachment_of_nothing_is_refused(self) -> None:
    """Qt reads the size of a render buffer where a color attachment has
    no texture, without looking whether there is one, which ended the
    program 9 of 9 times: so no target is handed such a description."""
    from cutienator.QtGui import QRhiColorAttachment
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    item = QRhiColorAttachment(self._createTexture(8, 4))
    empty = QRhiTextureRenderTargetDescription(QRhiColorAttachment())
    second = QRhiTextureRenderTargetDescription()
    second.setColorAttachments([item, QRhiColorAttachment()])
    target = self._createTarget(self._createTexture(6, 2))
    for desc, index in ((empty, 0), (second, 1)):
      for call in (self.rhi.newTextureRenderTarget, target.setDescription):
        with self.assertRaises(ValueError) as context:
          call(desc)
        self.assertIn(
            'color attachment at %d ' % index, str(context.exception))
    self.assertTrue(target.create())
    self.assertEqual(self._wide(target.pixelSize()), (6, 2))
    #  A render buffer alone is enough.
    self.assertTrue(self.rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(
            QRhiColorAttachment(self._createBuffer(3, 2)))).create())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A frame with no window # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_frame_gives_a_command_buffer(self) -> None:
    """'beginOffscreenFrame' gives whether it began and the command
    buffer, the same one each time, which holds the cute QRhi. Inside a
    frame Qt warns, goes on with that frame and gives none."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhi, QRhiCommandBuffer
    success = QRhi.FrameOpResult.FrameOpSuccess
    self.assertFalse(self.rhi.isRecordingFrame())
    result, cb = self.rhi.beginOffscreenFrame()
    self.assertIs(result, success)
    self.assertIsInstance(cb, QRhiCommandBuffer)
    self.assertIs(cb.__kept_rhi__, self.rhi)
    self.assertTrue(self.rhi.isRecordingFrame())
    self.assertEqual(self.rhi.beginOffscreenFrame(), (success, None))
    self.assertTrue(self.rhi.isRecordingFrame())
    self.assertIs(self.rhi.endOffscreenFrame(), success)
    self.assertFalse(self.rhi.isRecordingFrame())
    for args, kwargs in (((QRhi.BeginFrameFlags(),), dict()),
                         ((), dict(flags=QRhi.BeginFrameFlags()))):
      self.assertEqual(
          self.rhi.beginOffscreenFrame(*args, **kwargs), (success, cb))
      self.assertIs(
          self.rhi.endOffscreenFrame(QRhi.EndFrameFlags()), success)
    with self.assertRaises(DispatchException):
      self.rhi.beginOffscreenFrame('a')
    with self.assertRaises(DispatchException):
      self.rhi.endOffscreenFrame('a')

  def test_a_pass_into_a_texture_is_read_back(self) -> None:
    """Pixels that go into the texture within a pass are read back as the
    pass ends, and are there when 'endOffscreenFrame' returns. What was to
    go within the frame is gone after it."""
    from cutienator.QtGui import QColor, QImage, QRhiDepthStencilClearValue
    from cutienator.QtGui import QRhiReadbackDescription, QRhiReadbackResult
    texture = self._createTexture(8, 4)
    target = self._createTarget(texture, self._createBuffer(8, 4))
    image = QImage(8, 4, QImage.Format.Format_RGBA8888)
    image.fill(QColor(10, 20, 30, 255))
    result = QRhiReadbackResult()
    _, cb = self.rhi.beginOffscreenFrame()
    before = self.rhi.nextResourceUpdateBatch()
    before.uploadTexture(texture, image)
    cb.beginPass(
        target, QColor(0, 0, 0), QRhiDepthStencilClearValue(), before)
    after = self.rhi.nextResourceUpdateBatch()
    after.readBackTexture(QRhiReadbackDescription(texture), result)
    cb.endPass(after)
    target.deleteLater()
    self.rhi.endOffscreenFrame()
    self.assertEqual(self._wide(result.pixelSize), (8, 4))
    self.assertEqual(
        bytes(result.data.data()), bytes((10, 20, 30, 255)) * 32)
    with self.assertRaises(RuntimeError):
      target.pixelSize()

  def test_the_lines_of_the_docstring_run(self) -> None:
    """The example in the docstring of QRhiTextureRenderTarget, run as it
    stands there."""
    from cutienator import QtGui
    from cutienator.QtCore import QSize
    doc = inspect.cleandoc(QtGui.QRhiTextureRenderTarget.__doc__)
    section = doc.split('How a program draws into a texture')[1]
    section = section.split('What to expect')[0]
    blocks = [block for block in section.split('\n\n')
              if block.startswith('  ')]
    self.assertEqual(len(blocks), 2)
    names = {name: getattr(QtGui, name) for name in (
        'QColor', 'QRhiColorAttachment', 'QRhiDepthStencilClearValue',
        'QRhiTexture', 'QRhiTextureRenderTargetDescription')}
    names.update(rhi=self.rhi, size=QSize(8, 4))
    for block in blocks:
      exec(compile(textwrap.dedent(block), 'docstring', 'exec'), names)
    self.assertEqual(self._wide(names['target'].pixelSize()), (8, 4))
    self.assertIs(
        names['result'], QtGui.QRhi.FrameOpResult.FrameOpSuccess)
    self.assertFalse(self.rhi.isRecordingFrame())

  def test_a_pipeline_is_made_for_the_target_and_draws(self) -> None:
    """Qt makes a pipeline of the descriptor the target made, with no
    window anywhere, and a pass into the target draws with it."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QColor, QRhiBuffer, QRhiShaderStage
    from cutienator.QtGui import QRhiDepthStencilClearValue, QRhiViewport
    from cutienator.QtGui import QRhiShaderResourceBinding, QShader
    from cutienator.QtGui import QRhiVertexInputAttribute
    from cutienator.QtGui import QRhiVertexInputBinding
    from cutienator.QtGui import QRhiVertexInputLayout
    target = self._createTarget(self._createTexture(8, 4))
    usage = QRhiBuffer.UsageFlag
    corners = self.rhi.newBuffer(
        QRhiBuffer.Type.Immutable, usage.VertexBuffer, 24)
    numbers = self.rhi.newBuffer(
        QRhiBuffer.Type.Dynamic, usage.UniformBuffer, 64)
    self.assertTrue(corners.create() and numbers.create())
    bindings = self.rhi.newShaderResourceBindings()
    bindings.setBindings([QRhiShaderResourceBinding.uniformBuffer(
        0, QRhiShaderResourceBinding.StageFlag.VertexStage, numbers)])
    self.assertTrue(bindings.create())
    layout = QRhiVertexInputLayout()
    layout.setBindings([QRhiVertexInputBinding(8)])
    layout.setAttributes([QRhiVertexInputAttribute(
        0, 0, QRhiVertexInputAttribute.Format.Float2, 0)])
    stages = QRhiShaderStage.Type
    pipeline = self.rhi.newGraphicsPipeline()
    pipeline.setShaderStages([
        QRhiShaderStage(
            stages.Vertex, QShader.fromSerialized(QByteArray(_VERTEX))),
        QRhiShaderStage(
            stages.Fragment,
            QShader.fromSerialized(QByteArray(_FRAGMENT)))])
    pipeline.setVertexInputLayout(layout)
    pipeline.setShaderResourceBindings(bindings)
    self.assertFalse(pipeline.create())
    pipeline.setRenderPassDescriptor(target.renderPassDescriptor())
    self.assertTrue(pipeline.create())
    _, cb = self.rhi.beginOffscreenFrame()
    cb.beginPass(target, QColor(0, 0, 0), QRhiDepthStencilClearValue())
    cb.setGraphicsPipeline(pipeline)
    cb.setViewport(QRhiViewport(0, 0, 8, 4))
    cb.setShaderResources()
    cb.setVertexInput(0, [(corners, 0)])
    cb.draw(3)
    cb.endPass()
    self.rhi.endOffscreenFrame()
    self.assertFalse(self.rhi.isRecordingFrame())

  def test_a_qrhi_outlives_what_it_made(self) -> None:
    """A QRhi of Python stays while a program holds a command buffer, a
    target, a descriptor or a render buffer of it alone, and goes with
    the last of them."""
    from cutienator.QtGui import QRhi

    def hold(what: str) -> Any:
      """One thing of a QRhi of its own, and nothing else."""
      self.setUp()
      self.rhi.addCleanupCallback(lambda rhi: gone.append(what))
      target = self._createTarget(self._createTexture(8, 4))
      _, cb = self.rhi.beginOffscreenFrame()
      self.rhi.endOffscreenFrame()
      return dict(
          cb=cb, target=target, buffer=self._createBuffer(8, 4),
          descriptor=target.newCompatibleRenderPassDescriptor())[what]

    other = QRhi.create(QRhi.Implementation.Null, None)
    for name in ('cb', 'target', 'buffer', 'descriptor'):
      gone = []
      held = hold(name)
      self.rhi = other
      gc.collect()
      self.assertEqual(gone, [], name)
      self.assertIsNotNone(held)
      del held
      gc.collect()
      self.assertEqual(gone, [name])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What QRhiWidget and Qt Quick hand out  # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _createScene(seen: List[Any], samples: int) -> Dict[str, Any]:
    """A render control with its window and an item of that many samples a
    point, whose renderer notes what it is handed as it draws."""
    from cutienator.QtQuick import QQuickRenderControl, QQuickRhiItem
    from cutienator.QtQuick import QQuickRhiItemRenderer, QQuickWindow
    kept = dict()

    class Renderer(QQuickRhiItemRenderer):
      """Notes the two render buffers."""

      def initialize(self, cb: Any) -> None:
        """Notes them, and what a frame begun within a frame gives."""
        seen.append((
            self.msaaColorBuffer(), self.depthStencilBuffer(),
            self.renderTarget(), self.rhi().beginOffscreenFrame()))

      def synchronize(self, item: Any) -> None:
        """Nothing to take from the item."""

      def render(self, cb: Any) -> None:
        """Nothing to draw."""

    class Item(QQuickRhiItem):
      """An item whose renderer is a Renderer."""

      def createRenderer(self) -> Any:
        """A new renderer, kept, as Qt owns it from here on."""
        kept['renderer'] = Renderer()
        return kept['renderer']

    kept['control'] = QQuickRenderControl()
    kept['window'] = QQuickWindow(kept['control'])
    kept['window'].resize(64, 48)
    kept['item'] = Item()
    kept['item'].setSampleCount(samples)
    kept['item'].setParentItem(kept['window'].contentItem())
    kept['item'].setWidth(64)
    kept['item'].setHeight(48)
    if not kept['control'].initialize():
      raise RuntimeError('Qt Quick has no QRhi here')
    return kept

  def test_a_renderer_of_qt_quick_has_its_buffers(self) -> None:
    """The render buffer for depth is there in each case; the one for
    colors only where the item has several samples a point. The size is
    that of the item. Inside the frame of Qt Quick no other is begun."""
    from cutienator.QtGui import QRhi, QRhiRenderBuffer
    for samples in (1, 4):
      seen = []
      kept = self._createScene(seen, samples)
      control = kept['control']
      control.polishItems()
      control.beginFrame()
      control.sync()
      control.render()
      control.endFrame()
      self.assertEqual(len(seen), 1)
      color, depth, target, frame = seen[0]
      self.assertIsInstance(depth, QRhiRenderBuffer)
      self.assertIs(depth.type(), QRhiRenderBuffer.Type.DepthStencil)
      self.assertEqual(depth.sampleCount(), samples)
      self.assertEqual(
          self._wide(depth.pixelSize()), self._wide(target.pixelSize()))
      self.assertEqual(
          frame, (QRhi.FrameOpResult.FrameOpSuccess, None))
      if samples == 1:
        self.assertIsNone(color)
        continue
      self.assertIsInstance(color, QRhiRenderBuffer)
      self.assertIs(color.type(), QRhiRenderBuffer.Type.Color)
      self.assertEqual(color.sampleCount(), samples)

  def test_a_widget_that_has_not_drawn_has_none(self) -> None:
    """No headless platform of Qt gives a QRhiWidget a QRhi, so it has
    neither buffer here: None."""
    from cutienator.QtWidgets import QRhiWidget
    widget = QRhiWidget()
    self.assertIsNone(widget.msaaColorBuffer())
    self.assertIsNone(widget.depthStencilBuffer())
