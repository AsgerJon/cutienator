"""
TestLedgerEldritchRhiFunctions tests the functions written by hand on
2026-12-14 in eight classes cutienator had already: those of Qt's public
API that give or take a QRhi, a QRhiTexture or a QRhiResourceUpdateBatch,
the eldritch classes of Qt's rendering layer written by hand that day.
They run against the real target files of QtQuick, QtWidgets and
QtMultimedia, with a QRhi of the Null backend, which draws nothing and
needs no graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The package, the class as Python names it, the stem of its ritual
#  file, and each function with its ritual and its sigil.
_FUNCTIONS = (
  ('QtQuick', 'QQuickWindow', 'q_quick_window', (
    ('rhi', 'ritual_cute_quick_window_rhi', ['address', 'address']),
    ('createTextureFromRhiTexture',
     'ritual_cute_quick_window_create_texture_from_rhi_texture',
     ['address', 'address', 'address', 'int']),
  )),
  ('QtQuick', 'QQuickRenderControl', 'q_quick_render_control', (
    ('rhi', 'ritual_cute_quick_render_control_rhi',
     ['address', 'address']),
  )),
  ('QtQuick', 'QQuickGraphicsDevice', 'q_quick_graphics_device', (
    ('fromRhi', 'ritual_cute_quick_graphics_device_from_rhi',
     ['address', 'address']),
  )),
  ('QtQuick', 'QQuickRenderTarget', 'q_quick_render_target', (
    ('depthTexture', 'ritual_cute_quick_render_target_depth_texture',
     ['address', 'address']),
    ('setDepthTexture',
     'ritual_cute_quick_render_target_set_depth_texture',
     ['nothing', 'address', 'address']),
  )),
  ('QtQuick', 'QQuickRhiItemRenderer', 'q_quick_rhi_item_renderer', (
    ('rhi', 'ritual_cute_quick_rhi_item_renderer_rhi',
     ['address', 'address']),
    ('colorTexture', 'ritual_cute_quick_rhi_item_renderer_color_texture',
     ['address', 'address']),
    ('resolveTexture',
     'ritual_cute_quick_rhi_item_renderer_resolve_texture',
     ['address', 'address']),
  )),
  ('QtQuick', 'QSGMaterialShader.RenderState', 'q_s_g_material_shader', (
    ('rhi', 'ritual_cute_sg_render_state_rhi', ['address', 'address']),
    ('resourceUpdateBatch',
     'ritual_cute_sg_render_state_resource_update_batch',
     ['address', 'address']),
  )),
  ('QtWidgets', 'QRhiWidget', 'q_rhi_widget', (
    ('rhi', 'ritual_cute_rhi_widget_rhi', ['address', 'address']),
    ('colorTexture', 'ritual_cute_rhi_widget_color_texture',
     ['address', 'address']),
    ('resolveTexture', 'ritual_cute_rhi_widget_resolve_texture',
     ['address', 'address']),
  )),
  ('QtMultimedia', 'QVideoSink', 'q_video_sink', (
    ('rhi', 'ritual_cute_video_sink_rhi', ['address', 'address']),
    ('setRhi', 'ritual_cute_video_sink_set_rhi',
     ['nothing', 'address', 'address']),
  )),
)


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchRhiFunctions(BaseTest):
  """The functions that give or take a QRhi or a QRhiTexture."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, a QRhi of the Null backend, and Qt Quick told to
    draw through a QRhi of that backend, before its first window."""
    from cutienator.QtGui import QRhi
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = _app()
    cls.rhi = QRhi.create(QRhi.Implementation.Null, None)
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  @classmethod
  def tearDownClass(cls) -> None:
    """Lets go of the QRhi before the application."""
    cls.rhi = None

  @staticmethod
  def _classOf(part: str, name: str) -> type:
    """Gives the cute class of the name, one written inside another
    by its dotted name."""
    module = __import__('cutienator.%s' % part, fromlist=['_'])
    found = module
    for piece in name.split('.'):
      found = getattr(found, piece)
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is there  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_function_has_its_ritual_and_sigil(self) -> None:
    """Each of the 16 functions is in its cute class, names its ritual,
    and the ritual has its sigil and is in the target file."""
    import inspect
    from cutienator.occult import Rituals
    here = os.path.dirname(os.path.abspath(__file__))
    rituals = os.path.join(
        here, '..', 'src', 'cutienator', 'occult', 'rituals')
    count = 0
    for part, name, stem, functions in _FUNCTIONS:
      path = os.path.join(rituals, '%sRituals' % part, '%s.json' % stem)
      with open(path) as file:
        sigils = json.load(file)['sigils']
      cls = self._classOf(part, name)
      source = inspect.getsource(cls)
      for function, ritual, sigil in functions:
        where = '%s.%s' % (name, function)
        self.assertTrue(callable(getattr(cls, function)), where)
        self.assertIn("'%s'" % ritual, source, where)
        self.assertEqual(sigils[ritual], sigil, where)
        self.assertIn(part, Rituals.getPartsOf(ritual), where)
        count += 1
    self.assertEqual(count, 16)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtMultimedia   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_video_sink_takes_and_gives_a_rhi(self) -> None:
    """'QVideoSink.setRhi' hands Qt the QRhi, 'rhi' gives the very cute
    object back, and None takes it away again."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtMultimedia import QVideoSink
    sink = QVideoSink()
    self.assertIsNone(sink.rhi())
    sink.setRhi(self.rhi)
    self.assertIs(sink.rhi(), self.rhi)
    self.assertIs(sink.__kept_rhi__, self.rhi)
    sink.setRhi(None)
    self.assertIsNone(sink.rhi())
    self.assertIsNone(sink.__kept_rhi__)
    with self.assertRaises(DispatchException):
      sink.setRhi('a rhi')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtQuick  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_graphics_device_of_a_rhi(self) -> None:
    """'QQuickGraphicsDevice.fromRhi' gives a device that is not null,
    which holds the cute QRhi."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtQuick import QQuickGraphicsDevice
    self.assertTrue(QQuickGraphicsDevice().isNull())
    device = QQuickGraphicsDevice.fromRhi(self.rhi)
    self.assertIsInstance(device, QQuickGraphicsDevice)
    self.assertFalse(device.isNull())
    self.assertIs(device.__kept_rhi__, self.rhi)
    with self.assertRaises(DispatchException):
      QQuickGraphicsDevice.fromRhi(7)

  def test_a_render_target_takes_and_gives_a_depth_texture(self) -> None:
    """'QQuickRenderTarget.setDepthTexture' hands Qt the texture,
    'depthTexture' gives the very cute object back."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    from cutienator.QtQuick import QQuickRenderTarget
    texture = self.rhi.newTexture(QRhiTexture.Format.D24S8, QSize(64, 64))
    self.assertTrue(texture.create())
    target = QQuickRenderTarget()
    self.assertIsNone(target.depthTexture())
    target.setDepthTexture(texture)
    self.assertIs(target.depthTexture(), texture)
    target.setDepthTexture(None)
    self.assertIsNone(target.depthTexture())
    with self.assertRaises(DispatchException):
      target.setDepthTexture(self.rhi)
    texture.deleteLater()

  def test_a_window_and_its_render_control_give_their_rhi(self) -> None:
    """'QQuickRenderControl.rhi' and 'QQuickWindow.rhi' give None before
    'initialize', and one cute QRhi of the Null backend after it. The
    window makes a QSGTexture of a QRhiTexture of that QRhi, and refuses
    None, which Qt would read without looking."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhi, QRhiTexture
    from cutienator.QtQuick import QQuickRenderControl, QQuickWindow
    from cutienator.QtQuick import QSGTexture
    control = QQuickRenderControl()
    window = QQuickWindow(control)
    self.assertIsNone(control.rhi())
    self.assertIsNone(window.rhi())
    self.assertTrue(control.initialize())
    found = control.rhi()
    self.assertIsInstance(found, QRhi)
    self.assertIsNot(found, self.rhi)
    self.assertEqual(found.backendName(), 'Null')
    self.assertIs(window.rhi(), found)
    #  A texture without the flag of an alpha channel, and one with it.
    plain = found.newTexture(QRhiTexture.Format.RGBA8, QSize(32, 24))
    self.assertTrue(plain.create())
    first = window.createTextureFromRhiTexture(plain)
    self.assertIsInstance(first, QSGTexture)
    self.assertIs(first.rhiTexture(), plain)
    self.assertEqual(first.textureSize().width(), 32)
    self.assertEqual(first.textureSize().height(), 24)
    self.assertFalse(first.hasAlphaChannel())
    clear = found.newTexture(QRhiTexture.Format.RGBA8, QSize(16, 16))
    self.assertTrue(clear.create())
    second = window.createTextureFromRhiTexture(
        clear, QQuickWindow.CreateTextureOption.TextureHasAlphaChannel)
    self.assertIs(second.rhiTexture(), clear)
    self.assertTrue(second.hasAlphaChannel())
    with self.assertRaises(DispatchException):
      window.createTextureFromRhiTexture(None)
    with self.assertRaises(DispatchException):
      window.createTextureFromRhiTexture(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtWidgets  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_rhi_widget_that_has_not_drawn_gives_none(self) -> None:
    """The three functions of QRhiWidget reach Qt and give None on a
    widget that has not drawn. Qt has a QRhi and a texture for them
    inside 'initialize' and 'render' alone, which a program cannot write
    yet: both take a QRhiCommandBuffer, a class cutienator does not
    have."""
    from cutienator.QtWidgets import QRhiWidget
    widget = QRhiWidget()
    widget.setApi(QRhiWidget.Api.Null)
    self.assertIsNone(widget.rhi())
    self.assertIsNone(widget.colorTexture())
    self.assertIsNone(widget.resolveTexture())
