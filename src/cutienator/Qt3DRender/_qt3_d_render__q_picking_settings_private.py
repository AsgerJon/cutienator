"""
Qt3DRender::QPickingSettingsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qpickingsettings_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QPickingSettingsPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender


class QPickingSettingsPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QPickingSettingsPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QPickingSettingsPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QPickingSettingsPrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DRender::QPickingSettingsPrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QPickingSettingsPrivate that Python can read are attributes, 4
  in all: 'm_pickMethod', 'm_pickResultMode', 'm_faceOrientationPickingMode',
  'm_worldSpaceTolerance'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::QPickingSettingsPrivate is created at the first use,
    not by 'Qt3DRender::QPickingSettingsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QPickingSettingsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QPickingSettingsPrivate'

  #  A C++ Qt3DRender::QPickingSettingsPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QPickingSettingsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QPickingSettingsPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_pickMethod = Field()
  m_pickResultMode = Field()
  m_faceOrientationPickingMode = Field()
  m_worldSpaceTolerance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pickMethod.GET
  def _getM_pickMethod(self) -> Qt3DRender.QPickingSettings.PickMethod:
    """
    Reads Qt's data member 'Qt3DRender::QPickingSettings::PickMethod
    Qt3DRender::QPickingSettingsPrivate::m_pickMethod'.
    """
    #  reads the data member QPickingSettings::PickMethod
    #      Qt3DRender::QPickingSettingsPrivate::m_pickMethod
    return Qt3DRender.QPickingSettings.PickMethod(self.uglySide.call(
        'ritual_get_10Qt3DRender23QPickingSettingsPrivate12m_pickMethod',
    ))

  @m_pickResultMode.GET
  def _getM_pickResultMode(
      self,
  ) -> Qt3DRender.QPickingSettings.PickResultMode:
    """
    Reads Qt's data member 'Qt3DRender::QPickingSettings::PickResultMode
    Qt3DRender::QPickingSettingsPrivate::m_pickResultMode'.
    """
    #  reads the data member QPickingSettings::PickResultMode
    #      Qt3DRender::QPickingSettingsPrivate::m_pickResultMode
    return Qt3DRender.QPickingSettings.PickResultMode(self.uglySide.call(
        'ritual_get_10Qt3DRender23QPickingSettingsPrivate16m_pickResultMode',
    ))

  @m_faceOrientationPickingMode.GET
  def _getM_faceOrientationPickingMode(
      self,
  ) -> Qt3DRender.QPickingSettings.FaceOrientationPickingMode:
    """
    Reads Qt's data member
    'Qt3DRender::QPickingSettings::FaceOrientationPickingMode
    Qt3DRender::QPickingSettingsPrivate::m_faceOrientationPickingMode'.
    """
    #  reads the data member QPickingSettings::FaceOrientationPickingMode
    #      Qt3DRender::QPickingSettingsPrivate::m_faceOrientationPickingMode
    return Qt3DRender.QPickingSettings.FaceOrientationPickingMode(
        self.uglySide.call(
            'ritual_get_10Qt3DRender23QPickingSettingsPrivate28m_faceOrient'
            'ationPickingMode',
        ))

  @m_worldSpaceTolerance.GET
  def _getM_worldSpaceTolerance(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QPickingSettingsPrivate::m_worldSpaceTolerance'.
    """
    #  reads the data member float
    #      Qt3DRender::QPickingSettingsPrivate::m_worldSpaceTolerance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QPickingSettingsPrivate21m_worldSpaceTole'
        'rance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pickMethod.SET
  def _setM_pickMethod(
      self,
      value: Qt3DRender.QPickingSettings.PickMethod,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPickingSettings::PickMethod
    Qt3DRender::QPickingSettingsPrivate::m_pickMethod'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.PickMethod):
      raise TypeException(
          'm_pickMethod', value, Qt3DRender.QPickingSettings.PickMethod)
    #  writes the data member QPickingSettings::PickMethod
    #      Qt3DRender::QPickingSettingsPrivate::m_pickMethod
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QPickingSettingsPrivate12m_pickMethod',
        value.value,
    )

  @m_pickResultMode.SET
  def _setM_pickResultMode(
      self,
      value: Qt3DRender.QPickingSettings.PickResultMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPickingSettings::PickResultMode
    Qt3DRender::QPickingSettingsPrivate::m_pickResultMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.PickResultMode):
      raise TypeException(
          'm_pickResultMode', value, Qt3DRender.QPickingSettings.PickResultMode)
    #  writes the data member QPickingSettings::PickResultMode
    #      Qt3DRender::QPickingSettingsPrivate::m_pickResultMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QPickingSettingsPrivate16m_pickResultMode',
        value.value,
    )

  @m_faceOrientationPickingMode.SET
  def _setM_faceOrientationPickingMode(
      self,
      value: Qt3DRender.QPickingSettings.FaceOrientationPickingMode,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QPickingSettings::FaceOrientationPickingMode
    Qt3DRender::QPickingSettingsPrivate::m_faceOrientationPickingMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.FaceOrientationPickingMode):
      raise TypeException(
          'm_faceOrientationPickingMode', value, Qt3DRender.QPickingSettings.FaceOrientationPickingMode)
    #  writes the data member QPickingSettings::FaceOrientationPickingMode
    #      Qt3DRender::QPickingSettingsPrivate::m_faceOrientationPickingMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QPickingSettingsPrivate28m_faceOrientatio'
        'nPickingMode',
        value.value,
    )

  @m_worldSpaceTolerance.SET
  def _setM_worldSpaceTolerance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QPickingSettingsPrivate::m_worldSpaceTolerance'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_worldSpaceTolerance', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QPickingSettingsPrivate::m_worldSpaceTolerance
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QPickingSettingsPrivate21m_worldSpaceTole'
        'rance',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QPickingSettingsPrivate::QPickingSettingsPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpickingsettingsprivate.html
    """
    #  Qt3DRender::QPickingSettingsPrivate::QPickingSettingsPrivate()
    self._noteCreation(QPickingSettingsPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender23QPickingSettingsPrivateC1Ev',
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
