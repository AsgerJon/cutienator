"""
Qt3DRender::RayCasting::QCollisionQueryResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qcollisionqueryresult_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::RayCasting::QCollisionQueryResult to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QVector3D


class QCollisionQueryResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::RayCasting::QCollisionQueryResult: a
  plain Python object standing in front of one C++
  Qt3DRender::RayCasting::QCollisionQueryResult.

  C++ hands a Qt3DRender::RayCasting::QCollisionQueryResult around as a copy,
  so every C++ Qt3DRender::RayCasting::QCollisionQueryResult behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::RayCasting::QCollisionQueryResult that
  has a ritual and that Python can call so far, 3 names in all: 'swap',
  'handle', 'd_func'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::RayCasting::QCollisionQueryResult::~QCollisionQueryResult(
    )': the destructor: Python removes its C++
    Qt3DRender::RayCasting::QCollisionQueryResult by it, and has no other use
    for it.
  - Qt's 'QCollisionQueryResult
    &Qt3DRender::RayCasting::QCollisionQueryResult::operator=(const
    QCollisionQueryResult &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QCollisionQueryResult
    &Qt3DRender::RayCasting::QCollisionQueryResult::operator=(
    QCollisionQueryResult &&other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'const std::vector<Hit>
    &Qt3DRender::RayCasting::QCollisionQueryResult::hits() const': gives
    'std::vector<Qt3DRender::RayCasting::QCollisionQueryResult::Hit>', which
    has no cute class yet.
  - Qt's 'std::vector<Qt3DCore::QNodeId>
    Qt3DRender::RayCasting::QCollisionQueryResult::entitiesHit() const':
    gives a type Python has no way to take yet.
  - Qt's 'const QCollisionQueryResultPrivate
    *Qt3DRender::RayCasting::QCollisionQueryResult::d_func() const': takes in
    Python what 'QCollisionQueryResultPrivate
    *Qt3DRender::RayCasting::QCollisionQueryResult::d_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::RayCasting::QCollisionQueryResult is created at the
    first use, not by 'Qt3DRender::RayCasting::QCollisionQueryResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::RayCasting::QCollisionQueryResult back
    gives a copy the ritual made for Python, in a new cute
    Qt3DRender::RayCasting::QCollisionQueryResult.
  - Each name of Qt's Qt3DRender::RayCasting::QCollisionQueryResult that has
    no cute function yet, 'entitiesHit', 'hits', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside
  #  Qt3DRender::RayCasting::QCollisionQueryResult, each a class in here as
  #  in C++.

  class Hit(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::RayCasting::QCollisionQueryResult::Hit:
    a plain Python object standing in front of one C++
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit.

    C++ hands a Qt3DRender::RayCasting::QCollisionQueryResult::Hit around as
    a copy, so every C++ Qt3DRender::RayCasting::QCollisionQueryResult::Hit
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::RayCasting::QCollisionQueryResult::Hit
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DRender::RayCasting::QCollisionQueryResult::Hit that
    Python can read are attributes, 6 in all: 'm_entityId', 'm_type',
    'm_intersection', 'm_distance', 'm_primitiveIndex', 'm_uvw'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::RayCasting::QCollisionQueryResult::Hit::~Hit()': the
      destructor: Python removes its C++
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::RayCasting::QCollisionQueryResult::Hit is created
      at the first use, not by
      'Qt3DRender::RayCasting::QCollisionQueryResult::Hit(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::RayCasting::QCollisionQueryResult::Hit
      back gives a copy the ritual made for Python, in a new cute
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QVector3D = WAIT['QVector3D']

    #  The enums Qt writes inside
    #  Qt3DRender::RayCasting::QCollisionQueryResult::Hit, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class HitType(CuteNum):
      """
      The enum 'Qt3DRender::RayCasting::QCollisionQueryResult::Hit::HitType'
      of Qt, with the 4 names Qt gives in it.
      """

      Entity = Kee[int](0)
      Point = Kee[int](1)
      Edge = Kee[int](2)
      Triangle = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::RayCasting::QCollisionQueryResult::Hit'

    #  Qt's '~Qt3DRender::RayCasting::QCollisionQueryResult::Hit()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DRender::RayCasting::QCollisionQueryResult::Hit behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DRender::RayCasting::QCollisionQueryResult::Hit, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_entityId = Field()
    m_type = Field()
    m_intersection = Field()
    m_distance = Field()
    m_primitiveIndex = Field()
    m_uvw = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_entityId.GET
    def _getM_entityId(self) -> Qt3DCore.QNodeId:
      """
      Reads Qt's data member 'Qt3DCore::QNodeId
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_entityId' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit. It keeps this
      object alive while it is held.
      """
      #  reads the data member Qt3DCore::QNodeId
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_entityId
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10'
          'm_entityId',
      )
      return Qt3DCore.QNodeId._cuteInside(address, self)

    @m_type.GET
    def _getM_type(self) -> HitType:
      """
      Reads Qt's data member
      'Qt3DRender::RayCasting::QCollisionQueryResult::Hit::HitType
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_type'.
      """
      #  reads the data member HitType
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_type
      return QCollisionQueryResult.Hit.HitType(self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit6m'
          '_type',
      ))

    @m_intersection.GET
    def _getM_intersection(self) -> QVector3D:
      """
      Reads Qt's data member 'Vector3D
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_intersection' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit. It keeps this
      object alive while it is held.
      """
      #  reads the data member Vector3D
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::
      #      m_intersection
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit14'
          'm_intersection',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @m_distance.GET
    def _getM_distance(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_distance'.
      """
      #  reads the data member float
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_distance
      return self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10'
          'm_distance',
      )

    @m_primitiveIndex.GET
    def _getM_primitiveIndex(self) -> int:
      """
      Reads Qt's data member 'uint
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_primitiveIndex'.
      """
      #  reads the data member uint
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::
      #      m_primitiveIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit16'
          'm_primitiveIndex',
      )

    @m_uvw.GET
    def _getM_uvw(self) -> QVector3D:
      """
      Reads Qt's data member 'Vector3D
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_uvw' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DRender::RayCasting::QCollisionQueryResult::Hit. It
      keeps this object alive while it is held.
      """
      #  reads the data member Vector3D
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_uvw
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit5m'
          '_uvw',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_entityId.SET
    def _setM_entityId(self, value: Qt3DCore.QNodeId) -> None:
      """
      Writes Qt's data member 'Qt3DCore::QNodeId
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_entityId'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DCore.QNodeId):
        raise TypeException('m_entityId', value, Qt3DCore.QNodeId)
      #  writes the data member Qt3DCore::QNodeId
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_entityId
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10'
          'm_entityId',
          self._valueOf(value),
      )

    @m_type.SET
    def _setM_type(self, value: HitType) -> None:
      """
      Writes Qt's data member
      'Qt3DRender::RayCasting::QCollisionQueryResult::Hit::HitType
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_type'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCollisionQueryResult.Hit.HitType):
        raise TypeException(
            'm_type', value, QCollisionQueryResult.Hit.HitType)
      #  writes the data member HitType
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_type
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit6m'
          '_type',
          value.value,
      )

    @m_intersection.SET
    def _setM_intersection(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'Vector3D
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_intersection'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('m_intersection', value, QVector3D)
      #  writes the data member Vector3D
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::
      #      m_intersection
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit14'
          'm_intersection',
          self._valueOf(value),
      )

    @m_distance.SET
    def _setM_distance(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_distance'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('m_distance', value, int, float)
      #  writes the data member float
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_distance
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10'
          'm_distance',
          value,
      )

    @m_primitiveIndex.SET
    def _setM_primitiveIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_primitiveIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_primitiveIndex', value, int)
      #  writes the data member uint
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::
      #      m_primitiveIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit16'
          'm_primitiveIndex',
          value,
      )

    @m_uvw.SET
    def _setM_uvw(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'Vector3D
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_uvw'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('m_uvw', value, QVector3D)
      #  writes the data member Vector3D
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_uvw
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit5m'
          '_uvw',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Hit:
      """
      Gives a new Qt3DRender::RayCasting::QCollisionQueryResult::Hit made by
      Qt's copy constructor: a C++
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit of its own, which
      Python owns, holding what this one holds.
      """
      return QCollisionQueryResult.Hit(self)

    def __deepcopy__(self, memo: dict) -> Hit:
      """As '__copy__': C++ copies a Qt3DRender::RayCasting::QCollisionQueryResult::Hit whole."""
      return QCollisionQueryResult.Hit(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult-hit.html
      """
      #  Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit()
      self._noteCreation(QCollisionQueryResult.Hit, lambda: Rituals.call(
          'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitC1Ev',
      ))

    @overload(WAIT['Qt3DCore.QNodeId'], QVector3D, float, QVector3D)
    def __init__(
        self,
        entity: Qt3DCore.QNodeId,
        intersection: QVector3D,
        distance: float,
        uvw: QVector3D,
    ) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit(Qt3DCore::
      QNodeId entity, const Vector3D &intersection, float distance, const
      Vector3D &uvw)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult-hit.html

      Parameters
      ----------

      entity : Qt3DCore.QNodeId
        Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
        Python's own.

      intersection : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.

      distance : float
        Passed on as it is.

      uvw : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.
      """
      #  Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit(
      #      Qt3DCore::QNodeId entity, const Vector3D &intersection, float
      #      distance, const Vector3D &uvw)
      self._noteCreation(QCollisionQueryResult.Hit, lambda: Rituals.call(
          'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitC1EN'
          '8Qt3DCore7QNodeIdERK9QVector3DfS7_',
          self._valueOf(entity), self._valueOf(intersection), distance,
          self._valueOf(uvw),
      ))

    @overload(THIS)
    def __init__(self, other: QCollisionQueryResult.Hit) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit(const
      Qt3DRender::RayCasting::QCollisionQueryResult::Hit &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult-hit.html

      Parameters
      ----------

      other : QCollisionQueryResult.Hit
        Passed on as a value: Qt reads the C++
        Qt3DRender::RayCasting::QCollisionQueryResult::Hit, which stays
        Python's own.
      """
      #  Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit(const
      #      Qt3DRender::RayCasting::QCollisionQueryResult::Hit &other)
      self._noteCreation(QCollisionQueryResult.Hit, lambda: Rituals.call(
          'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitC1ER'
          'KS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::RayCasting::QCollisionQueryResult'

  #  Qt's '~Qt3DRender::RayCasting::QCollisionQueryResult()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DRender::RayCasting::QCollisionQueryResult behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResultD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def handle(self) -> int:
    """
    Calls Qt's 'QQueryHandle
    Qt3DRender::RayCasting::QCollisionQueryResult::handle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult.html
    """
    #  QQueryHandle Qt3DRender::RayCasting::QCollisionQueryResult::handle()
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender10RayCasting21QCollisionQueryResult6handleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCollisionQueryResult:
    """
    Gives a new Qt3DRender::RayCasting::QCollisionQueryResult made by Qt's
    copy constructor: a C++ Qt3DRender::RayCasting::QCollisionQueryResult of
    its own, which Python owns, holding what this one holds.
    """
    return QCollisionQueryResult(self)

  def __deepcopy__(self, memo: dict) -> QCollisionQueryResult:
    """As '__copy__': C++ copies a Qt3DRender::RayCasting::QCollisionQueryResult whole."""
    return QCollisionQueryResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RayCasting::QCollisionQueryResult::QCollisionQueryResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult.html
    """
    #  Qt3DRender::RayCasting::QCollisionQueryResult::QCollisionQueryResult()
    self._noteCreation(QCollisionQueryResult, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QCollisionQueryResult) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RayCasting::QCollisionQueryResult::QCollisionQueryResult(
    const QCollisionQueryResult &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult.html

    Parameters
    ----------

    a0 : QCollisionQueryResult
      Passed on as a value: Qt reads the C++
      Qt3DRender::RayCasting::QCollisionQueryResult, which stays Python's
      own.
    """
    #  Qt3DRender::RayCasting::QCollisionQueryResult::
    #      QCollisionQueryResult(const QCollisionQueryResult &a0)
    self._noteCreation(QCollisionQueryResult, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResultC1ERKS1_',
        self._valueOf(a0),
    ))

  @overload(WAIT['Qt3DRender.RayCasting.QCollisionQueryResultPrivate'])
  def __init__(
      self,
      p: Qt3DRender.RayCasting.QCollisionQueryResultPrivate,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RayCasting::QCollisionQueryResult::QCollisionQueryResult(
    QCollisionQueryResultPrivate &p)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult.html

    Parameters
    ----------

    p : Qt3DRender.RayCasting.QCollisionQueryResultPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  Qt3DRender::RayCasting::QCollisionQueryResult::
    #      QCollisionQueryResult(QCollisionQueryResultPrivate &p)
    self._noteCreation(QCollisionQueryResult, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResultC1ERNS0_28'
        'QCollisionQueryResultPrivateE',
        self._addressOf(p),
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

  @overload(THIS)
  def swap(self, other: QCollisionQueryResult) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::RayCasting::QCollisionQueryResult::swap(QCollisionQueryResult
    &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult.html

    Parameters
    ----------

    other : QCollisionQueryResult
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Qt3DRender::RayCasting::QCollisionQueryResult::swap(
    #      QCollisionQueryResult &other)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult4swapERS1_',
        self._addressOf(other),
    )

  def d_func(
      self,
  ) -> Optional[Qt3DRender.RayCasting.QCollisionQueryResultPrivate]:
    """
    Calls Qt's 'QCollisionQueryResultPrivate
    *Qt3DRender::RayCasting::QCollisionQueryResult::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qcollisionqueryresult.html

    Returns
    -------

    Optional[Qt3DRender.RayCasting.QCollisionQueryResultPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCollisionQueryResultPrivate
    #      *Qt3DRender::RayCasting::QCollisionQueryResult::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult6d_funcEv',
    )
    return Qt3DRender.RayCasting.QCollisionQueryResultPrivate._cuteAt(address)

  @staticmethod
  def entitiesHit(*__, **_) -> Never:
    """
    Qt's 'std::vector<Qt3DCore::QNodeId>
    Qt3DRender::RayCasting::QCollisionQueryResult::entitiesHit() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.RayCasting.QCollisionQueryResult.entitiesHit' has no "
        "cute function yet. Qt's 'std::vector<Qt3DCore::QNodeId> "
        "Qt3DRender::RayCasting::QCollisionQueryResult::entitiesHit() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def hits(*__, **_) -> Never:
    """
    Qt's 'const std::vector<Hit>
    &Qt3DRender::RayCasting::QCollisionQueryResult::hits() const': gives
    'std::vector<Qt3DRender::RayCasting::QCollisionQueryResult::Hit>', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.RayCasting.QCollisionQueryResult.hits' has no cute "
        "function yet. Qt's 'const std::vector<Hit> "
        "&Qt3DRender::RayCasting::QCollisionQueryResult::hits() const': "
        "gives "
        "'std::vector<Qt3DRender::RayCasting::QCollisionQueryResult::Hit>', "
        "which has no cute class yet.")


#  Qt's 'QList<Qt3DRender::RayCasting::QCollisionQueryResult>': the list of
#  Qt3DRender::RayCasting::QCollisionQueryResult, which
#  'QList[QCollisionQueryResult]' gives. It is made here, so that there is
#  one as soon as there can be a
#  Qt3DRender::RayCasting::QCollisionQueryResult.
QList.createKind(
    QCollisionQueryResult, 'value',
    make='ritual_list_make_Qt3DRender__RayCasting__QCollisionQueryResult',
    add='ritual_list_add_Qt3DRender__RayCasting__QCollisionQueryResult',
    size='ritual_list_size_Qt3DRender__RayCasting__QCollisionQueryResult',
    at='ritual_list_at_Qt3DRender__RayCasting__QCollisionQueryResult',
    drop='ritual_list_drop_Qt3DRender__RayCasting__QCollisionQueryResult',
)
