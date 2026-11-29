"""Transport plays a project of Cute Video: it keeps the playhead, moves
it while playing, and has the frames at it ready for the preview."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QObject

from ._frame_bank import FrameBank

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional

  from cutienator.QtCore import QTimerEvent
  from cutienator.QtGui import QImage

  from ._clip import Clip
  from ._project import Project

  Listener = Callable[[], None]


class Transport(QObject):
  """
  The playhead of a project, and playing it.

  A tick at a time
  ----------------

  'timerEvent', a function Qt calls itself, written anew here, ticks
  every 15 milliseconds; cutienator has no signals yet, so the frames
  are asked for at each tick, not announced.

  - Paused, a tick seeks the file of the video clip at the playhead to
    its time, and takes its frame once the sink shows it; from then on
    the ticks do nothing, until the playhead or the project changes.
  - Playing, the file of the video clip at the playhead plays, with its
    sound, and its player is the clock: the playhead follows where the
    player is. Where no video clip is, as on a still image or between
    clips, the clock on the wall moves the playhead. At the end of a
    clip, the next tick finds the next one and plays it.

  Whenever the playhead or a frame changes, the functions handed to
  'addListener' are called, as the preview and the timeline hand them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How often the transport ticks, in milliseconds.
  TICK = 15

  #  Fallback Variables

  #  Private Variables
  __transport_project__ = None
  __transport_listeners__ = None
  __frame_bank__ = None
  __playhead_time__ = 0.0
  __is_playing__ = False
  __tick_time__ = 0.0
  #  The video clip whose file plays, while playing.
  __active_clip__ = None
  __shown_frames__ = None
  #  The clip and the time of the file whose frame is shown while
  #  paused, so the ticks that follow have nothing to do.
  __settled_at__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> Project:
    """Gives the project played."""
    if self.__transport_project__ is None:
      raise MissingVariable(self, '__transport_project__', object)
    return self.__transport_project__

  def getPlayhead(self) -> float:
    """Gives where the playhead is, in milliseconds."""
    return self.__playhead_time__

  def isPlaying(self) -> bool:
    """Says whether the project plays."""
    return self.__is_playing__

  def getFrames(self) -> Dict[Clip, QImage]:
    """Gives the frames of the video clips at the playhead, as far as
    they are shown yet."""
    return self.__shown_frames__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setProject(self, project: Project) -> None:
    """Plays a project, and is told when it changes."""
    self.__transport_project__ = project
    project.addListener(self._noteProject)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def addListener(self, listener: Listener) -> None:
    """Has a function called whenever the playhead or a frame changes."""
    self.__transport_listeners__.append(listener)

  def _noteChange(self) -> None:
    """Tells every listener."""
    for listener in self.__transport_listeners__:
      listener()

  def _noteProject(self) -> None:
    """The project changed: frames of clips no longer at the playhead
    are let go, and the playhead stays within the project."""
    self.__settled_at__ = None
    at = self.getPlayhead()
    self.__shown_frames__ = {
        clip: image for clip, image in self.__shown_frames__.items()
        if clip in self.getProject().getClips() and clip.covers(at)}
    self.__active_clip__ = None
    self._noteChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QObject] = None) -> None:
    """A transport at the start, paused, ticking."""
    super().__init__(parent)
    self.__transport_listeners__ = []  # type: List[Listener]
    self.__shown_frames__ = {}  # type: Dict[Clip, QImage]
    self.__frame_bank__ = FrameBank()
    self.__frame_bank__.setSound(True)
    self.__tick_time__ = time.perf_counter()
    self.startTimer(self.TICK)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def seek(self, at: float) -> None:
    """Moves the playhead to a time, within the project; playing goes on
    from there."""
    length = self.getProject().getLength()
    self.__playhead_time__ = min(max(0.0, float(at)), float(length))
    if self.__active_clip__ is not None:
      self.__frame_bank__.pauseAll()
      self.__active_clip__ = None
    self._noteChange()

  def step(self, frames: int) -> None:
    """Pauses, and moves the playhead a number of frames of 30 a second
    on, or back for a negative number."""
    self.pause()
    self.seek(self.getPlayhead() + frames * 1000.0 / 30.0)

  def play(self) -> None:
    """Plays from the playhead, or from the start when it is at the
    end."""
    if self.getPlayhead() >= self.getProject().getLength():
      self.__playhead_time__ = 0.0
    self.__is_playing__ = True
    self.__active_clip__ = None
    self.__tick_time__ = time.perf_counter()
    self._noteChange()

  def pause(self) -> None:
    """Pauses where the playhead is."""
    self.__is_playing__ = False
    self.__active_clip__ = None
    self.__frame_bank__.pauseAll()
    self._noteChange()

  def toggle(self) -> None:
    """Plays when paused, pauses when playing."""
    if self.isPlaying():
      self.pause()
    else:
      self.play()

  def _advance(self, elapsed: float) -> None:
    """Moves the playhead while playing: by the player of the video clip
    at it, else by the clock on the wall."""
    project, at = self.getProject(), self.getPlayhead()
    clip = project.getPictureAt(at)
    if clip is not None and clip.getKind() == 'video':
      source = self.__frame_bank__.get(clip.getMedia())
      if clip is not self.__active_clip__:
        self.__frame_bank__.pauseAll()
        source.setMuted(clip.isMuted())
        source.play(clip.getSourceTime(at))
        self.__active_clip__ = clip
        at += elapsed
      else:
        at = clip.getStart() + source.getPosition() - clip.getInPoint()
        at = max(at, self.getPlayhead())
      at = min(at, float(clip.getEnd()))
    else:
      if self.__active_clip__ is not None:
        self.__frame_bank__.pauseAll()
        self.__active_clip__ = None
      at += elapsed
    if at >= project.getLength():
      at = float(project.getLength())
      self.__playhead_time__ = at
      self.pause()
    self.__playhead_time__ = at

  def _gather(self) -> bool:
    """Takes the frame of the video clip at the playhead, seeking it when
    paused, and gives whether it changed."""
    at = self.getPlayhead()
    clip = self.getProject().getPictureAt(at)
    if clip is None or clip.getKind() != 'video':
      return False
    wanted = clip.getSourceTime(at)
    if not self.isPlaying() and self.__settled_at__ == (clip, wanted):
      return False
    source = self.__frame_bank__.get(clip.getMedia())
    if not self.isPlaying():
      source.seek(wanted)
      if not source.isShowing(wanted):
        return False
    image = source.takeImage()
    if not self.isPlaying() and image is not None:
      self.__settled_at__ = (clip, wanted)
    if image is None or self.__shown_frames__.get(clip) is image:
      return False
    self.__shown_frames__ = {clip: image}
    return True

  def tick(self) -> None:
    """Moves the playhead while playing, takes the frame at it, and
    tells the listeners when either changed."""
    if self.__transport_project__ is None:
      return
    now = time.perf_counter()
    elapsed, self.__tick_time__ = (now - self.__tick_time__) * 1e3, now
    before = self.getPlayhead()
    if self.isPlaying():
      self._advance(elapsed)
    if self._gather() or self.getPlayhead() != before:
      self._noteChange()

  def close(self) -> None:
    """Stops playing and closes the files opened."""
    self.pause()
    self.__frame_bank__.close()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def timerEvent(self, event: QTimerEvent) -> None:
    """Qt's timer ticked."""
    self.tick()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
