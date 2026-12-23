"""
The ledger's P220: functions that take nothing, called on an object that has
nothing, and constructors handed None: each ended the program, as Qt reads
what is not there without a look.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import os
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractListModel, QModelIndex  # NOQA
from cutienator.QtCore import QPointF, Qt  # NOQA
from cutienator.QtGui import QEventPoint, QStandardItemModel  # NOQA
from cutienator.QtGui import QTextBlock, QTextBlockGroup  # NOQA
from cutienator.QtGui import QTextCharFormat, QTextCursor  # NOQA
from cutienator.QtGui import QTextDocument, QTextFrame  # NOQA
from cutienator.QtGui import QTextImageFormat, QTextInlineObject  # NOQA
from cutienator.QtGui import QTextList, QTextObject, QTextTable  # NOQA
from cutienator.QtWidgets import QAccessibleWidget, QApplication  # NOQA
from cutienator.QtWidgets import QAccessibleWidgetV2, QLabel  # NOQA
from cutienator.QtWidgets import QPlainTextDocumentLayout  # NOQA
from cutienator.QtWidgets import QWidgetItem, QWidgetItemV2  # NOQA


def _part(name: str) -> Any:
  """Gives a package of cutienator, or skips the test where it is not
  installed."""
  try:
    return importlib.import_module('cutienator.%s' % name)
  except (ImportError, OSError) as error:
    raise unittest.SkipTest('no %s here: %s' % (name, error))


class Rows(QAbstractListModel):
  """A model of a program, which begins and ends its changes itself."""

  def __init__(self) -> None:
    """Three rows."""
    super().__init__()
    self.names = ['a', 'b', 'c']

  def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
    """How many there are."""
    return 0 if parent.isValid() else len(self.names)

  def data(self, index: QModelIndex, role: int = 0) -> Any:
    """The name."""
    if role == Qt.ItemDataRole.DisplayRole:
      return self.names[index.row()]
    return None


class TestNothingThere(unittest.TestCase):
  """
  Each line ended the program before.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = QApplication.instance() or QApplication(['p220'])

  def test_a_change_of_a_model(self) -> None:
    """The end of a change belongs to its begin, and one that Qt refused to
    begin is not open."""
    none, kinds = QModelIndex(), (
        'InsertRows', 'RemoveRows', 'InsertColumns', 'RemoveColumns',
        'MoveRows', 'MoveColumns')
    for model in (Rows(), QStandardItemModel(3, 3)):
      for kind in kinds:
        with self.subTest(model=type(model).__name__, kind=kind):
          with self.assertRaises(RuntimeError) as caught:
            getattr(model, 'end%s' % kind)()
          self.assertIn("no 'begin%s' before" % kind, str(caught.exception))
    model, seen = Rows(), []
    model.rowsInserted.connect(lambda *given: seen.append(given[1:]))
    model.beginInsertRows(none, 3, 3)
    with self.assertRaises(RuntimeError) as caught:
      model.endRemoveRows()
    self.assertIn("'beginInsertRows' was called last", str(caught.exception))
    model.names.append('d')
    model.endInsertRows()
    self.assertEqual(seen, [(3, 3)])
    with self.assertRaises(RuntimeError):
      model.endInsertRows()
    with self.assertRaises(OverflowError):
      model.beginInsertRows(none, 2 ** 40, 2 ** 40)
    with self.assertRaises(RuntimeError):
      model.endInsertRows()
    #  Qt does not begin a move of a row to where it is.
    self.assertFalse(model.beginMoveRows(none, 1, 1, none, 1))
    with self.assertRaises(RuntimeError):
      model.endMoveRows()
    self.assertTrue(model.beginMoveRows(none, 0, 0, none, 4))
    model.names.append(model.names.pop(0))
    model.endMoveRows()
    self.assertEqual(model.names, ['b', 'c', 'd', 'a'])
    self.assertFalse(model.__open_changes__)

  def test_a_change_while_a_signal_raises(self) -> None:
    """Qt has begun it, so it is open and can be ended."""
    model = Rows()

    def refuse(*_: Any) -> None:
      """An error of the program."""
      raise ValueError('mine')

    model.rowsAboutToBeInserted.connect(refuse)
    with self.assertRaises(ValueError):
      model.beginInsertRows(QModelIndex(), 3, 3)
    model.rowsAboutToBeInserted.disconnect(refuse)
    model.names.append('d')
    model.endInsertRows()
    with self.assertRaises(RuntimeError):
      model.endInsertRows()

  def test_a_model_of_a_query(self) -> None:
    """QSqlQueryModel has a begin and an end of its own."""
    model = _part('QtSql').QSqlQueryModel()
    for kind in ('InsertRows', 'RemoveRows', 'InsertColumns',
                 'RemoveColumns'):
      with self.assertRaises(RuntimeError):
        getattr(model, 'end%s' % kind)()
      getattr(model, 'begin%s' % kind)(QModelIndex(), 0, 0)
      getattr(model, 'end%s' % kind)()

  def test_a_text(self) -> None:
    """What stands for nothing in a text gives what is empty, or says so."""
    for kind in (QTextCharFormat, QTextImageFormat):
      self.assertEqual(kind().fontFamily(), '')
    shape = QTextCharFormat()
    shape.setFontFamilies(['Arial', 'Times'])
    self.assertEqual(shape.fontFamily(), 'Arial')
    self.assertIs(QTextBlock().textDirection(),
                  Qt.LayoutDirection.LeftToRight)
    self.assertIsNone(QTextCursor().document())
    text = QTextDocument('abc')
    self.assertIs(QTextCursor(text).document(), text)
    piece = QTextInlineObject()
    self.assertFalse(piece.isValid())
    for name in ('rect', 'width', 'ascent', 'descent', 'height',
                 'textDirection', 'textPosition', 'formatIndex', 'format'):
      with self.subTest(name=name):
        with self.assertRaises(ValueError):
          getattr(piece, name)()
    for name in ('setWidth', 'setAscent', 'setDescent'):
      with self.assertRaises(ValueError):
        getattr(piece, name)(2.)

  def test_none_is_refused(self) -> None:
    """Each of these reads what it is made of."""
    for kind in (QTextObject, QTextFrame, QTextTable, QTextBlockGroup,
                 QTextList, QPlainTextDocumentLayout, QAccessibleWidget,
                 QAccessibleWidgetV2, QWidgetItem, QWidgetItemV2):
      with self.subTest(kind=kind.__name__):
        with self.assertRaises(TypeError):
          kind(None)
    text, label = QTextDocument('abc'), QLabel('abc')
    self.assertIs(QTextObject(text).document(), text)
    item = QWidgetItem(label)
    self.assertIs(item.widget(), label)
    with self.assertRaises(TypeError):
      item.wid = None
    #  A widget that was never shown takes no room in a layout.
    self.assertTrue(QWidgetItemV2(label).isEmpty())

  def test_the_point_of_a_finger(self) -> None:
    """One of no device has no place on it."""
    point = QEventPoint()
    self.assertIsNone(point.device())
    self.assertEqual(point.normalizedPosition(), QPointF())

  def test_a_picture_that_was_not_loaded(self) -> None:
    """It has no animation."""
    picture = _part('QtSvg').QSvgRenderer()
    self.assertEqual(picture.currentFrame(), 0)
    self.assertEqual(picture.animationDuration(), 0)
    picture.setCurrentFrame(3)
    self.assertEqual(picture.currentFrame(), 0)

  def test_qml(self) -> None:
    """A controller that no engine has, and two classes made of None."""
    qml, quick = _part('QtQml'), _part('QtQuick')
    controller, engine = qml.QQmlIncubationController(), qml.QQmlEngine()
    self.assertIsNone(controller.engine())
    engine.setIncubationController(controller)
    self.assertIs(controller.engine(), engine)
    engine.setIncubationController(None)
    self.assertIsNone(controller.engine())
    for kind in (qml.QQmlFileSelector, quick.QQuickTextDocument):
      with self.assertRaises(TypeError):
        kind(None)


if __name__ == '__main__':
  unittest.main()
