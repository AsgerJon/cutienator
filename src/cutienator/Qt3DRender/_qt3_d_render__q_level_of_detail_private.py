"""
Qt3DRender::QLevelOfDetailPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qlevelofdetail_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QLevelOfDetailPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLevelOfDetailPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DRender::QLevelOfDetailPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QLevelOfDetailPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DRender::QLevelOfDetailPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QLevelOfDetailPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'q_func',
  'setCurrentIndex'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DRender::QLevelOfDetailPrivate that Python can
  read are attributes, 5 in all: 'm_camera', 'm_currentIndex',
  'm_thresholdType', 'm_thresholds', 'm_volumeOverride'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QLevelOfDetail *Qt3DRender::QLevelOfDetailPrivate::q_func()
    const': takes in Python what 'QLevelOfDetail
    *Qt3DRender::QLevelOfDetailPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ Qt3DRender::QLevelOfDetailPrivate is created at the first use,
    not by 'Qt3DRender::QLevelOfDetailPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QLevelOfDetailPrivate.
  - Each name of Qt's Qt3DRender::QLevelOfDetailPrivate that has no cute
    function yet, '_q_centerChanged', '_q_radiusChanged', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QLevelOfDetailPrivate'

  #  A C++ Qt3DRender::QLevelOfDetailPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QLevelOfDetailPrivate'

  #  The functions Qt calls itself that Qt3DRender::QLevelOfDetailPrivate is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setCurrentIndex': (
          ('_ZN10Qt3DRender21QLevelOfDetailPrivate15setCurrentIndexEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QLevelOfDetailPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_camera = Field()
  m_currentIndex = Field()
  m_thresholdType = Field()
  m_thresholds = Field()
  m_volumeOverride = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.GET
  def _getM_camera(self) -> Optional[Qt3DRender.QCamera]:
    """
    Reads Qt's data member 'Qt3DRender::QCamera *
    Qt3DRender::QLevelOfDetailPrivate::m_camera'.
    """
    #  reads the data member QCamera *
    #      Qt3DRender::QLevelOfDetailPrivate::m_camera
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QLevelOfDetailPrivate8m_camera',
    )
    return Qt3DRender.QCamera._cuteAt(address)

  @m_currentIndex.GET
  def _getM_currentIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QLevelOfDetailPrivate::m_currentIndex'.
    """
    #  reads the data member int
    #      Qt3DRender::QLevelOfDetailPrivate::m_currentIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender21QLevelOfDetailPrivate14m_currentIndex',
    )

  @m_thresholdType.GET
  def _getM_thresholdType(self) -> Qt3DRender.QLevelOfDetail.ThresholdType:
    """
    Reads Qt's data member 'Qt3DRender::QLevelOfDetail::ThresholdType
    Qt3DRender::QLevelOfDetailPrivate::m_thresholdType'.
    """
    #  reads the data member QLevelOfDetail::ThresholdType
    #      Qt3DRender::QLevelOfDetailPrivate::m_thresholdType
    return Qt3DRender.QLevelOfDetail.ThresholdType(self.uglySide.call(
        'ritual_get_10Qt3DRender21QLevelOfDetailPrivate15m_thresholdType',
    ))

  @m_thresholds.GET
  def _getM_thresholds(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal>
    Qt3DRender::QLevelOfDetailPrivate::m_thresholds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QLevelOfDetailPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<qreal>
    #      Qt3DRender::QLevelOfDetailPrivate::m_thresholds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QLevelOfDetailPrivate12m_thresholds',
    )
    return QList[float]._cuteInside(address, self)

  @m_volumeOverride.GET
  def _getM_volumeOverride(self) -> Qt3DRender.QLevelOfDetailBoundingSphere:
    """
    Reads Qt's data member 'Qt3DRender::QLevelOfDetailBoundingSphere
    Qt3DRender::QLevelOfDetailPrivate::m_volumeOverride' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QLevelOfDetailPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QLevelOfDetailBoundingSphere
    #      Qt3DRender::QLevelOfDetailPrivate::m_volumeOverride
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QLevelOfDetailPrivate16m_volumeOverride',
    )
    return Qt3DRender.QLevelOfDetailBoundingSphere._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.SET
  def _setM_camera(self, value: Qt3DRender.QCamera) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QCamera *
    Qt3DRender::QLevelOfDetailPrivate::m_camera'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QCamera, NoneType)):
      raise TypeException('m_camera', value, Qt3DRender.QCamera, NoneType)
    #  writes the data member QCamera *
    #      Qt3DRender::QLevelOfDetailPrivate::m_camera
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QLevelOfDetailPrivate8m_camera',
        self._addressOf(value),
    )

  @m_currentIndex.SET
  def _setM_currentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QLevelOfDetailPrivate::m_currentIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentIndex', value, int)
    #  writes the data member int
    #      Qt3DRender::QLevelOfDetailPrivate::m_currentIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QLevelOfDetailPrivate14m_currentIndex',
        value,
    )

  @m_thresholdType.SET
  def _setM_thresholdType(
      self,
      value: Qt3DRender.QLevelOfDetail.ThresholdType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLevelOfDetail::ThresholdType
    Qt3DRender::QLevelOfDetailPrivate::m_thresholdType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLevelOfDetail.ThresholdType):
      raise TypeException(
          'm_thresholdType', value, Qt3DRender.QLevelOfDetail.ThresholdType)
    #  writes the data member QLevelOfDetail::ThresholdType
    #      Qt3DRender::QLevelOfDetailPrivate::m_thresholdType
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QLevelOfDetailPrivate15m_thresholdType',
        value.value,
    )

  @m_thresholds.SET
  def _setM_thresholds(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    Qt3DRender::QLevelOfDetailPrivate::m_thresholds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_thresholds', value, QList[float])
    #  writes the data member QList<qreal>
    #      Qt3DRender::QLevelOfDetailPrivate::m_thresholds
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QLevelOfDetailPrivate12m_thresholds',
        self._valueOf(value),
    )

  @m_volumeOverride.SET
  def _setM_volumeOverride(
      self,
      value: Qt3DRender.QLevelOfDetailBoundingSphere,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLevelOfDetailBoundingSphere
    Qt3DRender::QLevelOfDetailPrivate::m_volumeOverride'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLevelOfDetailBoundingSphere):
      raise TypeException(
          'm_volumeOverride', value, Qt3DRender.QLevelOfDetailBoundingSphere)
    #  writes the data member QLevelOfDetailBoundingSphere
    #      Qt3DRender::QLevelOfDetailPrivate::m_volumeOverride
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QLevelOfDetailPrivate16m_volumeOverride',
        self._valueOf(value),
    )

  @overload(int)
  def setCurrentIndex(self, currentIndex: int) -> None:
    """
    Calls Qt's 'void Qt3DRender::QLevelOfDetailPrivate::setCurrentIndex(int
    currentIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlevelofdetailprivate.html

    Parameters
    ----------

    currentIndex : int
      Passed on as it is.
    """
    #  void Qt3DRender::QLevelOfDetailPrivate::setCurrentIndex(int
    #      currentIndex)
    ritual = (
        'ritual_ZN10Qt3DRender21QLevelOfDetailPrivate15setCurrentIndexEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender21QLevelOfDetailPrivate15setCurrentInde'
          'xEi')
    self.uglySide.call(ritual, currentIndex)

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
    'Qt3DRender::QLevelOfDetailPrivate::QLevelOfDetailPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlevelofdetailprivate.html
    """
    #  Qt3DRender::QLevelOfDetailPrivate::QLevelOfDetailPrivate()
    self._noteCreation(QLevelOfDetailPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QLevelOfDetailPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QLevelOfDetail]:
    """
    Calls Qt's 'QLevelOfDetail *Qt3DRender::QLevelOfDetailPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlevelofdetailprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QLevelOfDetail]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLevelOfDetail *Qt3DRender::QLevelOfDetailPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender21QLevelOfDetailPrivate6q_funcEv',
    )
    return Qt3DRender.QLevelOfDetail._cuteAt(address)

  @staticmethod
  def _q_centerChanged(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::QLevelOfDetailPrivate::_q_centerChanged(const
    QVector3D &center)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.QLevelOfDetailPrivate._q_centerChanged' has no cute "
        "function yet. Qt's 'void "
        "Qt3DRender::QLevelOfDetailPrivate::_q_centerChanged(const "
        "QVector3D &center)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def _q_radiusChanged(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::QLevelOfDetailPrivate::_q_radiusChanged(float
    radius)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.QLevelOfDetailPrivate._q_radiusChanged' has no cute "
        "function yet. Qt's 'void "
        "Qt3DRender::QLevelOfDetailPrivate::_q_radiusChanged(float "
        "radius)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
