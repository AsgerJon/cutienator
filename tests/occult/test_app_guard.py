"""
TestAppGuard calls what needs an application, in a program that has none. By
hand, on what Charon's tests found on 2026-12-25 (the ledger's P321).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast

from worktoy.work_test import BaseTest

from cutienator.occult import AppGuard

from tests.cute.own_program import runProgram

#  Run in a program of its own: each is tried, and says what it did.
PROGRAM = """
import importlib, sys

def said(part, line):
  names = {}
  for each in (part, 'QtCore', 'QtGui'):
    module = importlib.import_module('cutienator.' + each)
    names.update((name, module) for name in module.__all__)
  class Names(dict):
    def __missing__(self, name):
      return getattr(names[name], name)
  held = Names()
  try:
    exec(line, {'__builtins__': __builtins__}, held)
  except NotImplementedError:
    return 'no part'
  except RuntimeError as error:
    return str(error)
  finally:
    KEPT.append(held)
  return 'done'

KEPT = []
print([said(*each) for each in eval(sys.argv[1])], flush=True)
"""

DRAG = """Qt.DropAction.CopyAction, m, Qt.MouseButton.LeftButton,
    Qt.KeyboardModifier.NoModifier)"""


class TestAppGuard(BaseTest):
  """Forgetting the application is the first mistake of nearly everybody:
  each of these ended the program."""

  __refused__ = (
      ('QtCharts', 'QChart()'), ('QtCharts', 'QPolarChart()'),
      ('QtGraphs', "QPieSlice('a', 1.0)"),
      ('QtGraphs', "QPieSlice().setLabel('a')"),
      ('QtGraphs', "QPieSeries().append('a', 1.0)"),
      ('QtGraphs', 'QGraphsTheme()'),
      ('Qt3DRender', 'QRenderSettings()'),
      ('Qt3DRender', 'QRenderCapabilities()'),
      ('Qt3DExtras', "QExtrudedTextGeometry().setText('a')"),
      ('Qt3DExtras', "QExtrudedTextMesh().setText('a')"),
      ('Qt3DQuick.Qt3DCore.Quick', 'QQmlAspectEngine()'),
      ('Qt3DQuickScene2D.Qt3DRender.Quick', 'QScene2D()'),
      ('QtQuick', 'QQuickTextureFactory.textureFactoryForImage(QImage())'),
      ('QtUiTools', "QUiLoader().createAction(None, 'a')"),
      ('QtLabsStyleKit', "QStyleKitStyle('a')"),
      ('QtLabsStyleKit', "QStyleKitStyle().setStylePath('a')"),
      ('QtVirtualKeyboard', 'QVirtualKeyboardInputContext()'),
      ('QtGui', 'm = QMimeData(); QDropEvent(QPointF(), %s' % DRAG),
      ('QtGui', 'm = QMimeData(); QDragMoveEvent(QPoint(), %s' % DRAG),
      ('QtGui', 'm = QMimeData(); QDragEnterEvent(QPoint(), %s' % DRAG),
      ('QtWidgets', 'QScroller.scroller(QObject())'),
      ('QtWidgets', 'QScroller.grabGesture(QObject())'),
      ('QtWidgets', 'QFormLayout().setGeometry(QRect(0, 0, 9, 9))'),
      ('QtWidgets', 'QGraphicsWidget(None, Qt.WindowType.Window)'),
      ('QtWidgets', 'QGraphicsWidget().setWindowFlags(Qt.WindowType.Tool)'),
      ('QtWidgets', "QGraphicsWidget().grabShortcut(QKeySequence('A'))"),
      *(('QtWidgets', '%s().setGeometry(QRectF(0, 0, 9, 9))' % name)
        for name in ('QGraphicsLinearLayout', 'QGraphicsGridLayout',
                     'QGraphicsAnchorLayout')),
  )
  __fine__ = (
      ('QtWidgets', 'QGraphicsWidget()'), ('QtCharts', 'QLineSeries()'),
      ('QtCharts', "QPieSlice('a', 1.0)"), ('QtGraphs', 'QPieSlice()'),
      ('QtCharts', "QPieSeries().append('a', 1.0)"),
      ('Qt3DExtras', 'QExtrudedTextGeometry()'),
      ('QtLabsStyleKit', 'QStyleKitStyle()'),
      ('QtGui', 'QDragLeaveEvent()'),
      ('QtWidgets', 'QScroller.hasScroller(QObject())'))

  def test_refused(self) -> None:
    """Each error names an application."""
    said = ast.literal_eval(runProgram(PROGRAM, repr(self.__refused__)))
    self.assertEqual(len(said), len(self.__refused__))
    for each, text in zip(self.__refused__, said):
      with self.subTest(each=each):
        if text != 'no part':
          self.assertRegex(text, 'needs a Q(Core|Gui|)Application')

  def test_fine(self) -> None:
    """What Qt can do without one goes on."""
    said = ast.literal_eval(runProgram(PROGRAM, repr(self.__fine__)))
    for each, text in zip(self.__fine__, said):
      with self.subTest(each=each):
        self.assertIn(text, ('done', 'no part'))

  def test_free(self) -> None:
    """One name of a ritual may need an application in one part, or for one
    call, alone."""
    slices = 'ritual_ZN9QPieSliceC1ERK7QStringdP7QObject'
    window = 'ritual_ZN15QGraphicsWidgetC1EP13QGraphicsItem6QFlagsE'
    self.assertFalse(AppGuard.isFree('QtGraphs', slices, ()))
    self.assertTrue(AppGuard.isFree('QtCharts', slices, ()))
    self.assertFalse(AppGuard.isFree('QtWidgets', window, (None, 1)))
    self.assertTrue(AppGuard.isFree('QtWidgets', window, (None, 0)))
    self.assertFalse(AppGuard.isFree('QtGui', 'ritual_ZN7QPixmapC1Ev', ()))
