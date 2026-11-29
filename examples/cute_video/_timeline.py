"""Timeline is the timeline of Cute Video: the ruler with the playhead,
and the title, video and audio tracks with their clips."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QPointF, QRectF, QSize, Qt
from cutienator.QtGui import QBrush, QColor, QImage, QPainter
from cutienator.QtGui import QPainterPath, QPen
from cutienator.QtWidgets import QApplication, QInputDialog
from cutienator.QtWidgets import QWidget

from ..cute_kit import Command, Menu, Theme
from ._media_bin import MediaBin
from ._waveform import Waveform
from ._waveform_bank import WaveformBank

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional, Tuple

  from cutienator.QtCore import QEvent, QMimeData
  from cutienator.QtGui import QDragEnterEvent, QDragLeaveEvent
  from cutienator.QtGui import QDragMoveEvent, QDropEvent, QMouseEvent
  from cutienator.QtGui import QPaintEvent, QWheelEvent

  from ._clip import Clip
  from ._media_item import MediaItem
  from ._project import Project
  from ._transport import Transport

  ImportAction = Callable[[List[str]], List[MediaItem]]


class Timeline(QWidget):
  """
  The timeline: a ruler of seconds at the top, and three tracks under
  it: the titles, the video, and the audio of the video clips, drawn as
  the outline of their sound, which grows while the files are decoded.

  The left button
  ---------------

  - A press on the ruler, or on no clip, moves the playhead there; a
    drag scrubs it.
  - A press on a clip chooses it; with Ctrl held, it is added to the
    clips chosen, or taken out. A drag of its middle moves it, and every
    other clip chosen with it; a drag of an edge trims it. Both snap to
    the playhead, the start, and the edges of the other clips of the
    track, and each drag is one step of the history.
  - A double click on a title edits its text.

  The right button
  ----------------

  - A click opens a menu of what can be done there: on a clip, split it
    where it is clicked, delete the clips chosen or ripple delete them,
    mute or unmute the sound of a video clip, or edit the text of a
    title; anywhere, add a title. A click on a clip not chosen chooses
    it alone first. The menu is a 'Menu' of 'Command's of 'cute_kit',
    made once and kept; its entries act on the clip and the time of the
    last click.
  - A drag draws a rectangle, and chooses every clip it touches; with
    Ctrl held, they are added to the clips chosen.

  The audio of a video clip goes with it: a press on it is a press on
  the clip.

  Dropping
  --------

  A file of the media dragged from the list of media is put on the video
  track where it is dropped; files dragged from outside the program are
  imported first, through the function of 'setImportAction', and put
  one after the other.

  Every one of these is a function Qt calls itself, written anew here;
  the timeline uses no signal.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The tracks, top first, and the names shown at their left.
  TRACKS = ('titles', 'video', 'audio')
  TRACK_NAMES = ('Titles', 'Video', 'Audio')
  HEADER = 76
  RULER = 26
  TRACK = 54
  GAP = 4
  #  The most columns the image of the outline of a file has.
  WAVE_COLUMNS = 8192
  #  How near an edge, in pixels, a press trims, and a drag snaps.
  EDGE = 7
  SNAP = 8
  #  The fewest and the most pixels a second may take.
  ZOOMS = (4.0, 800.0)

  #  Fallback Variables

  #  Private Variables
  __timeline_project__ = None
  __timeline_transport__ = None
  __timeline_waves__ = None
  __import_action__ = None
  #  Pixels a second, and the time at the left of the tracks.
  __zoom__ = 80.0
  __scrolled_to__ = 0.0
  #  What a drag of the left button drags: 'seek', 'body', 'start' or
  #  'end', the clip pressed, the clips moved with it and where they
  #  began, where in it it was gripped, and whether anything changed.
  __drag_part__ = None
  __drag_clip__ = None
  __drag_group__ = ()
  __drag_starts__ = ()
  __drag_grip__ = 0.0
  __drag_changed__ = False
  #  Where the right button went down, and the rectangle it draws.
  __right_from__ = None
  __band_rect__ = None
  #  The menu of the right button, its entries by name, and the clip
  #  and the time it was opened at.
  __context_menu__ = None
  __context_commands__ = None
  __context_clip__ = None
  __context_time__ = 0.0
  #  Where something dragged over would be put, and how long it is.
  __drop_mark__ = None
  #  The image of the outline of the sound of each file, by its path
  #  and whether muted, with how many peaks it was made of and how many
  #  peaks each of its columns joins.
  __wave_images__ = None
  #  For each height from the middle, the table that marks the columns
  #  reaching it; made once.
  __reach_tables__ = {}
  #  Where the playhead was drawn last, across the widget.
  __drawn_at__ = -1.0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> Project:
    """Gives the project whose clips are shown."""
    if self.__timeline_project__ is None:
      raise MissingVariable(self, '__timeline_project__', object)
    return self.__timeline_project__

  def getTransport(self) -> Transport:
    """Gives the transport whose playhead is shown."""
    if self.__timeline_transport__ is None:
      raise MissingVariable(self, '__timeline_transport__', object)
    return self.__timeline_transport__

  def toX(self, at: float) -> float:
    """Gives where a time is across the widget."""
    return self.HEADER + (at - self.__scrolled_to__) * self.__zoom__ / 1e3

  def toTime(self, across: float) -> float:
    """Gives the time at a place across the widget."""
    shift = (across - self.HEADER) * 1e3 / self.__zoom__
    return self.__scrolled_to__ + shift

  def _getTrackTop(self, track: str) -> float:
    """Gives where a track begins down the widget."""
    index = self.TRACKS.index(track)
    return self.RULER + self.GAP + index * (self.TRACK + self.GAP)

  def _getTrackAt(self, down: float) -> Optional[str]:
    """Gives the track at a place down the widget, or None."""
    for track in self.TRACKS:
      top = self._getTrackTop(track)
      if top <= down < top + self.TRACK:
        return track
    return None

  def _getClipRect(self, clip: Clip, track: Optional[str] = None) -> QRectF:
    """Gives where a clip is drawn on its track, or on the audio track
    for the sound of a video clip."""
    left, right = self.toX(clip.getStart()), self.toX(clip.getEnd())
    top = self._getTrackTop(track or clip.getTrack())
    return QRectF(left, top + 2, max(2.0, right - left), self.TRACK - 4)

  def _getSounding(self) -> Tuple[Clip, ...]:
    """Gives the video clips whose files have sound."""
    return (*(clip for clip in self.getProject().getClips('video')
              if clip.getKind() == 'video' and clip.getMedia().hasSound()),)

  def _findClipAt(self, point: QPointF) -> Tuple[Optional[Clip], str]:
    """Gives the clip at a point, the video clip for its sound, and which
    part of it: 'start' or 'end' for an edge, 'body' for the rest; or
    None and ''."""
    track = self._getTrackAt(point.y())
    if track is None or point.x() < self.HEADER:
      return None, ''
    if track == 'audio':
      clips = self._getSounding()
    else:
      clips = self.getProject().getClips(track)
    for clip in reversed(clips):
      rect = self._getClipRect(clip, track)
      if rect.left() - 3 <= point.x() <= rect.right() + 3:
        edge = min(self.EDGE, rect.width() / 3)
        if point.x() <= rect.left() + edge:
          return clip, 'start'
        if point.x() >= rect.right() - edge:
          return clip, 'end'
        return clip, 'body'
    return None, ''

  def _readDropped(self, mime: QMimeData) -> Optional[Tuple[str, Any]]:
    """Gives what is dragged: ('media', index) for a file of the list of
    media, ('files', paths) for files from outside, or None."""
    if mime.hasFormat(MediaBin.MEDIA_MIME):
      return 'media', int(mime.data(MediaBin.MEDIA_MIME).data())
    if mime.hasUrls():
      paths = [url.toLocalFile() for url in mime.urls() if url.isLocalFile()]
      if paths:
        return 'files', paths
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setProject(self, project: Project) -> None:
    """Shows the clips of a project, and is told when they change."""
    self.__timeline_project__ = project
    project.addListener(self.update)

  def setTransport(self, transport: Transport) -> None:
    """Shows the playhead of a transport, and is told when it moves."""
    self.__timeline_transport__ = transport
    transport.addListener(self._noteTransport)

  def setImportAction(self, action: ImportAction) -> None:
    """Sets the function that imports files dropped from outside, and
    gives the files of media made of them."""
    self.__import_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteTransport(self) -> None:
    """The playhead moved: while playing, the timeline follows it, and is
    drawn again when the playhead moved a pixel or more."""
    transport = self.getTransport()
    across = self.toX(transport.getPlayhead())
    if transport.isPlaying():
      if across > self.width() - 24 or across < self.HEADER:
        room = (self.width() - self.HEADER) * 1e3 / self.__zoom__
        self.__scrolled_to__ = max(0.0, transport.getPlayhead() - room / 4)
        across = self.toX(transport.getPlayhead())
      if abs(across - self.__drawn_at__) < 1.0:
        return
    self.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A timeline that follows the mouse, for the cursor at the edges of
    clips, takes drops, and draws the sound of the files as it is
    decoded."""
    super().__init__(parent)
    self.setMouseTracking(True)
    self.setAcceptDrops(True)
    self.setMinimumHeight(self.sizeHint().height())
    self.__timeline_waves__ = WaveformBank(self)
    self.__timeline_waves__.addListener(self.update)
    self.__wave_images__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def zoom(self, factor: float, around: Optional[float] = None) -> None:
    """Zooms by a factor, keeping a place across the widget where it is,
    the middle when none is given."""
    if around is None:
      around = (self.HEADER + self.width()) / 2.0
    fixed = self.toTime(around)
    low, high = self.ZOOMS
    self.__zoom__ = min(high, max(low, self.__zoom__ * factor))
    self.__scrolled_to__ = max(
        0.0, fixed - (around - self.HEADER) * 1e3 / self.__zoom__)
    self.update()

  def fit(self) -> None:
    """Zooms so the whole project fits the widget."""
    length = max(1000, self.getProject().getLength())
    low, high = self.ZOOMS
    room = max(100, self.width() - self.HEADER - 24)
    self.__zoom__ = min(high, max(low, room * 1e3 / length))
    self.__scrolled_to__ = 0.0
    self.update()

  def _findMarks(self, track: str, apart: Optional[Clip] = None
                 ) -> List[float]:
    """Gives the times a clip on a track snaps to: the start, the
    playhead, and the edges of the other clips of the track."""
    marks = [0.0, self.getTransport().getPlayhead()]
    for other in self.getProject().getClips(track):
      if other is not apart:
        marks.extend((other.getStart(), other.getEnd()))
    return marks

  def _snap(self, at: float, marks: List[float], length: int = 0) -> float:
    """Gives a time moved onto the nearest mark, where one is near
    enough; with a length, the end at the time plus it may snap too."""
    reach = self.SNAP * 1e3 / self.__zoom__
    best, moved = at, reach
    for shift in ((0,) if not length else (0, length)):
      for mark in marks:
        if abs(at + shift - mark) < moved:
          best, moved = mark - shift, abs(at + shift - mark)
    return best

  def _drawRuler(self, painter: QPainter) -> None:
    """Draws the ruler, with a mark at each step of time that leaves room
    for its label."""
    painter.fillRect(QRectF(0, 0, self.width(), self.RULER),
                     Theme.getColor('window'))
    steps = (100, 250, 500, 1000, 2000, 5000, 10000, 30000, 60000, 300000)
    step = next((s for s in steps if s * self.__zoom__ / 1e3 >= 70),
                steps[-1])
    at = int(self.__scrolled_to__ // step) * step
    painter.setPen(Theme.getColor('muted'))
    while self.toX(at) < self.width():
      across = self.toX(at)
      if across >= self.HEADER:
        painter.drawLine(QPointF(across, self.RULER - 8),
                         QPointF(across, self.RULER))
        seconds = at / 1000.0
        label = '%d:%02d' % divmod(int(seconds), 60)
        if step < 1000:
          label = '%.2f' % seconds
        painter.drawText(QPointF(across + 3, self.RULER - 10), label)
      at += step

  def _drawClip(self, painter: QPainter, clip: Clip) -> None:
    """Draws a clip: its color, its small picture, its name and fades."""
    rect = self._getClipRect(clip)
    colors = dict(video=QColor(64, 104, 160), image=QColor(70, 140, 100),
                  title=QColor(160, 74, 122))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(colors[clip.getKind()])
    painter.drawRoundedRect(rect, 4.0, 4.0)
    painter.save()
    painter.setClipRect(rect)
    left = rect.left() + 4
    media = clip.getMedia()
    thumbnail = None if media is None else media.getThumbnail()
    if thumbnail is not None and rect.width() > 40:
      height = rect.height() - 8
      width = height * thumbnail.width() / max(1, thumbnail.height())
      painter.drawImage(QRectF(left, rect.top() + 4, width, height),
                        thumbnail)
      left += width + 6
    self._shadeFades(painter, clip, rect)
    painter.setPen(Theme.getColor('bright'))
    painter.drawText(QRectF(left, rect.top() + 4, rect.right() - left - 4,
                            rect.height() - 8),
                     Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop,
                     clip.getName())
    painter.restore()

  def _shadeFades(self, painter: QPainter, clip: Clip,
                  rect: QRectF) -> None:
    """Shades the fades of a clip, a triangle at each end it fades."""
    fadeIn, fadeOut = clip.getFades()
    for start, width in ((rect.left(), fadeIn), (rect.right(), -fadeOut)):
      if width:
        reach = width * self.__zoom__ / 1e3
        shade = QPainterPath()
        shade.moveTo(QPointF(start, rect.top()))
        shade.lineTo(QPointF(start + reach, rect.top()))
        shade.lineTo(QPointF(start, rect.bottom()))
        shade.closeSubpath()
        painter.fillPath(shade, QBrush(QColor(0, 0, 0, 90)))

  def _getWaveImage(self, item: MediaItem, muted: bool) -> QImage:
    """
    Gives the outline of the sound of a file as an image, made again
    only when the outline has grown: one column for each peak, at most
    'WAVE_COLUMNS', each as high as its peak, teal, or grey for a clip
    muted. The timeline draws a stretch of it into each clip, scaled to
    the zoom, by one call to Qt.

    No pixel is drawn one at a time: for each row, 'bytes.translate'
    turns the heights of the columns into the bytes of a mask, which
    goes into the mask through 'QImage.bits', and Qt colors it all at
    once, with 'setAlphaChannel'.
    """
    wave = self.__timeline_waves__.get(item)
    peaks = wave.getPeaks()
    key = (item.getPath(), muted)
    kept = self.__wave_images__.get(key)
    if kept is not None and (kept[0] == len(peaks) or (
        not wave.isDone() and len(peaks) < kept[0] * 1.25)):
      return kept[1]
    together = max(1, -(-len(peaks) // self.WAVE_COLUMNS))
    merged = [max(peaks[i:i + together])
              for i in range(0, len(peaks), together)] or [0.0]
    height = self.TRACK - 8
    half = height / 2.0
    heights = bytes(min(255, int(peak * half + 0.5)) for peak in merged)
    mask = QImage(len(merged), height, QImage.Format.Format_Grayscale8)
    view, line = mask.bits(), mask.bytesPerLine()
    for row in range(height):
      reach = max(1, int(abs(row + 0.5 - half)))
      table = self.__reach_tables__.get(reach)
      if table is None:
        table = bytes(255 if level >= reach else 0 for level in range(256))
        self.__reach_tables__[reach] = table
      view[row * line:row * line + len(merged)] = heights.translate(table)
    image = QImage(len(merged), height,
                   QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(QColor(150, 150, 156) if muted else QColor(120, 220, 210))
    image.setAlphaChannel(mask)
    self.__wave_images__[key] = (len(peaks), image, together)
    return image

  def _drawAudio(self, painter: QPainter) -> None:
    """Draws the audio track: for each video clip with sound, its box,
    the stretch of the outline of its file it plays, and its fades."""
    painter.setPen(Qt.PenStyle.NoPen)
    for clip in self._getSounding():
      rect = self._getClipRect(clip, 'audio')
      if rect.right() < self.HEADER or rect.left() > self.width():
        continue
      muted = clip.isMuted()
      painter.setBrush(QColor(60, 66, 74) if muted else QColor(40, 96, 100))
      painter.drawRoundedRect(rect, 4.0, 4.0)
      image = self._getWaveImage(clip.getMedia(), muted)
      together = self.__wave_images__[(clip.getMedia().getPath(), muted)][2]
      column = Waveform.BUCKET * together
      source = QRectF(clip.getInPoint() / column, 0,
                      clip.getLength() / column, image.height())
      painter.drawImage(rect.adjusted(0, 2, 0, -2), image, source)
      self._shadeFades(painter, clip, rect)
      if muted:
        painter.setPen(Theme.getColor('bright'))
        painter.drawText(QPointF(rect.left() + 6, rect.top() + 16), 'muted')
        painter.setPen(Qt.PenStyle.NoPen)

  def _drawChosen(self, painter: QPainter) -> None:
    """Outlines the clips chosen, and the sound of those of video."""
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.setPen(QPen(QBrush(Theme.getColor('highlight')), 2.0))
    sounding = self._getSounding()
    for clip in self.getProject().getSelection():
      tracks = [clip.getTrack()]
      if clip in sounding:
        tracks.append('audio')
      for track in tracks:
        rect = self._getClipRect(clip, track).adjusted(1, 1, -1, -1)
        painter.drawRoundedRect(rect, 4.0, 4.0)

  def _drawPlayhead(self, painter: QPainter) -> None:
    """Draws the playhead, across every track."""
    across = self.toX(self.getTransport().getPlayhead())
    self.__drawn_at__ = across
    painter.setPen(QPen(QBrush(Theme.getColor('highlight')), 2.0))
    painter.drawLine(QPointF(across, 0), QPointF(across, self.height()))
    head = QPainterPath()
    head.moveTo(QPointF(across - 6, 0))
    head.lineTo(QPointF(across + 6, 0))
    head.lineTo(QPointF(across, 9))
    head.closeSubpath()
    painter.fillPath(head, QBrush(Theme.getColor('highlight')))

  def _drawDropMark(self, painter: QPainter) -> None:
    """Draws where a file dragged over the timeline would be put."""
    if self.__drop_mark__ is None:
      return
    at, length = self.__drop_mark__
    across = self.toX(at)
    top = self._getTrackTop('video')
    if length:
      reach = length * self.__zoom__ / 1e3
      painter.fillRect(QRectF(across, top, reach, self.TRACK),
                       Theme.getColor('highlight', 80))
    painter.setPen(QPen(QBrush(Theme.getColor('bright')), 2.0))
    painter.drawLine(QPointF(across, top - 4),
                     QPointF(across, top + self.TRACK + 4))

  def _editTitle(self, clip: Clip) -> None:
    """Asks for the text of a title, with Qt's 'QInputDialog.getText'."""
    text, ok = QInputDialog.getText(self, 'Edit Title', 'Text',
                                    text=clip.getText())
    if ok and text.strip():
      project = self.getProject()
      project.beginChange('Edit Title')
      clip.setTitle(text.strip(), clip.getTextSize(), clip.getTextColor(),
                    clip.getTextHeight())
      project.endChange()

  def _getContextMenu(self) -> Menu:
    """Gives the menu of the right button, made the first time: its
    entries act on the clip and the time of the last click."""
    if self.__context_menu__ is not None:
      return self.__context_menu__
    project = self.getProject()
    menu = Menu('', self)
    entries = (
        ('split', '&Split Here', self._splitHere),
        ('delete', '&Delete\tDelete',
         lambda: project.removeClips(project.getSelection())),
        ('ripple', 'R&ipple Delete\tShift+Delete',
         lambda: project.removeClips(project.getSelection(), True)),
        (None, None, None),
        ('mute', '&Mute Sound', self._toggleMuted),
        ('text', '&Edit Text...',
         lambda: self._editTitle(self.__context_clip__)),
        (None, None, None),
        ('title', 'Add &Title Here',
         lambda: project.addTitle(int(round(self.__context_time__)))),
    )
    commands = {}
    for key, text, action in entries:
      if key is None:
        commands['line%d' % len(commands)] = menu.addSeparator()
        continue
      command = Command(text, self)
      command.setAction(action)
      menu.addAction(command)
      commands[key] = command
    self.__context_menu__ = menu
    self.__context_commands__ = commands
    return menu

  def _openContextMenu(self, point: QPointF) -> None:
    """Opens the menu of the right button where it was clicked, showing
    what can be done with the clip there, if any."""
    project = self.getProject()
    clip, part = self._findClipAt(point)
    if clip is not None and clip not in project.getSelection():
      project.setSelected(clip)
    self.__context_clip__ = clip
    self.__context_time__ = max(0.0, self.toTime(point.x()))
    menu = self._getContextMenu()
    commands = self.__context_commands__
    sounding = clip is not None and clip.getKind() == 'video' and (
        clip.getMedia().hasSound())
    for key in ('split', 'delete', 'ripple', 'line3'):
      commands[key].setVisible(clip is not None)
    commands['mute'].setVisible(sounding)
    commands['text'].setVisible(clip is not None
                                and clip.getKind() == 'title')
    commands['line6'].setVisible(clip is not None)
    if sounding:
      commands['mute'].setText(
          '&Unmute Sound' if clip.isMuted() else '&Mute Sound')
    menu.exec(self.mapToGlobal(point.toPoint()))

  def _splitHere(self) -> None:
    """Splits the clip clicked where it was clicked."""
    clip = self.__context_clip__
    if clip is not None:
      self.getProject().split(clip, int(round(self.__context_time__)))

  def _toggleMuted(self) -> None:
    """Mutes the video clips chosen, or unmutes them, as the clip
    clicked is not, or is."""
    project, clip = self.getProject(), self.__context_clip__
    muted = not clip.isMuted()
    project.beginChange('Mute Sound' if muted else 'Unmute Sound')
    for one in project.getSelection():
      if one.getKind() == 'video':
        one.setMuted(muted)
    project.endChange()

  def _chooseInBand(self, band: QRectF, adding: bool) -> None:
    """Chooses every clip a rectangle touches, its sound included."""
    project = self.getProject()
    touched = [*project.getSelection()] if adding else []
    sounding = self._getSounding()
    for clip in project.getClips():
      tracks = [clip.getTrack()] + (['audio'] if clip in sounding else [])
      if any(band.intersects(self._getClipRect(clip, track))
             for track in tracks) and clip not in touched:
        touched.append(clip)
    project.setSelection(touched)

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
    """The ruler and the three tracks."""
    tracks = len(self.TRACKS) * (self.TRACK + self.GAP)
    return QSize(800, self.RULER + self.GAP + tracks + 8)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the ruler, the tracks, their clips, the rectangle of the
    right button, where a drop would go, and the playhead."""
    project = self.getProject()
    painter = QPainter(self)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.fillRect(self.rect(), Theme.getColor('base'))
    self._drawRuler(painter)
    for index, track in enumerate(self.TRACKS):
      top = self._getTrackTop(track)
      painter.fillRect(QRectF(self.HEADER, top, self.width(), self.TRACK),
                       Theme.getColor('alternate'))
      painter.fillRect(QRectF(0, top, self.HEADER - 2, self.TRACK),
                       Theme.getColor('window'))
      painter.setPen(Theme.getColor('text'))
      painter.drawText(QRectF(8, top, self.HEADER - 12, self.TRACK),
                       Qt.AlignmentFlag.AlignLeft
                       | Qt.AlignmentFlag.AlignVCenter,
                       self.TRACK_NAMES[index])
    painter.save()
    painter.setClipRect(QRectF(self.HEADER, 0, self.width(), self.height()))
    for clip in project.getClips():
      self._drawClip(painter, clip)
    self._drawAudio(painter)
    self._drawChosen(painter)
    if self.__band_rect__ is not None:
      painter.fillRect(self.__band_rect__, Theme.getColor('highlight', 50))
      painter.setPen(QPen(QBrush(Theme.getColor('highlight')), 1.0))
      painter.setBrush(Qt.BrushStyle.NoBrush)
      painter.drawRect(self.__band_rect__)
    self._drawDropMark(painter)
    self._drawPlayhead(painter)
    painter.restore()
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """The left button chooses the clip pressed and begins to drag it,
    or moves the playhead where no clip is; the right button begins a
    click or a rectangle."""
    point = event.position()
    if event.button() == Qt.MouseButton.RightButton:
      self.__right_from__ = point
      self.__band_rect__ = None
      return
    if event.button() != Qt.MouseButton.LeftButton:
      return
    clip, part = self._findClipAt(point)
    project = self.getProject()
    self.__drag_changed__ = False
    if clip is None:
      self.__drag_part__, self.__drag_clip__ = 'seek', None
      if point.y() >= self.RULER:
        project.setSelected(None)
      self.getTransport().seek(self.toTime(point.x()))
      return
    if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
      project.toggleSelected(clip)
      self.__drag_part__, self.__drag_clip__ = None, None
      return
    if clip not in project.getSelection():
      project.setSelected(clip)
    group = project.getSelection() if part == 'body' else (clip,)
    self.__drag_part__, self.__drag_clip__ = part, clip
    self.__drag_group__ = group
    self.__drag_starts__ = (*(one.getStart() for one in group),)
    self.__drag_grip__ = self.toTime(point.x()) - clip.getStart()

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Drags what was pressed, draws the rectangle of the right button,
    or sets the cursor where the mouse is."""
    point = event.position()
    if self.__right_from__ is not None:
      start = self.__right_from__
      far = abs(point.x() - start.x()) + abs(point.y() - start.y())
      if far >= QApplication.startDragDistance():
        left, right = sorted((start.x(), point.x()))
        top, bottom = sorted((start.y(), point.y()))
        self.__band_rect__ = QRectF(left, top, right - left, bottom - top)
        self.update()
      return
    part, clip = self.__drag_part__, self.__drag_clip__
    if part is None:
      found, hovered = self._findClipAt(point)
      shape = Qt.CursorShape.ArrowCursor
      if hovered in ('start', 'end'):
        shape = Qt.CursorShape.SizeHorCursor
      elif hovered == 'body':
        shape = Qt.CursorShape.OpenHandCursor
      self.setCursor(shape)
      return
    at = self.toTime(point.x())
    if part == 'seek':
      self.getTransport().seek(at)
      return
    project = self.getProject()
    if not self.__drag_changed__:
      project.beginChange('Move Clip' if part == 'body' else 'Trim Clip')
      self.__drag_changed__ = True
    marks = self._findMarks(clip.getTrack(), clip)
    if part == 'body':
      start = self._snap(at - self.__drag_grip__, marks, clip.getLength())
      first = self.__drag_starts__[self.__drag_group__.index(clip)]
      project.moveClips(self.__drag_group__, self.__drag_starts__,
                        int(round(start - first)))
    else:
      project.trimClip(clip, part, int(round(self._snap(at, marks))))

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """Ends a drag, as one step of the history; ends a click of the
    right button, which opens its menu, or its rectangle, which chooses
    the clips it touches."""
    point = event.position()
    if event.button() == Qt.MouseButton.RightButton:
      band, self.__band_rect__ = self.__band_rect__, None
      self.__right_from__ = None
      if band is not None:
        adding = event.modifiers() & Qt.KeyboardModifier.ControlModifier
        self._chooseInBand(band, bool(adding))
        self.update()
      else:
        self.update()
        self._openContextMenu(point)
      return
    project, clip = self.getProject(), self.__drag_clip__
    if self.__drag_changed__:
      project.endChange()
    elif clip is not None and len(project.getSelection()) > 1:
      project.setSelected(clip)
    self.__drag_part__, self.__drag_clip__ = None, None
    self.__drag_changed__ = False

  def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
    """Edits the text of the title double clicked."""
    clip, part = self._findClipAt(event.position())
    if clip is not None and clip.getKind() == 'title':
      self._editTitle(clip)

  def wheelEvent(self, event: QWheelEvent) -> None:
    """Moves along the timeline, or zooms with Ctrl held."""
    steps = event.angleDelta().y() / 120.0
    if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
      self.zoom(1.25 ** steps, event.position().x())
      return
    shift = steps * 120.0 * 1e3 / self.__zoom__
    self.__scrolled_to__ = max(0.0, self.__scrolled_to__ - shift)
    self.update()

  def leaveEvent(self, event: QEvent) -> None:
    """The mouse left: the cursor is the arrow again."""
    self.setCursor(Qt.CursorShape.ArrowCursor)

  def dragEnterEvent(self, event: QDragEnterEvent) -> None:
    """Takes a file of the media, or files from outside, dragged in."""
    if self._readDropped(event.mimeData()) is None:
      event.ignore()
      return
    event.acceptProposedAction()

  def dragMoveEvent(self, event: QDragMoveEvent) -> None:
    """Shows where what is dragged would be put, snapped to the edges of
    the clips of the video track and the playhead."""
    dropped = self._readDropped(event.mimeData())
    if dropped is None:
      event.ignore()
      return
    length = 0
    if dropped[0] == 'media':
      length = self.getProject().getMedia()[dropped[1]].getLength()
    at = self.toTime(event.position().x())
    at = max(0.0, self._snap(at, self._findMarks('video'), length))
    self.__drop_mark__ = (at, length)
    event.accept()
    self.update()

  def dragLeaveEvent(self, event: QDragLeaveEvent) -> None:
    """What was dragged left: no mark."""
    self.__drop_mark__ = None
    self.update()

  def dropEvent(self, event: QDropEvent) -> None:
    """Puts the file of the media dropped where the mark is; files from
    outside are imported first, and put one after the other."""
    dropped = self._readDropped(event.mimeData())
    mark, self.__drop_mark__ = self.__drop_mark__, None
    if dropped is None:
      event.ignore()
      return
    at = mark[0] if mark is not None else max(
        0.0, self.toTime(event.position().x()))
    project = self.getProject()
    kind, what = dropped
    items = [project.getMedia()[what]] if kind == 'media' else []
    if kind == 'files' and self.__import_action__ is not None:
      items = self.__import_action__(what)
    for item in items:
      project.place(item, int(round(at)))
      at += item.getLength()
    event.acceptProposedAction()
    self.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
