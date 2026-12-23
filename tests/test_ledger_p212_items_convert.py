"""
The ledger's P212: the items of a list, a set or a map of Python handed to Qt
are converted as C++ does, where the list does not fit as it is.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import unittest
from unittest import mock

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.occult import Ugly  # NOQA
from cutienator.QtCore import QByteArray, QHash, QList, QMimeData  # NOQA
from cutienator.QtCore import QPoint, QPointF, QRect, QRectF  # NOQA
from cutienator.QtCore import QSet, QStringList, Qt, QUrl  # NOQA
from cutienator.QtGui import QAction, QBrush, QColor, QImage  # NOQA
from cutienator.QtGui import QKeySequence, QPainter, QPolygonF  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA


class TestItemsConvert(unittest.TestCase):
  """
  Lists of what C++ makes the items of by itself.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """An action and a scene need an application."""
    cls.app = QApplication.instance() or QApplication(['p212'])

  def test_lists_a_function_takes(self) -> None:
    """Texts as shortcuts and as addresses, a key among them."""
    action, data = QAction('x', None), QMimeData()
    action.setShortcuts(['Ctrl+B', Qt.Key.Key_F5, QKeySequence('Q')])
    self.assertEqual([one.toString() for one in action.shortcuts()],
                     ['Ctrl+B', 'F5', 'Q'])
    data.setUrls(('file:///a.txt', QUrl('file:///b.txt')))
    self.assertEqual([url.fileName() for url in data.urls()],
                     ['a.txt', 'b.txt'])

  def test_the_roles_of_a_change(self) -> None:
    """'dataChanged.emit(index, index, [Qt.ItemDataRole.DisplayRole])', as
    models are written."""
    model, heard = QStandardItemModel(2, 2), []
    index = model.index(0, 0)
    model.dataChanged.connect(lambda a, b, roles: heard.append([*roles]))
    model.dataChanged.emit(index, index, [Qt.ItemDataRole.DisplayRole])
    model.dataChanged.emit(
        index, index, [Qt.ItemDataRole.EditRole, 0, Qt.UserRole])
    self.assertEqual(heard, [[0], [2, 0, 256]])

  def test_a_list_made_and_changed(self) -> None:
    """In the making, 'append', '[...] =', 'contains' and 'indexOf'; the
    list holds only its own class."""
    colors = QList[QColor](['red', Qt.GlobalColor.blue])
    colors.append('#00ff00')
    colors[0] = 'black'
    self.assertEqual([type(one) for one in colors], [QColor] * 3)
    self.assertEqual([one.name() for one in colors],
                     ['#000000', '#0000ff', '#00ff00'])
    self.assertTrue(colors.contains('black'))
    self.assertFalse(colors.contains('white'))
    self.assertEqual(colors.indexOf(Qt.GlobalColor.blue), 1)
    self.assertEqual([*QPolygonF([QPoint(1, 2)])], [QPointF(1, 2)])
    self.assertEqual([*QList[QRectF]([QRect(1, 2, 3, 4)])],
                     [QRectF(1, 2, 3, 4)])
    self.assertEqual([*QStringList([b'a', QByteArray(b'b'), 'c'])],
                     ['a', 'b', 'c'])

  def test_sets_and_maps(self) -> None:
    """The elements of a set, and the keys and values of a map."""
    self.assertIn(2, QSet[int]([Qt.ItemDataRole.EditRole]))
    self.assertIn(Qt.ItemDataRole.EditRole, QSet[int]([2]))
    names = QHash[int, QByteArray]({Qt.ItemDataRole.EditRole: b'edit'})
    self.assertEqual(bytes(names[2]), b'edit')
    names[Qt.ItemDataRole.DisplayRole] = b'show'
    self.assertEqual(sorted(names.keys()), [0, 2])

  def test_what_does_not_fit_is_refused(self) -> None:
    """What C++ makes no item of, one item of many, and an item held by its
    address; the message names what the list holds."""
    for kind, given in ((QUrl, [5]), (QUrl, ['a', None]),
                        (QColor, [Qt.AlignmentFlag.AlignLeft]),
                        (QKeySequence, ['Ctrl+B', 2.5]),
                        (QPointF, [QRect(0, 0, 1, 1)]), (int, ['1']),
                        (int, [1.5]), (QGraphicsItem, ['a'])):
      with self.subTest(kind=kind.__name__, given=given):
        with self.assertRaises(TypeError) as raised:
          QList[kind](given)
        self.assertIn(kind.__name__, str(raised.exception))
    action = QAction('x', None)
    action.setShortcuts(['Ctrl+B'])
    with self.assertRaises(TypeError):
      action.setShortcuts(['Ctrl+C', 2.5])
    self.assertEqual(len(action.shortcuts()), 1)

  def test_a_list_that_fits_picks_its_own_form(self) -> None:
    """'drawPolygon' of QPoints calls the form for whole numbers, though the
    one for a QPointF stands first; only a mixed list is converted."""
    image = QImage(8, 8, QImage.Format.Format_ARGB32)
    painter, called, call = QPainter(image), [], Ugly.call

    def noted(ugly: object, ritual: str, *args: object) -> object:
      """Notes the ritual and runs it."""
      if 'drawPoly' in ritual or 'drawPoints' in ritual:
        called.append('F' if 'PointF' in ritual or 'PolygonF' in ritual
                      else 'whole')
      return call(ugly, ritual, *args)

    with mock.patch.object(Ugly, 'call', noted):
      painter.drawPolyline([QPoint(1, 1), QPoint(5, 5)])
      painter.drawPolyline([QPointF(1, 1), QPointF(5, 5)])
      painter.drawPolyline([QPoint(1, 1), QPointF(5, 5)])
    painter.end()
    self.assertEqual(called, ['whole', 'F', 'F'])

  def test_what_a_function_of_a_program_gives(self) -> None:
    """Qt is handed what a class of a program gives back converted as well:
    a member for an int, and a list of texts for a list of QUrls."""

    class Mark(QGraphicsRectItem):
      """An item with a type of its own."""

      def type(self) -> object:
        """As 'enum { Type = UserType };' in C++."""
        return QGraphicsItem.UserType

    class Data(QMimeData):
      """Data that names its formats as bytes."""

      def formats(self) -> object:
        """One format."""
        return [b'text/plain']

    scene, mark = QGraphicsScene(), Mark(0., 0., 5., 5.)
    scene.addItem(mark)
    found = scene.items(QRectF(0, 0, 5, 5))
    self.assertIs(found[0], mark)
    self.assertTrue(Data().hasFormat('text/plain'))
    self.assertEqual(QBrush(QColor('red')).color().name(), '#ff0000')


if __name__ == '__main__':
  unittest.main()
