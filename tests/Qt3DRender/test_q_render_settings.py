"""
TestQRenderSettings asks each function of QRenderSettings what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QPickingSettings, QRenderCapabilities
from cutienator.Qt3DRender import QRenderSettings
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderSettings(CharonTest):
  """The functions of QRenderSettings."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderSettings()
    self.other = QRenderSettings()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderSettings::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QRenderSettings.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderSettings.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderSettings.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderSettings.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderSettings::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_active_frame_graph(self) -> None:
    """What 'activeFrameGraph' answers."""
    one, other = self.one, self.other
    #  QFrameGraphNode *Qt3DRender::QRenderSettings::activeFrameGraph() const
    self.assertIsNone(one.activeFrameGraph())
    self.assertIsNone(other.activeFrameGraph())

  def test_render_policy(self) -> None:
    """What 'renderPolicy' answers."""
    one, other = self.one, self.other
    #  RenderPolicy Qt3DRender::QRenderSettings::renderPolicy() const
    self.assertAnswer(
        one.renderPolicy(), QRenderSettings.RenderPolicy.Always)
    self.assertAnswer(
        other.renderPolicy(), QRenderSettings.RenderPolicy.Always)

  def test_set_render_policy(self) -> None:
    """What 'setRenderPolicy' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderSettings::setRenderPolicy(RenderPolicy
    #      renderPolicy)
    one.setRenderPolicy(QRenderSettings.RenderPolicy.Always)
    other.setRenderPolicy(QRenderSettings.RenderPolicy.Always)

  def test_render_capabilities(self) -> None:
    """What 'renderCapabilities' answers."""
    one, other = self.one, self.other
    #  QRenderCapabilities *Qt3DRender::QRenderSettings::renderCapabilities()
    self.assertIs(type(one.renderCapabilities()), QRenderCapabilities)
    self.assertIs(type(other.renderCapabilities()), QRenderCapabilities)

  def test_picking_settings(self) -> None:
    """What 'pickingSettings' answers."""
    one, other = self.one, self.other
    #  QPickingSettings *Qt3DRender::QRenderSettings::pickingSettings()
    self.assertIs(type(one.pickingSettings()), QPickingSettings)
    self.assertIs(type(other.pickingSettings()), QPickingSettings)

  def test_render_policy_changed(self) -> None:
    """What 'renderPolicyChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderSettings::renderPolicyChanged(RenderPolicy
    #      renderPolicy)
    self.assertEmits(
        one.renderPolicyChanged,
        (QRenderSettings.RenderPolicy.Always,),
        (QRenderSettings.RenderPolicy.Always,))
    self.assertEmits(
        other.renderPolicyChanged,
        (QRenderSettings.RenderPolicy.Always,),
        (QRenderSettings.RenderPolicy.Always,))
