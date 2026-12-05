"""
Qt3DCore::QGeometryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qgeometry_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QGeometryPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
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


class QGeometryPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DCore::QGeometryPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QGeometryPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DCore::QGeometryPrivate is built on Qt's Qt3DCore::QNodePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QGeometryPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'q_func', 'setScene',
  'update', 'setExtent', 'get'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DCore::QGeometryPrivate that Python
  can read are attributes, 5 in all: 'm_attributes',
  'm_boundingVolumePositionAttribute', 'm_minExtent', 'm_maxExtent',
  'm_dirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGeometry *Qt3DCore::QGeometryPrivate::q_func() const': takes
    in Python what 'QGeometry *Qt3DCore::QGeometryPrivate::q_func()' takes.
  - Qt's 'Qt3DCore::QGeometryPrivate::~QGeometryPrivate()': the destructor:
    Python never removes a C++ Qt3DCore::QGeometryPrivate.

  What to expect
  --------------

  - The C++ Qt3DCore::QGeometryPrivate is created at the first use, not by
    'Qt3DCore::QGeometryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QGeometryPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QGeometry'])
  @overload(NoneType)
  def get(q: Optional[Qt3DCore.QGeometry]) -> Optional[QGeometryPrivate]:
    """
    Calls Qt's 'QGeometryPrivate *Qt3DCore::QGeometryPrivate::get(QGeometry
    *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qgeometryprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DCore.QGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeometryPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeometryPrivate *Qt3DCore::QGeometryPrivate::get(QGeometry *q)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore16QGeometryPrivate3getEPNS_9QGeometryE',
        CuteMixin._addressOf(q),
    )
    return QGeometryPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QGeometryPrivate'

  #  A C++ Qt3DCore::QGeometryPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QGeometryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QGeometryPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_attributes = Field()
  m_boundingVolumePositionAttribute = Field()
  m_minExtent = Field()
  m_maxExtent = Field()
  m_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attributes.GET
  def _getM_attributes(self) -> QList[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QAttribute *>
    Qt3DCore::QGeometryPrivate::m_attributes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QGeometryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAttribute *>
    #      Qt3DCore::QGeometryPrivate::m_attributes
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore16QGeometryPrivate12m_attributes',
    )
    return QList[Qt3DCore.QAttribute]._cuteInside(address, self)

  @m_boundingVolumePositionAttribute.GET
  def _getM_boundingVolumePositionAttribute(
      self,
  ) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::QGeometryPrivate::m_boundingVolumePositionAttribute'.
    """
    #  reads the data member QAttribute *
    #      Qt3DCore::QGeometryPrivate::m_boundingVolumePositionAttribute
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore16QGeometryPrivate33m_boundingVolumePositionAt'
        'tribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_minExtent.GET
  def _getM_minExtent(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QGeometryPrivate::m_minExtent' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QGeometryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QGeometryPrivate::m_minExtent
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore16QGeometryPrivate11m_minExtent',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_maxExtent.GET
  def _getM_maxExtent(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QGeometryPrivate::m_maxExtent' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QGeometryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QGeometryPrivate::m_maxExtent
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore16QGeometryPrivate11m_maxExtent',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::QGeometryPrivate::m_dirty'.
    """
    #  reads the data member bool Qt3DCore::QGeometryPrivate::m_dirty
    return self.uglySide.call(
        'ritual_get_8Qt3DCore16QGeometryPrivate7m_dirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attributes.SET
  def _setM_attributes(self, value: QList[Qt3DCore.QAttribute]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QAttribute *>
    Qt3DCore::QGeometryPrivate::m_attributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QAttribute](value)
    if not isinstance(value, QList[Qt3DCore.QAttribute]):
      raise TypeException('m_attributes', value, QList[Qt3DCore.QAttribute])
    #  writes the data member QList<QAttribute *>
    #      Qt3DCore::QGeometryPrivate::m_attributes
    self.uglySide.call(
        'ritual_set_8Qt3DCore16QGeometryPrivate12m_attributes',
        self._valueOf(value),
    )

  @m_boundingVolumePositionAttribute.SET
  def _setM_boundingVolumePositionAttribute(
      self,
      value: Qt3DCore.QAttribute,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::QGeometryPrivate::m_boundingVolumePositionAttribute'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_boundingVolumePositionAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member QAttribute *
    #      Qt3DCore::QGeometryPrivate::m_boundingVolumePositionAttribute
    self.uglySide.call(
        'ritual_set_8Qt3DCore16QGeometryPrivate33m_boundingVolumePositionAt'
        'tribute',
        self._addressOf(value),
    )

  @m_minExtent.SET
  def _setM_minExtent(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QGeometryPrivate::m_minExtent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_minExtent', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QGeometryPrivate::m_minExtent
    self.uglySide.call(
        'ritual_set_8Qt3DCore16QGeometryPrivate11m_minExtent',
        self._valueOf(value),
    )

  @m_maxExtent.SET
  def _setM_maxExtent(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QGeometryPrivate::m_maxExtent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_maxExtent', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QGeometryPrivate::m_maxExtent
    self.uglySide.call(
        'ritual_set_8Qt3DCore16QGeometryPrivate11m_maxExtent',
        self._valueOf(value),
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::QGeometryPrivate::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool Qt3DCore::QGeometryPrivate::m_dirty
    self.uglySide.call(
        'ritual_set_8Qt3DCore16QGeometryPrivate7m_dirty', value,
    )

  @overload(WAIT['Qt3DCore.QScene'])
  @overload(NoneType)
  def setScene(self, scene: Optional[Qt3DCore.QScene]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QGeometryPrivate::setScene(QScene *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryprivate.html#setScene

    Parameters
    ----------

    scene : Optional[Qt3DCore.QScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QGeometryPrivate::setScene(QScene *scene)
    ritual = 'ritual_ZN8Qt3DCore16QGeometryPrivate8setSceneEPNS_6QSceneE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore16QGeometryPrivate8setSceneEPNS_6QSceneE')
    self.uglySide.call(ritual, self._addressOf(scene))

  @overload(QVector3D, QVector3D)
  def setExtent(self, minExtent: QVector3D, maxExtent: QVector3D) -> None:
    """
    Calls Qt's 'void Qt3DCore::QGeometryPrivate::setExtent(const QVector3D
    &minExtent, const QVector3D &maxExtent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryprivate.html#setExtent

    Parameters
    ----------

    minExtent : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    maxExtent : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Qt3DCore::QGeometryPrivate::setExtent(const QVector3D &minExtent,
    #      const QVector3D &maxExtent)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore16QGeometryPrivate9setExtentERK9QVector3DS3_',
        self._valueOf(minExtent), self._valueOf(maxExtent),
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
    'Qt3DCore::QGeometryPrivate::QGeometryPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryprivate.html#QGeometryPrivate
    """
    #  Qt3DCore::QGeometryPrivate::QGeometryPrivate()
    self._noteCreation(QGeometryPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore16QGeometryPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QGeometry]:
    """
    Calls Qt's 'QGeometry *Qt3DCore::QGeometryPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeometry *Qt3DCore::QGeometryPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore16QGeometryPrivate6q_funcEv',
    )
    return Qt3DCore.QGeometry._cuteAt(address)

  def update(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QGeometryPrivate::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryprivate.html#update
    """
    #  void Qt3DCore::QGeometryPrivate::update()
    ritual = 'ritual_ZN8Qt3DCore16QGeometryPrivate6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore16QGeometryPrivate6updateEv'
    self.uglySide.call(ritual)
