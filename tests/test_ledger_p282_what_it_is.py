"""
TestWhatItIs tests that a layout of a scene is of its own class whoever asks
for it, and that an entry of a listing stays the file it was.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import sys
import tempfile
import unittest
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QDirListing, QStringListModel  # NOQA
from cutienator.QtCore import Qt, QTimeZone  # NOQA
from cutienator.QtGui import QBrush, QConicalGradient, QImage  # NOQA
from cutienator.QtGui import QLinearGradient, QPainter  # NOQA
from cutienator.QtGui import QRadialGradient  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsAnchorLayout  # NOQA
from cutienator.QtWidgets import QGraphicsGridLayout  # NOQA
from cutienator.QtWidgets import QGraphicsLinearLayout  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsWidget, QGridLayout  # NOQA
from cutienator.QtWidgets import QComboBox, QGroupBox, QLabel  # NOQA
from cutienator.QtWidgets import QLineEdit, QListView, QMenu  # NOQA
from cutienator.QtWidgets import QProgressBar, QProxyStyle  # NOQA
from cutienator.QtWidgets import QPushButton, QRubberBand, QSlider  # NOQA
from cutienator.QtWidgets import QSpacerItem, QSpinBox  # NOQA
from cutienator.QtWidgets import QStyleOptionButton  # NOQA
from cutienator.QtWidgets import QStyleOptionComboBox  # NOQA
from cutienator.QtWidgets import QStyleOptionComplex  # NOQA
from cutienator.QtWidgets import QStyleOptionFrame  # NOQA
from cutienator.QtWidgets import QStyleOptionGroupBox  # NOQA
from cutienator.QtWidgets import QStyleOptionMenuItem  # NOQA
from cutienator.QtWidgets import QStyleOptionProgressBar  # NOQA
from cutienator.QtWidgets import QStyleOptionSlider  # NOQA
from cutienator.QtWidgets import QStyleOptionSpinBox  # NOQA
from cutienator.QtWidgets import QStyleOptionTab  # NOQA
from cutienator.QtWidgets import QStyleOptionToolButton  # NOQA
from cutienator.QtWidgets import QTabBar, QTableWidget, QToolButton  # NOQA
from cutienator.QtWidgets import QStyledItemDelegate, QVBoxLayout  # NOQA
from cutienator.QtWidgets import QWidget, QWidgetItem  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class TestWhatItIs(BaseTest):
  """The ledger's P282."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  LAYOUTS OF A SCENE # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_layout_of_a_widget(self) -> None:
    """A program that kept no reference to it gets it whole."""
    for make in (QGraphicsLinearLayout, QGraphicsGridLayout,
                 QGraphicsAnchorLayout):
      for isMade in (False, True):
        with self.subTest(make=make.__name__, isMade=isMade):
          widget = QGraphicsWidget()
          if isMade:
            make(widget)
          else:
            widget.setLayout(make())
          gc.collect()
          self.assertIs(type(widget.layout()), make)
          held = widget.layout()
          self.assertIs(widget.layout(), held)

  def test_what_is_in_a_layout(self) -> None:
    """A layout, a widget, and one that is added by what 'layout' gave."""
    scene, widget = QGraphicsScene(), QGraphicsWidget()
    scene.addItem(widget)
    widget.setLayout(QGraphicsLinearLayout())
    gc.collect()
    widget.layout().addItem(QGraphicsWidget())
    widget.layout().addItem(QGraphicsGridLayout())
    gc.collect()
    self.assertEqual(widget.layout().count(), 2)
    self.assertIs(type(widget.layout().itemAt(0)), QGraphicsWidget)
    self.assertIs(type(widget.layout().itemAt(1)), QGraphicsGridLayout)
    inner = widget.layout().itemAt(0)
    self.assertIs(type(inner.parentLayoutItem()), QGraphicsLinearLayout)
    self.assertIs(inner.parentWidget(), widget)
    self.assertIs(widget.layout().parentLayoutItem(), widget)

  def test_items_as_before(self) -> None:
    """An item that is in no layout is found by its own number still."""
    scene = QGraphicsScene()
    scene.addItem(QGraphicsRectItem(0, 0, 4, 4))
    scene.addItem(QGraphicsWidget())
    gc.collect()
    found = {type(item) for item in scene.items()}
    self.assertEqual(found, {QGraphicsRectItem, QGraphicsWidget})
    self.assertTrue(all(isinstance(i, QGraphicsItem) for i in scene.items()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  LAYOUTS OF WIDGETS, AND DEVICES  # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_items_of_a_layout(self) -> None:
    """A program that tidies up asks for the class of each."""
    room, box = QWidget(), QVBoxLayout()
    room.setLayout(box)
    box.addWidget(QLabel('a'))
    box.addSpacing(4)
    box.addLayout(QGridLayout())
    box.addItem(QSpacerItem(1, 1))
    box.addItem(QWidgetItem(QLabel('b')))
    gc.collect()
    wanted = (QWidgetItem, QSpacerItem, QGridLayout, QSpacerItem,
              QWidgetItem)
    for at, each in enumerate(wanted):
      with self.subTest(at=at):
        self.assertIsInstance(box.itemAt(at), each)
        self.assertIs(box.itemAt(at).spacerItem() is None,
                      each is not QSpacerItem)
    taken = [box.takeAt(0) for _ in wanted]
    for item, each in zip(taken, wanted):
      self.assertIsInstance(item, each)
    self.assertEqual(box.count(), 0)
    self.assertEqual(taken[0].widget().text(), 'a')

  def test_the_device_of_a_painter(self) -> None:
    """The widget a delegate draws on, and an image as before."""
    seen = []

    class Delegate(QStyledItemDelegate):
      """Asks the painter it is lent."""

      def paint(self, painter: Any, option: Any, index: Any) -> None:
        """Asked by Qt."""
        seen.append(painter.device())

    view, model = QListView(), QStringListModel(['a'])
    delegate = Delegate()
    view.setItemDelegate(delegate)
    view.setModel(model)
    view.grab()
    self.assertIs(seen[0], view.viewport())
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    self.assertIs(painter.device(), image)
    painter.end()

  def test_the_options_of_a_style(self) -> None:
    """A style of the program reads what it is to draw."""
    seen, texts = {}, {}

    class Style(QProxyStyle):
      """Notes each option."""

      def drawControl(self, element: Any, option: Any, painter: Any,
                      widget: Any = None) -> None:
        """Asked by Qt."""
        seen.setdefault(type(option), element)
        texts.setdefault(type(option), getattr(option, 'text', None))
        super().drawControl(element, option, painter, widget)

      def drawComplexControl(self, control: Any, option: Any, painter: Any,
                             widget: Any = None) -> None:
        """Asked by Qt."""
        seen.setdefault(type(option), option.subControls)
        super().drawComplexControl(control, option, painter, widget)

      def drawPrimitive(self, element: Any, option: Any, painter: Any,
                        widget: Any = None) -> None:
        """Asked by Qt."""
        seen.setdefault(type(option), option.rect.width())
        super().drawPrimitive(element, option, painter, widget)

      def styleHint(self, hint: Any, option: Any = None, widget: Any = None,
                    returnData: Any = None) -> int:
        """Asked by Qt."""
        if returnData is not None:
          seen.setdefault(type(returnData), returnData.type)
        return super().styleHint(hint, option, widget, returnData)

    style, tabs, table = Style(), QTabBar(), QTableWidget(1, 1)
    tabs.addTab('a tab')
    menu = QMenu()
    menu.addAction('an action')
    for widget in (QPushButton('a button'), QSlider(), QComboBox(),
                   QSpinBox(), QProgressBar(), QGroupBox('g'), tabs,
                   QToolButton(), table, menu, QLineEdit('x'),
                   QRubberBand(QRubberBand.Shape.Rectangle)):
      with self.subTest(widget=type(widget).__name__):
        widget.setStyle(style)
        widget.resize(90, 60)
        widget.grab()
    self.assertEqual(texts[QStyleOptionButton], 'a button')
    self.assertEqual(texts[QStyleOptionTab], 'a tab')
    self.assertIn('an action', texts[QStyleOptionMenuItem])
    for each in (QStyleOptionSlider, QStyleOptionComboBox,
                 QStyleOptionSpinBox, QStyleOptionProgressBar,
                 QStyleOptionGroupBox, QStyleOptionToolButton,
                 QStyleOptionFrame):
      self.assertIn(each, seen)
    self.assertNotIn(QStyleOptionComplex, seen)

  def test_the_gradient_of_a_brush(self) -> None:
    """Each has what its class has."""
    line = QBrush(QLinearGradient(1, 2, 3, 4)).gradient()
    circle = QBrush(QRadialGradient(5, 6, 7)).gradient()
    cone = QBrush(QConicalGradient(8, 9, 10)).gradient()
    self.assertIs(type(line), QLinearGradient)
    self.assertEqual((line.start().x(), line.finalStop().y()), (1, 4))
    self.assertIs(type(circle), QRadialGradient)
    self.assertEqual(circle.radius(), 7)
    self.assertIs(type(cone), QConicalGradient)
    self.assertEqual(cone.angle(), 10)
    brush = QBrush(QLinearGradient(1, 2, 3, 4))
    line = brush.gradient()
    brush.setStyle(Qt.BrushStyle.SolidPattern)
    self.assertIsNone(brush.gradient())
    del brush
    gc.collect()
    self.assertEqual((line.start().x(), line.finalStop().y()), (1, 4))

  def test_the_bounds_of_a_shape(self) -> None:
    """Computing them at once ended the program."""
    if 'Qt3DExtras' not in Rituals.getInstalledParts():
      self.skipTest('Qt3DExtras is not here')
    from cutienator.Qt3DCore import QBoundingVolume, QGeometry
    from cutienator.Qt3DCore import QGeometryView
    from cutienator.Qt3DExtras import QTorusMesh
    with self.assertRaises(RuntimeError):
      QTorusMesh().updateImplicitBounds()
    volume, view = QBoundingVolume(), QGeometryView()
    self.assertFalse(volume.updateImplicitBounds())
    volume.setView(view)
    self.assertFalse(volume.updateImplicitBounds())
    view.setGeometry(QGeometry())
    self.assertFalse(volume.updateImplicitBounds())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ENTRIES OF A LISTING # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _folder(self) -> str:
    """A folder with five files, each longer than the one before."""
    held = tempfile.TemporaryDirectory()
    self.addCleanup(held.cleanup)
    for number in range(5):
      path = os.path.join(held.name, 'f%d.tar.gz' % number)
      with open(path, 'w', encoding='utf-8') as file:
        file.write('x' * number)
    return held.name

  @staticmethod
  def _names(entries: list) -> List[str]:
    """Their names, in order."""
    return sorted(entry.fileName() for entry in entries)

  def test_entries_that_are_kept(self) -> None:
    """Each is its own file, in every way Python keeps them."""
    path = self._folder()
    names = ['f%d.tar.gz' % number for number in range(5)]
    self.assertEqual(self._names(list(QDirListing(path))), names)
    self.assertEqual(self._names([e for e in QDirListing(path)]), names)
    bySize = sorted(QDirListing(path), key=lambda entry: -entry.size())
    self.assertEqual([entry.size() for entry in bySize], [4, 3, 2, 1, 0])
    self.assertEqual([entry.fileName() for entry in bySize], names[::-1])

  def test_every_function_of_one(self) -> None:
    """Gives the same after the listing has gone on as before."""
    zone, before, kept = QTimeZone.systemTimeZone(), [], []

    def ask(entry: QDirListing.DirEntry) -> list:
      """All there is to ask."""
      from cutienator.QtCore import QFileDevice
      out = [getattr(entry, name)() for name in (
          'fileName', 'baseName', 'completeBaseName', 'suffix',
          'bundleName', 'completeSuffix', 'filePath', 'isDir', 'isFile',
          'isSymLink', 'exists', 'isHidden', 'isReadable', 'isWritable',
          'isExecutable', 'canonicalFilePath', 'absoluteFilePath',
          'absolutePath', 'size')]
      out += [getattr(entry, name)(zone).toString() for name in (
          'birthTime', 'metadataChangeTime', 'lastModified', 'lastRead')]
      when = QFileDevice.FileTime.FileModificationTime
      out.append(entry.fileTime(when, zone).toString())
      out.append(entry.fileInfo().filePath())
      return out

    for entry in QDirListing(self._folder()):
      before.append(ask(entry))
      kept.append(entry)
    self.assertEqual([ask(entry) for entry in kept], before)
    self.assertEqual(len({asked[6] for asked in before}), 5)

  def test_one_a_loop_was_left_at(self) -> None:
    """It stays itself as the listing is walked anew; and so does a copy."""
    listing = QDirListing(self._folder())
    for entry in listing:
      twin, name = copy.copy(entry), entry.fileName()
      break
    others = [other for other in listing if other.fileName() != name]
    self.assertEqual(len(others), 4)
    self.assertEqual((entry.fileName(), twin.fileName()), (name, name))
    with self.assertRaises(RuntimeError):
      QDirListing.DirEntry().fileName()
    with self.assertRaises(RuntimeError):
      copy.copy(QDirListing.DirEntry()).fileName()


if __name__ == '__main__':
  unittest.main()
