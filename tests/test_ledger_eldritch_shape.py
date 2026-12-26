"""
TestLedgerEldritchShape tests what was written by hand on 2026-12-14 so
that a program can hand Qt's rendering layer what a shape is drawn from:
the eldritch class QRhiBuffer and the value classes QRhiViewport and
QRhiScissor of QtGui, and the functions of QRhi, QRhiResourceUpdateBatch
and QRhiCommandBuffer that give or take them. They run against the real
target files, on a QRhi of the Null backend, which draws nothing and
needs no graphics card, and with Qt Quick drawing through such a QRhi.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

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
#  class with a class written inside it, the stem of the ritual file of
#  that one after it.
_CLASSES = (
  ('QRhiBuffer', '_q_rhi_buffer', 'q_rhi_buffer',
   'q_rhi_buffer__native_buffer'),
  ('QRhiViewport', '_q_rhi_viewport', 'q_rhi_viewport'),
  ('QRhiScissor', '_q_rhi_scissor', 'q_rhi_scissor'),
  ('QRhi', '_q_rhi', 'q_rhi'),
  ('QRhiResourceUpdateBatch', '_q_rhi_resource_update_batch',
   'q_rhi_resource_update_batch'),
)

#  The three corners of a triangle, two numbers of C's 'float' each.
_CORNERS = struct.pack('6f', 0.0, 0.5, -0.5, -0.5, 0.5, -0.5)


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchShape(BaseTest):
  """What a shape is drawn from: buffers, a viewport, a scissor."""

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_one_is_eldritch_and_two_are_made(self) -> None:
    """QRhiBuffer is built on QRhiResource and refuses to be made; a
    QRhiViewport and a QRhiScissor are made."""
    from cutienator.cute import EldritchError
    from cutienator.QtGui import QRhiBuffer, QRhiResource, QRhiScissor
    from cutienator.QtGui import QRhiViewport
    self.assertTrue(issubclass(QRhiBuffer, QRhiResource))
    with self.assertRaises(EldritchError):
      QRhiBuffer()
    self.assertIsInstance(QRhiViewport(), QRhiViewport)
    self.assertIsInstance(QRhiScissor(), QRhiScissor)
    kind = QRhiBuffer.Type
    self.assertEqual(
        [kind.Immutable.value, kind.Static.value, kind.Dynamic.value],
        [0, 1, 2])
    flag = QRhiBuffer.UsageFlag
    self.assertEqual(
        [flag.VertexBuffer.value, flag.IndexBuffer.value,
         flag.UniformBuffer.value, flag.StorageBuffer.value,
         flag.IndirectBuffer.value], [1, 2, 4, 8, 16])
    self.assertIs(QRhiBuffer.UsageFlags, flag)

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
      self.assertEqual(named, sigils, name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A buffer   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_qrhi_makes_a_buffer(self) -> None:
    """'QRhi.newBuffer' gives a QRhiBuffer of the type, usage and size
    asked for, which holds its QRhi; each of the three can be changed."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiBuffer, QRhiResource
    rhi = self._createRhi()
    flag = QRhiBuffer.UsageFlag
    buffer = rhi.newBuffer(
        QRhiBuffer.Type.Immutable, flag.VertexBuffer, len(_CORNERS))
    self.assertIsInstance(buffer, QRhiBuffer)
    self.assertEqual(buffer.resourceType(), QRhiResource.Type.Buffer)
    self.assertIs(buffer.type(), QRhiBuffer.Type.Immutable)
    self.assertEqual(buffer.usage().value, 1)
    self.assertEqual(buffer.size(), 24)
    self.assertIs(buffer.rhi(), rhi)
    self.assertIs(buffer.__kept_rhi__, rhi)
    self.assertTrue(buffer.create())
    both = rhi.newBuffer(
        QRhiBuffer.Type.Static, flag.VertexBuffer | flag.IndexBuffer, 12)
    self.assertEqual(both.usage().value, 3)
    both.setType(QRhiBuffer.Type.Dynamic)
    both.setUsage(flag.UniformBuffer)
    both.setSize(64)
    self.assertIs(both.type(), QRhiBuffer.Type.Dynamic)
    self.assertEqual(both.usage().value, 4)
    self.assertEqual(both.size(), 64)
    self.assertTrue(both.create())
    for wrong in ((None, flag.VertexBuffer, 8),
                  (QRhiBuffer.Type.Static, flag.VertexBuffer, 'eight'),
                  (QRhiBuffer.Type.Static, flag.VertexBuffer)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        rhi.newBuffer(*wrong)
    buffer.deleteLater()
    both.deleteLater()

  def test_a_dynamic_buffer_is_written_whole(self) -> None:
    """The memory Qt gives for a whole update is a view Python writes
    into, and the bytes are the buffer's after it; the function that
    takes the bytes does the same, and refuses more than the buffer
    holds."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QRhiBuffer
    rhi = self._createRhi()
    buffer = rhi.newBuffer(
        QRhiBuffer.Type.Dynamic, QRhiBuffer.UsageFlag.UniformBuffer, 64)
    self.assertTrue(buffer.create())
    view = buffer.beginFullDynamicBufferUpdateForCurrentFrame()
    self.assertIsInstance(view, memoryview)
    self.assertEqual(len(view), 64)
    self.assertEqual(view.format, 'B')
    self.assertEqual(bytes(view), bytes(64))
    view[:len(_CORNERS)] = _CORNERS
    buffer.endFullDynamicBufferUpdateForCurrentFrame()
    del view
    again = buffer.beginFullDynamicBufferUpdateForCurrentFrame()
    self.assertEqual(bytes(again[:len(_CORNERS)]), _CORNERS)
    buffer.endFullDynamicBufferUpdateForCurrentFrame()
    buffer.fullDynamicBufferUpdateForCurrentFrame(
        QByteArray(b'\x01\x02\x03'))
    buffer.fullDynamicBufferUpdateForCurrentFrame(b'\x09\x08')
    buffer.fullDynamicBufferUpdateForCurrentFrame(
        bytearray(b'\x07\x06\x05'), 1)
    again = buffer.beginFullDynamicBufferUpdateForCurrentFrame()
    self.assertEqual(bytes(again[:4]), b'\x07\x08\x03\x00')
    buffer.endFullDynamicBufferUpdateForCurrentFrame()
    del again
    for wrong in ((b'',), (bytes(65),), (b'\x01\x02', 3), (b'\x01', -1)):
      with self.assertRaises(ValueError, msg=repr(wrong)):
        buffer.fullDynamicBufferUpdateForCurrentFrame(*wrong)
    for wrong in (7, 'bytes', None, [1, 2]):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        buffer.fullDynamicBufferUpdateForCurrentFrame(wrong)
    buffer.deleteLater()

  def test_a_batch_takes_the_bytes_of_a_buffer(self) -> None:
    """Every form of 'uploadStaticBuffer' and 'updateDynamicBuffer'
    reaches Qt, with a QByteArray and with memory of Python; a size the
    bytes do not hold is refused before Qt reads past them, and so is
    what holds no bytes."""
    from array import array
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QRhiBuffer
    rhi = self._createRhi()
    flag = QRhiBuffer.UsageFlag
    still = rhi.newBuffer(
        QRhiBuffer.Type.Immutable, flag.VertexBuffer, len(_CORNERS))
    moving = rhi.newBuffer(QRhiBuffer.Type.Dynamic, flag.UniformBuffer, 64)
    self.assertTrue(still.create())
    self.assertTrue(moving.create())
    batch = rhi.nextResourceUpdateBatch()
    held = QByteArray(_CORNERS)
    self.assertIsNone(batch.uploadStaticBuffer(still, held))
    self.assertIsNone(batch.uploadStaticBuffer(still, _CORNERS))
    self.assertIsNone(batch.uploadStaticBuffer(still, 0, held))
    self.assertIsNone(batch.uploadStaticBuffer(still, 8, _CORNERS[:8]))
    self.assertIsNone(batch.uploadStaticBuffer(still, 0, 8, held))
    self.assertIsNone(batch.uploadStaticBuffer(still, 0, 24, _CORNERS))
    self.assertIsNone(batch.updateDynamicBuffer(moving, 0, held))
    self.assertIsNone(batch.updateDynamicBuffer(moving, 4, _CORNERS))
    self.assertIsNone(batch.updateDynamicBuffer(moving, 4, 8, held))
    self.assertIsNone(batch.updateDynamicBuffer(moving, 4, 8, _CORNERS))
    self.assertEqual(held.size(), 24)
    #  Memory of Python: a bytearray, a memoryview, an array of numbers.
    numbers = array('f', (0.0, 0.5, -0.5, -0.5, 0.5, -0.5))
    self.assertEqual(bytes(numbers), _CORNERS)
    for memory in (bytearray(_CORNERS), memoryview(_CORNERS), numbers):
      self.assertIsNone(batch.uploadStaticBuffer(still, memory))
      self.assertIsNone(batch.uploadStaticBuffer(still, 0, memory))
      self.assertIsNone(batch.updateDynamicBuffer(moving, 0, memory))
      self.assertIsNone(batch.updateDynamicBuffer(moving, 0, 4, memory))
    self.assertEqual(bytes(numbers), _CORNERS)
    self.assertIsNone(batch.updateDynamicBuffer(moving, 0, b''))
    for short in (_CORNERS[:8], b''):
      with self.assertRaises(ValueError, msg=len(short)):
        batch.uploadStaticBuffer(still, short)
    with self.assertRaises(ValueError):
      batch.uploadStaticBuffer(still, 0, b'')
    for size in (0, 25, -1):
      with self.assertRaises(ValueError, msg=size):
        batch.uploadStaticBuffer(still, 0, size, _CORNERS)
      with self.assertRaises(ValueError, msg=size):
        batch.updateDynamicBuffer(moving, 0, size, held)
    for wrong in ((still, 7), (still, 0, 0, 0), (still, 'corners'),
                  (still, None), (still, 0, [0.0, 0.5])):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        batch.uploadStaticBuffer(*wrong)
    with self.assertRaises(TypeException):
      batch.updateDynamicBuffer(moving, 0, 7)
    for wrong in ((None, _CORNERS), (still,), ('still', 0, _CORNERS)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        batch.uploadStaticBuffer(*wrong)
    with self.assertRaises(DispatchException):
      batch.updateDynamicBuffer(moving, _CORNERS)
    batch.release()
    still.deleteLater()
    moving.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A viewport and a scissor   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_viewport(self) -> None:
    """A QRhiViewport holds its six numbers, compares by them and is
    copied whole."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiViewport
    plain = QRhiViewport()
    self.assertEqual(plain.viewport(), (0.0, 0.0, 0.0, 0.0))
    self.assertEqual(plain.minDepth(), 0.0)
    self.assertEqual(plain.maxDepth(), 1.0)
    made = QRhiViewport(1, 2, 640, 480)
    self.assertEqual(made.viewport(), (1.0, 2.0, 640.0, 480.0))
    self.assertEqual(made.maxDepth(), 1.0)
    self.assertEqual(QRhiViewport(0, 0, 1, 1, 0.5).minDepth(), 0.5)
    deep = QRhiViewport(1.5, 2.5, 3.5, 4.5, 0.25, 0.75)
    self.assertEqual(deep.viewport(), (1.5, 2.5, 3.5, 4.5))
    self.assertEqual(deep.minDepth(), 0.25)
    self.assertEqual(deep.maxDepth(), 0.75)
    self.assertTrue(deep == QRhiViewport(1.5, 2.5, 3.5, 4.5, 0.25, 0.75))
    self.assertTrue(deep != made)
    self.assertFalse(deep == made)
    self.assertFalse(deep == 'a viewport')
    deep.setViewport(0, 0, 10, 20)
    deep.setMinDepth(0.5)
    deep.setMaxDepth(1)
    again = copy.copy(deep)
    self.assertIsNot(again, deep)
    self.assertTrue(again == deep)
    self.assertEqual(again.viewport(), (0.0, 0.0, 10.0, 20.0))
    again.setMinDepth(0.0)
    self.assertEqual(deep.minDepth(), 0.5)
    with self.assertRaises(DispatchException):
      QRhiViewport('left', 0, 1, 1).viewport()
    with self.assertRaises(DispatchException):
      QRhiViewport(0, 0, 1).viewport()

  def test_a_scissor(self) -> None:
    """A QRhiScissor holds its four numbers, compares by them and is
    copied whole."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiScissor
    self.assertEqual(QRhiScissor().scissor(), (0, 0, 0, 0))
    made = QRhiScissor(1, 2, 3, 4)
    self.assertEqual(made.scissor(), (1, 2, 3, 4))
    self.assertTrue(made == QRhiScissor(1, 2, 3, 4))
    self.assertTrue(made != QRhiScissor())
    self.assertFalse(made == 3)
    made.setScissor(5, 6, 7, 8)
    again = copy.deepcopy(made)
    self.assertIsNot(again, made)
    self.assertEqual(again.scissor(), (5, 6, 7, 8))
    again.setScissor(0, 0, 1, 1)
    self.assertEqual(made.scissor(), (5, 6, 7, 8))
    with self.assertRaises(DispatchException):
      QRhiScissor(1.5, 2, 3, 4).scissor()
    with self.assertRaises(DispatchException):
      QRhiScissor(1, 2, 3).scissor()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt Quick   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _createScene(seen: List[Any]) -> Any:
    """A render control with its window and, in the window, an item of
    64 by 48 whose renderer is of a class of Python. The renderer makes
    its buffers in 'initialize' and hands them to the command buffer in
    'render', and notes into 'seen' what happened. Gives the control,
    the window and the list the renderers Qt was given are kept in."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QColor, QRhiBuffer, QRhiCommandBuffer
    from cutienator.QtGui import QRhiDepthStencilClearValue, QRhiScissor
    from cutienator.QtGui import QRhiViewport
    from cutienator.QtQuick import QQuickRenderControl, QQuickRhiItem
    from cutienator.QtQuick import QQuickRhiItemRenderer, QQuickWindow
    kept = []

    class Renderer(QQuickRhiItemRenderer):
      """Hands buffers, a viewport and a scissor to the command buffer."""

      def initialize(self, cb: Any) -> None:
        """Makes a buffer of corners, one of their order and one of
        draws, and has a batch take their bytes."""
        rhi = self.rhi()
        flag = QRhiBuffer.UsageFlag
        still = QRhiBuffer.Type.Immutable
        self.corners = rhi.newBuffer(
            still, flag.VertexBuffer, len(_CORNERS))
        order = struct.pack('3H', 0, 1, 2)
        self.order = rhi.newBuffer(still, flag.IndexBuffer, len(order))
        draws = struct.pack('4I', 3, 1, 0, 0)
        self.draws = rhi.newBuffer(still, flag.IndirectBuffer, len(draws))
        made = [one.create() for one in (
            self.corners, self.order, self.draws)]
        batch = rhi.nextResourceUpdateBatch()
        batch.uploadStaticBuffer(self.corners, _CORNERS)
        batch.uploadStaticBuffer(self.order, order)
        batch.uploadStaticBuffer(self.draws, draws)
        cb.resourceUpdate(batch)
        seen.append(('initialize', made))

      def synchronize(self, item: Any) -> None:
        """Nothing to read."""

      def render(self, cb: Any) -> None:
        """Draws one pass with every function that takes a buffer, a
        viewport or a scissor."""
        target = self.renderTarget()
        size = target.pixelSize()
        cb.beginPass(
            target, QColor(0, 0, 0), QRhiDepthStencilClearValue())
        cb.setViewport(QRhiViewport(0, 0, size.width(), size.height()))
        cb.setScissor(QRhiScissor(0, 0, size.width(), size.height()))
        cb.setVertexInput(0, [(self.corners, 0)])
        cb.draw(3)
        cb.setVertexInput(0, [(self.corners, 0)], self.order)
        cb.setVertexInput(0, [[self.corners, 0]], self.order, 0)
        cb.setVertexInput(
            0, [(self.corners, 0), (self.corners, 8)], self.order, 0,
            QRhiCommandBuffer.IndexFormat.IndexUInt16)
        cb.drawIndexed(3)
        cb.setVertexInput(0, [], None)
        cb.setVertexInput(0, [(self.corners, 0)], None, 0)
        cb.setVertexInput(
            0, [(self.corners, 0)], None, 0,
            QRhiCommandBuffer.IndexFormat.IndexUInt32)
        cb.drawIndirect(self.draws, 0, 1)
        cb.drawIndirect(self.draws, 0, 1, 16)
        cb.drawIndexedIndirect(self.draws, 0, 0)
        cb.drawIndexedIndirect(self.draws, 0, 0, 20)
        refused = []
        for wrong in ((0, [self.corners]), (0, [(self.corners, 'far')]),
                      (0, [(None, 0)]), (0, [(self.corners, True)]),
                      (0, [(self.corners, 0, 0)])):
          try:
            cb.setVertexInput(*wrong)
          except TypeException:
            refused.append('pair')
        try:
          cb.setVertexInput(0, [(self.corners, -1)])
        except ValueError:
          refused.append('offset')
        for wrong in ((0, (self.corners, 0)), ('first', []),
                      (0, [], self.corners, 0, 'wide')):
          try:
            cb.setVertexInput(*wrong)
          except DispatchException:
            refused.append('signature')
        for call, wrong in ((cb.setViewport, (0, 0, 1, 1)),
                            (cb.setScissor, QRhiViewport()),
                            (cb.drawIndirect, None)):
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

  def test_a_renderer_hands_its_buffers_to_a_pass(self) -> None:
    """A renderer of a class of Python makes three buffers when Qt Quick
    sets it up, and in a pass hands them, a viewport and a scissor to
    the command buffer of the frame; what is no pair of a buffer and an
    offset is refused before it reaches Qt."""
    from cutienator.QtQuick import QQuickRenderTarget
    seen = []
    control, window, item, kept = self._createScene(seen)
    self.assertTrue(control.initialize())
    self._drawFrame(control)
    self.assertEqual(seen, [('initialize', [True, True, True])])
    renderer = kept[0]
    self.assertEqual(renderer.corners.size(), 24)
    self.assertEqual(renderer.order.size(), 6)
    self.assertEqual(renderer.draws.size(), 16)
    window.setRenderTarget(
        QQuickRenderTarget.fromRhiRenderTarget(renderer.renderTarget()))
    del seen[:]
    self._drawFrame(control)
    self.assertEqual(seen, [('render', [
        'pair', 'pair', 'pair', 'pair', 'pair', 'offset', 'signature',
        'signature', 'signature', 'setViewport', 'setScissor',
        'drawIndirect'])])
