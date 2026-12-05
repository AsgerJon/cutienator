"""
Qt3DCore::BoundingVolumeComputeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/calcboundingvolumejob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::BoundingVolumeComputeData to be private: it declares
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
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BoundingVolumeComputeData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::BoundingVolumeComputeData: a plain Python
  object standing in front of one C++ Qt3DCore::BoundingVolumeComputeData.

  C++ hands a Qt3DCore::BoundingVolumeComputeData around as a copy, so every
  C++ Qt3DCore::BoundingVolumeComputeData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::BoundingVolumeComputeData that has a
  ritual and that Python can call so far, 3 names in all: 'fromView',
  'valid', 'compute'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's Qt3DCore::BoundingVolumeComputeData that Python
  can read are attributes, 5 in all: 'entity', 'provider',
  'positionAttribute', 'indexAttribute', 'vertexCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::BoundingVolumeComputeData::~BoundingVolumeComputeData()':
    the destructor: Python removes its C++
    Qt3DCore::BoundingVolumeComputeData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::BoundingVolumeComputeData is created at the first use,
    not by 'Qt3DCore::BoundingVolumeComputeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::BoundingVolumeComputeData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DCore::BoundingVolumeComputeData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QGeometryView'])
  @overload(NoneType)
  def fromView(
      view: Optional[Qt3DCore.QGeometryView],
  ) -> BoundingVolumeComputeData:
    """
    Calls Qt's 'BoundingVolumeComputeData
    Qt3DCore::BoundingVolumeComputeData::fromView(QGeometryView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputedata.html#fromView

    Parameters
    ----------

    view : Optional[Qt3DCore.QGeometryView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    BoundingVolumeComputeData
      A new cute Qt3DCore::BoundingVolumeComputeData around the copy Qt gave
      back. Python owns it.
    """
    #  BoundingVolumeComputeData
    #      Qt3DCore::BoundingVolumeComputeData::fromView(QGeometryView *view)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore25BoundingVolumeComputeData8fromViewEPNS_13QGeom'
        'etryViewE',
        CuteMixin._addressOf(view),
    )
    return BoundingVolumeComputeData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::BoundingVolumeComputeData'

  #  Qt's '~Qt3DCore::BoundingVolumeComputeData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DCore::BoundingVolumeComputeData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore25BoundingVolumeComputeDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::BoundingVolumeComputeData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  entity = Field()
  provider = Field()
  positionAttribute = Field()
  indexAttribute = Field()
  vertexCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entity.GET
  def _getEntity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::BoundingVolumeComputeData::entity'.
    """
    #  reads the data member QEntity *
    #      Qt3DCore::BoundingVolumeComputeData::entity
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore25BoundingVolumeComputeData6entity',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @provider.GET
  def _getProvider(self) -> Optional[Qt3DCore.QBoundingVolume]:
    """
    Reads Qt's data member 'Qt3DCore::QBoundingVolume *
    Qt3DCore::BoundingVolumeComputeData::provider'.
    """
    #  reads the data member QBoundingVolume *
    #      Qt3DCore::BoundingVolumeComputeData::provider
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore25BoundingVolumeComputeData8provider',
    )
    return Qt3DCore.QBoundingVolume._cuteAt(address)

  @positionAttribute.GET
  def _getPositionAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeData::positionAttribute'.
    """
    #  reads the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeData::positionAttribute
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore25BoundingVolumeComputeData17positionAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @indexAttribute.GET
  def _getIndexAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeData::indexAttribute'.
    """
    #  reads the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeData::indexAttribute
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore25BoundingVolumeComputeData14indexAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @vertexCount.GET
  def _getVertexCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::BoundingVolumeComputeData::vertexCount'.
    """
    #  reads the data member int
    #      Qt3DCore::BoundingVolumeComputeData::vertexCount
    return self.uglySide.call(
        'ritual_get_8Qt3DCore25BoundingVolumeComputeData11vertexCount',
    )

  def valid(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::BoundingVolumeComputeData::valid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputedata.html#valid
    """
    #  bool Qt3DCore::BoundingVolumeComputeData::valid() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore25BoundingVolumeComputeData5validEv',
    )

  def compute(self) -> Qt3DCore.BoundingVolumeComputeResult:
    """
    Calls Qt's 'BoundingVolumeComputeResult
    Qt3DCore::BoundingVolumeComputeData::compute() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputedata.html#compute

    Returns
    -------

    Qt3DCore.BoundingVolumeComputeResult
      A new cute Qt3DCore::BoundingVolumeComputeResult around the copy Qt
      gave back. Python owns it.
    """
    #  BoundingVolumeComputeResult
    #      Qt3DCore::BoundingVolumeComputeData::compute() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore25BoundingVolumeComputeData7computeEv',
    )
    return Qt3DCore.BoundingVolumeComputeResult._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entity.SET
  def _setEntity(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::BoundingVolumeComputeData::entity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('entity', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member QEntity *
    #      Qt3DCore::BoundingVolumeComputeData::entity
    self.uglySide.call(
        'ritual_set_8Qt3DCore25BoundingVolumeComputeData6entity',
        self._addressOf(value),
    )

  @provider.SET
  def _setProvider(self, value: Qt3DCore.QBoundingVolume) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBoundingVolume *
    Qt3DCore::BoundingVolumeComputeData::provider'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBoundingVolume, NoneType)):
      raise TypeException(
          'provider', value, Qt3DCore.QBoundingVolume, NoneType)
    #  writes the data member QBoundingVolume *
    #      Qt3DCore::BoundingVolumeComputeData::provider
    self.uglySide.call(
        'ritual_set_8Qt3DCore25BoundingVolumeComputeData8provider',
        self._addressOf(value),
    )

  @positionAttribute.SET
  def _setPositionAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeData::positionAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'positionAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeData::positionAttribute
    self.uglySide.call(
        'ritual_set_8Qt3DCore25BoundingVolumeComputeData17positionAttribute',
        self._addressOf(value),
    )

  @indexAttribute.SET
  def _setIndexAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DCore::BoundingVolumeComputeData::indexAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'indexAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member QAttribute *
    #      Qt3DCore::BoundingVolumeComputeData::indexAttribute
    self.uglySide.call(
        'ritual_set_8Qt3DCore25BoundingVolumeComputeData14indexAttribute',
        self._addressOf(value),
    )

  @vertexCount.SET
  def _setVertexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::BoundingVolumeComputeData::vertexCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vertexCount', value, int)
    #  writes the data member int
    #      Qt3DCore::BoundingVolumeComputeData::vertexCount
    self.uglySide.call(
        'ritual_set_8Qt3DCore25BoundingVolumeComputeData11vertexCount',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BoundingVolumeComputeData:
    """
    Gives a new Qt3DCore::BoundingVolumeComputeData made by Qt's copy
    constructor: a C++ Qt3DCore::BoundingVolumeComputeData of its own, which
    Python owns, holding what this one holds.
    """
    return BoundingVolumeComputeData(self)

  def __deepcopy__(self, memo: dict) -> BoundingVolumeComputeData:
    """As '__copy__': C++ copies a Qt3DCore::BoundingVolumeComputeData whole."""
    return BoundingVolumeComputeData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::BoundingVolumeComputeData::BoundingVolumeComputeData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputedata.html
    """
    #  Qt3DCore::BoundingVolumeComputeData::BoundingVolumeComputeData()
    self._noteCreation(BoundingVolumeComputeData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore25BoundingVolumeComputeDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BoundingVolumeComputeData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::BoundingVolumeComputeData::BoundingVolumeComputeData(const
    Qt3DCore::BoundingVolumeComputeData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecomputedata.html

    Parameters
    ----------

    other : BoundingVolumeComputeData
      Passed on as a value: Qt reads the C++
      Qt3DCore::BoundingVolumeComputeData, which stays Python's own.
    """
    #  Qt3DCore::BoundingVolumeComputeData::BoundingVolumeComputeData(const
    #      Qt3DCore::BoundingVolumeComputeData &other)
    self._noteCreation(BoundingVolumeComputeData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore25BoundingVolumeComputeDataC1ERKS0_',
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
