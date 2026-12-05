"""
Qt3DCore::BoundingVolumeComputeResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/calcboundingvolumejob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::BoundingVolumeComputeResult to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BoundingVolumeComputeResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::BoundingVolumeComputeResult: a plain Python
  object standing in front of one C++ Qt3DCore::BoundingVolumeComputeResult.

  C++ hands a Qt3DCore::BoundingVolumeComputeResult around as a copy, so
  every C++ Qt3DCore::BoundingVolumeComputeResult behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::BoundingVolumeComputeResult that has a
  ritual and that Python can call so far, 1 name in all: 'valid'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::BoundingVolumeComputeResult that Python can read are attributes,
  8 in all: 'entity', 'provider', 'positionAttribute', 'indexAttribute',
  'm_min', 'm_max', 'm_center', 'm_radius'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DCore::BoundingVolumeComputeResult::~BoundingVolumeComputeResult()':
    the destructor: Python removes its C++
    Qt3DCore::BoundingVolumeComputeResult by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::BoundingVolumeComputeResult is created at the first
    use, not by 'Qt3DCore::BoundingVolumeComputeResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::BoundingVolumeComputeResult back gives a
    copy the ritual made for Python, in a new cute
    Qt3DCore::BoundingVolumeComputeResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::BoundingVolumeComputeResult'

  #  Qt's '~Qt3DCore::BoundingVolumeComputeResult()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DCore::BoundingVolumeComputeResult
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore27BoundingVolumeComputeResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::BoundingVolumeComputeResult, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  entity = Field()
  provider = Field()
  positionAttribute = Field()
  indexAttribute = Field()
  m_min = Field()
  m_max = Field()
  m_center = Field()
  m_radius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entity.GET
  def _getEntity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::BoundingVolumeComputeResult::entity'.
    """
    #  reads the data member QEntity *
    #      Qt3DCore::BoundingVolumeComputeResult::entity
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult6entity',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @provider.GET
  def _getProvider(self) -> Optional[Qt3DCore.QBoundingVolume]:
    """
    Reads Qt's data member 'Qt3DCore::QBoundingVolume *
    Qt3DCore::BoundingVolumeComputeResult::provider'.
    """
    #  reads the data member QBoundingVolume *
    #      Qt3DCore::BoundingVolumeComputeResult::provider
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult8provider',
    )
    return Qt3DCore.QBoundingVolume._cuteAt(address)

  @positionAttribute.GET
  def _getPositionAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeResult::positionAttribute'.
    """
    #  reads the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeResult::positionAttribute
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult17positionAttribu'
        'te',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @indexAttribute.GET
  def _getIndexAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeResult::indexAttribute'.
    """
    #  reads the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeResult::indexAttribute
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult14indexAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_min.GET
  def _getM_min(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeComputeResult::m_min' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::BoundingVolumeComputeResult. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::BoundingVolumeComputeResult::m_min
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult5m_min',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_max.GET
  def _getM_max(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeComputeResult::m_max' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::BoundingVolumeComputeResult. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::BoundingVolumeComputeResult::m_max
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult5m_max',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_center.GET
  def _getM_center(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeComputeResult::m_center' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::BoundingVolumeComputeResult. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::BoundingVolumeComputeResult::m_center
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult8m_center',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DCore::BoundingVolumeComputeResult::m_radius'.
    """
    #  reads the data member float
    #      Qt3DCore::BoundingVolumeComputeResult::m_radius
    return self.uglySide.call(
        'ritual_get_8Qt3DCore27BoundingVolumeComputeResult8m_radius',
    )

  def valid(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::BoundingVolumeComputeResult::valid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputeresult.html#valid
    """
    #  bool Qt3DCore::BoundingVolumeComputeResult::valid() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore27BoundingVolumeComputeResult5validEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entity.SET
  def _setEntity(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::BoundingVolumeComputeResult::entity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('entity', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member QEntity *
    #      Qt3DCore::BoundingVolumeComputeResult::entity
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult6entity',
        self._addressOf(value),
    )

  @provider.SET
  def _setProvider(self, value: Qt3DCore.QBoundingVolume) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBoundingVolume *
    Qt3DCore::BoundingVolumeComputeResult::provider'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBoundingVolume, NoneType)):
      raise TypeException(
          'provider', value, Qt3DCore.QBoundingVolume, NoneType)
    #  writes the data member QBoundingVolume *
    #      Qt3DCore::BoundingVolumeComputeResult::provider
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult8provider',
        self._addressOf(value),
    )

  @positionAttribute.SET
  def _setPositionAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeResult::positionAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'positionAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeResult::positionAttribute
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult17positionAttribu'
        'te',
        self._addressOf(value),
    )

  @indexAttribute.SET
  def _setIndexAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeResult::indexAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'indexAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeResult::indexAttribute
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult14indexAttribute',
        self._addressOf(value),
    )

  @m_min.SET
  def _setM_min(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeComputeResult::m_min'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_min', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::BoundingVolumeComputeResult::m_min
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult5m_min',
        self._valueOf(value),
    )

  @m_max.SET
  def _setM_max(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeComputeResult::m_max'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_max', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::BoundingVolumeComputeResult::m_max
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult5m_max',
        self._valueOf(value),
    )

  @m_center.SET
  def _setM_center(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeComputeResult::m_center'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_center', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::BoundingVolumeComputeResult::m_center
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult8m_center',
        self._valueOf(value),
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DCore::BoundingVolumeComputeResult::m_radius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member float
    #      Qt3DCore::BoundingVolumeComputeResult::m_radius
    self.uglySide.call(
        'ritual_set_8Qt3DCore27BoundingVolumeComputeResult8m_radius', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BoundingVolumeComputeResult:
    """
    Gives a new Qt3DCore::BoundingVolumeComputeResult made by Qt's copy
    constructor: a C++ Qt3DCore::BoundingVolumeComputeResult of its own,
    which Python owns, holding what this one holds.
    """
    return BoundingVolumeComputeResult(self)

  def __deepcopy__(self, memo: dict) -> BoundingVolumeComputeResult:
    """As '__copy__': C++ copies a Qt3DCore::BoundingVolumeComputeResult whole."""
    return BoundingVolumeComputeResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::BoundingVolumeComputeResult::BoundingVolumeComputeResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputeresult.html
    """
    #  Qt3DCore::BoundingVolumeComputeResult::BoundingVolumeComputeResult()
    self._noteCreation(BoundingVolumeComputeResult, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore27BoundingVolumeComputeResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BoundingVolumeComputeResult) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::BoundingVolumeComputeResult::BoundingVolumeComputeResult(const
    Qt3DCore::BoundingVolumeComputeResult &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputeresult.html

    Parameters
    ----------

    other : BoundingVolumeComputeResult
      Passed on as a value: Qt reads the C++
      Qt3DCore::BoundingVolumeComputeResult, which stays Python's own.
    """
    #  Qt3DCore::BoundingVolumeComputeResult::
    #      BoundingVolumeComputeResult(const
    #      Qt3DCore::BoundingVolumeComputeResult &other)
    self._noteCreation(BoundingVolumeComputeResult, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore27BoundingVolumeComputeResultC1ERKS0_',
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
