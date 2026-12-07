"""
TestStubsByHandG33QtWebEngineCoreMore tests the functions written by hand
on 2026-12-06 in the place of their stubs: the callbacks of
QWebEngineView.findText, QWebView.runJavaScript,
QFileDialog.getOpenFileContent and QLabel.setResourceProvider and
resourceProvider, and the lists of pairs of QGraphicsItemAnimation. They
run against the real target files. Where a check stands on a ritual
written by hand on 2026-12-06, which the target files here do not have
yet, it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import unittest
import tempfile
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtWidgets import QApplication
  found = QApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class _Counted:
  """A callable keeping what it was called with."""

  def __init__(self) -> None:
    """Nothing called yet."""
    self.given = []

  def __call__(self, *args: Any) -> None:
    """Notes the call."""
    self.given.append(args)


class TestStubsByHandG33QtWebEngineCoreMore(BaseTest):
  """The stubs of group g33-qtwebenginecore-more, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a widget wants."""
    cls.app = _app()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another '
          'application was made before them in this run')

  def setUp(self) -> None:
    """Skips the tests that make a widget where the application of the
    whole run is no QApplication: Qt ends the program there."""
    name = self._testMethodName
    if 'item_animation' in name:
      return
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    if not isinstance(QCoreApplication.instance(), QApplication):
      self.skipTest('a widget needs a QApplication, and another '
                    'application was made before these tests')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _flush(self) -> None:
    """Runs what Qt has posted, removals included."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(3):
      QCoreApplication.processEvents()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    gc.collect()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QGraphicsItemAnimation: lists of pairs
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_item_animation_empty_lists(self) -> None:
    """An animation with nothing set gives empty lists."""
    from cutienator.QtWidgets import QGraphicsItemAnimation
    animation = QGraphicsItemAnimation()
    self.assertEqual(self._orSkip(animation.posList), [])
    self.assertEqual(animation.rotationList(), [])
    self.assertEqual(animation.scaleList(), [])
    self.assertEqual(animation.shearList(), [])
    self.assertEqual(animation.translationList(), [])

  def test_item_animation_point_lists(self) -> None:
    """Each list of points gives its steps in order, each with a QPointF
    holding what was set."""
    from cutienator.QtCore import QPointF
    from cutienator.QtWidgets import QGraphicsItemAnimation
    animation = QGraphicsItemAnimation()
    animation.setPosAt(0.75, QPointF(5.5, -6.25))
    animation.setPosAt(0.25, QPointF(1.0, 2.0))
    animation.setScaleAt(0.5, 2.0, 3.0)
    animation.setShearAt(1.0, 0.25, 0.75)
    animation.setTranslationAt(0.0, 10.0, -20.0)
    positions = self._orSkip(animation.posList)
    self.assertIsInstance(positions, list)
    self.assertEqual(len(positions), 2)
    self.assertEqual([pair[0] for pair in positions], [0.25, 0.75])
    for pair in positions:
      self.assertIsInstance(pair, tuple)
      self.assertIsInstance(pair[1], QPointF)
    self.assertEqual(positions[0][1].x(), 1.0)
    self.assertEqual(positions[0][1].y(), 2.0)
    self.assertEqual(positions[1][1].x(), 5.5)
    self.assertEqual(positions[1][1].y(), -6.25)
    [(step, scale)] = animation.scaleList()
    self.assertEqual((step, scale.x(), scale.y()), (0.5, 2.0, 3.0))
    [(step, shear)] = animation.shearList()
    self.assertEqual((step, shear.x(), shear.y()), (1.0, 0.25, 0.75))
    [(step, move)] = animation.translationList()
    self.assertEqual((step, move.x(), move.y()), (0.0, 10.0, -20.0))

  def test_item_animation_rotation_list(self) -> None:
    """The rotations are pairs of two floats, in the order of the steps,
    and a step set again holds its last angle."""
    from cutienator.QtWidgets import QGraphicsItemAnimation
    animation = QGraphicsItemAnimation()
    animation.setRotationAt(1.0, 360.0)
    animation.setRotationAt(0.5, 45.0)
    animation.setRotationAt(0.5, 90.0)
    rotations = self._orSkip(animation.rotationList)
    self.assertEqual(rotations, [(0.5, 90.0), (1.0, 360.0)])
    for step, angle in rotations:
      self.assertIsInstance(step, float)
      self.assertIsInstance(angle, float)
    animation.clear()
    self.assertEqual(animation.rotationList(), [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QLabel: the resource provider
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_label_provider_refusals(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtWidgets import QLabel
    label = QLabel()
    with self.assertRaises(TypeException):
      label.setResourceProvider(5)
    with self.assertRaises(TypeError):
      label.setResourceProvider(lambda url, more: None)

  def test_label_provider_given_back(self) -> None:
    """The function handed over is the one given back, None none."""
    from cutienator.QtWidgets import QLabel
    label = QLabel()
    self.assertIsNone(self._orSkip(label.resourceProvider))

    def provider(url: Any) -> None:
      """Gives no resource."""
      return None

    self._orSkip(lambda: label.setResourceProvider(provider))
    self.assertIs(label.resourceProvider(), provider)
    label.setResourceProvider(None)
    self.assertIsNone(label.resourceProvider())

  def test_label_provider_called_and_let_go(self) -> None:
    """Qt asks the function for an image of the rich text, with a QUrl,
    and Python lets go of it when Qt does."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGui import QColor, QImage
    from cutienator.QtWidgets import QLabel
    asked = []

    def provider(url: Any) -> Any:
      """Gives a red image of 7 by 5."""
      asked.append(url)
      image = QImage(7, 5, QImage.Format.Format_ARGB32)
      image.fill(QColor(255, 0, 0))
      return image

    label = QLabel()
    self._orSkip(lambda: label.setResourceProvider(provider))
    label.setText('<p>a<img src="cute:red.png"/></p>')
    label.resize(200, 50)
    label.grab()
    self.assertTrue(asked)
    self.assertIsInstance(asked[0], QUrl)
    self.assertEqual(asked[0].toString(), 'cute:red.png')
    self.assertIs(label.resourceProvider(), provider)
    kept = weakref.ref(provider)
    del provider
    gc.collect()
    self.assertIsNotNone(kept())
    label.setResourceProvider(None)
    gc.collect()
    self.assertIsNone(kept())

  def test_label_provider_let_go_with_label(self) -> None:
    """Python lets go of the function as Qt removes the label, and the
    copy in the document of its rich text with it."""
    from cutienator.QtWidgets import QLabel
    asked = []

    def provider(url: Any) -> bytes:
      """Gives bytes, which Qt cannot draw: no image."""
      asked.append(url.toString())
      return b'not an image'

    kept = weakref.ref(provider)
    label = QLabel()
    self._orSkip(lambda: label.setResourceProvider(provider))
    label.setText('<p><img src="cute:bytes.png"/></p>')
    label.resize(100, 40)
    label.grab()
    self.assertEqual(asked[:1], ['cute:bytes.png'])
    del provider
    gc.collect()
    self.assertIsNotNone(kept())
    label.deleteLater()
    del label
    self._flush()
    self.assertIsNone(kept())

  def test_label_provider_exception_raised(self) -> None:
    """What the function raises is raised where Python was."""
    from cutienator.QtWidgets import QLabel

    def provider(url: Any) -> None:
      """Raises."""
      raise KeyError('cute')

    label = QLabel()
    self._orSkip(lambda: label.setResourceProvider(provider))
    label.setText('<p><img src="cute:none.png"/></p>')
    label.resize(100, 40)
    with self.assertRaises(KeyError):
      label.grab()
    label.setResourceProvider(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QFileDialog.getOpenFileContent
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_open_file_content_refusals(self) -> None:
    """What C++ refuses is refused before C++, None among it."""
    from cutienator.QtWidgets import QFileDialog
    with self.assertRaises(TypeException):
      QFileDialog.getOpenFileContent('*', None)
    with self.assertRaises(TypeException):
      QFileDialog.getOpenFileContent('*', 'not a function')
    with self.assertRaises(TypeError):
      QFileDialog.getOpenFileContent('*', lambda name: None)

  def _findFileDialog(self) -> Any:
    """Gives the file dialog Qt opened."""
    from cutienator.QtWidgets import QApplication, QFileDialog
    for widget in QApplication.topLevelWidgets():
      if isinstance(widget, QFileDialog) and widget.isVisible():
        return widget
    self.fail('Qt opened no file dialog')

  def test_open_file_content_called(self) -> None:
    """The function is called with the name and the content of the file
    chosen, and let go of as the dialog goes."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtWidgets import QFileDialog
    folder = tempfile.mkdtemp()
    path = os.path.join(folder, 'cute.txt')
    with open(path, 'wb') as file:
      file.write(b'cute\x00bytes')
    ready = _Counted()
    kept = weakref.ref(ready)
    try:
      self._orSkip(lambda: QFileDialog.getOpenFileContent(
          'Text (*.txt)', ready))
      dialog = self._findFileDialog()
      dialog.setDirectory(folder)
      dialog.selectFile(path)
      dialog.accept()
      self.assertEqual(len(ready.given), 1)
      name, content = ready.given[0]
      self.assertEqual(os.path.realpath(name), os.path.realpath(path))
      self.assertIsInstance(content, QByteArray)
      self.assertEqual(content.toStdString(), b'cute\x00bytes')
      del ready, dialog, name, content
      self._flush()
      self.assertIsNone(kept())
    finally:
      os.remove(path)
      os.rmdir(folder)

  def test_open_file_content_rejected(self) -> None:
    """A dialog closed without a file calls nothing, and Python lets go
    of the function as the dialog goes."""
    from cutienator.QtWidgets import QFileDialog
    ready = _Counted()
    kept = weakref.ref(ready)
    self._orSkip(lambda: QFileDialog.getOpenFileContent('*', ready, None))
    dialog = self._findFileDialog()
    dialog.reject()
    self.assertEqual(ready.given, [])
    del ready, dialog
    self._flush()
    self.assertIsNone(kept())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QWebEngineView.findText and QWebView.runJavaScript
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_find_text_refusals(self) -> None:
    """What C++ refuses is refused before C++."""
    try:
      from cutienator.QtWebEngineCore import QWebEnginePage
      from cutienator.QtWebEngineWidgets import QWebEngineView
    except ImportError as missing:
      self.skipTest('no Qt WebEngine here: %s' % missing)
    view = QWebEngineView()
    flags = QWebEnginePage.FindFlags()
    with self.assertRaises(TypeException):
      view.findText('cute', flags, 5)
    with self.assertRaises(TypeError):
      view.findText('cute', flags, lambda a, b: None)

  def test_run_java_script_refusals(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtCore import QLibraryInfo
    try:
      from cutienator.QtWebView import QWebView
    except ImportError as missing:
      self.skipTest('no Qt WebView here: %s' % missing)
    plugins = QLibraryInfo.path(QLibraryInfo.LibraryPath.PluginsPath)
    folder = os.path.join(plugins, 'webview')
    if not os.path.isdir(folder) or not os.listdir(folder):
      #  Qt ends the program making a QWebView without one.
      self.skipTest('no plug-in of Qt WebView in %s' % folder)
    view = QWebView()
    with self.assertRaises(TypeException):
      view.runJavaScript('1 + 1', 'not a function')
    with self.assertRaises(TypeError):
      view.runJavaScript('1 + 1', lambda: None)
