"""
TestLedgerEldritchCommandBuffer tests what was written by hand on
2026-12-14 so that a program can draw through Qt's rendering layer: the
eldritch classes QRhiCommandBuffer and QRhiRenderTarget and the value
class QRhiDepthStencilClearValue of QtGui; 'initialize' and 'render' of
QRhiWidget and of QQuickRhiItemRenderer, which a class of a program
writes; and the functions that hand out a QRhiRenderTarget or a
QRhiCommandBuffer. They run against the real target files, with Qt Quick
drawing through a QRhi of the Null backend, which draws nothing and needs
no graphics card.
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
  from typing import Any, List

#  The class, the stem of its class file and of its ritual file.
_CLASSES = (
  ('QRhiCommandBuffer', '_q_rhi_command_buffer', 'q_rhi_command_buffer'),
  ('QRhiRenderTarget', '_q_rhi_render_target', 'q_rhi_render_target'),
  ('QRhiDepthStencilClearValue', '_q_rhi_depth_stencil_clear_value',
   'q_rhi_depth_stencil_clear_value'),
)


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchCommandBuffer(BaseTest):
  """A program draws: QRhiCommandBuffer and what goes with it."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the
    Null backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  @staticmethod
  def _createScene(seen: List[Any]) -> Any:
    """A render control with its window and, in the window, an item of
    64 by 48 whose renderer is of a class of Python. The renderer notes
    what Qt hands it into 'seen'. Gives the control, the window, the item
    and the list the renderers Qt was given are kept in."""
    from cutienator.QtCore import QByteArray, QSize
    from cutienator.QtGui import QColor, QRhiCommandBuffer
    from cutienator.QtGui import QRhiDepthStencilClearValue
    from cutienator.QtQuick import QQuickRenderControl, QQuickRhiItem
    from cutienator.QtQuick import QQuickRhiItemRenderer, QQuickWindow
    kept = []

    class Renderer(QQuickRhiItemRenderer):
      """Clears what it draws into, and uses every function of the
      command buffer on the way."""

      def initialize(self, cb: Any) -> None:
        """Notes the command buffer and what the renderer has."""
        seen.append(('initialize', cb, self.rhi(), self.colorTexture(),
                     self.resolveTexture(), self.renderTarget()))

      def synchronize(self, item: Any) -> None:
        """Notes the item."""
        seen.append(('synchronize', item))

      def render(self, cb: Any) -> None:
        """Draws one pass that clears to red, and more with nothing in
        them."""
        target = self.renderTarget()
        rhi = self.rhi()
        clear = QRhiDepthStencilClearValue(1.0, 0)
        cb.beginPass(
            target, QColor(255, 0, 0), clear, rhi.nextResourceUpdateBatch())
        cb.setBlendConstants(QColor(1, 2, 3))
        cb.setStencilRef(1)
        cb.setShadingRate(QSize(1, 1))
        cb.draw(3)
        cb.draw(3, 1, 0, 0)
        cb.drawIndexed(3)
        cb.drawIndexed(3, 1, 0, 0, 0)
        cb.debugMarkBegin(QByteArray(b'mark'))
        cb.debugMarkMsg(QByteArray(b'said'))
        cb.debugMarkEnd()
        cb.beginExternal()
        cb.endExternal()
        cb.endPass(None)
        cb.resourceUpdate(rhi.nextResourceUpdateBatch())
        cb.beginComputePass()
        cb.dispatch(1, 1, 1)
        cb.endComputePass()
        cb.beginComputePass(
            None, QRhiCommandBuffer.BeginPassFlag.ExternalContent)
        cb.endComputePass(None)
        cb.beginPass(target, QColor(0, 0, 0), QRhiDepthStencilClearValue())
        cb.endPass()
        cb.beginPass(target, QColor(0, 0, 0), clear, None,
                     QRhiCommandBuffer.BeginPassFlags())
        cb.endPass(rhi.nextResourceUpdateBatch())
        refused = []
        for wrong in ((None, QColor(0, 0, 0), clear),
                      (target, QColor(0, 0, 0), 1.0),
                      (target, QColor(0, 0, 0))):
          try:
            cb.beginPass(*wrong)
          except Exception as exception:
            refused.append(type(exception).__name__)
        seen.append(('render', cb, target, cb.lastCompletedGpuTime(),
                     refused))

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_two_are_eldritch_and_one_is_made(self) -> None:
    """QRhiCommandBuffer and QRhiRenderTarget are built on QRhiResource
    and refuse to be made; a QRhiDepthStencilClearValue is made."""
    from cutienator.cute import EldritchError
    from cutienator.QtGui import QRhiCommandBuffer, QRhiRenderTarget
    from cutienator.QtGui import QRhiDepthStencilClearValue, QRhiResource
    for cls in (QRhiCommandBuffer, QRhiRenderTarget):
      self.assertTrue(issubclass(cls, QRhiResource))
      with self.assertRaises(EldritchError, msg=cls.__name__):
        cls()
    self.assertIsInstance(
        QRhiDepthStencilClearValue(), QRhiDepthStencilClearValue)
    self.assertEqual(QRhiCommandBuffer.IndexFormat.IndexUInt16.value, 0)
    self.assertEqual(QRhiCommandBuffer.IndexFormat.IndexUInt32.value, 1)
    flag = QRhiCommandBuffer.BeginPassFlag
    self.assertEqual(flag.ExternalContent.value, 1)
    self.assertEqual(flag.DoNotTrackResourcesForCompute.value, 2)
    self.assertIs(QRhiCommandBuffer.BeginPassFlags, flag)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the three class files name is in the sigil file of
    its class, and every sigil there is named by the class file."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    for name, classStem, ritualStem in _CLASSES:
      path = os.path.join(package, 'QtGui', '%s.py' % classStem)
      with open(path) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      path = os.path.join(
          package, 'occult', 'rituals', 'QtGuiRituals',
          '%s.json' % ritualStem)
      with open(path) as file:
        #  Its QMetaType is asked for by QMetaType.
        sigils = {one for one in json.load(file)['sigils']
                  if not one.startswith('ritual_meta_type_')}
      self.assertTrue(named, name)
      self.assertEqual(named, sigils, name)

  def test_a_clear_value(self) -> None:
    """A QRhiDepthStencilClearValue holds its two numbers, compares by
    them and is copied whole."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiDepthStencilClearValue
    plain = QRhiDepthStencilClearValue()
    self.assertEqual(plain.depthClearValue(), 1.0)
    self.assertEqual(plain.stencilClearValue(), 0)
    made = QRhiDepthStencilClearValue(0.5, 3)
    self.assertEqual(made.depthClearValue(), 0.5)
    self.assertEqual(made.stencilClearValue(), 3)
    self.assertTrue(made == QRhiDepthStencilClearValue(0.5, 3))
    self.assertTrue(made != plain)
    self.assertFalse(made == plain)
    self.assertFalse(made == 'a clear value')
    made.setDepthClearValue(0.25)
    made.setStencilClearValue(9)
    again = copy.copy(made)
    self.assertIsNot(again, made)
    self.assertTrue(again == made)
    self.assertEqual(again.depthClearValue(), 0.25)
    self.assertEqual(again.stencilClearValue(), 9)
    again.setStencilClearValue(1)
    self.assertEqual(made.stencilClearValue(), 9)
    self.assertEqual(QRhiDepthStencilClearValue(1, 2).depthClearValue(), 1.0)
    with self.assertRaises(DispatchException):
      QRhiDepthStencilClearValue('deep', 1).depthClearValue()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt Quick   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_qt_quick_has_a_class_of_a_program_draw(self) -> None:
    """Qt Quick makes the renderer of an item, hands 'initialize' the
    command buffer of the frame, and 'render' too once the window has
    something to draw into. The renderer has a QRhi, a texture of the
    size of the item and a render target, and draws a pass."""
    from cutienator.QtGui import QRhi, QRhiCommandBuffer, QRhiRenderTarget
    from cutienator.QtGui import QRhiResource, QRhiTexture
    from cutienator.QtQuick import QQuickRenderTarget
    seen = []
    control, window, item, kept = self._createScene(seen)
    self.assertTrue(control.initialize())
    self.assertIsNone(control.commandBuffer())
    #  The first frame: the window has nothing to draw into yet, so Qt
    #  sets the renderer up and does not have it draw.
    self._drawFrame(control)
    self.assertEqual([one[0] for one in seen], ['initialize', 'synchronize'])
    _, cb, rhi, color, resolve, target = seen[0]
    self.assertIsInstance(cb, QRhiCommandBuffer)
    self.assertIs(cb, control.commandBuffer())
    self.assertEqual(cb.resourceType(), QRhiResource.Type.CommandBuffer)
    self.assertIsInstance(rhi, QRhi)
    self.assertIs(rhi, control.rhi())
    self.assertEqual(rhi.backendName(), 'Null')
    self.assertIsInstance(color, QRhiTexture)
    self.assertEqual(color.pixelSize().width(), 64)
    self.assertEqual(color.pixelSize().height(), 48)
    self.assertIsNone(resolve)
    self.assertIsInstance(target, QRhiRenderTarget)
    self.assertEqual(target.pixelSize().width(), 64)
    self.assertEqual(target.pixelSize().height(), 48)
    self.assertEqual(target.sampleCount(), 1)
    self.assertEqual(target.devicePixelRatio(), 1.0)
    self.assertEqual(
        target.resourceType(), QRhiResource.Type.TextureRenderTarget)
    self.assertIs(seen[1][1], item)
    self.assertEqual(len(kept), 1)
    #  A render target of a QRhiRenderTarget for the window, and the
    #  second frame: Qt has the renderer draw.
    self.assertTrue(QQuickRenderTarget.fromRhiRenderTarget(None).isNull())
    whole = QQuickRenderTarget.fromRhiRenderTarget(target)
    self.assertFalse(whole.isNull())
    window.setRenderTarget(whole)
    del seen[:]
    self._drawFrame(control)
    self.assertEqual([one[0] for one in seen], ['render'])
    _, cb, drawnInto, seconds, refused = seen[0]
    self.assertIs(cb, control.commandBuffer())
    self.assertIs(drawnInto, target)
    self.assertEqual(seconds, 0.0)
    self.assertEqual(
        refused, ['DispatchException', 'DispatchException',
                  'DispatchException'])

  def test_a_renderer_has_to_write_all_three(self) -> None:
    """'initialize', 'synchronize' and 'render' of QQuickRhiItemRenderer
    are abstract, as in Qt: a class of a program that leaves one out is
    not made, and nothing is left to Qt alone."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtQuick import QQuickRhiItemRenderer
    self.assertEqual(QQuickRhiItemRenderer.__virtual_left_out__, {})
    for name in ('initialize', 'synchronize', 'render'):
      self.assertIn(name, QQuickRhiItemRenderer.__virtual_functions__)

    class Half(QQuickRhiItemRenderer):
      """Writes one of the three."""

      def synchronize(self, item: Any) -> None:
        """Nothing to read."""

    with self.assertRaises(MissingImplementation) as caught:
      Half()
    self.assertIn('initialize', str(caught.exception))
    self.assertIn('render', str(caught.exception))

  def test_a_node_outside_a_frame_gives_none(self) -> None:
    """'QSGRenderNode.renderTarget' and 'commandBuffer' reach Qt and give
    None on a node the scene graph is not drawing."""
    from cutienator.QtQuick import QSGRenderNode

    class Node(QSGRenderNode):
      """A node that draws nothing."""

      def render(self, state: Any) -> None:
        """Nothing to draw."""

    node = Node()
    self.assertIsNone(node.renderTarget())
    self.assertIsNone(node.commandBuffer())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtWidgets  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_rhi_widget_of_a_program_is_called_to_draw(self) -> None:
    """A class of a program built on QRhiWidget writes 'initialize' and
    'render', and a call through Qt's own table of functions reaches
    them with the command buffer handed in. The command buffer is a real
    one, of a frame of Qt Quick: no headless platform of Qt gives a
    QRhiWidget a QRhi of its own, so Qt never draws one here."""
    from cutienator.occult import Rituals
    from cutienator.QtWidgets import QRhiWidget
    self.assertEqual(QRhiWidget.__virtual_left_out__, {})
    for name in ('initialize', 'render', 'releaseResources'):
      self.assertIn(name, QRhiWidget.__virtual_functions__)
    seen = []

    class Widget(QRhiWidget):
      """Notes what it is handed."""

      def initialize(self, cb: Any) -> None:
        """Notes the command buffer."""
        seen.append(('initialize', cb))

      def render(self, cb: Any) -> None:
        """Notes the command buffer."""
        seen.append(('render', cb))

    control = self._createScene([])[0]
    self.assertTrue(control.initialize())
    control.beginFrame()
    cb = control.commandBuffer()
    widget = Widget()
    for name in ('initialize', 'render'):
      Rituals.callFrom(
          'QtWidgets', 'ritual_cute_rhi_widget_%s' % name,
          widget.uglySide.getAddress(), cb.uglySide.getAddress())
    self.assertEqual(seen, [('initialize', cb), ('render', cb)])
    self.assertIs(seen[0][1], cb)
    #  Qt's own two do nothing, and a widget that is not drawing has
    #  nothing to draw into.
    plain = QRhiWidget()
    self.assertIsNone(plain.initialize(cb))
    self.assertIsNone(plain.render(cb))
    self.assertIsNone(plain.renderTarget())
    control.endFrame()
