"""
QuickScene is what tests are built on that have Qt Quick draw as on a
graphics card, where there is none: on Qt's own backend that draws nothing,
frame by frame, as the test asks for it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QSize, QSizeF
from cutienator.QtGui import QGuiApplication, QRhiColorAttachment
from cutienator.QtGui import QRhiTexture
from cutienator.QtGui import QRhiTextureRenderTargetDescription
from cutienator.QtQuick import QQuickItem, QQuickRenderControl
from cutienator.QtQuick import QQuickRenderTarget, QQuickWindow
from cutienator.QtQuick import QSGNode, QSGRendererInterface

from tests.kept_test import KeptTest


class Built(QQuickItem):
  """An item that has a function build its nodes below one, once."""

  def __init__(self, build: Callable) -> None:
    """It has something to draw."""
    super().__init__()
    self.build, self.failed = build, []  # type: Any
    self.setFlag(QQuickItem.Flag.ItemHasContents)
    self.setSize(QSizeF(20., 20.))

  def updatePaintNode(self, node: Any, data: Any) -> Any:
    """Builds what is drawn below one node."""
    if node is None:
      node = QSGNode()
      try:
        self.build(self.window(), node)
      except Exception as exception:
        self.failed.append(exception)
    return node


class QuickScene(KeptTest):
  """A window of 64 by 48 that draws into a texture when it is told to."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and the backend, before the first window."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  def scene(self, control: Any = None) -> Any:
    """Makes the window with what it draws into, and gives it. All it needs
    is kept in the test."""
    self.control = control or QQuickRenderControl()
    self.window = QQuickWindow(self.control)
    self.window.resize(64, 48)
    self.assertTrue(self.control.initialize())
    rhi = self.control.rhi()
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(64, 48), 1,
                             QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    about = QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture))
    target = rhi.newTextureRenderTarget(about)
    kind = target.newCompatibleRenderPassDescriptor()
    target.setRenderPassDescriptor(kind)
    self.assertTrue(target.create())
    self.window.setRenderTarget(
        QQuickRenderTarget.fromRhiRenderTarget(target))
    self.drawnInto = [texture, about, kind, target]  # type: List[Any]
    self.addCleanup(self.over)
    return self.window

  def over(self) -> None:
    """Lets go of the scene before the window."""
    self.control.invalidate()

  def built(self, build: Callable) -> Any:
    """Has nodes built in the scene, and gives the item."""
    item = Built(build)
    item.setParentItem(self.window.contentItem())
    self.frame()
    for each in item.failed:
      raise each
    return item

  def frame(self) -> None:
    """Draws one."""
    self.control.polishItems()
    self.control.beginFrame()
    self.control.sync()
    self.control.render()
    self.control.endFrame()
