"""ProjectFile reads and writes the files of a project of Cute Video,
'.cutevideo'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import tempfile
from typing import TYPE_CHECKING

from ._clip import Clip
from ._media_probe import MediaProbe

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  from ._media_item import MediaItem
  from ._project import Project


class ProjectFile:
  """
  The file of a project of Cute Video, ending in '.cutevideo': a JSON
  file naming the kind of file and its version, the full path of each
  file of media, and each clip, as 'Clip.toRecord' gives it. The media
  stay where they are: the project names them, and opening it reads
  them again with 'MediaProbe'.

  A file is written beside the one it replaces first, and put in its
  place when whole, so a failed save leaves the old file as it was.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def write(cls, project: Project, path: str) -> None:
    """
    Writes a project to a file.

    Raises
    ------

    OSError
      The file could not be written; the old one is as it was.
    """
    media = [*project.getMedia()]
    record = dict(
        format=cls.FORMAT_NAME, version=cls.VERSION,
        media=[dict(path=item.getPath()) for item in media],
        clips=[clip.toRecord(media) for clip in project.getClips()])
    folder = os.path.dirname(os.path.abspath(path))
    handle, written = tempfile.mkstemp(suffix=cls.SUFFIX, dir=folder)
    try:
      with os.fdopen(handle, 'w', encoding='utf-8') as file:
        json.dump(record, file, indent=1)
      os.replace(written, path)
    except BaseException:
      if os.path.exists(written):
        os.remove(written)
      raise

  @classmethod
  def _readRecord(cls, path: str) -> Dict[str, Any]:
    """
    Gives what a file holds, checked.

    Raises
    ------

    ValueError
      It is no file of a project of Cute Video, or of a newer version.
    """
    try:
      with open(path, encoding='utf-8') as file:
        record = json.load(file)
    except (UnicodeDecodeError, json.JSONDecodeError):
      infoSpec = """'%s' is no file of a project of Cute Video."""
      raise ValueError(infoSpec % path) from None
    if not isinstance(record, dict) or (
        record.get('format') != cls.FORMAT_NAME):
      infoSpec = """'%s' is no file of a project of Cute Video."""
      raise ValueError(infoSpec % path)
    if record.get('version', 0) > cls.VERSION:
      infoSpec = """'%s' is of version %s of the files of Cute Video, and
      this Cute Video reads version %d and before."""
      info = infoSpec % (path, record['version'], cls.VERSION)
      raise ValueError(' '.join(info.split()))
    return record

  @classmethod
  def read(cls, path: str) -> Tuple[List[MediaItem], List[Clip]]:
    """
    Reads a file of a project, and gives its media, read again from
    their files, and its clips.

    Raises
    ------

    OSError
      The file cannot be read, or a file of media is gone or cannot be
      read; the message names each that is gone.

    ValueError
      It is no file of a project of Cute Video, or a broken one.
    """
    record = cls._readRecord(path)
    paths = [str(entry['path']) for entry in record.get('media', ())]
    gone = [one for one in paths if not os.path.isfile(one)]
    if gone:
      infoSpec = """The project '%s' names files of media that are not
      there: %s"""
      info = infoSpec % (path, ', '.join(gone))
      raise OSError(' '.join(info.split()))
    media = [MediaProbe.probe(one) for one in paths]
    try:
      clips = [Clip.fromRecord(entry, media)
               for entry in record.get('clips', ())]
    except (KeyError, IndexError, TypeError, ValueError) as error:
      infoSpec = """The project '%s' holds a broken clip: %s"""
      raise ValueError(infoSpec % (path, error)) from None
    return media, clips

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FORMAT_NAME = 'cutevideo'
  VERSION = 1
  SUFFIX = '.cutevideo'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
