"""
QSSGRhiParticleData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiParticleData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiParticleData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiParticleData: a plain Python object standing
  in front of one C++ QSSGRhiParticleData.

  C++ hands a QSSGRhiParticleData around as a copy, so every C++
  QSSGRhiParticleData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiParticleData yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSSGRhiParticleData that
  Python can read are attributes, 7 in all: 'texture', 'sortedData',
  'convertData', 'sortData', 'particleCount', 'serial', 'sorting'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiParticleData::~QSSGRhiParticleData()': the destructor:
    Python removes its C++ QSSGRhiParticleData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRhiParticleData is created at the first use, not by
    'QSSGRhiParticleData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiParticleData back gives a copy the ritual made
    for Python, in a new cute QSSGRhiParticleData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiParticleData'

  #  Qt's '~QSSGRhiParticleData()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiParticleData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGRhiParticleDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiParticleData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  texture = Field()
  sortedData = Field()
  convertData = Field()
  sortData = Field()
  particleCount = Field()
  serial = Field()
  sorting = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @texture.GET
  def _getTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSSGRhiParticleData::texture'.
    """
    #  reads the data member QRhiTexture * QSSGRhiParticleData::texture
    address = self.uglySide.call('ritual_get_19QSSGRhiParticleData7texture')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @sortedData.GET
  def _getSortedData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRhiParticleData::sortedData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiParticleData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGRhiParticleData::sortedData
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiParticleData10sortedData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @convertData.GET
  def _getConvertData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRhiParticleData::convertData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiParticleData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGRhiParticleData::convertData
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiParticleData11convertData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @sortData.GET
  def _getSortData(self) -> QList[QSSGRhiSortData]:
    """
    Reads Qt's data member 'QList<QSSGRhiSortData>
    QSSGRhiParticleData::sortData' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRhiParticleData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRhiSortData>
    #      QSSGRhiParticleData::sortData
    address = self.uglySide.call('ritual_get_19QSSGRhiParticleData8sortData')
    from . import QSSGRhiSortData
    return QList[QSSGRhiSortData]._cuteInside(address, self)

  @particleCount.GET
  def _getParticleCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiParticleData::particleCount'.
    """
    #  reads the data member int QSSGRhiParticleData::particleCount
    return self.uglySide.call(
        'ritual_get_19QSSGRhiParticleData13particleCount',
    )

  @serial.GET
  def _getSerial(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiParticleData::serial'.
    """
    #  reads the data member int QSSGRhiParticleData::serial
    return self.uglySide.call('ritual_get_19QSSGRhiParticleData6serial')

  @sorting.GET
  def _getSorting(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRhiParticleData::sorting'.
    """
    #  reads the data member bool QSSGRhiParticleData::sorting
    return self.uglySide.call('ritual_get_19QSSGRhiParticleData7sorting')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @texture.SET
  def _setTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QSSGRhiParticleData::texture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSSGRhiParticleData::texture
    self.uglySide.call(
        'ritual_set_19QSSGRhiParticleData7texture', self._addressOf(value),
    )

  @sortedData.SET
  def _setSortedData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGRhiParticleData::sortedData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('sortedData', value, QByteArray)
    #  writes the data member QByteArray QSSGRhiParticleData::sortedData
    self.uglySide.call(
        'ritual_set_19QSSGRhiParticleData10sortedData', self._valueOf(value),
    )

  @convertData.SET
  def _setConvertData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGRhiParticleData::convertData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('convertData', value, QByteArray)
    #  writes the data member QByteArray QSSGRhiParticleData::convertData
    self.uglySide.call(
        'ritual_set_19QSSGRhiParticleData11convertData',
        self._valueOf(value),
    )

  @sortData.SET
  def _setSortData(self, value: QList[QSSGRhiSortData]) -> None:
    """
    Writes Qt's data member 'QList<QSSGRhiSortData>
    QSSGRhiParticleData::sortData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiSortData
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRhiSortData](value)
    if not isinstance(value, QList[QSSGRhiSortData]):
      raise TypeException('sortData', value, QList[QSSGRhiSortData])
    #  writes the data member QList<QSSGRhiSortData>
    #      QSSGRhiParticleData::sortData
    self.uglySide.call(
        'ritual_set_19QSSGRhiParticleData8sortData', self._valueOf(value),
    )

  @particleCount.SET
  def _setParticleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiParticleData::particleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('particleCount', value, int)
    #  writes the data member int QSSGRhiParticleData::particleCount
    self.uglySide.call(
        'ritual_set_19QSSGRhiParticleData13particleCount', value,
    )

  @serial.SET
  def _setSerial(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiParticleData::serial'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serial', value, int)
    #  writes the data member int QSSGRhiParticleData::serial
    self.uglySide.call('ritual_set_19QSSGRhiParticleData6serial', value)

  @sorting.SET
  def _setSorting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRhiParticleData::sorting'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sorting', value, bool)
    #  writes the data member bool QSSGRhiParticleData::sorting
    self.uglySide.call('ritual_set_19QSSGRhiParticleData7sorting', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiParticleData:
    """
    Gives a new QSSGRhiParticleData made by Qt's copy constructor: a C++
    QSSGRhiParticleData of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRhiParticleData(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiParticleData:
    """As '__copy__': C++ copies a QSSGRhiParticleData whole."""
    return QSSGRhiParticleData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiParticleData::QSSGRhiParticleData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhiparticledata.html#QSSGRhiParticleData
    """
    #  QSSGRhiParticleData::QSSGRhiParticleData()
    self._noteCreation(QSSGRhiParticleData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRhiParticleDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiParticleData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiParticleData::QSSGRhiParticleData(const QSSGRhiParticleData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhiparticledata.html#QSSGRhiParticleData

    Parameters
    ----------

    other : QSSGRhiParticleData
      Passed on as a value: Qt reads the C++ QSSGRhiParticleData, which stays
      Python's own.
    """
    #  QSSGRhiParticleData::QSSGRhiParticleData(const QSSGRhiParticleData
    #      &other)
    self._noteCreation(QSSGRhiParticleData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRhiParticleDataC1ERKS_',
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
