"""
Qt3DRender::QCameraLensData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qcameralens_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QCameraLensData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCameraLensData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QCameraLensData: a plain Python object
  standing in front of one C++ Qt3DRender::QCameraLensData.

  C++ hands a Qt3DRender::QCameraLensData around as a copy, so every C++
  Qt3DRender::QCameraLensData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QCameraLensData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QCameraLensData that Python can read are attributes, 2 in all:
  'projectionMatrix', 'exposure'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QCameraLensData::~QCameraLensData()': the destructor:
    Python removes its C++ Qt3DRender::QCameraLensData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QCameraLensData is created at the first use, not by
    'Qt3DRender::QCameraLensData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QCameraLensData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QCameraLensData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QCameraLensData'

  #  Qt's '~Qt3DRender::QCameraLensData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QCameraLensData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender15QCameraLensDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QCameraLensData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  projectionMatrix = Field()
  exposure = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @projectionMatrix.GET
  def _getProjectionMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DRender::QCameraLensData::projectionMatrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QCameraLensData. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DRender::QCameraLensData::projectionMatrix
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender15QCameraLensData16projectionMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @exposure.GET
  def _getExposure(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QCameraLensData::exposure'.
    """
    #  reads the data member float Qt3DRender::QCameraLensData::exposure
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15QCameraLensData8exposure',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @projectionMatrix.SET
  def _setProjectionMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DRender::QCameraLensData::projectionMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('projectionMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DRender::QCameraLensData::projectionMatrix
    self.uglySide.call(
        'ritual_set_10Qt3DRender15QCameraLensData16projectionMatrix',
        self._valueOf(value),
    )

  @exposure.SET
  def _setExposure(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::QCameraLensData::exposure'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('exposure', value, int, float)
    #  writes the data member float Qt3DRender::QCameraLensData::exposure
    self.uglySide.call(
        'ritual_set_10Qt3DRender15QCameraLensData8exposure', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCameraLensData:
    """
    Gives a new Qt3DRender::QCameraLensData made by Qt's copy constructor: a
    C++ Qt3DRender::QCameraLensData of its own, which Python owns, holding
    what this one holds.
    """
    return QCameraLensData(self)

  def __deepcopy__(self, memo: dict) -> QCameraLensData:
    """As '__copy__': C++ copies a Qt3DRender::QCameraLensData whole."""
    return QCameraLensData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QCameraLensData::QCameraLensData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensdata.html#QCameraLensData
    """
    #  Qt3DRender::QCameraLensData::QCameraLensData()
    self._noteCreation(QCameraLensData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender15QCameraLensDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCameraLensData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QCameraLensData::QCameraLensData(const
    Qt3DRender::QCameraLensData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensdata.html#QCameraLensData

    Parameters
    ----------

    other : QCameraLensData
      Passed on as a value: Qt reads the C++ Qt3DRender::QCameraLensData,
      which stays Python's own.
    """
    #  Qt3DRender::QCameraLensData::QCameraLensData(const
    #      Qt3DRender::QCameraLensData &other)
    self._noteCreation(QCameraLensData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender15QCameraLensDataC1ERKS0_',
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
