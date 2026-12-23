"""
Ledger P252: 'Qt.DayOfWeek(300)' is a member without a name. Where Qt looks
into a table by its number it read past the end; it raises ValueError now.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, Callable, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QEvent, QLibraryInfo, QPoint, QPointF  # NOQA
from cutienator.QtCore import QRect, Qt  # NOQA
from cutienator.QtGui import QBrush, QColorSpace, QFont  # NOQA
from cutienator.QtGui import QFontDatabase, QGradient, QIcon  # NOQA
from cutienator.QtGui import QImage, QPageSize, QPaintDevice  # NOQA
from cutienator.QtGui import QPaintEngine, QPainter, QPalette  # NOQA
from cutienator.QtGui import QPixmap, QRawFont, QRegion  # NOQA
from cutienator.QtGui import QTextCharFormat, QTextFrameFormat  # NOQA
from cutienator.QtGui import QTextTableCellFormat  # NOQA
from cutienator.QtWidgets import QApplication, QCalendarWidget  # NOQA
from cutienator.QtWidgets import QFontComboBox, QMainWindow  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget, QWizard  # NOQA
from cutienator.occult import Rituals  # NOQA


def _part(name: str) -> Any:
  """A part of Qt, or None where it is not here."""
  if name not in Rituals.getInstalledParts():
    return None
  return __import__('cutienator.%s' % name, fromlist=['x'])


class TestNameless(TestCase):
  """Numbers no member has."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _refused(self, kind: type, *works: Callable) -> None:
    """Each refuses the number after the last, one far off, and -1."""
    top = max(int(member.value) for member in kind)
    for number in (top + 1, top + 300, -1):
      member = kind(number)
      if not kind.isNameless(member):
        continue
      for place, work in enumerate(works):
        with self.subTest('%s %d, %d' % (kind.__qualname__, number, place)):
          with self.assertRaises(ValueError):
            work(member)

  def test_painting(self) -> None:
    """Brushes, palettes, colour spaces, regions and pages."""
    image = QImage(9, 9, QImage.Format.Format_RGB32)
    painter, palette, space = QPainter(image), QPalette(), QColorSpace()
    self._refused(
        Qt.BrushStyle, QBrush, QBrush().setStyle, painter.setBrush,
        lambda m: QBrush(Qt.GlobalColor.red, m),
        lambda m: painter.fillRect(QRect(0, 0, 5, 5), m))
    painter.end()
    self._refused(
        QPalette.ColorRole, palette.color, palette.brush,
        lambda m: palette.setColor(m, Qt.GlobalColor.red),
        QWidget().setBackgroundRole, QWidget().setForegroundRole)
    self._refused(
        QPalette.ColorGroup,
        lambda m: palette.color(m, QPalette.ColorRole.Text),
        lambda m: palette.isEqual(m, QPalette.ColorGroup.Active))
    self._refused(QColorSpace.Primaries, space.setPrimaries)
    self._refused(QColorSpace.TransferFunction, space.setTransferFunction,
                  space.withTransferFunction)
    self._refused(QRegion.RegionType, lambda m: QRegion(1, 1, 5, 5, m))
    self._refused(QGradient.Preset, QGradient)
    self._refused(QPageSize.PageSizeId, QPageSize, QPageSize.key,
                  QPageSize.name, QPageSize.sizePoints)
    self._refused(QTextFrameFormat.BorderStyle,
                  QTextFrameFormat().setBorderStyle,
                  QTextTableCellFormat().setTopBorderStyle)

  def test_what_is_good(self) -> None:
    """The members with a name, and numbers of the program where Qt takes
    them."""
    self.assertEqual(QBrush(Qt.BrushStyle.Dense4Pattern).style(),
                     Qt.BrushStyle.Dense4Pattern)
    self.assertTrue(QPalette().color(QPalette.ColorRole.Text).isValid())
    self.assertEqual(QPageSize.key(QPageSize.PageSizeId.A4), 'A4')
    calendar = QCalendarWidget()
    calendar.setFirstDayOfWeek(Qt.DayOfWeek.Sunday)
    self.assertEqual(calendar.firstDayOfWeek(), Qt.DayOfWeek.Sunday)
    self.assertEqual(QEvent(QEvent.Type(1001)).type().value, 1001)

  def test_fonts_and_icons(self) -> None:
    """Writing systems and the icons of a theme."""
    self._refused(QFontDatabase.WritingSystem, QFontDatabase.families,
                  QFontComboBox().setWritingSystem,
                  lambda m: QRawFont.fromFont(QFont(), m))
    self._refused(QIcon.ThemeIcon, QIcon.fromTheme, QIcon.hasThemeIcon)

  def test_widgets(self) -> None:
    """A calendar, attributes, corners, a wizard and layouts."""
    calendar, widget, window = QCalendarWidget(), QWidget(), QMainWindow()
    self._refused(
        Qt.DayOfWeek, calendar.setFirstDayOfWeek, calendar.weekdayTextFormat,
        lambda m: calendar.setWeekdayTextFormat(m, QTextCharFormat()))
    self._refused(Qt.WidgetAttribute, widget.setAttribute,
                  widget.testAttribute)
    self._refused(
        Qt.Corner, window.corner,
        lambda m: window.setCorner(m, Qt.DockWidgetArea.LeftDockWidgetArea))
    wizard = QWizard()
    self._refused(QWizard.WizardPixmap, wizard.pixmap,
                  lambda m: wizard.setPixmap(m, QPixmap(3, 3)))
    self.assertIsNotNone(QVBoxLayout())

  def test_others(self) -> None:
    """Folders of Qt, headers, shaders, charts and rooms."""
    self._refused(QLibraryInfo.LibraryPath, QLibraryInfo.path)
    network = _part('QtNetwork')
    if network is not None:
      headers = network.QHttpHeaders()
      self._refused(
          network.QHttpHeaders.WellKnownHeader, headers.contains,
          headers.value, network.QHttpHeaders.wellKnownHeaderName,
          lambda m: headers.append(m, 'a'))
      self.assertTrue(headers.append(
          network.QHttpHeaders.WellKnownHeader.Accept, 'a'))
    render, charts = _part('Qt3DRender'), _part('QtCharts')
    if render is not None:
      program = render.QShaderProgram()
      self._refused(render.QShaderProgram.ShaderType, program.shaderCode,
                    lambda m: program.setShaderCode(m, b'a'))
    if charts is not None:
      self._refused(charts.QChart.ChartType,
                    lambda m: charts.QChart(m, None, Qt.WindowType.Widget))
    audio, pdf = _part('QtSpatialAudio'), _part('QtPdf')
    if audio is not None:
      engine = audio.QAudioEngine()
      room = audio.QAudioRoom(engine)
      self._refused(audio.QAudioRoom.Wall, room.wallMaterial)
    if pdf is not None:
      self._refused(pdf.QPdfPageRenderer.RenderMode,
                    pdf.QPdfPageRenderer().setRenderMode)


