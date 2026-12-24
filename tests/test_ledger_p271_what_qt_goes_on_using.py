"""
TestWhatQtGoesOnUsing tests objects Qt made and hands out, which a program
asks to go while their owner uses them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtCore import QUrl
from cutienator.QtWidgets import QApplication, QCompleter, QListView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

QML = b'import QtQuick\nRectangle { width: 50; height: 40; Item { } }'


class TestWhatQtGoesOnUsing(BaseTest):
  """The ledger's P271."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _needs(self, *parts: str) -> None:
    """Skips a test for a part that is not installed."""
    for part in parts:
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)

  def _remove(self, one: QObject) -> None:
    """Has Qt remove an object."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(one, QEvent.Type.DeferredDelete.value)

  def _stays(self, one: Any) -> None:
    """A program neither removes it nor gives it another parent."""
    with self.assertRaises(RuntimeError):
      one.deleteLater()

  def test_a_completer(self) -> None:
    """Its list, that of Qt and one it was handed."""
    completer, mine = QCompleter(['abc']), QListView()
    self._stays(completer.popup())
    completer.setPopup(mine)
    self._stays(mine)
    self.assertIs(completer.popup(), mine)
    own = QListView()
    self._remove(own)
    self.assertTrue(own.uglySide.isGone())

  def test_a_renderer(self) -> None:
    """That of a QSvgWidget, and not one the program made."""
    self._needs('QtSvg', 'QtSvgWidgets')
    from cutienator.QtSvg import QSvgRenderer
    from cutienator.QtSvgWidgets import QSvgWidget
    widget = QSvgWidget()
    renderer = widget.renderer()
    self._stays(renderer)
    with self.assertRaises(RuntimeError):
      renderer.setParent(None)
    self.assertIs(widget.renderer(), renderer)
    mine = QSvgRenderer()
    self._remove(mine)
    self.assertTrue(mine.uglySide.isGone())
    self._remove(widget)
    self.assertTrue(renderer.uglySide.isGone())

  def test_contexts_and_managers(self) -> None:
    """The first context of an engine, and none made in it."""
    self._needs('QtQml')
    from cutienator.QtQml import QQmlContext, QQmlEngine, QQmlFileSelector
    engine = QQmlEngine()
    first = engine.rootContext()
    self._stays(first)
    self._stays(engine.networkAccessManager())
    self._stays(QQmlFileSelector(engine).selector())
    more = QQmlContext(first)
    self._remove(more)
    self.assertTrue(more.uglySide.isGone())
    self.assertIs(engine.rootContext(), first)

  def test_items(self) -> None:
    """The item a window has all others in, however it was come by."""
    self._needs('QtQuick')
    from cutienator.QtQuick import QQuickItem, QQuickWindow
    window, item = QQuickWindow(), QQuickItem()
    item.setParentItem(window.contentItem())
    self._stays(window.contentItem())
    self._stays(item.parentItem())
    inner = QQuickItem(item)
    inner.setParentItem(item)
    self._remove(inner)
    self._remove(item)
    self.assertTrue(item.uglySide.isGone())
    self.assertEqual(len(window.contentItem().childItems()), 0)

  def test_a_closed_window(self) -> None:
    """One that was on the screen gives no picture once it is closed, where
    Qt has nothing to draw with, and gives one again as it is shown."""
    self._needs('QtQuick')
    from cutienator.QtQuick import QQuickView
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'a.qml')
      with open(path, 'wb') as file:
        file.write(QML)
      view = QQuickView()
      view.setSource(QUrl.fromLocalFile(path))
      self._shows(view)
      self.assertFalse(view.grabWindow().isNull())
      view.hide()
      self.assertFalse(view.grabWindow().isNull())
      self._shows(view)
      view.close()
      try:
        view.grabWindow()
      except RuntimeError as error:
        self.assertIn('was closed', str(error))
      self._shows(view)
      self.assertFalse(view.grabWindow().isNull())
      view.close()

  def _shows(self, view: Any) -> None:
    """Shows a window and lets it draw."""
    from cutienator.QtCore import QElapsedTimer
    view.show()
    clock = QElapsedTimer()
    clock.start()
    while clock.elapsed() < 100:
      self.app.processEvents()

  def test_a_reply(self) -> None:
    """That of a QRenderCapture goes once its picture has come."""
    self._needs('Qt3DRender')
    from cutienator.Qt3DRender import QRenderCapture
    capture, gone = QRenderCapture(), []
    reply = capture.requestCapture()
    reply.destroyed.connect(lambda *_: gone.append(True))
    self.assertFalse(reply.isComplete())
    for _ in range(2):
      self._remove(reply)
    self.assertEqual(gone, [])
    reply.completed.emit()
    #  Not complete yet, so it waits on.
    QCoreApplication.sendPostedEvents(
        reply, QEvent.Type.DeferredDelete.value)
    self.assertEqual(gone, [])

  def test_parts_of_a_scene(self) -> None:
    """The settings Qt 3D makes for one of its own."""
    self._needs('Qt3DRender')
    from cutienator.Qt3DRender import QRenderSettings, QTechnique
    from cutienator.Qt3DRender import QTexture2D
    settings, technique, texture = (
        QRenderSettings(), QTechnique(), QTexture2D())
    for one in (settings.pickingSettings(), settings.renderCapabilities(),
                technique.graphicsApiFilter(), texture.wrapMode()):
      self._stays(one)
    for one in (settings, technique, texture):
      self._remove(one)
      self.assertTrue(one.uglySide.isGone())


if __name__ == '__main__':
  unittest.main()
