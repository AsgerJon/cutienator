"""
Qt3DExtras::QOrbitCameraControllerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qorbitcameracontroller_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QOrbitCameraControllerPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOrbitCameraControllerPrivate(Qt3DExtras.QAbstractCameraControllerPrivate):
  """
  The cute side of Qt's Qt3DExtras::QOrbitCameraControllerPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QOrbitCameraControllerPrivate.

  It is built on the cute 'Qt3DExtras::QAbstractCameraControllerPrivate', as
  Qt's Qt3DExtras::QOrbitCameraControllerPrivate is built on Qt's
  Qt3DExtras::QAbstractCameraControllerPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QOrbitCameraControllerPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QOrbitCameraControllerPrivate that Python can read are
  attributes, 8 in all: 'm_zoomInLimit', 'm_upVector', 'm_inverseXTranslate',
  'm_inverseYTranslate', 'm_inversePan', 'm_inverseTilt',
  'm_zoomTranslateViewCenter', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOrbitCameraController
    *Qt3DExtras::QOrbitCameraControllerPrivate::q_func() const': takes in
    Python what 'QOrbitCameraController
    *Qt3DExtras::QOrbitCameraControllerPrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ Qt3DExtras::QOrbitCameraControllerPrivate is created at the first
    use, not by 'Qt3DExtras::QOrbitCameraControllerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QOrbitCameraControllerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QOrbitCameraControllerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QOrbitCameraControllerPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_zoomInLimit = Field()
  m_upVector = Field()
  m_inverseXTranslate = Field()
  m_inverseYTranslate = Field()
  m_inversePan = Field()
  m_inverseTilt = Field()
  m_zoomTranslateViewCenter = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_zoomInLimit.GET
  def _getM_zoomInLimit(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomInLimit'.
    """
    #  reads the data member float
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomInLimit
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate13m_zoomInLi'
        'mit',
    )

  @m_upVector.GET
  def _getM_upVector(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DExtras::QOrbitCameraControllerPrivate::m_upVector' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DExtras::QOrbitCameraControllerPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_upVector
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate10m_upVector',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_inverseXTranslate.GET
  def _getM_inverseXTranslate(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseXTranslate'.
    """
    #  reads the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseXTranslate
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseX'
        'Translate',
    )

  @m_inverseYTranslate.GET
  def _getM_inverseYTranslate(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseYTranslate'.
    """
    #  reads the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseYTranslate
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseY'
        'Translate',
    )

  @m_inversePan.GET
  def _getM_inversePan(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inversePan'.
    """
    #  reads the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inversePan
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate12m_inverseP'
        'an',
    )

  @m_inverseTilt.GET
  def _getM_inverseTilt(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseTilt'.
    """
    #  reads the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseTilt
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate13m_inverseT'
        'ilt',
    )

  @m_zoomTranslateViewCenter.GET
  def _getM_zoomTranslateViewCenter(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomTranslateViewCenter'.
    """
    #  reads the data member bool Qt3DExtras::QOrbitCameraControllerPrivate::
    #      m_zoomTranslateViewCenter
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate25m_zoomTran'
        'slateViewCenter',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[Qt3DExtras.QOrbitCameraController]:
    """
    Reads Qt's data member 'Qt3DExtras::QOrbitCameraController *
    Qt3DExtras::QOrbitCameraControllerPrivate::q_ptr'.
    """
    #  reads the data member QOrbitCameraController *
    #      Qt3DExtras::QOrbitCameraControllerPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate5q_ptr',
    )
    return Qt3DExtras.QOrbitCameraController._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_zoomInLimit.SET
  def _setM_zoomInLimit(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomInLimit'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zoomInLimit', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomInLimit
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate13m_zoomInLi'
        'mit',
        value,
    )

  @m_upVector.SET
  def _setM_upVector(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DExtras::QOrbitCameraControllerPrivate::m_upVector'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_upVector', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_upVector
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate10m_upVector',
        self._valueOf(value),
    )

  @m_inverseXTranslate.SET
  def _setM_inverseXTranslate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseXTranslate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inverseXTranslate', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseXTranslate
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseX'
        'Translate',
        value,
    )

  @m_inverseYTranslate.SET
  def _setM_inverseYTranslate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseYTranslate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inverseYTranslate', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseYTranslate
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseY'
        'Translate',
        value,
    )

  @m_inversePan.SET
  def _setM_inversePan(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inversePan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inversePan', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inversePan
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate12m_inverseP'
        'an',
        value,
    )

  @m_inverseTilt.SET
  def _setM_inverseTilt(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseTilt'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inverseTilt', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseTilt
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate13m_inverseT'
        'ilt',
        value,
    )

  @m_zoomTranslateViewCenter.SET
  def _setM_zoomTranslateViewCenter(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomTranslateViewCenter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_zoomTranslateViewCenter', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QOrbitCameraControllerPrivate::
    #      m_zoomTranslateViewCenter
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate25m_zoomTran'
        'slateViewCenter',
        value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: Qt3DExtras.QOrbitCameraController) -> None:
    """
    Writes Qt's data member 'Qt3DExtras::QOrbitCameraController *
    Qt3DExtras::QOrbitCameraControllerPrivate::q_ptr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DExtras.QOrbitCameraController, NoneType)):
      raise TypeException(
          'q_ptr', value, Qt3DExtras.QOrbitCameraController, NoneType)
    #  writes the data member QOrbitCameraController *
    #      Qt3DExtras::QOrbitCameraControllerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate5q_ptr',
        self._addressOf(value),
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
    'Qt3DExtras::QOrbitCameraControllerPrivate::
    QOrbitCameraControllerPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qorbitcameracontrollerprivate.html
    """
    #  Qt3DExtras::QOrbitCameraControllerPrivate::
    #      QOrbitCameraControllerPrivate()
    self._noteCreation(
        QOrbitCameraControllerPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras29QOrbitCameraControllerPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.QOrbitCameraController]:
    """
    Calls Qt's 'QOrbitCameraController
    *Qt3DExtras::QOrbitCameraControllerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qorbitcameracontrollerprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QOrbitCameraController]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOrbitCameraController
    #      *Qt3DExtras::QOrbitCameraControllerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras29QOrbitCameraControllerPrivate6q_funcEv',
    )
    return Qt3DExtras.QOrbitCameraController._cuteAt(address)
