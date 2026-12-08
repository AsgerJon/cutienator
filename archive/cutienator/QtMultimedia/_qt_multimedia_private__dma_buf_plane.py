"""
QtMultimediaPrivate::DmaBufPlane binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qdmabuftextureimporter_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::DmaBufPlane to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtMultimediaPrivate


class DmaBufPlane(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::DmaBufPlane: a plain Python
  object standing in front of one C++ QtMultimediaPrivate::DmaBufPlane.

  C++ hands a QtMultimediaPrivate::DmaBufPlane around as a copy, so every C++
  QtMultimediaPrivate::DmaBufPlane behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::DmaBufPlane yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtMultimediaPrivate::DmaBufPlane that Python can read are attributes, 5 in
  all: 'fd', 'offset', 'pitch', 'drmFormat', 'modifier'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::DmaBufPlane::~DmaBufPlane()': the destructor:
    Python removes its C++ QtMultimediaPrivate::DmaBufPlane by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::DmaBufPlane is created at the first use, not
    by 'QtMultimediaPrivate::DmaBufPlane(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::DmaBufPlane back gives a copy
    the ritual made for Python, in a new cute
    QtMultimediaPrivate::DmaBufPlane.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::DmaBufPlane'

  #  Qt's '~QtMultimediaPrivate::DmaBufPlane()'. Naming it makes this a value
  #  class: Python owns every C++ QtMultimediaPrivate::DmaBufPlane behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QtMultimediaPrivate11DmaBufPlaneD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMultimediaPrivate::DmaBufPlane, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fd = Field()
  offset = Field()
  pitch = Field()
  drmFormat = Field()
  modifier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fd.GET
  def _getFd(self) -> int:
    """
    Reads Qt's data member 'int QtMultimediaPrivate::DmaBufPlane::fd'.
    """
    #  reads the data member int QtMultimediaPrivate::DmaBufPlane::fd
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate11DmaBufPlane2fd',
    )

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QtMultimediaPrivate::DmaBufPlane::offset'.
    """
    #  reads the data member uint32_t
    #      QtMultimediaPrivate::DmaBufPlane::offset
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate11DmaBufPlane6offset',
    )

  @pitch.GET
  def _getPitch(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QtMultimediaPrivate::DmaBufPlane::pitch'.
    """
    #  reads the data member uint32_t QtMultimediaPrivate::DmaBufPlane::pitch
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate11DmaBufPlane5pitch',
    )

  @drmFormat.GET
  def _getDrmFormat(self) -> QtMultimediaPrivate.DRMFormat:
    """
    Reads Qt's data member 'QtMultimediaPrivate::DRMFormat
    QtMultimediaPrivate::DmaBufPlane::drmFormat'.
    """
    #  reads the data member DRMFormat
    #      QtMultimediaPrivate::DmaBufPlane::drmFormat
    return QtMultimediaPrivate.DRMFormat(self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate11DmaBufPlane9drmFormat',
    ))

  @modifier.GET
  def _getModifier(self) -> int:
    """
    Reads Qt's data member 'uint64_t
    QtMultimediaPrivate::DmaBufPlane::modifier'.
    """
    #  reads the data member uint64_t
    #      QtMultimediaPrivate::DmaBufPlane::modifier
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate11DmaBufPlane8modifier',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fd.SET
  def _setFd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtMultimediaPrivate::DmaBufPlane::fd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fd', value, int)
    #  writes the data member int QtMultimediaPrivate::DmaBufPlane::fd
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate11DmaBufPlane2fd', value,
    )

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QtMultimediaPrivate::DmaBufPlane::offset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member uint32_t
    #      QtMultimediaPrivate::DmaBufPlane::offset
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate11DmaBufPlane6offset', value,
    )

  @pitch.SET
  def _setPitch(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QtMultimediaPrivate::DmaBufPlane::pitch'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pitch', value, int)
    #  writes the data member uint32_t
    #      QtMultimediaPrivate::DmaBufPlane::pitch
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate11DmaBufPlane5pitch', value,
    )

  @drmFormat.SET
  def _setDrmFormat(self, value: QtMultimediaPrivate.DRMFormat) -> None:
    """
    Writes Qt's data member 'QtMultimediaPrivate::DRMFormat
    QtMultimediaPrivate::DmaBufPlane::drmFormat'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtMultimediaPrivate.DRMFormat):
      raise TypeException('drmFormat', value, QtMultimediaPrivate.DRMFormat)
    #  writes the data member DRMFormat
    #      QtMultimediaPrivate::DmaBufPlane::drmFormat
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate11DmaBufPlane9drmFormat',
        value.value,
    )

  @modifier.SET
  def _setModifier(self, value: int) -> None:
    """
    Writes Qt's data member 'uint64_t
    QtMultimediaPrivate::DmaBufPlane::modifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('modifier', value, int)
    #  writes the data member uint64_t
    #      QtMultimediaPrivate::DmaBufPlane::modifier
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate11DmaBufPlane8modifier', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DmaBufPlane:
    """
    Gives a new QtMultimediaPrivate::DmaBufPlane made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::DmaBufPlane of its own, which
    Python owns, holding what this one holds.
    """
    return DmaBufPlane(self)

  def __deepcopy__(self, memo: dict) -> DmaBufPlane:
    """As '__copy__': C++ copies a QtMultimediaPrivate::DmaBufPlane whole."""
    return DmaBufPlane(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::DmaBufPlane::DmaBufPlane()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufplane.html#DmaBufPlane
    """
    #  QtMultimediaPrivate::DmaBufPlane::DmaBufPlane()
    self._noteCreation(DmaBufPlane, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QtMultimediaPrivate11DmaBufPlaneC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DmaBufPlane) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::DmaBufPlane::DmaBufPlane(const
    QtMultimediaPrivate::DmaBufPlane &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufplane.html#DmaBufPlane

    Parameters
    ----------

    other : DmaBufPlane
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::DmaBufPlane, which stays Python's own.
    """
    #  QtMultimediaPrivate::DmaBufPlane::DmaBufPlane(const
    #      QtMultimediaPrivate::DmaBufPlane &other)
    self._noteCreation(DmaBufPlane, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate11DmaBufPlaneC1ERKS0_',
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
