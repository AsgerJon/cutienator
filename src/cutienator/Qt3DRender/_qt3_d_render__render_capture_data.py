"""
Qt3DRender::RenderCaptureData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::RenderCaptureData to be private: it declares the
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


class RenderCaptureData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::RenderCaptureData: a plain Python object
  standing in front of one C++ Qt3DRender::RenderCaptureData.

  C++ hands a Qt3DRender::RenderCaptureData around as a copy, so every C++
  Qt3DRender::RenderCaptureData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::RenderCaptureData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::RenderCaptureData that Python can read are attributes, 2 in
  all: 'image', 'captureId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::RenderCaptureData::~RenderCaptureData()': the
    destructor: Python removes its C++ Qt3DRender::RenderCaptureData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::RenderCaptureData is created at the first use, not by
    'Qt3DRender::RenderCaptureData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::RenderCaptureData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::RenderCaptureData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::RenderCaptureData'

  #  Qt's '~Qt3DRender::RenderCaptureData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::RenderCaptureData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender17RenderCaptureDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::RenderCaptureData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  image = Field()
  captureId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @image.GET
  def _getImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage Qt3DRender::RenderCaptureData::image' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::RenderCaptureData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QImage Qt3DRender::RenderCaptureData::image
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17RenderCaptureData5image',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @captureId.GET
  def _getCaptureId(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::RenderCaptureData::captureId'.
    """
    #  reads the data member int Qt3DRender::RenderCaptureData::captureId
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17RenderCaptureData9captureId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @image.SET
  def _setImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage Qt3DRender::RenderCaptureData::image'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('image', value, QImage)
    #  writes the data member QImage Qt3DRender::RenderCaptureData::image
    self.uglySide.call(
        'ritual_set_10Qt3DRender17RenderCaptureData5image',
        self._valueOf(value),
    )

  @captureId.SET
  def _setCaptureId(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::RenderCaptureData::captureId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('captureId', value, int)
    #  writes the data member int Qt3DRender::RenderCaptureData::captureId
    self.uglySide.call(
        'ritual_set_10Qt3DRender17RenderCaptureData9captureId', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RenderCaptureData:
    """
    Gives a new Qt3DRender::RenderCaptureData made by Qt's copy constructor:
    a C++ Qt3DRender::RenderCaptureData of its own, which Python owns,
    holding what this one holds.
    """
    return RenderCaptureData(self)

  def __deepcopy__(self, memo: dict) -> RenderCaptureData:
    """As '__copy__': C++ copies a Qt3DRender::RenderCaptureData whole."""
    return RenderCaptureData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RenderCaptureData::RenderCaptureData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-rendercapturedata.html
    """
    #  Qt3DRender::RenderCaptureData::RenderCaptureData()
    self._noteCreation(RenderCaptureData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17RenderCaptureDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RenderCaptureData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RenderCaptureData::RenderCaptureData(const
    Qt3DRender::RenderCaptureData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-rendercapturedata.html

    Parameters
    ----------

    other : RenderCaptureData
      Passed on as a value: Qt reads the C++ Qt3DRender::RenderCaptureData,
      which stays Python's own.
    """
    #  Qt3DRender::RenderCaptureData::RenderCaptureData(const
    #      Qt3DRender::RenderCaptureData &other)
    self._noteCreation(RenderCaptureData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17RenderCaptureDataC1ERKS0_',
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
