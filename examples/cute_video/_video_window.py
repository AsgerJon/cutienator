"""VideoWindow is the main window of Cute Video: the preview and the
timeline in the middle, the media at the left, the clip chosen at the
right, the menus above and the status bar below."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import Qt
from cutienator.QtGui import QKeySequence
from cutienator.QtWidgets import QDockWidget, QFileDialog, QFrame
from cutienator.QtWidgets import QMainWindow, QMessageBox, QProgressDialog
from cutienator.QtWidgets import QScrollArea, QSplitter, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import Command, IconStrip, Menu, SaveQuestion
from ._clip_panel import ClipPanel
from ._export_dialog import ExportDialog
from ._exporter import Exporter
from ._media_bin import MediaBin
from ._media_probe import MediaProbe
from ._preview import Preview
from ._project import Project
from ._project_file import ProjectFile
from ._timeline import Timeline
from ._transport import Transport
from ._transport_bar import TransportBar
from ._video_icons import VideoIcons

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Union

  from cutienator.QtGui import QCloseEvent, QDragEnterEvent, QDropEvent

  from ._media_item import MediaItem

  Keys = Union[str, QKeySequence.StandardKey, None]


class VideoWindow(QMainWindow):
  """
  The main window of Cute Video. 'build' makes everything in it, once
  'setProject' has given it the project to edit.

  Every menu is a 'Menu', and every entry of it a 'Command' running a
  method of this window, of the project or of the transport; the keys
  of each entry are shown in its menu and work anywhere in the window.
  See 'cute_kit' for how they reach Python without signals.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  APP_NAME = 'Cute Video'
  PROJECT_FILTER = 'Cute Video projects (*.cutevideo)'
  MEDIA_FILTER = ('Media (*.mp4 *.mov *.mkv *.webm *.avi *.png *.jpg '
                  '*.jpeg *.bmp *.gif *.webp);;All files (*)')
  ABOUT = """<h3>Cute Video</h3>
  <p>The second example program of <b>cutienator</b>: a small video
  editor written in Python on the cute classes of QtCore, QtGui,
  QtWidgets and QtMultimedia.</p>
  <p>Clips of video and still images on a timeline, titles over them,
  fades, splitting and trimming, undo, and export to MP4 with sound.
  cutienator has no signals yet, so frames are asked for at each tick
  of a timer, and every click reaches Python through a function Qt
  calls itself.</p>"""

  #  Fallback Variables

  #  Private Variables
  __window_project__ = None
  __window_transport__ = None
  __window_timeline__ = None
  __window_bin__ = None
  __undo_command__ = None
  __redo_command__ = None
  __progress_dialog__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> Project:
    """Gives the project edited."""
    if self.__window_project__ is None:
      raise MissingVariable(self, '__window_project__', Project)
    return self.__window_project__

  def getTransport(self) -> Transport:
    """Gives the transport playing the project."""
    if self.__window_transport__ is None:
      raise MissingVariable(self, '__window_transport__', Transport)
    return self.__window_transport__

  def getTimeline(self) -> Timeline:
    """Gives the timeline."""
    if self.__window_timeline__ is None:
      raise MissingVariable(self, '__window_timeline__', Timeline)
    return self.__window_timeline__

  def getMediaBin(self) -> MediaBin:
    """Gives the list of media."""
    if self.__window_bin__ is None:
      raise MissingVariable(self, '__window_bin__', MediaBin)
    return self.__window_bin__

  def _getProgressDialog(self) -> QProgressDialog:
    """Gives the dialog showing how far an export is, made the first
    time, a child of the window, and kept: a dialog removed later, by
    'deleteLater', may be removed while the program ends, when Qt can
    no longer remove a window."""
    if self.__progress_dialog__ is None:
      dialog = QProgressDialog(self)
      dialog.setWindowTitle('Export Video')
      dialog.setCancelButtonText('Cancel')
      dialog.setWindowModality(Qt.WindowModality.WindowModal)
      dialog.setMinimumDuration(0)
      dialog.reset()
      self.__progress_dialog__ = dialog
    return self.__progress_dialog__


  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setProject(self, project: Project) -> None:
    """Sets the project edited."""
    self.__window_project__ = project

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteProject(self) -> None:
    """The project changed: the title follows its file, and undo and
    redo name their steps."""
    project = self.getProject()
    path = project.getFilePath()
    name = 'Untitled' if path is None else os.path.basename(path)
    self.setWindowTitle('%s%s - %s' % (
        '*' if project.isModified() else '', name, self.APP_NAME))
    history = project.getHistory()
    for command, verb, step in (
        (self.__undo_command__, 'Undo', history.getUndoName()),
        (self.__redo_command__, 'Redo', history.getRedoName())):
      command.setText('%s %s' % (verb, step) if step else verb)
      command.setEnabled(step is not None)

  def _say(self, text: str) -> None:
    """Says something in the status bar for a few seconds."""
    self.statusBar().showMessage(text, 5000)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def build(self) -> None:
    """Makes the preview, the timeline, the panels, the menus and the
    status bar."""
    project = self.getProject()
    self.setWindowIcon(VideoIcons.createAppIcon())
    transport = Transport(self)
    transport.setProject(project)
    self.__window_transport__ = transport
    preview, bar, timeline = Preview(), TransportBar(), Timeline()
    preview.setTransport(transport)
    bar.setTransport(transport)
    timeline.setProject(project)
    timeline.setTransport(transport)
    self.__window_timeline__ = timeline
    top = QWidget()
    stacked = QVBoxLayout(top)
    stacked.setContentsMargins(0, 0, 0, 0)
    stacked.addWidget(preview, 1)
    stacked.addWidget(bar)
    splitter = QSplitter(Qt.Orientation.Vertical)
    splitter.addWidget(top)
    splitter.addWidget(timeline)
    splitter.setStretchFactor(0, 3)
    splitter.setStretchFactor(1, 1)
    self.setCentralWidget(splitter)
    self._buildPanels()
    self._buildMenus()
    timeline.setImportAction(lambda paths: self.importFiles(*paths))
    self.setAcceptDrops(True)
    project.addListener(self._noteProject)
    self._noteProject()
    self.statusBar().showMessage(
        'Drop media in, drag it to the timeline, and press Space to play. '
        'Right click a clip for its menu; a right drag chooses clips.')
    self.resize(1360, 860)

  def _addPanel(self, title: str, widget: QWidget,
                area: Qt.DockWidgetArea) -> None:
    """Puts a widget in a panel of a title at a side of the window."""
    dock = QDockWidget(title, self)
    Feature = QDockWidget.DockWidgetFeature
    dock.setFeatures(Feature.DockWidgetMovable | Feature.DockWidgetFloatable)
    dock.setWidget(widget)
    self.addDockWidget(area, dock)

  def _buildPanels(self) -> None:
    """Makes the panel of media, with its buttons, and the panel of the
    clip chosen."""
    project = self.getProject()
    mediaBin = MediaBin()
    mediaBin.setProject(project)
    self.__window_bin__ = mediaBin
    scroll = QScrollArea()
    scroll.setWidget(mediaBin)
    scroll.setWidgetResizable(True)
    scroll.setFrameShape(QFrame.Shape.NoFrame)
    buttons = IconStrip()
    buttons.addButton(VideoIcons.drawImport, 'Import media  (Ctrl+I)',
                      self.importMedia)
    buttons.addButton(VideoIcons.drawAdd, 'Put on the timeline',
                      self.addChosenMedia)
    buttons.addButton(VideoIcons.drawTitle, 'Add a title  (T)',
                      self.addTitle)
    holder = QWidget()
    stacked = QVBoxLayout(holder)
    stacked.setContentsMargins(6, 6, 6, 6)
    stacked.addWidget(scroll, 1)
    stacked.addWidget(buttons)
    panel = ClipPanel()
    panel.setProject(project)
    self._addPanel('Media', holder, Qt.DockWidgetArea.LeftDockWidgetArea)
    self._addPanel('Clip', panel, Qt.DockWidgetArea.RightDockWidgetArea)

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
    project, transport = self.getProject(), self.getTransport()
    timeline, add = self.getTimeline(), self._addCommand
    Standard = QKeySequence.StandardKey
    menu = self._addMenu('&File')
    add(menu, '&New Project', Standard.New, self.newProject)
    add(menu, '&Open Project...', Standard.Open, self.openProject)
    add(menu, '&Save Project', Standard.Save, self.saveProject)
    add(menu, 'Save Project &As...', 'Shift+Ctrl+S', self.saveProjectAs)
    menu.addSeparator()
    add(menu, '&Import Media...', 'Ctrl+I', self.importMedia)
    add(menu, '&Export Video...', 'Ctrl+E', self.exportVideo)
    menu.addSeparator()
    add(menu, '&Quit', 'Ctrl+Q', self.close)
    menu = self._addMenu('&Edit')
    self.__undo_command__ = add(menu, '&Undo', Standard.Undo, self.undo)
    self.__redo_command__ = add(menu, '&Redo', Standard.Redo, self.redo)
    menu.addSeparator()
    add(menu, '&Split at Playhead', 'S', self.splitClip)
    add(menu, '&Delete', 'Delete', self.deleteClips)
    add(menu, 'R&ipple Delete', 'Shift+Delete',
        lambda: self.deleteClips(ripple=True))
    add(menu, 'Add &Title', 'T', self.addTitle)
    menu = self._addMenu('&Playback')
    add(menu, '&Play or Pause', 'Space', transport.toggle)
    add(menu, 'Go to &Start', 'Home', lambda: transport.seek(0))
    add(menu, 'Go to &End', 'End',
        lambda: transport.seek(project.getLength()))
    add(menu, 'A Frame &Back', 'Left', lambda: transport.step(-1))
    add(menu, 'A Frame &On', 'Right', lambda: transport.step(1))
    menu = self._addMenu('&View')
    add(menu, 'Zoom &In', '+', lambda: timeline.zoom(1.25))
    add(menu, 'Zoom &Out', '-', lambda: timeline.zoom(0.8))
    add(menu, '&Fit Timeline', 'Shift+Z', timeline.fit)
    menu = self._addMenu('&Help')
    add(menu, '&About Cute Video', None, self.showAbout)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _askToLose(self, doing: str, saveText: str = 'Save',
                 dropText: str = "Don't Save") -> bool:
    """Gives whether to go on with something that leaves the project,
    asking first where it has changes not saved: saving them first,
    going on without, or cancelling."""
    project = self.getProject()
    if not project.isModified():
      return True
    path = project.getFilePath()
    name = 'Untitled' if path is None else os.path.basename(path)
    answer = SaveQuestion.ask(
        self, doing, 'The project "%s" has changes that are not saved.'
        % name, saveText, dropText)
    if answer == SaveQuestion.SAVE:
      self.saveProject()
      return not project.isModified()
    return answer == SaveQuestion.DROP

  def newProject(self) -> None:
    """Begins an empty project."""
    if self._askToLose('New Project'):
      self.getTransport().pause()
      self.getProject().load([], [], None)
      self.getTransport().seek(0)

  def openProject(self) -> None:
    """Asks for a file of a project, and opens it."""
    if not self._askToLose('Open Project'):
      return
    path = QFileDialog.getOpenFileName(self, 'Open Project', '',
                                       self.PROJECT_FILTER)
    if path:
      self.openProjectFile(path)

  def openProjectFile(self, path: str) -> None:
    """Opens the project of a file, or says why it could not."""
    try:
      media, clips = ProjectFile.read(path)
    except (OSError, ValueError) as error:
      QMessageBox.warning(self, 'Open Project', str(error))
      return
    self.getTransport().pause()
    self.getProject().load(media, clips, path)
    self.getTransport().seek(0)
    self.getTimeline().fit()

  def saveProject(self) -> None:
    """Saves the project to its file, or asks for one."""
    path = self.getProject().getFilePath()
    if path is None:
      self.saveProjectAs()
    else:
      self._saveTo(path)

  def saveProjectAs(self) -> None:
    """Asks for a file, and saves the project to it."""
    path = QFileDialog.getSaveFileName(self, 'Save Project',
                                       'Untitled%s' % ProjectFile.SUFFIX,
                                       self.PROJECT_FILTER)
    if not path:
      return
    if not path.lower().endswith(ProjectFile.SUFFIX):
      path = '%s%s' % (path, ProjectFile.SUFFIX)
    self._saveTo(path)

  def _saveTo(self, path: str) -> None:
    """Saves the project to a file, and says so, or why it could not."""
    try:
      ProjectFile.write(self.getProject(), path)
    except OSError as error:
      QMessageBox.warning(self, 'Save Project', str(error))
      return
    self.getProject().setFilePath(path)
    self._say('Saved %s' % path)

  def importMedia(self) -> None:
    """Asks for files of media, and imports them."""
    paths = QFileDialog.getOpenFileNames(self, 'Import Media', '',
                                         self.MEDIA_FILTER)
    self.importFiles(*paths)

  def importFiles(self, *paths: str) -> List[MediaItem]:
    """Imports files of media, says which could not be, and gives the
    files of media made of the others."""
    refused, made = [], []
    for path in paths:
      try:
        item = MediaProbe.probe(path)
      except (OSError, ValueError) as error:
        refused.append(str(error))
        continue
      self.getProject().addMedia(item)
      made.append(item)
    if refused:
      QMessageBox.warning(self, 'Import Media', '\n\n'.join(refused))
    return made

  def addChosenMedia(self) -> None:
    """Puts the file chosen in the list of media at the end of the
    video track."""
    item = self.getMediaBin().getChosen()
    if item is None:
      self._say('Choose a file of the media first.')
      return
    self.getProject().place(item)

  def addTitle(self) -> None:
    """Puts a title on the title track at the playhead."""
    self.getProject().addTitle(int(self.getTransport().getPlayhead()))

  def splitClip(self) -> None:
    """Cuts in two at the playhead a clip chosen that is there; else the
    clip of the video track shown there."""
    project, at = self.getProject(), int(self.getTransport().getPlayhead())
    chosen = [one for one in project.getSelection() if one.covers(at)]
    clip = chosen[0] if chosen else project.getPictureAt(at)
    if clip is None or project.split(clip, at) is None:
      self._say('There is no clip at the playhead to split.')

  def deleteClips(self, ripple: bool = False) -> None:
    """Takes the clips chosen off the timeline; a ripple delete takes
    the time they took away too, so what came after moves back."""
    project = self.getProject()
    if not project.getSelection():
      self._say('Choose a clip first.')
      return
    project.removeClips(project.getSelection(), ripple)

  def undo(self) -> None:
    """Undoes the latest step, and says which."""
    name = self.getProject().undo()
    self._say('Undid %s' % name if name else 'Nothing to undo')

  def redo(self) -> None:
    """Redoes the step undone last, and says which."""
    name = self.getProject().redo()
    self._say('Redid %s' % name if name else 'Nothing to redo')

  def exportVideo(self) -> None:
    """Asks for a file, a size and a rate, and writes the video, with a
    dialog showing how far it is, which can cancel it."""
    project = self.getProject()
    if not project.getLength():
      self._say('Put something on the timeline first.')
      return
    path = QFileDialog.getSaveFileName(self, 'Export Video', 'video.mp4',
                                       'MP4 video (*.mp4)')
    if not path:
      return
    if not path.lower().endswith('.mp4'):
      path = '%s.mp4' % path
    chosen = ExportDialog.askExport(self)
    if chosen is None:
      return
    self.exportTo(path, *chosen)

  def exportTo(self, path: str, size: Any, rate: int) -> bool:
    """Writes the video to a file, of a size and a rate, and gives
    whether it was written whole."""
    self.getTransport().pause()
    exporter = Exporter()
    exporter.setProject(self.getProject())
    exporter.setTarget(path, size, rate)
    count = exporter.getFrameCount()
    dialog = self._getProgressDialog()
    dialog.setLabelText('Exporting %s' % os.path.basename(path))
    dialog.setRange(0, count)

    def progress(done: int, total: int) -> bool:
      dialog.setValue(done)
      return not dialog.wasCanceled()

    try:
      whole = exporter.run(progress)
    except OSError as error:
      QMessageBox.warning(self, 'Export Video', str(error))
      return False
    finally:
      dialog.reset()
    self._say('Exported %s' % path if whole else 'Export cancelled')
    return whole

  def showAbout(self) -> None:
    """Says what Cute Video is."""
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

  def dragEnterEvent(self, event: QDragEnterEvent) -> None:
    """Takes files dragged in from outside the program."""
    if event.mimeData().hasUrls():
      event.acceptProposedAction()
    else:
      event.ignore()

  def dropEvent(self, event: QDropEvent) -> None:
    """Imports the files dropped anywhere but on the timeline, which
    puts them on itself."""
    paths = [url.toLocalFile() for url in event.mimeData().urls()
             if url.isLocalFile()]
    event.acceptProposedAction()
    self.importFiles(*paths)

  def closeEvent(self, event: QCloseEvent) -> None:
    """Asks before closing a project with changes not saved, and stops
    playing."""
    if not self._askToLose('Quit %s' % self.APP_NAME, 'Save and Exit',
                           'Exit Without Saving'):
      event.ignore()
      return
    self.getTransport().close()
    event.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