class TestPaintEngine(TestCase):
  """Each 'drawPolygon' of Qt calls the other."""

  def test_no_circle(self) -> None:
    """With none of the two written, and with one that raises, a painter of
    a device of the program ends."""
    QApplication.instance() or QApplication([])
    seen = []  # type: List[int]

    class Engine(QPaintEngine):
      """Writes no 'drawPolygon'."""

      def begin(self, device: Any) -> bool:
        """Begins."""
        return True

      def end(self) -> bool:
        """Ends."""
        return True

      def updateState(self, state: Any) -> None:
        """Takes any."""

      def drawPixmap(self, *args: Any) -> None:
        """Draws none."""

      def type(self) -> Any:
        """One of a program."""
        return QPaintEngine.Type.User

    class Good(Engine):
      """Writes it."""

      def drawPolygon(self, *args: Any) -> None:
        """Counts."""
        seen.append(len(args))

    class Raises(Engine):
      """Raises there."""

      def drawPolygon(self, *args: Any) -> None:
        """Raises."""
        raise KeyError('mine')

    class Page(QPaintDevice):
      """A device with one of these."""

      def __init__(self, engine: QPaintEngine) -> None:
        super().__init__()
        self.held = engine

      def paintEngine(self) -> QPaintEngine:
        """The engine."""
        return self.held

      def metric(self, which: Any) -> int:
        """100 dots each way, 96 to an inch."""
        return 100 if which.value in (1, 2) else 96

    mode = QPaintEngine.PolygonDrawMode.OddEvenMode
    corners = [QPointF(1, 1), QPointF(9, 9), QPointF(1, 9)]
    for kind in (Engine, Good, Raises):
      with self.subTest(kind.__name__):
        engine = kind()
        page, painter = Page(engine), QPainter()
        self.assertTrue(painter.begin(page))
        if kind is Raises:
          with self.assertRaises(KeyError):
            painter.drawPolygon(corners)
          with self.assertRaises(KeyError):
            engine.drawPolygon([QPoint(1, 1), QPoint(2, 2)], mode)
        else:
          painter.drawPolygon(corners)
          painter.drawRect(1, 1, 5, 5)
          engine.drawPolygon([QPoint(1, 1), QPoint(2, 2)], mode)
        painter.end()
    self.assertGreaterEqual(len(seen), 3)
