"""
TestGoneWithItsOwner tests what an object hands out and takes along as it
goes, asked after that.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import tempfile
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QObject, QTimer
from cutienator.QtCore import QUntypedBindable
from cutienator.QtGui import QAccessible, QFileSystemModel, QImage, QPainter
from cutienator.QtGui import QPaintDevice, QPaintEngine, QPdfWriter
from cutienator.QtWidgets import QApplication, QFileDialog, QFileIconProvider
from cutienator.QtWidgets import QPushButton, QTableWidget, QTableWidgetItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

NAME = QAccessible.Text.Name


class TestGoneWithItsOwner(BaseTest):
  """The ledger's P269."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _remove(self, one: QObject) -> None:
    """Has Qt remove an object."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(one, QEvent.Type.DeferredDelete.value)
    self.app.processEvents()

  def _refused(self, *uses: Callable) -> None:
    """Each use is refused."""
    for use in uses:
      with self.assertRaises(RuntimeError):
        use()

  def test_an_interface(self) -> None:
    """What speaks for a button to a screen reader goes with the button, and
    so does what that hands out."""
    button = QPushButton('abc')
    face = QAccessible.queryAccessibleInterface(button)
    action = face.actionInterface()
    self.assertEqual(face.text(NAME), 'abc')
    self.assertIs(QAccessible.queryAccessibleInterface(button), face)
    self.assertIs(face.actionInterface(), action)
    self.assertTrue(len(action.actionNames()))
    self._remove(button)
    self._refused(face.isValid, lambda: face.text(NAME), action.actionNames)
    other = QPushButton('def')
    new = QAccessible.queryAccessibleInterface(other)
    self.assertEqual(new.text(NAME), 'def')
    self._refused(lambda: face.text(NAME))

  def test_a_cell(self) -> None:
    """And that of a cell of a table with the table."""
    table = QTableWidget(2, 2)
    table.setItem(0, 0, QTableWidgetItem('x'))
    face = QAccessible.queryAccessibleInterface(table)
    rows = face.tableInterface()
    cell = rows.cellAt(0, 0)
    place = cell.tableCellInterface()
    self.assertEqual((cell.text(NAME), place.rowIndex()), ('x', 0))
    self._remove(table)
    self._refused(rows.rowCount, cell.isValid, place.rowIndex)

  def test_engines(self) -> None:
    """The engine of a file is over with the file, and that of a painter
    as the painter ends."""
    with tempfile.TemporaryDirectory() as folder:
      writer = QPdfWriter('%s/a.pdf' % folder)
      engine = writer.paintEngine()
      engine.type()
      self.assertIs(writer.paintEngine(), engine)
      self._remove(writer)
      self._refused(engine.type, engine.coordinateOffset)
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    engine = painter.paintEngine()
    engine.type()
    painter.end()
    del painter, image
    gc.collect()
    self._refused(engine.type)

  def test_the_painter_of_an_engine(self) -> None:
    """The one Qt paints a widget with on a device of the program is over
    with that, and one the program made is its own."""
    kept = []

    class Engine(QPaintEngine):
      """Notes who paints."""

      def begin(self, device: Any) -> bool:
        """Begins."""
        self.setActive(True)
        return True

      def end(self) -> bool:
        """Ends."""
        self.setActive(False)
        return True

      def updateState(self, state: Any) -> None:
        """Keeps the painter, asked for in two ways."""
        assert self.painter().isActive()
        kept.append((self.painter(), state.painter()))

      def drawPixmap(self, *args: Any) -> None:
        """Draws none."""

      def drawPath(self, path: Any) -> None:
        """Draws none."""

      def type(self) -> Any:
        """One of a program."""
        return QPaintEngine.Type.User

    engine = Engine(QPaintEngine.PaintEngineFeature.AllFeatures)

    class Device(QPaintDevice):
      """Is painted on by the engine."""

      def paintEngine(self) -> Any:
        """The engine."""
        return engine

      def metric(self, metric: Any) -> int:
        """Of a plain screen."""
        return 1 if metric.name.startswith('PdmDevicePixelRatio') else 90

    device, button = Device(), QPushButton('abc')
    button.resize(60, 30)
    button.render(device)
    self.assertTrue(kept)
    for first, second in kept:
      self._refused(first.isActive, first.save, second.pen)
    del kept[:]
    painter = QPainter(device)
    painter.drawText(5, 5, 'a')
    self.assertTrue(kept)
    for pair in kept:
      self.assertIs(pair[0], painter)
      self.assertIs(pair[1], painter)
    self.assertTrue(painter.end())
    self.assertFalse(painter.isActive())

  def test_icon_providers(self) -> None:
    """That of a dialog or a model goes with it, and the program's own
    stays."""
    for owner in (QFileDialog(), QFileSystemModel()):
      provider = owner.iconProvider()
      provider.options()
      self._remove(owner)
      self._refused(provider.options)
    mine, model = QFileIconProvider(), QFileSystemModel()
    model.setIconProvider(mine)
    self.assertIs(model.iconProvider(), mine)
    self._remove(model)
    mine.options()

  def test_printers(self) -> None:
    """The printer of a dialog goes with it, and the program's own stays."""
    if 'QtPrintSupport' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtPrintSupport is not installed here')
    from cutienator.QtPrintSupport import QPageSetupDialog, QPrintDialog
    from cutienator.QtPrintSupport import QPrinter, QPrintPreviewDialog
    for cls in (QPageSetupDialog, QPrintDialog, QPrintPreviewDialog):
      with self.subTest(dialog=cls.__name__):
        dialog = cls()
        printer = dialog.printer()
        printer.collateCopies()
        self._remove(dialog)
        self._refused(printer.collateCopies)
    mine = QPrinter()
    dialog = QPrintDialog(mine)
    self.assertIs(dialog.printer(), mine)
    self._remove(dialog)
    mine.collateCopies()

  def test_bindings(self) -> None:
    """The binding of a property is over with the object that has it."""
    timer = QTimer()
    binding = timer.bindableInterval()
    meta = timer.metaObject()
    plain = meta.property(meta.indexOfProperty('interval')).bindable(timer)
    copy = QUntypedBindable(plain)
    self.assertFalse(binding.hasBinding() or copy.hasBinding())
    self._remove(timer)
    for one in (binding, plain, copy):
      self._refused(one.binding, one.hasBinding, one.takeBinding,
                    lambda: one.onValueChanged(print))
    self._refused(binding.value)

  def test_a_marker(self) -> None:
    """A legend goes on painting its markers: a program removes none."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtCharts is not installed here')
    from cutienator.QtCharts import QChart, QLineSeries
    chart, series = QChart(), QLineSeries()
    chart.addSeries(series)
    marker = chart.legend().markers()[0]
    self._refused(marker.deleteLater, lambda: marker.setParent(None))
    marker.label()
    chart.removeSeries(series)
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
    self._refused(marker.label)
    self.assertEqual(len(chart.legend().markers()), 0)


if __name__ == '__main__':
  unittest.main()
