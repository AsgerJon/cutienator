"""
VideoTransformation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qvideotransformation_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means VideoTransformation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtVideo


class VideoTransformation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's VideoTransformation: a plain Python object standing
  in front of one C++ VideoTransformation.

  C++ hands a VideoTransformation around as a copy, so every C++
  VideoTransformation behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's VideoTransformation that has a ritual and that
  Python can call so far, 5 names in all: 'rotate', 'mirrorHorizontally',
  'mirrorVertically', 'rotationIndex', 'appendRotation'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  VideoTransformation that Python can read are attributes, 2 in all:
  'rotation', 'mirroredHorizontallyAfterRotation'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'VideoTransformation::~VideoTransformation()': the destructor:
    Python removes its C++ VideoTransformation by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ VideoTransformation is created at the first use, not by
    'VideoTransformation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a VideoTransformation back gives a copy the ritual made
    for Python, in a new cute VideoTransformation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'VideoTransformation'

  #  Qt's '~VideoTransformation()'. Naming it makes this a value class:
  #  Python owns every C++ VideoTransformation behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19VideoTransformationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's VideoTransformation, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rotation = Field()
  mirroredHorizontallyAfterRotation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rotation.GET
  def _getRotation(self) -> QtVideo.Rotation:
    """
    Reads Qt's data member 'QtVideo::Rotation VideoTransformation::rotation'.
    """
    #  reads the data member QtVideo::Rotation VideoTransformation::rotation
    return QtVideo.Rotation(self.uglySide.call(
        'ritual_get_19VideoTransformation8rotation',
    ))

  @mirroredHorizontallyAfterRotation.GET
  def _getMirroredHorizontallyAfterRotation(self) -> bool:
    """
    Reads Qt's data member 'bool
    VideoTransformation::mirroredHorizontallyAfterRotation'.
    """
    #  reads the data member bool
    #      VideoTransformation::mirroredHorizontallyAfterRotation
    return self.uglySide.call(
        'ritual_get_19VideoTransformation33mirroredHorizontallyAfterRotatio'
        'n',
    )

  def rotationIndex(self) -> int:
    """
    Calls Qt's 'int VideoTransformation::rotationIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/videotransformation.html#rotationIndex
    """
    #  int VideoTransformation::rotationIndex() const
    return self.uglySide.call(
        'ritual_ZNK19VideoTransformation13rotationIndexEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rotation.SET
  def _setRotation(self, value: QtVideo.Rotation) -> None:
    """
    Writes Qt's data member 'QtVideo::Rotation
    VideoTransformation::rotation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtVideo.Rotation):
      raise TypeException('rotation', value, QtVideo.Rotation)
    #  writes the data member QtVideo::Rotation VideoTransformation::rotation
    self.uglySide.call(
        'ritual_set_19VideoTransformation8rotation', value.value,
    )

  @mirroredHorizontallyAfterRotation.SET
  def _setMirroredHorizontallyAfterRotation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    VideoTransformation::mirroredHorizontallyAfterRotation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mirroredHorizontallyAfterRotation', value, bool)
    #  writes the data member bool
    #      VideoTransformation::mirroredHorizontallyAfterRotation
    self.uglySide.call(
        'ritual_set_19VideoTransformation33mirroredHorizontallyAfterRotatio'
        'n',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> VideoTransformation:
    """
    Gives a new VideoTransformation made by Qt's copy constructor: a C++
    VideoTransformation of its own, which Python owns, holding what this one
    holds.
    """
    return VideoTransformation(self)

  def __deepcopy__(self, memo: dict) -> VideoTransformation:
    """As '__copy__': C++ copies a VideoTransformation whole."""
    return VideoTransformation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'VideoTransformation::VideoTransformation()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/videotransformation.html#VideoTransformation
    """
    #  VideoTransformation::VideoTransformation()
    self._noteCreation(VideoTransformation, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19VideoTransformationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: VideoTransformation) -> None:
    """
    Notes what was given, for Qt's
    'VideoTransformation::VideoTransformation(const VideoTransformation
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/videotransformation.html#VideoTransformation

    Parameters
    ----------

    other : VideoTransformation
      Passed on as a value: Qt reads the C++ VideoTransformation, which stays
      Python's own.
    """
    #  VideoTransformation::VideoTransformation(const VideoTransformation
    #      &other)
    self._noteCreation(VideoTransformation, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19VideoTransformationC1ERKS_',
        self._valueOf(other),
    ))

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

  @overload(QtVideo.Rotation)
  def rotate(self, rotation: QtVideo.Rotation) -> None:
    """
    Calls Qt's 'void VideoTransformation::rotate(QtVideo::Rotation
    rotation)'.

    Qt's own words: https://doc.qt.io/qt-6/videotransformation.html#rotate

    Parameters
    ----------

    rotation : QtVideo.Rotation
      Passed on as its number.
    """
    #  void VideoTransformation::rotate(QtVideo::Rotation rotation)
    self.uglySide.call(
        'ritual_ZN19VideoTransformation6rotateEN7QtVideo8RotationE',
        rotation.value,
    )

  @overload()
  @overload(bool)
  def mirrorHorizontally(self, mirror: bool = True) -> None:
    """
    Calls Qt's 'void VideoTransformation::mirrorHorizontally(bool mirror)'.

    Qt's own words:
    https://doc.qt.io/qt-6/videotransformation.html#mirrorHorizontally

    Parameters
    ----------

    mirror : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void VideoTransformation::mirrorHorizontally(bool mirror)
    self.uglySide.call(
        'ritual_ZN19VideoTransformation18mirrorHorizontallyEb', mirror,
    )

  @overload()
  @overload(bool)
  def mirrorVertically(self, mirror: bool = True) -> None:
    """
    Calls Qt's 'void VideoTransformation::mirrorVertically(bool mirror)'.

    Qt's own words:
    https://doc.qt.io/qt-6/videotransformation.html#mirrorVertically

    Parameters
    ----------

    mirror : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void VideoTransformation::mirrorVertically(bool mirror)
    self.uglySide.call(
        'ritual_ZN19VideoTransformation16mirrorVerticallyEb', mirror,
    )

  @overload(int)
  def appendRotation(self, angle: int) -> None:
    """
    Calls Qt's 'void VideoTransformation::appendRotation(quint32 angle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/videotransformation.html#appendRotation

    Parameters
    ----------

    angle : int
      Passed on as it is.
    """
    #  void VideoTransformation::appendRotation(quint32 angle)
    self.uglySide.call(
        'ritual_ZN19VideoTransformation14appendRotationEj', angle,
    )
