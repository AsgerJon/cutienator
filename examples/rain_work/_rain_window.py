"""RainWindow is the main window of RainWork: the plane in the middle,
the lines and the parameters at the left, the menus above and the
status bar below."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import Qt
from cutienator.QtGui import QKeySequence
from cutienator.QtWidgets import QDockWidget, QFileDialog, QLabel
from cutienator.QtWidgets import QMainWindow, QMessageBox

from ..cute_kit import SaveQuestion

from ._entry_panel import EntryPanel
from ._parameter_panel import ParameterPanel
from ._player import Player
from ._plot_canvas import PlotCanvas
from ._rain_file import RainFile
from ._rain_icon import RainIcon
from ._samples import Samples
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional, Union

  from cutienator.QtGui import QCloseEvent
  from cutienator.QtWidgets import QMenu, QWidget

  from ._entry import Entry

  Keys = Union[str, QKeySequence.StandardKey, None]


class RainWindow(QMainWindow):
  """
  The main window of RainWork. 'build' makes everything in it, once
  'setSheet' has given it the sheet it shows.

  The menus are Qt's own: each entry is a 'QAction' whose signal
  'triggered' is connected to a method of the window, the canvas or
  the sheet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  APP_NAME = 'RainWork'
  OPEN_FILTER = 'RainWork sheets (*.rain);;All files (*)'
  SAVE_FILTER = 'RainWork sheet (*.rain)'
  EXPORT_FILTER = 'PNG image (*.png)'
  ABOUT = """<h3>RainWork</h3>
  <p>The fourth example program of <b>cutienator</b>: a plotter of
  curves, regions, areas, direction fields and complex maps, written in
  Python on the cute classes of QtCore, QtGui and QtWidgets, with numpy
  for the numbers.</p>
  <p>In Danish, <i>regn</i> is both the rain and the reckoning.</p>"""
  SYNTAX = """<h3>Writing lines</h3>
  <table cellspacing="6">
  <tr><td><code>y = x^2 - 1</code></td><td>a curve; also just
  <code>x^2 - 1</code></td></tr>
  <tr><td><code>x = sin(y)</code></td><td>a curve along y</td></tr>
  <tr><td><code>x^2 + y^2 = 4</code></td><td>a curve F(x, y) = 0
  </td></tr>
  <tr><td><code>y &lt; sin(x)</code></td><td>a region; also &lt;=, &gt;,
  &gt;=</td></tr>
  <tr><td><code>&sect; x^2 dx | x in [0, 2]</code></td><td>an area and
  its integral; &int; works too</td></tr>
  <tr><td><code>dy/dx = x - y</code></td><td>a direction field; click
  the plane for a solution curve</td></tr>
  <tr><td><code>(dy/dx)^2 = x</code></td><td>a direction field of
  several slopes; y' works too</td></tr>
  <tr><td><code>z = (s - 1)/(s + i)</code></td><td>a complex map,
  colored by z: hue is arg z, light is |z|</td></tr>
  </table>
  <p>Write <code>2*x</code>, not <code>2x</code>. <code>^</code> is a
  power. Constants: <code>pi</code>, <code>e</code>, <code>tau</code>,
  <code>i</code>. Functions: sin, cos, tan, sec, csc, cot, asin, acos,
  atan, atan2, sinh, cosh, tanh, exp, log (= ln), log2, log10, sqrt,
  cbrt, abs, sign, floor, ceil, round, min, max, hypot, re, im, conj,
  arg.</p>
  <p>Any other name, as <code>a</code>, is a parameter: it gets a
  slider, and can play as an animation.</p>"""

  #  Fallback Variables

  #  Private Variables
  __window_sheet__ = None
  __window_canvas__ = None
  __entry_panel__ = None
  __parameter_panel__ = None
  __window_player__ = None
  __pointer_label__ = None
  __play_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSheet(self) -> Sheet:
    """
    Gives the sheet the window shows.

    Raises
    ------

    MissingVariable
      'setSheet' has not been called.
    """
    if self.__window_sheet__ is None:
      raise MissingVariable(self, '__window_sheet__', Sheet)
    return self.__window_sheet__

  def getCanvas(self) -> PlotCanvas:
    """
    Gives the canvas in the middle of the window.

    Raises
    ------

    MissingVariable
      'build' has not been called.
    """
    if self.__window_canvas__ is None:
      raise MissingVariable(self, '__window_canvas__', PlotCanvas)
    return self.__window_canvas__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSheet(self, sheet: Sheet) -> None:
    """
    Sets the sheet the window shows.

    Raises
    ------

    TypeException
      It is not a 'Sheet'.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    self.__window_sheet__ = sheet

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The sheet changed: the title, and the entry playing or pausing
    all, follow it."""
    sheet = self.getSheet()
    self.setWindowTitle('%s%s - %s' % (
        '*' if sheet.isModified() else '', sheet.getTitle(),
        self.APP_NAME))
    if change == 'ranges':
      playing = sheet.isPlaying()
      self.__play_action__.setText('&Pause All' if playing else (
          '&Play All'))

  def _noteCurrent(self, entry: Optional[Entry]) -> None:
    """A line is being edited."""
    self.getCanvas().setCurrentEntry(entry)

  def _say(self, text: str) -> None:
    """Says something in the status bar for a few seconds."""
    self.statusBar().showMessage(text, 4000)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def build(self) -> None:
    """Makes the canvas, the panels, the menus, the status bar and the
    player, from the sheet set."""
    sheet = self.getSheet()
    self.setWindowIcon(RainIcon.createAppIcon())
    canvas = PlotCanvas(self)
    canvas.setSheet(sheet)
    self.__window_canvas__ = canvas
    self.setCentralWidget(canvas)
    lines = EntryPanel()
    lines.setSheet(sheet)
    lines.setCurrentAction(self._noteCurrent)
    parameters = ParameterPanel()
    parameters.setSheet(sheet)
    self.__entry_panel__, self.__parameter_panel__ = lines, parameters
    left = Qt.DockWidgetArea.LeftDockWidgetArea
    for title, widget in (('Lines', lines), ('Parameters', parameters)):
      self._addPanel(title, widget, left)
    pointer = QLabel()
    pointer.setMinimumWidth(260)
    self.statusBar().addPermanentWidget(pointer)
    self.__pointer_label__ = pointer
    canvas.setStatusAction(pointer.setText)
    self._buildMenus()
    self.__window_player__ = Player(sheet, self)
    sheet.addListener(self._noteSheet)
    self._noteSheet('ranges')
    self.resize(1440, 880)

  def _addPanel(self, title: str, widget: QWidget,
                area: Qt.DockWidgetArea) -> None:
    """Puts a widget in a panel of a title at a side of the window."""
    dock = QDockWidget(title, self)
    Feature = QDockWidget.DockWidgetFeature
    dock.setFeatures(Feature.DockWidgetMovable | Feature.DockWidgetFloatable)
    dock.setWidget(widget)
    dock.setMinimumWidth(430)
    self.addDockWidget(area, dock)

  def _addCommand(self, menu: QMenu, text: str, keys: Keys,
                  action: Callable[[], Any]) -> Any:
    """Puts an entry in a menu: its text, its keys, or None, and the
    function its signal 'triggered' runs."""
    command = menu.addAction(text)
    if keys is not None:
      command.setShortcut(QKeySequence(keys))
    command.triggered.connect(lambda *_: action())
    return command

  def _buildMenus(self) -> None:
    """Makes the menus and their entries."""
    sheet, canvas = self.getSheet(), self.getCanvas()
    Standard = QKeySequence.StandardKey
    add = self._addCommand
    bar = self.menuBar()
    menu = bar.addMenu('&File')
    add(menu, '&New', Standard.New, self.newSheet)
    add(menu, '&Open...', Standard.Open, self.openSheet)
    add(menu, '&Save', Standard.Save, self.saveSheet)
    add(menu, 'Save &As...', 'Shift+Ctrl+S', self.saveSheetAs)
    add(menu, '&Export Image...', 'Shift+Ctrl+E', self.exportImage)
    menu.addSeparator()
    add(menu, '&Quit', 'Ctrl+Q', self.close)
    menu = bar.addMenu('&Edit')
    add(menu, '&Add Line', 'Ctrl+L', lambda: sheet.addEntry())
    add(menu, '&Clear Solution Curves', None, sheet.clearSeeds)
    menu = bar.addMenu('&View')
    add(menu, 'Zoom &In', 'Ctrl++', lambda: canvas.zoomBy(1.5))
    add(menu, 'Zoom &Out', 'Ctrl+-', lambda: canvas.zoomBy(1 / 1.5))
    add(menu, '&Reset View', 'Ctrl+0', canvas.resetView)
    menu = bar.addMenu('&Animate')
    self.__play_action__ = add(menu, '&Play All', 'Ctrl+P',
                               self.togglePlaying)
    add(menu, '&Stop All', None, lambda: sheet.setAllPlaying(False))
    menu = bar.addMenu('E&xamples')
    for title in Samples.getTitles():
      add(menu, title, None, self._createSampleOpener(title))
    menu = bar.addMenu('&Help')
    add(menu, '&Writing Lines', 'F1', self.showSyntax)
    add(menu, '&About RainWork', None, self.showAbout)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createSampleOpener(self, title: str) -> Callable[[], None]:
    """Gives the function opening a sample."""
    return lambda: self.openSample(title)

  def _askToLose(self, doing: str, saveText: str, dropText: str) -> bool:
    """Gives whether to go on with something that leaves the sheet,
    asking first where it has changes not saved."""
    sheet = self.getSheet()
    if not sheet.isModified():
      return True
    answer = SaveQuestion.ask(
        self, doing, 'The sheet "%s" has changes that are not saved.'
        % sheet.getTitle(), saveText, dropText)
    if answer == SaveQuestion.SAVE:
      self.saveSheet()
      return not sheet.isModified()
    return answer == SaveQuestion.DROP

  def newSheet(self) -> None:
    """Shows an empty sheet."""
    if self._askToLose('New Sheet', 'Save', "Don't Save"):
      self.getSheet().clear()

  def openSample(self, title: str) -> None:
    """Shows a sample of the menu 'Examples', as a sheet of no file."""
    if self._askToLose('Open Example', 'Save', "Don't Save"):
      self.getSheet().load(Samples.getData(title), None)
      self._say('Example: %s' % title)

  def openSheet(self) -> None:
    """Asks for a file of RainWork, and shows it."""
    if not self._askToLose('Open Sheet', 'Save', "Don't Save"):
      return
    path = QFileDialog.getOpenFileName(self, 'Open Sheet', '',
                                       self.OPEN_FILTER)
    if path:
      self.openPath(path)

  def openPath(self, path: str) -> None:
    """Shows the sheet of a file, or says why it cannot."""
    try:
      RainFile.read(self.getSheet(), path)
    except (OSError, ValueError) as error:
      QMessageBox.warning(self, 'Open Sheet', str(error))
      return
    self._say('Opened %s' % path)

  def saveSheet(self) -> None:
    """Saves the sheet to its file, or asks for one when it has none."""
    path = self.getSheet().getFilePath()
    if path is None:
      self.saveSheetAs()
    else:
      self._saveTo(path)

  def saveSheetAs(self) -> None:
    """Asks for a file, and saves the sheet to it; the name gets
    '.rain' at its end where it lacks it."""
    sheet = self.getSheet()
    start = sheet.getFilePath() or sheet.getTitle()
    path = QFileDialog.getSaveFileName(self, 'Save Sheet', start,
                                       self.SAVE_FILTER)
    if not path:
      return
    if not path.lower().endswith(RainFile.SUFFIX):
      path = '%s%s' % (path, RainFile.SUFFIX)
    self._saveTo(path)

  def _saveTo(self, path: str) -> None:
    """Saves the sheet to a file, and says so, or why it could not."""
    try:
      RainFile.write(self.getSheet(), path)
    except OSError as error:
      QMessageBox.warning(self, 'Save Sheet', str(error))
      return
    self._noteSheet('lines')
    self._say('Saved %s' % path)

  def exportImage(self) -> None:
    """Asks for a file, and writes the plane to it as a PNG image, as
    large as the canvas, drawn fine."""
    stem = os.path.splitext(self.getSheet().getTitle())[0]
    path = QFileDialog.getSaveFileName(self, 'Export Image',
                                       '%s.png' % stem,
                                       self.EXPORT_FILTER)
    if not path:
      return
    if not path.lower().endswith('.png'):
      path = '%s.png' % path
    canvas = self.getCanvas()
    image = canvas.createImage(canvas.width(), canvas.height())
    if not image.save(path):
      QMessageBox.warning(self, 'Export Image',
                          'Cannot write the image to %s.' % path)
      return
    self._say('Exported %s' % path)

  def togglePlaying(self) -> None:
    """Pauses every parameter where one plays, or plays them all."""
    sheet = self.getSheet()
    sheet.setAllPlaying(not sheet.isPlaying())

  def showSyntax(self) -> None:
    """Shows how lines are written."""
    QMessageBox.about(self, 'Writing Lines', self.SYNTAX)

  def showAbout(self) -> None:
    """Says what RainWork is."""
    QMessageBox.about(self, 'About %s' % self.APP_NAME, self.ABOUT)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def closeEvent(self, event: QCloseEvent) -> None:
    """Asks before closing a sheet with changes not saved."""
    if not self._askToLose('Quit %s' % self.APP_NAME, 'Save and Exit',
                           'Exit Without Saving'):
      event.ignore()
      return
    self.getSheet().setAllPlaying(False)
    event.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
