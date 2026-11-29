"""Clip is one clip on the timeline of Cute Video: a stretch of a video,
a still image, or a title."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ._media_item import MediaItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


class Clip:
  """
  One clip on the timeline, of one of three kinds:

  - 'video': a stretch of a video file, from 'inPoint' on, on the video
    track, with its sound unless muted.
  - 'image': a still image, on the video track.
  - 'title': a line of text over the picture, on the title track.

  Every time is in milliseconds: 'start' on the timeline, 'inPoint' in
  the file, 'length' on both. A clip fades in from black and out to
  black over 'fadeIn' and 'fadeOut', a title from and to nothing.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def fromRecord(record: Dict[str, Any], media: List[MediaItem]) -> Clip:
    """Gives the clip a record of 'toRecord' describes, its media found
    by index in a list."""
    clip = Clip()
    index = record.get('media')
    clip.setKind(record['kind'], None if index is None else media[index])
    clip.setPlace(int(record['start']), int(record['inPoint']),
                  int(record['length']))
    clip.setMuted(bool(record.get('muted', False)))
    clip.setFades(int(record.get('fadeIn', 0)),
                  int(record.get('fadeOut', 0)))
    clip.setTitle(str(record.get('text', 'Title')),
                  float(record.get('textSize', 8.0)),
                  int(record.get('textColor', 0xffffffff)),
                  float(record.get('textHeight', 80.0)))
    return clip

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The shortest a clip can be.
  SHORTEST = 40

  #  Fallback Variables

  #  Private Variables
  __clip_kind__ = 'title'
  __clip_media__ = None
  __clip_start__ = 0
  __in_point__ = 0
  __clip_length__ = 3000
  __clip_muted__ = False
  __fade_in__ = 0
  __fade_out__ = 0
  __title_text__ = 'Title'
  __text_size__ = 8.0
  __text_color__ = 0xffffffff
  __text_height__ = 80.0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKind(self) -> str:
    """Gives 'video', 'image' or 'title'."""
    return self.__clip_kind__

  def getMedia(self) -> Optional[MediaItem]:
    """Gives the file of a video or an image clip, None for a title."""
    return self.__clip_media__

  def getTrack(self) -> str:
    """Gives 'titles' for a title, and 'video' for any other clip."""
    return 'titles' if self.__clip_kind__ == 'title' else 'video'

  def getStart(self) -> int:
    """Gives where the clip begins on the timeline."""
    return self.__clip_start__

  def getEnd(self) -> int:
    """Gives where the clip ends on the timeline."""
    return self.__clip_start__ + self.__clip_length__

  def getInPoint(self) -> int:
    """Gives where in its video file the clip begins."""
    return self.__in_point__

  def getLength(self) -> int:
    """Gives how long the clip is."""
    return self.__clip_length__

  def getSourceTime(self, at: float) -> float:
    """Gives the time in the file shown at a time of the timeline."""
    return self.__in_point__ + at - self.__clip_start__

  def covers(self, at: float) -> bool:
    """Says whether the clip is on at a time of the timeline."""
    return self.getStart() <= at < self.getEnd()

  def isMuted(self) -> bool:
    """Says whether the sound of a video clip is left out."""
    return self.__clip_muted__

  def getFades(self) -> Tuple[int, int]:
    """Gives how long the clip fades in and out."""
    return self.__fade_in__, self.__fade_out__

  def getOpacity(self, at: float) -> float:
    """Gives how much of the clip shows at a time of the timeline, as its
    fades say: 0.0 at the dark ends of a fade, 1.0 elsewhere."""
    into, left = at - self.getStart(), self.getEnd() - at
    opacity = 1.0
    if self.__fade_in__ > 0:
      opacity = min(opacity, max(0.0, into / self.__fade_in__))
    if self.__fade_out__ > 0:
      opacity = min(opacity, max(0.0, left / self.__fade_out__))
    return opacity

  def getText(self) -> str:
    """Gives the text of a title."""
    return self.__title_text__

  def getTextSize(self) -> float:
    """Gives the height of the letters of a title, in percent of the
    height of the picture."""
    return self.__text_size__

  def getTextColor(self) -> int:
    """Gives the color of a title, as Qt's number of its red, green, blue
    and alpha."""
    return self.__text_color__

  def getTextHeight(self) -> float:
    """Gives where a title stands, in percent of the height of the
    picture, from the top."""
    return self.__text_height__

  def getName(self) -> str:
    """Gives what the timeline writes on the clip."""
    if self.__clip_kind__ == 'title':
      return self.__title_text__
    return self.__clip_media__.getName()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setKind(self, kind: str, media: Optional[MediaItem]) -> None:
    """Sets the kind of the clip, and its file, None for a title."""
    if kind not in ('video', 'image', 'title'):
      infoSpec = """A clip is a 'video', an 'image' or a 'title', not %r."""
      raise ValueError(infoSpec % kind)
    if (kind == 'title') != (media is None):
      infoSpec = """A clip of the kind %r takes %s."""
      raise ValueError(infoSpec % (
          kind, 'no file' if kind == 'title' else 'a file'))
    if media is not None and not isinstance(media, MediaItem):
      raise TypeException('media', media, MediaItem)
    self.__clip_kind__ = kind
    self.__clip_media__ = media

  def setPlace(self, start: int, inPoint: int, length: int) -> None:
    """Sets where the clip begins on the timeline and in its file, and
    how long it is, at least one frame of 'SHORTEST'."""
    self.__clip_start__ = max(0, int(start))
    self.__in_point__ = max(0, int(inPoint))
    self.__clip_length__ = max(self.SHORTEST, int(length))

  def setMuted(self, muted: bool) -> None:
    """Leaves the sound of a video clip out, or puts it back."""
    self.__clip_muted__ = bool(muted)

  def setFades(self, fadeIn: int, fadeOut: int) -> None:
    """Sets how long the clip fades in and out."""
    self.__fade_in__ = max(0, int(fadeIn))
    self.__fade_out__ = max(0, int(fadeOut))

  def setTitle(self, text: str, size: float, color: int,
               height: float) -> None:
    """Sets the text of a title, the height of its letters and where it
    stands, both in percent of the height of the picture, and its color
    as Qt's number."""
    self.__title_text__ = text
    self.__text_size__ = min(40.0, max(2.0, float(size)))
    self.__text_color__ = int(color)
    self.__text_height__ = min(100.0, max(0.0, float(height)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Names the clip and where it is."""
    infoSpec = """<Clip %s '%s', %.2f s to %.2f s>"""
    return infoSpec % (self.getKind(), self.getName(),
                       self.getStart() / 1000.0, self.getEnd() / 1000.0)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def copy(self) -> Clip:
    """Gives a clip like this one."""
    clip = Clip()
    clip.setKind(self.getKind(), self.getMedia())
    clip.setPlace(self.getStart(), self.getInPoint(), self.getLength())
    clip.setMuted(self.isMuted())
    clip.setFades(*self.getFades())
    clip.setTitle(self.getText(), self.getTextSize(), self.getTextColor(),
                  self.getTextHeight())
    return clip

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toRecord(self, media: List[MediaItem]) -> Dict[str, Any]:
    """Gives the clip as plain values, its file as its index in a list
    of media, for a file of a project."""
    record = dict(kind=self.getKind(), start=self.getStart(),
                  inPoint=self.getInPoint(), length=self.getLength(),
                  muted=self.isMuted(), fadeIn=self.getFades()[0],
                  fadeOut=self.getFades()[1])
    if self.getMedia() is not None:
      record['media'] = media.index(self.getMedia())
    else:
      record.update(text=self.getText(), textSize=self.getTextSize(),
                    textColor=self.getTextColor(),
                    textHeight=self.getTextHeight())
    return record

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
