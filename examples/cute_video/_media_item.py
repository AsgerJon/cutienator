"""MediaItem is one file of the media of a project of Cute Video: a video,
or a still image, as it was found when imported."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from cutienator.QtGui import QImage


class MediaItem:
  """
  One file of the media of a project: a video, with or without sound, or
  a still image; its length, its size, and a small picture of it. A clip
  on the timeline shows a stretch of one. 'MediaProbe' makes them.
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
  __media_path__ = None
  __media_kind__ = None
  __media_length__ = 0
  __media_size__ = (0, 0)
  __has_sound__ = False
  __media_thumbnail__ = None
  __media_image__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPath(self) -> str:
    """Gives the full path of the file."""
    if self.__media_path__ is None:
      raise MissingVariable(self, '__media_path__', str)
    return self.__media_path__

  def getName(self) -> str:
    """Gives the name of the file, without its folder."""
    return os.path.basename(self.getPath())

  def getKind(self) -> str:
    """Gives 'video' or 'image'."""
    if self.__media_kind__ is None:
      raise MissingVariable(self, '__media_kind__', str)
    return self.__media_kind__

  def isVideo(self) -> bool:
    """Says whether the file is a video."""
    return self.getKind() == 'video'

  def getLength(self) -> int:
    """Gives how long the video is, in milliseconds; for an image, how
    long a clip of it is at first."""
    return self.__media_length__

  def getSize(self) -> Tuple[int, int]:
    """Gives the width and the height of its pictures."""
    return self.__media_size__

  def hasSound(self) -> bool:
    """Says whether the file has sound."""
    return self.__has_sound__

  def getThumbnail(self) -> Optional[QImage]:
    """Gives a small picture of it, or None when there is none."""
    return self.__media_thumbnail__

  def getImage(self) -> Optional[QImage]:
    """Gives the picture of a still image, whole, or None for a video."""
    return self.__media_image__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFile(self, path: str, kind: str) -> None:
    """Sets the file and its kind, 'video' or 'image'."""
    if kind not in ('video', 'image'):
      infoSpec = """A file of media is a 'video' or an 'image', not %r."""
      raise ValueError(infoSpec % kind)
    self.__media_path__ = os.path.abspath(path)
    self.__media_kind__ = kind

  def setFacts(self, length: int, size: Tuple[int, int],
               sound: bool) -> None:
    """Sets its length in milliseconds, its size and whether it has
    sound."""
    self.__media_length__ = int(length)
    self.__media_size__ = (int(size[0]), int(size[1]))
    self.__has_sound__ = bool(sound)

  def setThumbnail(self, thumbnail: QImage) -> None:
    """Sets its small picture."""
    self.__media_thumbnail__ = thumbnail

  def setImage(self, image: QImage) -> None:
    """Sets the picture of a still image."""
    self.__media_image__ = image

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Names the file, its kind and its length."""
    infoSpec = """<MediaItem %s '%s', %.1f s>"""
    return infoSpec % (self.getKind(), self.getName(),
                       self.getLength() / 1000.0)

  __repr__ = __str__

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
