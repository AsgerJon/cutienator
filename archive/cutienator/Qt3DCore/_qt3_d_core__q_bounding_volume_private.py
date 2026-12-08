"""
Qt3DCore::QBoundingVolumePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qboundingvolume_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QBoundingVolumePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBoundingVolumePrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DCore::QBoundingVolumePrivate: a plain Python
  object standing in front of one C++ Qt3DCore::QBoundingVolumePrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DCore::QBoundingVolumePrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QBoundingVolumePrivate that has a ritual
  and that Python can call so far, 4 names in all: 'q_func',
  'setImplicitBounds', 'setView', 'get'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DCore::QBoundingVolumePrivate that Python can read are attributes, 10 in
  all: 'm_view', 'm_implicitMinPoint', 'm_implicitMaxPoint',
  'm_implicitCenter', 'm_minPoint', 'm_maxPoint', 'm_implicitRadius',
  'm_implicitPointsValid', 'm_explicitPointsValid', 'm_primaryProvider'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBoundingVolume *Qt3DCore::QBoundingVolumePrivate::q_func()
    const': takes in Python what 'QBoundingVolume
    *Qt3DCore::QBoundingVolumePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QBoundingVolumePrivate is created at the first use, not
    by 'Qt3DCore::QBoundingVolumePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QBoundingVolumePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QBoundingVolume'])
  @overload(NoneType)
  def get(
      q: Optional[Qt3DCore.QBoundingVolume],
  ) -> Optional[QBoundingVolumePrivate]:
    """
    Calls Qt's 'QBoundingVolumePrivate
    *Qt3DCore::QBoundingVolumePrivate::get(QBoundingVolume *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qboundingvolumeprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DCore.QBoundingVolume]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QBoundingVolumePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBoundingVolumePrivate
    #      *Qt3DCore::QBoundingVolumePrivate::get(QBoundingVolume *q)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore22QBoundingVolumePrivate3getEPNS_15QBoundingVolu'
        'meE',
        CuteMixin._addressOf(q),
    )
    return QBoundingVolumePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QBoundingVolumePrivate'

  #  A C++ Qt3DCore::QBoundingVolumePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QBoundingVolumePrivate'

  #  The functions Qt calls itself that Qt3DCore::QBoundingVolumePrivate is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setView': (
          ('_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGeometryVie'
           'wE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DCore:Qt3DCore.QGeometryView'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QBoundingVolumePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_view = Field()
  m_implicitMinPoint = Field()
  m_implicitMaxPoint = Field()
  m_implicitCenter = Field()
  m_minPoint = Field()
  m_maxPoint = Field()
  m_implicitRadius = Field()
  m_implicitPointsValid = Field()
  m_explicitPointsValid = Field()
  m_primaryProvider = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_view.GET
  def _getM_view(self) -> Optional[Qt3DCore.QGeometryView]:
    """
    Reads Qt's data member 'Qt3DCore::QGeometryView *
    Qt3DCore::QBoundingVolumePrivate::m_view'.
    """
    #  reads the data member QGeometryView *
    #      Qt3DCore::QBoundingVolumePrivate::m_view
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate6m_view',
    )
    return Qt3DCore.QGeometryView._cuteAt(address)

  @m_implicitMinPoint.GET
  def _getM_implicitMinPoint(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_implicitMinPoint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::QBoundingVolumePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitMinPoint
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate18m_implicitMinPoint',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_implicitMaxPoint.GET
  def _getM_implicitMaxPoint(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_implicitMaxPoint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::QBoundingVolumePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitMaxPoint
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate18m_implicitMaxPoint',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_implicitCenter.GET
  def _getM_implicitCenter(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_implicitCenter' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::QBoundingVolumePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitCenter
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate16m_implicitCenter',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_minPoint.GET
  def _getM_minPoint(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_minPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QBoundingVolumePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_minPoint
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate10m_minPoint',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_maxPoint.GET
  def _getM_maxPoint(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_maxPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QBoundingVolumePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_maxPoint
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate10m_maxPoint',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_implicitRadius.GET
  def _getM_implicitRadius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DCore::QBoundingVolumePrivate::m_implicitRadius'.
    """
    #  reads the data member float
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitRadius
    return self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate16m_implicitRadius',
    )

  @m_implicitPointsValid.GET
  def _getM_implicitPointsValid(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QBoundingVolumePrivate::m_implicitPointsValid'.
    """
    #  reads the data member bool
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitPointsValid
    return self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate21m_implicitPointsVali'
        'd',
    )

  @m_explicitPointsValid.GET
  def _getM_explicitPointsValid(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QBoundingVolumePrivate::m_explicitPointsValid'.
    """
    #  reads the data member bool
    #      Qt3DCore::QBoundingVolumePrivate::m_explicitPointsValid
    return self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate21m_explicitPointsVali'
        'd',
    )

  @m_primaryProvider.GET
  def _getM_primaryProvider(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QBoundingVolumePrivate::m_primaryProvider'.
    """
    #  reads the data member bool
    #      Qt3DCore::QBoundingVolumePrivate::m_primaryProvider
    return self.uglySide.call(
        'ritual_get_8Qt3DCore22QBoundingVolumePrivate17m_primaryProvider',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_view.SET
  def _setM_view(self, value: Qt3DCore.QGeometryView) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QGeometryView *
    Qt3DCore::QBoundingVolumePrivate::m_view'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QGeometryView, NoneType)):
      raise TypeException('m_view', value, Qt3DCore.QGeometryView, NoneType)
    #  writes the data member QGeometryView *
    #      Qt3DCore::QBoundingVolumePrivate::m_view
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate6m_view',
        self._addressOf(value),
    )

  @m_implicitMinPoint.SET
  def _setM_implicitMinPoint(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_implicitMinPoint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_implicitMinPoint', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitMinPoint
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate18m_implicitMinPoint',
        self._valueOf(value),
    )

  @m_implicitMaxPoint.SET
  def _setM_implicitMaxPoint(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_implicitMaxPoint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_implicitMaxPoint', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitMaxPoint
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate18m_implicitMaxPoint',
        self._valueOf(value),
    )

  @m_implicitCenter.SET
  def _setM_implicitCenter(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_implicitCenter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_implicitCenter', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitCenter
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate16m_implicitCenter',
        self._valueOf(value),
    )

  @m_minPoint.SET
  def _setM_minPoint(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_minPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_minPoint', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_minPoint
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate10m_minPoint',
        self._valueOf(value),
    )

  @m_maxPoint.SET
  def _setM_maxPoint(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QBoundingVolumePrivate::m_maxPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_maxPoint', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QBoundingVolumePrivate::m_maxPoint
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate10m_maxPoint',
        self._valueOf(value),
    )

  @m_implicitRadius.SET
  def _setM_implicitRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DCore::QBoundingVolumePrivate::m_implicitRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_implicitRadius', value, int, float)
    #  writes the data member float
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitRadius
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate16m_implicitRadius',
        value,
    )

  @m_implicitPointsValid.SET
  def _setM_implicitPointsValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QBoundingVolumePrivate::m_implicitPointsValid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_implicitPointsValid', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QBoundingVolumePrivate::m_implicitPointsValid
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate21m_implicitPointsVali'
        'd',
        value,
    )

  @m_explicitPointsValid.SET
  def _setM_explicitPointsValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QBoundingVolumePrivate::m_explicitPointsValid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_explicitPointsValid', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QBoundingVolumePrivate::m_explicitPointsValid
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate21m_explicitPointsVali'
        'd',
        value,
    )

  @m_primaryProvider.SET
  def _setM_primaryProvider(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QBoundingVolumePrivate::m_primaryProvider'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_primaryProvider', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QBoundingVolumePrivate::m_primaryProvider
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QBoundingVolumePrivate17m_primaryProvider',
        value,
    )

  @overload(QVector3D, QVector3D, QVector3D, float)
  def setImplicitBounds(
      self,
      minPoint: QVector3D,
      maxPoint: QVector3D,
      center: QVector3D,
      radius: float,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QBoundingVolumePrivate::setImplicitBounds(const QVector3D
    &minPoint, const QVector3D &maxPoint, const QVector3D &center, float
    radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qboundingvolumeprivate.html

    Parameters
    ----------

    minPoint : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    maxPoint : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    center : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    radius : float
      Passed on as it is.
    """
    #  void Qt3DCore::QBoundingVolumePrivate::setImplicitBounds(const
    #      QVector3D &minPoint, const QVector3D &maxPoint, const QVector3D
    #      &center, float radius)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore22QBoundingVolumePrivate17setImplicitBoundsERK9Q'
        'Vector3DS3_S3_f',
        self._valueOf(minPoint), self._valueOf(maxPoint),
        self._valueOf(center), radius,
    )

  @overload(WAIT['Qt3DCore.QGeometryView'])
  @overload(NoneType)
  def setView(self, view: Optional[Qt3DCore.QGeometryView]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QBoundingVolumePrivate::setView(QGeometryView
    *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qboundingvolumeprivate.html#setView

    Parameters
    ----------

    view : Optional[Qt3DCore.QGeometryView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QBoundingVolumePrivate::setView(QGeometryView *view)
    ritual = (
        'ritual_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGeometry'
        'ViewE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGe'
          'ometryViewE')
    self.uglySide.call(ritual, self._addressOf(view))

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
    'Qt3DCore::QBoundingVolumePrivate::QBoundingVolumePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qboundingvolumeprivate.html
    """
    #  Qt3DCore::QBoundingVolumePrivate::QBoundingVolumePrivate()
    self._noteCreation(QBoundingVolumePrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore22QBoundingVolumePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QBoundingVolume]:
    """
    Calls Qt's 'QBoundingVolume *Qt3DCore::QBoundingVolumePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qboundingvolumeprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QBoundingVolume]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBoundingVolume *Qt3DCore::QBoundingVolumePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore22QBoundingVolumePrivate6q_funcEv',
    )
    return Qt3DCore.QBoundingVolume._cuteAt(address)
