"""PaintWindow is the main window of Cute Paint: the canvas in the middle,
the toolbox and the tool options at the left, the layers at the right,
the menus above and the status bar below."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import Qt
from cutienator.QtGui import QColor, QKeySequence, QTransform
from cutienator.QtWidgets import QDockWidget, QFileDialog, QInputDialog
from cutienator.QtWidgets import QLabel, QMainWindow
from cutienator.QtWidgets import QMessageBox, QVBoxLayout, QWidget

from ..cute_kit import Command, Menu, SaveQuestion

from ._canvas import Canvas
from ._document import Document
from ._filters import Filters
from ._icons import Icons
from ._layers_panel import LayersPanel
from ._paint_file import PaintFile
from ._size_dialog import SizeDialog
from ._tool_options import ToolOptions
from ._tool_settings import ToolSettings
from ._toolbox import Toolbox

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional, Union

  from cutienator.QtCore import QPointF
  from cutienator.QtGui import QCloseEvent, QImage

  Keys = Union[str, QKeySequence.StandardKey, None]


class PaintWindow(QMainWindow):
  """
  The main window of Cute Paint. 'build' makes everything in it, once
  'setDocument' and 'setSettings' have given it what it shows.

  Every menu is a 'Menu', and every entry of it a 'Command' running a
  method of this window or of the document; the keys of each entry are
  shown in its menu, and work anywhere in the window. The tools have
  their own menu, so their keys work the same way.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  APP_NAME = 'Cute Paint'
  #  The size of a new picture, unless the user picks another.
  NEW_SIZE = (800, 600)
  #  What a new picture may be filled with, as 'SizeDialog' offers it.
  FILLS = ('White', 'Background color', 'Foreground color', 'Transparent')
  #  The kinds of files offered when opening and saving.
  OPEN_FILTER = (
      'Pictures and images (*.cutepaint *.png *.jpg *.jpeg *.bmp *.gif '
      '*.webp *.ppm);;Cute Paint pictures (*.cutepaint);;Images (*.png '
      '*.jpg *.jpeg *.bmp *.gif *.webp *.ppm);;All files (*)')
  SAVE_FILTER = 'Cute Paint picture (*.cutepaint)'
  EXPORT_FILTER = 'PNG image (*.png);;JPEG image (*.jpg *.jpeg)'
  ABOUT = """<h3>Cute Paint</h3>
  <p>The example program of <b>cutienator</b>: a small painting program
  written in Python on the cute classes of QtCore, QtGui and QtWidgets,
  which call Qt through rituals.</p>
  <p>Layers, ten tools, filters, and undo. cutienator has no signals
  yet, so everything you do reaches Python through functions Qt calls
  itself, written anew in Python: <i>paintEvent</i>,
  <i>mousePressEvent</i>, <i>QAction.event</i> and their kind.</p>"""

  #  Fallback Variables

  #  Private Variables
  __window_document__ = None
  __window_settings__ = None
  __window_canvas__ = None
  #  The widgets and the menus of the window, kept by Python for as long
  #  as the window lives, so Qt can call what they write anew.
  __pointer_label__ = None
  __size_label__ = None
  __zoom_label__ = None
  __undo_command__ = None
  __redo_command__ = None
  #  The tool the status bar last named.
  __named_tool__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDocument(self) -> Document:
    """
    Gives the document the window shows.

    Raises
    ------

    MissingVariable
      'setDocument' has not been called.
    """
    if self.__window_document__ is None:
      raise MissingVariable(self, '__window_document__', Document)
    return self.__window_document__

  def getSettings(self) -> ToolSettings:
    """
    Gives the settings of the tools.

    Raises
    ------

    MissingVariable
      'setSettings' has not been called.
    """
    if self.__window_settings__ is None:
      raise MissingVariable(self, '__window_settings__', ToolSettings)
    return self.__window_settings__

  def getCanvas(self) -> Canvas:
    """
    Gives the canvas in the middle of the window.

    Raises
    ------

    MissingVariable
      'build' has not been called.
    """
    if self.__window_canvas__ is None:
      raise MissingVariable(self, '__window_canvas__', Canvas)
    return self.__window_canvas__


  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDocument(self, document: Document) -> None:
    """
    Sets the document the window shows.

    Raises
    ------

    TypeException
      It is not a 'Document'.
    """
    if not isinstance(document, Document):
      raise TypeException('document', document, Document)
    self.__window_document__ = document

  def setSettings(self, settings: ToolSettings) -> None:
    """
    Sets the settings of the tools.

    Raises
    ------

    TypeException
      They are not 'ToolSettings'.
    """
    if not isinstance(settings, ToolSettings):
      raise TypeException('settings', settings, ToolSettings)
    self.__window_settings__ = settings

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteLayers(self) -> None:
    """The picture changed: the title, the size in the status bar, and
    the names of undo and redo follow it."""
    document = self.getDocument()
    count = len(document.getLayers())
    title = '%s%s (%d x %d, %d layer%s) - %s' % (
        '*' if document.isModified() else '', document.getTitle(),
        document.getWidth(), document.getHeight(), count,
        '' if count == 1 else 's', self.APP_NAME)
    self.setWindowTitle(title)
    self.__size_label__.setText(
        '%d x %d px' % (document.getWidth(), document.getHeight()))
    history = document.getHistory()
    for command, verb, name in (
        (self.__undo_command__, 'Undo', history.getUndoName()),
        (self.__redo_command__, 'Redo', history.getRedoName())):
      command.setText('%s %s' % (verb, name) if name else verb)
      command.setEnabled(name is not None)

  def _noteSettings(self) -> None:
    """The settings changed: when the tool is another, the status bar
    says how it is used."""
    tool = self.getSettings().getTool()
    if tool is not self.__named_tool__:
      self.__named_tool__ = tool
      self.statusBar().showMessage(
          '%s: %s' % (tool.getName(), tool.getHint()))

  def _noteStatus(self, point: Optional[QPointF], zoom: float) -> None:
    """The mouse moved on the canvas, or the zoom changed: the status
    bar shows the pixel under the mouse, and the zoom."""
    if point is None:
      self.__pointer_label__.setText('')
    else:
      self.__pointer_label__.setText('%d, %d' % (
          math.floor(point.x()), math.floor(point.y())))
    self.__zoom_label__.setText('%g%%' % round(zoom * 100.0, 1))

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
    """Makes the canvas, the panels, the menus and the status bar, from
    the document and the settings set."""
    document, settings = self.getDocument(), self.getSettings()
    self.setWindowIcon(Icons.createAppIcon())
    canvas = Canvas(self)
    canvas.setDocument(document)
    canvas.setSettings(settings)
    canvas.setStatusAction(self._noteStatus)
    self.__window_canvas__ = canvas
    self.setCentralWidget(canvas)
    toolbox = Toolbox()
    toolbox.setSettings(settings)
    holder = QWidget()
    holding = QVBoxLayout(holder)
    holding.setContentsMargins(4, 4, 4, 4)
    holding.addWidget(toolbox)
    holder.setFixedHeight(toolbox.sizeHint().height() + 8)
    options = ToolOptions()
    options.setSettings(settings)
    layers = LayersPanel()
    layers.setDocument(document)
    left, right = (Qt.DockWidgetArea.LeftDockWidgetArea,
                   Qt.DockWidgetArea.RightDockWidgetArea)
    for title, widget, area in (('Toolbox', holder, left),
                                ('Tool Options', options, left),
                                ('Layers', layers, right)):
      self._addPanel(title, widget, area)
    self._buildStatusBar()
    self._buildMenus()
    document.addLayerListener(self._noteLayers)
    settings.addListener(self._noteSettings)
    self._noteLayers()
    self._noteSettings()
    self.resize(1280, 820)

  def _addPanel(self, title: str, widget: QWidget,
                area: Qt.DockWidgetArea) -> None:
    """Puts a widget in a panel of a title at a side of the window. The
    panels can be moved and floated, not closed."""
    dock = QDockWidget(title, self)
    Feature = QDockWidget.DockWidgetFeature
    dock.setFeatures(Feature.DockWidgetMovable | Feature.DockWidgetFloatable)
    dock.setWidget(widget)
    self.addDockWidget(area, dock)

  def _buildStatusBar(self) -> None:
    """Puts the labels of the pointer, the size and the zoom in the
    status bar."""
    labels = []
    for width in (90, 110, 60):
      label = QLabel()
      label.setMinimumWidth(width)
      label.setAlignment(Qt.AlignmentFlag.AlignRight
                         | Qt.AlignmentFlag.AlignVCenter)
      self.statusBar().addPermanentWidget(label)
      labels.append(label)
    self.__pointer_label__, self.__size_label__, self.__zoom_label__ = labels

  def _addMenu(self, title: str) -> Menu:
    """Puts a menu of a title on the menu bar."""
    menu = Menu(title, self)
    self.menuBar().addMenu(menu)
    return menu

  def _addCommand(self, menu: Menu, text: str, keys: Keys,
                  action: Callable[[], Any]) -> Command:
    """Puts a command in a menu: its text, its keys, or None, and the
    function it runs."""
    command = Command(text, self)
    if keys is not None:
      command.setShortcut(QKeySequence(keys))
    command.setAction(action)
    menu.addAction(command)
    return command

  def _buildMenus(self) -> None:
    """Makes the menus and their commands."""
    document, settings = self.getDocument(), self.getSettings()
    canvas = self.getCanvas()
    Standard = QKeySequence.StandardKey
    add = self._addCommand
    menu = self._addMenu('&File')
    add(menu, '&New...', Standard.New, self.newPicture)
    add(menu, '&Open...', Standard.Open, self.openPicture)
    add(menu, '&Save', Standard.Save, self.savePicture)
    add(menu, 'Save &As...', 'Shift+Ctrl+S', self.savePictureAs)
    add(menu, '&Export As...', 'Shift+Ctrl+E', self.exportPicture)
    menu.addSeparator()
    add(menu, '&Quit', 'Ctrl+Q', self.close)
    menu = self._addMenu('&Edit')
    self.__undo_command__ = add(menu, '&Undo', Standard.Undo, self.undo)
    self.__redo_command__ = add(menu, '&Redo', Standard.Redo, self.redo)
    menu.addSeparator()
    add(menu, 'Fill with &Foreground Color', 'Ctrl+,',
        lambda: document.fillCurrent('Fill with Foreground',
                                     settings.getForeground()))
    add(menu, 'Fill with &Background Color', 'Ctrl+.',
        lambda: document.fillCurrent('Fill with Background',
                                     settings.getBackground()))
    add(menu, '&Clear', 'Delete',
        lambda: document.fillCurrent('Clear', None))
    menu = self._addMenu('&Image')
    for text, job in (
        ('Flip &Horizontally', lambda image: image.mirrored(True, False)),
        ('Flip &Vertically', lambda image: image.mirrored(False, True)),
        ('Rotate 90\u00b0 &Clockwise', self._turnRight),
        ('Rotate 90\u00b0 C&ounter-Clockwise', self._turnLeft),
        ('Rotate &180\u00b0', lambda image: image.mirrored(True, True))):
      add(menu, text, None, self._createImageJob(text, job))
    menu.addSeparator()
    add(menu, '&Scale Image...', None, self.scalePicture)
    add(menu, 'F&latten Image', None, document.flattenLayers)
    menu = self._addMenu('&Layer')
    add(menu, '&New Layer', 'Shift+Ctrl+N', lambda: document.addLayer())
    add(menu, '&Duplicate Layer', 'Shift+Ctrl+D', document.duplicateLayer)
    add(menu, 'D&elete Layer', None, self.removeLayer)
    menu.addSeparator()
    add(menu, '&Raise Layer', None, lambda: document.moveLayer(1))
    add(menu, '&Lower Layer', None, lambda: document.moveLayer(-1))
    add(menu, '&Merge Down', None, self.mergeDown)
    menu.addSeparator()
    add(menu, 'Rena&me Layer...', 'F2', self.renameLayer)
    menu = self._addMenu('Filte&rs')
    for text, job in (('&Invert Colors', Filters.invert),
                      ('&Desaturate', Filters.desaturate),
                      ('&Sepia', Filters.sepia)):
      add(menu, text, None, self._createFilter(text, job))
    menu.addSeparator()
    add(menu, '&Blur...', None, self.blurLayer)
    add(menu, '&Pixelize...', None, self.pixelizeLayer)
    menu.addSeparator()
    add(menu, 'Drop S&hadow', None,
        self._createFilter('Drop S&hadow', Filters.dropShadow))
    menu = self._addMenu('&View')
    add(menu, 'Zoom &In', '+', canvas.zoomIn)
    add(menu, 'Zoom &Out', '-', canvas.zoomOut)
    add(menu, '&Actual Size', '1', canvas.zoomToActual)
    add(menu, '&Fit in Window', 'Shift+Ctrl+J', canvas.fitToWindow)
    menu = self._addMenu('&Tools')
    for tool in settings.getTools():
      add(menu, tool.getName(), tool.getKey(), self._createChooser(tool))
    menu.addSeparator()
    add(menu, '&Swap Colors', 'X', settings.swapColors)
    add(menu, '&Default Colors', 'D', settings.resetColors)
    add(menu, 'S&maller Brush', '[',
        lambda: settings.setSize(settings.getSize() / 1.25))
    add(menu, '&Larger Brush', ']',
        lambda: settings.setSize(settings.getSize() * 1.25))
    menu = self._addMenu('&Help')
    add(menu, '&About Cute Paint', None, self.showAbout)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _turnRight(image: QImage) -> QImage:
    """Gives an image turned a quarter clockwise."""
    return image.transformed(QTransform(0.0, 1.0, -1.0, 0.0, 0.0, 0.0))

  @staticmethod
  def _turnLeft(image: QImage) -> QImage:
    """Gives an image turned a quarter counter-clockwise."""
    return image.transformed(QTransform(0.0, -1.0, 1.0, 0.0, 0.0, 0.0))

  @staticmethod
  def _findName(text: str) -> str:
    """Gives the text of an entry as the history names it: without the
    marks of its letter key and its dots."""
    return text.replace('&', '').replace('...', '')

  def _createImageJob(self, text: str,
                      job: Callable[[QImage], QImage]) -> Callable[[], None]:
    """Gives the function an entry of the menu 'Image' runs: the job on
    every layer."""
    name = self._findName(text)
    return lambda: self.getDocument().applyToAll(name, job)

  def _createFilter(self, text: str,
                    job: Callable[[QImage], QImage]) -> Callable[[], None]:
    """Gives the function an entry of the menu 'Filters' runs: the job
    on the current layer."""
    name = self._findName(text)
    return lambda: self.getDocument().applyToCurrent(name, job)

  def _createChooser(self, tool: Any) -> Callable[[], None]:
    """Gives the function that chooses a tool."""
    return lambda: self.getSettings().setTool(tool)

  def _askToLose(self, doing: str, saveText: str, dropText: str) -> bool:
    """Gives whether to go on with something that leaves the picture,
    asking first where it has changes not saved: saving them first,
    going on without, or cancelling."""
    document = self.getDocument()
    if not document.isModified():
      return True
    answer = SaveQuestion.ask(
        self, doing, 'The picture "%s" has changes that are not saved.'
        % document.getTitle(), saveText, dropText)
    if answer == SaveQuestion.SAVE:
      self.savePicture()
      return not document.isModified()
    return answer == SaveQuestion.DROP

  def newPicture(self) -> None:
    """Asks for the size and the fill of a new picture, and shows it."""
    if not self._askToLose('New Image', 'Save', "Don't Save"):
      return
    width, height = self.NEW_SIZE
    chosen = SizeDialog.askSize(self, 'New Image', width, height,
                                self.FILLS)
    if chosen is None:
      return
    width, height, fill = chosen
    settings = self.getSettings()
    colors = (QColor(255, 255, 255), settings.getBackground(),
              settings.getForeground(), None)
    self.getDocument().reset(width, height, colors[fill])

  def openPicture(self) -> None:
    """Asks for an image file, and shows it."""
    if not self._askToLose('Open Image', 'Save', "Don't Save"):
      return
    path = QFileDialog.getOpenFileName(self, 'Open Image', '',
                                       self.OPEN_FILTER)
    if not path:
      return
    try:
      self.getDocument().openFile(path)
    except (OSError, ValueError) as error:
      QMessageBox.warning(self, 'Open Image', str(error))

  def savePicture(self) -> None:
    """Saves the picture to its file, or asks for one when it has
    none."""
    path = self.getDocument().getFilePath()
    if path is None:
      self.savePictureAs()
    else:
      self._saveTo(path)

  def savePictureAs(self) -> None:
    """Asks for a file, and saves the picture to it as a file of Cute
    Paint, every layer as it is; the name gets '.cutepaint' at its end
    where it lacks it."""
    document = self.getDocument()
    stem = os.path.splitext(document.getTitle())[0]
    start = document.getFilePath() or '%s%s' % (stem, PaintFile.SUFFIX)
    path = QFileDialog.getSaveFileName(self, 'Save Picture', start,
                                       self.SAVE_FILTER)
    if not path:
      return
    if not path.lower().endswith(PaintFile.SUFFIX):
      path = '%s%s' % (path, PaintFile.SUFFIX)
    self._saveTo(path)

  def _saveTo(self, path: str) -> None:
    """Saves the picture to a file, and says so, or why it could not."""
    try:
      self.getDocument().saveFile(path)
    except OSError as error:
      QMessageBox.warning(self, 'Save Picture', str(error))
      return
    self._say('Saved %s' % path)

  def exportPicture(self) -> None:
    """Asks for an image file, and writes the picture to it, its visible
    layers drawn into one, as a PNG file unless its name ends
    otherwise."""
    stem = os.path.splitext(self.getDocument().getTitle())[0]
    path = QFileDialog.getSaveFileName(self, 'Export Image', '%s.png' % stem,
                                       self.EXPORT_FILTER)
    if not path:
      return
    if not os.path.splitext(path)[1]:
      path = '%s.png' % path
    try:
      self.getDocument().exportFile(path)
    except OSError as error:
      QMessageBox.warning(self, 'Export Image', str(error))
      return
    self._say('Exported %s' % path)

  def scalePicture(self) -> None:
    """Asks for a new size, and scales every layer to it."""
    document = self.getDocument()
    chosen = SizeDialog.askSize(self, 'Scale Image', document.getWidth(),
                                document.getHeight())
    if chosen is None:
      return
    width, height, _ = chosen
    document.applyToAll('Scale Image', lambda image: image.scaled(
        width, height, Qt.AspectRatioMode.IgnoreAspectRatio,
        Qt.TransformationMode.SmoothTransformation))

  def undo(self) -> None:
    """Undoes the latest step, and says which."""
    name = self.getDocument().undo()
    self._say('Undid %s' % name if name else 'Nothing to undo')

  def redo(self) -> None:
    """Redoes the step undone last, and says which."""
    name = self.getDocument().redo()
    self._say('Redid %s' % name if name else 'Nothing to redo')

  def removeLayer(self) -> None:
    """Deletes the current layer, unless it is the only one."""
    if not self.getDocument().removeLayer():
      self._say('The only layer cannot be deleted')

  def mergeDown(self) -> None:
    """Merges the current layer into the one below it."""
    if not self.getDocument().mergeDown():
      self._say('The bottom layer has nothing to merge into')

  def renameLayer(self) -> None:
    """Asks for a new name of the current layer, with Qt's
    'QInputDialog.getText'."""
    document = self.getDocument()
    name, ok = QInputDialog.getText(
        self, 'Rename Layer', 'Name',
        text=document.getCurrentLayer().getName())
    if ok and name.strip():
      document.renameLayer(name.strip())

  def blurLayer(self) -> None:
    """Asks for the radius of the blur, with Qt's
    'QInputDialog.getInt', and blurs the current layer."""
    radius, ok = QInputDialog.getInt(
        self, 'Blur', 'Radius, in pixels', 3, 1, 8)
    if ok:
      self.getDocument().applyToCurrent(
          'Blur', lambda image: Filters.blur(image, radius))

  def pixelizeLayer(self) -> None:
    """Asks for the side of the squares, with Qt's
    'QInputDialog.getInt', and pixelizes the current layer."""
    side, ok = QInputDialog.getInt(
        self, 'Pixelize', 'Side of a square, in pixels', 10, 2, 200)
    if ok:
      self.getDocument().applyToCurrent(
          'Pixelize', lambda image: Filters.pixelize(image, side))

  def showAbout(self) -> None:
    """Says what Cute Paint is."""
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
    """Asks before closing a picture with changes not saved: save and
    exit, exit without saving, or cancel."""
    if not self._askToLose('Quit %s' % self.APP_NAME, 'Save and Exit',
                           'Exit Without Saving'):
      event.ignore()
      return
    event.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
