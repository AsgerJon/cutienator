"""RainWindow is the main window of RainWork: the plane in the middle,
the lines and the parameters at the left, the menus above and the
status bar below."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import Qt, QTimer
from cutienator.QtGui import QAction, QKeySequence
from cutienator.QtWidgets import QDockWidget, QFileDialog, QLabel
from cutienator.QtWidgets import QApplication, QInputDialog
from cutienator.QtWidgets import QMainWindow, QMessageBox
from cutienator.QtWidgets import QProgressDialog

from ..cute_kit import SaveQuestion

from ._emma import Emma
from ._emma_panel import EmmaPanel
from ._lines_panel import LinesPanel
from ._look_panel import LookPanel
from ._parameter_panel import ParameterPanel
from ._player import Player
from ._plot_canvas import PlotCanvas
from ._rain_file import RainFile
from ._rain_icon import RainIcon
from ._gpu import Gpu
from ._options_dialog import OptionsDialog
from ._plane_look import PlaneLook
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
  #  The milliseconds between two writings of the rate of frames.
  RATE_INTERVAL = 500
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
  <tr><td><code>y = x**2 - 1</code></td><td>a curve; also just
  <code>x**2 - 1</code></td></tr>
  <tr><td><code>x = sin(y)</code></td><td>a curve along y</td></tr>
  <tr><td><code>x**2 + y**2 = 4</code></td><td>a curve F(x, y) = 0
  </td></tr>
  <tr><td><code>y &lt; sin(x)</code></td><td>a region; also &lt;=, &gt;,
  &gt;=</td></tr>
  <tr><td><code>&sect; x**2 dx | x in [0, 2]</code></td><td>an area and
  its integral; &int; works too</td></tr>
  <tr><td><code>dy/dx = x - y</code></td><td>a direction field; click
  the plane for a solution curve</td></tr>
  <tr><td><code>(dy/dx)**2 = x</code></td><td>a direction field of
  several slopes; y' works too</td></tr>
  <tr><td><code>z = (s - 1)/(s + i)</code></td><td>a complex map,
  colored by z: hue is arg z, light is |z|</td></tr>
  <tr><td><code>z = z**2 + s</code></td><td>a fractal: z repeats the
  map; the Mandelbrot set</td></tr>
  </table>
  <p>Lines are Python: <code>**</code> is a power and <code>^</code> is
  XOR, of whole numbers. The menu <i>Syntax</i> switches to the syntax
  of mathematics, where <code>^</code> is a power. In both, write
  <code>2*x</code>, not <code>2x</code>; a single <code>=</code> is read
  as <code>==</code>.</p>
  <p>Constants: <code>pi</code>, <code>e</code>, <code>tau</code>,
  <code>i</code>. Functions: sin, cos, tan, sec, csc, cot, asin, acos,
  atan, atan2, sinh, cosh, tanh, exp, log (= ln), log2, log10, sqrt,
  cbrt, abs, sign, floor, ceil, round, min, max, hypot, re, im, conj,
  arg, and zeta, Riemann's zeta function.</p>
  <p>Any other name, as <code>a</code>, is a parameter: it gets a
  slider, and can play as an animation. A complex map or a fractal has
  options of its look, in the panel <i>Look</i> under the lines.</p>
  <p>One line of the field is one plot; a line starting with
  <code>#</code> is a comment. The dot beside a line shows its color:
  click it to show or hide the plot, right-click it for another
  color.</p>
  <p>The mouse: drag to move the plane, the wheel to zoom, drag with the
  right button for a rectangle to zoom to (Esc drops it), and click a
  direction field for a solution curve.</p>"""

  #  Fallback Variables

  #  Private Variables
  __window_sheet__ = None
  __window_canvas__ = None
  __lines_panel__ = None
  __look_panel__ = None
  __parameter_panel__ = None
  __window_player__ = None
  __pointer_label__ = None
  __play_action__ = None
  #  The entries of the menu 'Syntax', by the syntax they choose.
  __syntax_actions__ = None
  #  The dialog of the options of the plane, made once.
  __plane_dialog__ = None
  #  The entry turning the graphics card on and off.
  __card_action__ = None
  #  The label of the rate of frames, and the timer writing it anew.
  __rate_label__ = None
  __rate_timer__ = None
  __rate_action__ = None
  #  Emma, who compiles animations, and her panel.
  __window_emma__ = None
  __emma_panel__ = None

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
    if change == 'syntax':
      for syntax, action in self.__syntax_actions__.items():
        action.setChecked(syntax == sheet.getSyntax())
    emma = self.__window_emma__
    if emma is not None and emma.isPlaying() and change in (
        'rows', 'lines', 'values', 'place', 'look', 'syntax'):
      emma.stop()
      self._noteEmma()
      self._say('Emma stopped: the sheet changed; compile again')

  def _noteCurrent(self, entry: Optional[Entry]) -> None:
    """A line is being edited."""
    self.getCanvas().setCurrentEntry(entry)
    self.__look_panel__.setCurrentEntry(entry)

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
    lines = LinesPanel()
    look = LookPanel()
    look.setSheet(sheet)
    self.__look_panel__ = look
    lines.setSheet(sheet)
    lines.setCurrentAction(self._noteCurrent)
    parameters = ParameterPanel()
    parameters.setSheet(sheet)
    self.__lines_panel__, self.__parameter_panel__ = lines, parameters
    left = Qt.DockWidgetArea.LeftDockWidgetArea
    panel = EmmaPanel()
    panel.setSheet(sheet)
    self.__emma_panel__ = panel
    for title, widget in (('Lines', lines), ('Look', look),
                          ('Parameters', parameters),
                          ('Emma', panel)):
      self._addPanel(title, widget, left)
    pointer = QLabel()
    pointer.setMinimumWidth(260)
    self.statusBar().addPermanentWidget(pointer)
    self.__pointer_label__ = pointer
    rate = QLabel()
    rate.setMinimumWidth(130)
    rate.setToolTip('Frames the plane drew in the last second, and the '
                    'time the last one took')
    self.statusBar().addPermanentWidget(rate)
    self.__rate_label__ = rate
    timer = QTimer(self)
    timer.setInterval(self.RATE_INTERVAL)
    timer.timeout.connect(self._showFrameRate)
    timer.start()
    self.__rate_timer__ = timer
    canvas.setStatusAction(pointer.setText)
    emma = Emma(self)
    emma.setFrameAction(canvas.setShownFrame)
    self.__window_emma__ = emma
    panel.setSizeSource(lambda: (canvas.width(), canvas.height()))
    panel.setActions({'compile': self.compileAnimation,
                      'play': self.toggleEmma,
                      'mp4': lambda: self.exportAnimation('mp4'),
                      'gif': lambda: self.exportAnimation('gif'),
                      'drop': self.dropAnimation})
    for keys, action in (('Ctrl+E', self.compileAnimation),
                         ('Shift+Ctrl+E', self.toggleEmma)):
      shortcut = QAction(self)
      shortcut.setShortcut(QKeySequence(keys))
      shortcut.triggered.connect(lambda *_, run=action: run())
      self.addAction(shortcut)
    self._buildMenus()
    self.__window_player__ = Player(sheet, self)
    self._noteEmma()
    sheet.addListener(self._noteSheet)
    self._noteSheet('ranges')
    self._noteSheet('syntax')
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
    add(menu, '&Clear Solution Curves', None, sheet.clearSeeds)
    menu = bar.addMenu('&View')
    add(menu, 'Zoom &In', 'Ctrl++', lambda: canvas.zoomBy(1.5))
    add(menu, 'Zoom &Out', 'Ctrl+-', lambda: canvas.zoomBy(1 / 1.5))
    add(menu, '&Reset View', 'Ctrl+0', canvas.resetView)
    menu.addSeparator()
    add(menu, 'Plane &Options...', 'Shift+Ctrl+O', self.showPlaneOptions)
    menu.addSeparator()
    card = add(menu, 'Pictures on the &Graphics Card', None,
               self._noteCard)
    card.setCheckable(True)
    card.setChecked(Gpu.isEnabled())
    card.setEnabled(Gpu.isAvailable())
    card.setToolTip(Gpu.getName() if Gpu.isAvailable() else (
        'Needs torch, and a graphics card of CUDA'))
    self.__card_action__ = card
    rate = add(menu, 'Show &Frame Rate', None, self._noteRate)
    rate.setCheckable(True)
    rate.setChecked(True)
    self.__rate_action__ = rate
    menu = bar.addMenu('&Animate')
    self.__play_action__ = add(menu, '&Play All', 'Ctrl+P',
                               self.togglePlaying)
    add(menu, '&Stop All', None, lambda: sheet.setAllPlaying(False))
    menu = bar.addMenu('&Syntax')
    self.__syntax_actions__ = {}
    for syntax, text in (('python', '&Python: ** is a power, ^ is XOR'),
                         ('mathematics', '&Mathematics: ^ is a power')):
      action = add(menu, text, None, self._createSyntaxChooser(syntax))
      action.setCheckable(True)
      self.__syntax_actions__[syntax] = action
    menu = bar.addMenu('E&xamples')
    for category, titles in Samples.getCategories():
      submenu = menu.addMenu(category)
      for title in titles:
        add(submenu, title, None, self._createSampleOpener(title))
    menu = bar.addMenu('&Help')
    add(menu, '&Writing Lines', 'F1', self.showSyntax)
    add(menu, '&About RainWork', None, self.showAbout)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createSyntaxChooser(self, syntax: str) -> Callable[[], None]:
    """Gives the function choosing a syntax; the entries of the menu
    are checked as the sheet tells of it."""

    def choose() -> None:
      """Reads the lines in the syntax, and checks its entry."""
      self.getSheet().setSyntax(syntax)
      self._noteSheet('syntax')

    return choose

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

  def _noteRate(self) -> None:
    """The entry of the rate of frames was clicked: the rate shows,
    and is written anew, as it is checked now."""
    shown = self.__rate_action__.isChecked()
    self.__rate_label__.setVisible(shown)
    if shown:
      self.__rate_timer__.start()
      self._showFrameRate()
    else:
      self.__rate_timer__.stop()

  def _showFrameRate(self) -> None:
    """Writes the rate of frames of the canvas in the status bar: how
    many it drew in the last second and how long the last one took, or
    'at rest' where it drew none."""
    count, cost = self.getCanvas().getFrameRate()
    if not count:
      self.__rate_label__.setText('at rest')
      return
    self.__rate_label__.setText('%d fps   %.0f ms' % (count, cost * 1e3))

  def _noteCard(self) -> None:
    """The entry of the graphics card was clicked: fractals compute on
    the card, or with numpy, as it is checked now."""
    enabled = self.__card_action__.isChecked()
    Gpu.setEnabled(enabled)
    self._say('Complex maps and fractals compute %s' % (
        'on %s' % Gpu.getName() if enabled else 'with numpy'))

  def showPlaneOptions(self) -> None:
    """Shows the dialog of the look of the plane: its paper, title,
    grid, axes, numbers and legend; see 'PlaneLook'."""
    sheet = self.getSheet()
    if self.__plane_dialog__ is None:
      dialog = OptionsDialog(lambda: PlaneLook.OPTIONS, sheet.getLook,
                             sheet.setLookValue, self, sheet.clearLook)
      dialog.setWindowTitle('Plane Options')
      self.__plane_dialog__ = dialog
    self.__plane_dialog__.showOptions()
    self.__plane_dialog__.show()
    self.__plane_dialog__.raise_()

  def _noteEmma(self) -> None:
    """Emma compiled, dropped, began or stopped playing: her panel
    follows."""
    self.__emma_panel__.showState(self.__window_emma__)

  def _runWithProgress(self, title: str,
                       job: Callable[[Callable[[int, int], bool]], bool]
                       ) -> bool:
    """Runs a long job, showing its progress: how many steps are done of
    how many, the time gone and the time left, and a button cancelling
    it. Gives what the job gives: True where it ran whole."""
    dialog = QProgressDialog(title, 'Cancel', 0, 1, self)
    dialog.setWindowTitle(title)
    dialog.setWindowModality(Qt.WindowModality.WindowModal)
    dialog.setMinimumDuration(0)
    dialog.setMinimumWidth(420)
    began = time.perf_counter()

    def progress(done: int, total: int) -> bool:
      """Shows the steps done, and gives whether to go on."""
      gone = time.perf_counter() - began
      left = gone / done * (total - done) if done else 0.0
      dialog.setMaximum(total)
      dialog.setValue(done)
      dialog.setLabelText('%s\n%d of %d   %.0f s gone, about %.0f s left'
                          % (title, done, total, gone, left))
      QApplication.processEvents()
      return not dialog.wasCanceled()

    try:
      return job(progress)
    finally:
      dialog.close()

  def compileAnimation(self) -> None:
    """Compiles what the panel of Emma tells, showing the progress;
    then plays it."""
    sheet, canvas, emma = (self.getSheet(), self.getCanvas(),
                           self.__window_emma__)
    panel = self.__emma_panel__
    choice = panel.getChoice()
    if choice is None:
      self._say('Emma: %s' % panel.getProblem())
      return
    names, seconds, rate, size = choice
    emma.stop()
    sheet.setAllPlaying(False)
    done = self._runWithProgress(
        'Emma is compiling', lambda progress: emma.compile(
            canvas, sheet, names, seconds, rate, progress, size))
    self._noteEmma()
    if not done:
      self._say('Emma: compiling cancelled')
      return
    self._say(emma.describe())
    self.toggleEmma()

  def toggleEmma(self) -> None:
    """Plays what Emma compiled, or stops playing it. Where the sheet
    changed since it was compiled, it is not played: compile again."""
    emma, sheet = self.__window_emma__, self.getSheet()
    if emma.isPlaying():
      emma.stop()
    elif emma.isStale(sheet, *emma.getSize()):
      self._say('Emma: the sheet changed since compiling; compile again')
    else:
      sheet.setAllPlaying(False)
      emma.play()
      self._say(emma.describe())
    self._noteEmma()

  def dropAnimation(self) -> None:
    """Drops what Emma compiled."""
    self.__window_emma__.clear()
    self._noteEmma()
    self._say('Emma: frames dropped')

  def exportAnimation(self, kind: str) -> None:
    """Asks for a file, and writes what Emma compiled to it: 'mp4' as a
    video, 'gif' as a GIF that loops, at a size asked for."""
    emma = self.__window_emma__
    stem = os.path.splitext(self.getSheet().getTitle())[0]
    suffix = '.%s' % kind
    filters = {'mp4': 'MP4 video (*.mp4)', 'gif': 'GIF image (*.gif)'}
    path = QFileDialog.getSaveFileName(
        self, 'Export Animation', '%s%s' % (stem, suffix), filters[kind])
    if not path:
      return
    if not path.lower().endswith(suffix):
      path = '%s%s' % (path, suffix)
    if kind == 'gif':
      names = [name for name, _ in Emma.GIF_SCALES]
      chosen, ok = QInputDialog.getItem(self, 'Export GIF',
                                        'Size of the GIF', names, 2, False)
      if not ok:
        return
      scale = dict(Emma.GIF_SCALES)[chosen]
      job = lambda progress: emma.exportGif(path, scale, progress)
    else:
      job = lambda progress: emma.exportMp4(path, progress)
    try:
      done = self._runWithProgress('Emma is exporting', job)
    except (OSError, ImportError, ValueError) as error:
      QMessageBox.warning(self, 'Export Animation', str(error))
      return
    if done:
      self._say('Emma: exported %s' % path)
    else:
      self._say('Emma: export cancelled')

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
    self.__window_emma__.stop()
    event.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
