"""Project is the work Cute Video edits: the files of media, the clips on
the timeline, the clip chosen, and the history of steps."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..cute_kit import History
from ._clip import Clip
from ._media_item import MediaItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  Listener = Callable[[], None]
  Snapshot = Tuple[Tuple[Clip, ...], Tuple[int, ...]]


class Project:
  """
  The work Cute Video edits: the files of media imported, and the clips
  on the timeline, each a stretch of a file or a title.

  The timeline
  ------------

  The video track holds the video and image clips; where two overlap,
  the one beginning later is shown. The title track holds the titles,
  each shown over the picture; overlapping titles are all shown.

  Changing it
  -----------

  Whatever changes the clips first calls 'beginChange' with the name of
  the step, which keeps them for 'undo', and 'endChange' when done. A
  drag on the timeline is one step: it begins at the press and ends at
  the release, moving the clip as the mouse moves.

  Telling the widgets
  -------------------

  cutienator has no signals yet, so the widgets hand the project plain
  Python functions through 'addListener', each called whenever the
  media, the clips or the clip chosen change.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __project_media__ = None
  __project_clips__ = None
  __project_listeners__ = None
  __selected_clips__ = None
  __project_history__ = None
  __file_path__ = None
  __is_modified__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getMedia(self) -> Tuple[MediaItem, ...]:
    """Gives the files of media, in the order imported."""
    return (*self.__project_media__,)

  def getClips(self, track: Optional[str] = None) -> Tuple[Clip, ...]:
    """Gives the clips, by where they begin, of one track, 'video' or
    'titles', or of both when none is named."""
    clips = sorted(self.__project_clips__, key=Clip.getStart)
    if track is None:
      return (*clips,)
    return (*(clip for clip in clips if clip.getTrack() == track),)

  def getPictureAt(self, at: float) -> Optional[Clip]:
    """Gives the clip of the video track shown at a time: of the clips
    on there, the one beginning last; None where there is none."""
    covering = [c for c in self.getClips('video') if c.covers(at)]
    return covering[-1] if covering else None

  def getTitlesAt(self, at: float) -> Tuple[Clip, ...]:
    """Gives the titles shown at a time."""
    return (*(c for c in self.getClips('titles') if c.covers(at)),)

  def getLength(self) -> int:
    """Gives where the last clip ends, 0 with no clips."""
    return max([0, *(clip.getEnd() for clip in self.__project_clips__)])

  def getSelection(self) -> Tuple[Clip, ...]:
    """Gives the clips chosen, by where they begin."""
    return (*sorted(self.__selected_clips__, key=Clip.getStart),)

  def getSelected(self) -> Optional[Clip]:
    """Gives the clip chosen where exactly one is, else None."""
    chosen = self.__selected_clips__
    return chosen[0] if len(chosen) == 1 else None

  def getHistory(self) -> History:
    """Gives the steps that can be undone and redone."""
    if self.__project_history__ is None:
      self.__project_history__ = History()
    return self.__project_history__

  def getFilePath(self) -> Optional[str]:
    """Gives the file of the project, or None before it is saved."""
    return self.__file_path__

  def isModified(self) -> bool:
    """Says whether the project changed since it was opened or saved."""
    return self.__is_modified__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSelection(self, clips: Any) -> None:
    """Chooses some clips, or none."""
    chosen = []  # type: List[Clip]
    for clip in clips:
      if clip not in self.__project_clips__:
        infoSpec = """The clip %s is not on the timeline."""
        raise ValueError(infoSpec % clip)
      if clip not in chosen:
        chosen.append(clip)
    self.__selected_clips__ = chosen
    self.noteChange()

  def setSelected(self, clip: Optional[Clip]) -> None:
    """Chooses one clip alone, or none."""
    self.setSelection(() if clip is None else (clip,))

  def toggleSelected(self, clip: Clip) -> None:
    """Adds a clip to those chosen, or takes it out of them."""
    chosen = [*self.__selected_clips__]
    if clip in chosen:
      chosen.remove(clip)
    else:
      chosen.append(clip)
    self.setSelection(chosen)

  def setFilePath(self, path: Optional[str]) -> None:
    """Notes the file of the project, and that it is saved there."""
    self.__file_path__ = path
    self.__is_modified__ = False
    self.noteChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def addListener(self, listener: Listener) -> None:
    """Has a function called whenever the project changes."""
    self.__project_listeners__.append(listener)

  def noteChange(self) -> None:
    """Tells every listener that the project changed."""
    for listener in self.__project_listeners__:
      listener()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Says how many files and clips there are, and how long it is."""
    infoSpec = """<Project: %d files, %d clips, %.1f s>"""
    return infoSpec % (len(self.__project_media__),
                       len(self.__project_clips__), self.getLength() / 1e3)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """An empty project."""
    self.__project_media__ = []  # type: List[MediaItem]
    self.__project_clips__ = []  # type: List[Clip]
    self.__project_listeners__ = []  # type: List[Listener]
    self.__selected_clips__ = []  # type: List[Clip]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def addMedia(self, item: MediaItem) -> None:
    """Adds a file of media. It is not a step of the history: undo
    leaves the files as they are."""
    if not isinstance(item, MediaItem):
      raise TypeException('item', item, MediaItem)
    self.__project_media__.append(item)
    self.noteChange()

  def load(self, media: List[MediaItem], clips: List[Clip],
           path: Optional[str]) -> None:
    """Holds the media and clips of an opened file, or nothing for a new
    project. The history is forgotten."""
    self.__project_media__ = [*media]
    self.__project_clips__ = [*clips]
    self.__selected_clips__ = []
    self.getHistory().clear()
    self.setFilePath(path)

  def _takeSnapshot(self) -> Snapshot:
    """Gives the clips as they are now, copied, and which are chosen."""
    clips = self.__project_clips__
    chosen = (*(clips.index(clip) for clip in self.__selected_clips__),)
    return (*(clip.copy() for clip in clips),), chosen

  def beginChange(self, name: str) -> None:
    """Keeps the clips as they are for 'undo', under the name of the
    step about to change them."""
    self.getHistory().record(name, self._takeSnapshot())
    self.__is_modified__ = True

  def endChange(self) -> None:
    """Tells the widgets that a step is done."""
    self.noteChange()

  def _step(self, step: Optional[Tuple[str, Any]]) -> Optional[str]:
    """Holds the clips a step of the history gave, and gives its name."""
    if step is None:
      return None
    name, (clips, chosen) = step
    self.__project_clips__ = [*clips]
    self.__selected_clips__ = [clips[index] for index in chosen]
    self.__is_modified__ = True
    self.noteChange()
    return name

  def undo(self) -> Optional[str]:
    """Undoes the latest step, and gives its name, or None."""
    return self._step(self.getHistory().undo(self._takeSnapshot()))

  def redo(self) -> Optional[str]:
    """Redoes the step undone last, and gives its name, or None."""
    return self._step(self.getHistory().redo(self._takeSnapshot()))

  def place(self, item: MediaItem, at: Optional[int] = None) -> Clip:
    """Puts a clip of a whole file on the video track, at a time, or at
    the end of the track when none is given, and chooses it."""
    if at is None:
      at = max([0, *(c.getEnd() for c in self.getClips('video'))])
    clip = Clip()
    clip.setKind(item.getKind(), item)
    clip.setPlace(at, 0, item.getLength())
    self.beginChange('Add Clip')
    self.__project_clips__.append(clip)
    self.__selected_clips__ = [clip]
    self.endChange()
    return clip

  def addTitle(self, at: int) -> Clip:
    """Puts a title of three seconds on the title track at a time, and
    chooses it."""
    clip = Clip()
    clip.setKind('title', None)
    clip.setPlace(at, 0, 3000)
    clip.setFades(400, 400)
    self.beginChange('Add Title')
    self.__project_clips__.append(clip)
    self.__selected_clips__ = [clip]
    self.endChange()
    return clip

  @staticmethod
  def _mergeSpans(clips: Any) -> List[Tuple[int, int]]:
    """Gives the stretches of time some clips take, those that overlap
    or touch made one, earliest first."""
    spans = []  # type: List[List[int]]
    for clip in sorted(clips, key=Clip.getStart):
      if spans and clip.getStart() <= spans[-1][1]:
        spans[-1][1] = max(spans[-1][1], clip.getEnd())
      else:
        spans.append([clip.getStart(), clip.getEnd()])
    return [(start, end) for start, end in spans]

  def removeClips(self, clips: Any, ripple: bool = False) -> None:
    """Takes clips off the timeline. A ripple delete also takes away the
    time they took: every clip after a stretch of time deleted moves
    back by as much, on every track, so no gap is left."""
    clips = [clip for clip in clips if clip in self.__project_clips__]
    if not clips:
      return
    self.beginChange('Ripple Delete' if ripple else 'Delete')
    spans = self._mergeSpans(clips)
    for clip in clips:
      self.__project_clips__.remove(clip)
    if ripple:
      for clip in self.__project_clips__:
        shift = sum(end - start for start, end in spans
                    if end <= clip.getStart())
        if shift:
          clip.setPlace(clip.getStart() - shift, clip.getInPoint(),
                        clip.getLength())
    self.__selected_clips__ = []
    self.endChange()

  def remove(self, clip: Clip) -> None:
    """Takes one clip off the timeline, leaving its time empty."""
    self.removeClips((clip,))

  def split(self, clip: Clip, at: int) -> Optional[Clip]:
    """Cuts a clip in two at a time within it, and gives the second
    half, chosen; gives None where the time is not within the clip."""
    if not clip.getStart() + Clip.SHORTEST <= at <= (
        clip.getEnd() - Clip.SHORTEST):
      return None
    self.beginChange('Split Clip')
    second = clip.copy()
    first = at - clip.getStart()
    second.setPlace(at, clip.getInPoint() + first, clip.getLength() - first)
    clip.setPlace(clip.getStart(), clip.getInPoint(), first)
    fadeIn, fadeOut = clip.getFades()
    clip.setFades(fadeIn, 0)
    second.setFades(0, fadeOut)
    self.__project_clips__.append(second)
    self.__selected_clips__ = [second]
    self.endChange()
    return second

  def moveClip(self, clip: Clip, start: int) -> None:
    """Moves a clip to begin at a time, within a step begun already."""
    clip.setPlace(start, clip.getInPoint(), clip.getLength())
    self.noteChange()

  def moveClips(self, clips: Any, starts: Any, shift: int) -> None:
    """Moves clips together, within a step begun already: each to where
    it began, of 'starts', and a shift on, no clip before the start of
    the timeline."""
    shift = max(shift, -min(starts))
    for clip, start in zip(clips, starts):
      clip.setPlace(start + shift, clip.getInPoint(), clip.getLength())
    self.noteChange()

  def trimClip(self, clip: Clip, edge: str, at: int) -> None:
    """Moves the 'start' or the 'end' edge of a clip to a time, within a
    step begun already. A video clip reaches no further than its file:
    not before its first frame, nor after its last."""
    start, end, inPoint = clip.getStart(), clip.getEnd(), clip.getInPoint()
    media = clip.getMedia()
    if edge == 'start':
      at = min(at, end - Clip.SHORTEST)
      if clip.getKind() == 'video':
        at = max(at, start - inPoint)
        inPoint += at - start
      clip.setPlace(at, inPoint, end - at)
    else:
      at = max(at, start + Clip.SHORTEST)
      if clip.getKind() == 'video':
        at = min(at, start + media.getLength() - inPoint)
      clip.setPlace(start, inPoint, at - start)
    self.noteChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
