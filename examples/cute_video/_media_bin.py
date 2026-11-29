"""MediaBin is the list of the files of media of a project of Cute
Video."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QByteArray, QMimeData, QRectF, QSize, Qt
from cutienator.QtGui import QDrag, QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QWidget

from ..cute_kit import Theme
from ._compositor import Compositor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtGui import QMouseEvent, QPaintEvent

  from ._media_item import MediaItem
  from ._project import Project


class MediaBin(QWidget):
  """
  The files of media of the project, a row each: its small picture, its
  name, and its kind, length and whether it has sound. A click chooses
  a file; a double click puts it at the end of the video track; a drag
  carries it to the timeline, by Qt's own drag and drop: a 'QDrag' of a
  'QMimeData' of the kind 'MEDIA_MIME', holding the index of the file.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  ROW = 52
  #  The kind of the data of a file of the media dragged.
  MEDIA_MIME = 'application/x-cute-video-media'

  #  Fallback Variables

  #  Private Variables
  __bin_project__ = None
  __chosen_index__ = None
  #  Where the button went down, while a drag may begin.
  __pressed_at__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> Project:
    """Gives the project whose media are listed."""
    if self.__bin_project__ is None:
      raise MissingVariable(self, '__bin_project__', object)
    return self.__bin_project__

  def getChosen(self) -> Optional[MediaItem]:
    """Gives the file chosen, or None."""
    media = self.getProject().getMedia()
    if self.__chosen_index__ is None:
      return None
    if self.__chosen_index__ >= len(media):
      return None
    return media[self.__chosen_index__]

  def _findIndex(self, down: float) -> Optional[int]:
    """Gives the index of the file of the row at a height, or None."""
    index = int(down // self.ROW)
    if 0 <= index < len(self.getProject().getMedia()):
      return index
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setProject(self, project: Project) -> None:
    """Lists the media of a project, and is told when they change."""
    self.__bin_project__ = project
    project.addListener(self._noteProject)
    self._noteProject()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteProject(self) -> None:
    """The project changed: the list is as high as its rows."""
    count = len(self.getProject().getMedia())
    self.setMinimumHeight(max(1, count) * self.ROW)
    self.updateGeometry()
    self.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sizeHint(self) -> QSize:
    """A row for each file."""
    count = 1 if self.__bin_project__ is None else len(
        self.getProject().getMedia())
    return QSize(260, max(1, count) * self.ROW)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws a row for each file, the chosen one lit."""
    media = self.getProject().getMedia()
    painter = QPainter(self)
    painter.fillRect(self.rect(), Theme.getColor('base'))
    if not media:
      painter.setPen(Theme.getColor('muted'))
      painter.drawText(QRectF(self.rect()).adjusted(10, 0, -10, 0),
                       Qt.AlignmentFlag.AlignCenter,
                       'Import media: File, Import Media...')
    for index, item in enumerate(media):
      top = index * self.ROW
      row = QRectF(0, top, self.width(), self.ROW)
      if index == self.__chosen_index__:
        painter.fillRect(row, Theme.getColor('highlight', 70))
      elif index % 2:
        painter.fillRect(row, Theme.getColor('alternate'))
      box = QRectF(6, top + 5, 72, self.ROW - 10)
      painter.fillRect(box, Theme.getColor('canvas'))
      thumbnail = item.getThumbnail()
      if thumbnail is not None:
        painter.drawImage(Compositor.fit(thumbnail.width(),
                                         thumbnail.height(), box),
                          thumbnail)
      kind = '%s, %.1f s' % (item.getKind(), item.getLength() / 1000.0)
      if item.hasSound():
        kind = '%s, sound' % kind
      text = QRectF(86, top + 4, self.width() - 92, self.ROW - 8)
      painter.setPen(Theme.getColor('text'))
      painter.drawText(text, Qt.AlignmentFlag.AlignLeft
                       | Qt.AlignmentFlag.AlignTop, item.getName())
      painter.setPen(Theme.getColor('muted'))
      painter.drawText(text, Qt.AlignmentFlag.AlignLeft
                       | Qt.AlignmentFlag.AlignBottom, kind)
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Chooses the file clicked, and notes where, for a drag."""
    self.__chosen_index__ = self._findIndex(event.position().y())
    self.__pressed_at__ = event.position()
    self.update()

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Begins to drag the file pressed, once the mouse is far enough
    from where it was pressed."""
    start, index = self.__pressed_at__, self.__chosen_index__
    if start is None or index is None:
      return
    point = event.position()
    far = abs(point.x() - start.x()) + abs(point.y() - start.y())
    if far < QApplication.startDragDistance():
      return
    self.__pressed_at__ = None
    item = self.getProject().getMedia()[index]
    text = str(index)
    mime = QMimeData()
    mime.setData(self.MEDIA_MIME, QByteArray(text, len(text)))
    drag = QDrag(self)
    drag.setMimeData(mime)
    if item.getThumbnail() is not None:
      drag.setPixmap(QPixmap.fromImage(item.getThumbnail()))
    drag.exec(Qt.DropAction.CopyAction)

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """No drag begins after the button is up."""
    self.__pressed_at__ = None

  def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
    """Puts the file double clicked at the end of the video track."""
    index = self._findIndex(event.position().y())
    if index is not None:
      project = self.getProject()
      project.place(project.getMedia()[index])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
