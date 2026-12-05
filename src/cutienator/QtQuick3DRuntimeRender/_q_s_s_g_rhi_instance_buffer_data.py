"""
QSSGRhiInstanceBufferData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiInstanceBufferData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiInstanceBufferData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiInstanceBufferData: a plain Python object
  standing in front of one C++ QSSGRhiInstanceBufferData.

  C++ hands a QSSGRhiInstanceBufferData around as a copy, so every C++
  QSSGRhiInstanceBufferData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiInstanceBufferData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRhiInstanceBufferData that Python can read are attributes, 9 in all:
  'buffer', 'sortedData', 'sortData', 'sortedCameraDirection',
  'cameraPosition', 'lodData', 'serial', 'owned', 'sorting'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiInstanceBufferData::~QSSGRhiInstanceBufferData()': the
    destructor: Python removes its C++ QSSGRhiInstanceBufferData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiInstanceBufferData is created at the first use, not by
    'QSSGRhiInstanceBufferData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiInstanceBufferData back gives a copy the
    ritual made for Python, in a new cute QSSGRhiInstanceBufferData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiInstanceBufferData'

  #  Qt's '~QSSGRhiInstanceBufferData()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiInstanceBufferData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGRhiInstanceBufferDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiInstanceBufferData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  buffer = Field()
  sortedData = Field()
  sortData = Field()
  sortedCameraDirection = Field()
  cameraPosition = Field()
  lodData = Field()
  serial = Field()
  owned = Field()
  sorting = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buffer.GET
  def _getBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * QSSGRhiInstanceBufferData::buffer'.
    """
    #  reads the data member QRhiBuffer * QSSGRhiInstanceBufferData::buffer
    address = self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData6buffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @sortedData.GET
  def _getSortedData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRhiInstanceBufferData::sortedData'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiInstanceBufferData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGRhiInstanceBufferData::sortedData
    address = self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData10sortedData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @sortData.GET
  def _getSortData(self) -> QList[QSSGRhiSortData]:
    """
    Reads Qt's data member 'QList<QSSGRhiSortData>
    QSSGRhiInstanceBufferData::sortData' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRhiInstanceBufferData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRhiSortData>
    #      QSSGRhiInstanceBufferData::sortData
    address = self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData8sortData',
    )
    from . import QSSGRhiSortData
    return QList[QSSGRhiSortData]._cuteInside(address, self)

  @sortedCameraDirection.GET
  def _getSortedCameraDirection(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QSSGRhiInstanceBufferData::sortedCameraDirection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRhiInstanceBufferData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QSSGRhiInstanceBufferData::sortedCameraDirection
    address = self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData21sortedCameraDirection',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @cameraPosition.GET
  def _getCameraPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QSSGRhiInstanceBufferData::cameraPosition' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRhiInstanceBufferData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QSSGRhiInstanceBufferData::cameraPosition
    address = self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData14cameraPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @lodData.GET
  def _getLodData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRhiInstanceBufferData::lodData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiInstanceBufferData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGRhiInstanceBufferData::lodData
    address = self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData7lodData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @serial.GET
  def _getSerial(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiInstanceBufferData::serial'.
    """
    #  reads the data member int QSSGRhiInstanceBufferData::serial
    return self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData6serial',
    )

  @owned.GET
  def _getOwned(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRhiInstanceBufferData::owned'.
    """
    #  reads the data member bool QSSGRhiInstanceBufferData::owned
    return self.uglySide.call('ritual_get_25QSSGRhiInstanceBufferData5owned')

  @sorting.GET
  def _getSorting(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRhiInstanceBufferData::sorting'.
    """
    #  reads the data member bool QSSGRhiInstanceBufferData::sorting
    return self.uglySide.call(
        'ritual_get_25QSSGRhiInstanceBufferData7sorting',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buffer.SET
  def _setBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * QSSGRhiInstanceBufferData::buffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('buffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * QSSGRhiInstanceBufferData::buffer
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData6buffer',
        self._addressOf(value),
    )

  @sortedData.SET
  def _setSortedData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRhiInstanceBufferData::sortedData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('sortedData', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRhiInstanceBufferData::sortedData
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData10sortedData',
        self._valueOf(value),
    )

  @sortData.SET
  def _setSortData(self, value: QList[QSSGRhiSortData]) -> None:
    """
    Writes Qt's data member 'QList<QSSGRhiSortData>
    QSSGRhiInstanceBufferData::sortData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRhiSortData
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRhiSortData](value)
    if not isinstance(value, QList[QSSGRhiSortData]):
      raise TypeException('sortData', value, QList[QSSGRhiSortData])
    #  writes the data member QList<QSSGRhiSortData>
    #      QSSGRhiInstanceBufferData::sortData
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData8sortData',
        self._valueOf(value),
    )

  @sortedCameraDirection.SET
  def _setSortedCameraDirection(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRhiInstanceBufferData::sortedCameraDirection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('sortedCameraDirection', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGRhiInstanceBufferData::sortedCameraDirection
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData21sortedCameraDirection',
        self._valueOf(value),
    )

  @cameraPosition.SET
  def _setCameraPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRhiInstanceBufferData::cameraPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('cameraPosition', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGRhiInstanceBufferData::cameraPosition
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData14cameraPosition',
        self._valueOf(value),
    )

  @lodData.SET
  def _setLodData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGRhiInstanceBufferData::lodData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('lodData', value, QByteArray)
    #  writes the data member QByteArray QSSGRhiInstanceBufferData::lodData
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData7lodData',
        self._valueOf(value),
    )

  @serial.SET
  def _setSerial(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiInstanceBufferData::serial'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serial', value, int)
    #  writes the data member int QSSGRhiInstanceBufferData::serial
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData6serial', value,
    )

  @owned.SET
  def _setOwned(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRhiInstanceBufferData::owned'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('owned', value, bool)
    #  writes the data member bool QSSGRhiInstanceBufferData::owned
    self.uglySide.call('ritual_set_25QSSGRhiInstanceBufferData5owned', value)

  @sorting.SET
  def _setSorting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRhiInstanceBufferData::sorting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sorting', value, bool)
    #  writes the data member bool QSSGRhiInstanceBufferData::sorting
    self.uglySide.call(
        'ritual_set_25QSSGRhiInstanceBufferData7sorting', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiInstanceBufferData:
    """
    Gives a new QSSGRhiInstanceBufferData made by Qt's copy constructor: a
    C++ QSSGRhiInstanceBufferData of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGRhiInstanceBufferData(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiInstanceBufferData:
    """As '__copy__': C++ copies a QSSGRhiInstanceBufferData whole."""
    return QSSGRhiInstanceBufferData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiInstanceBufferData::QSSGRhiInstanceBufferData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhiinstancebufferdata.html
    """
    #  QSSGRhiInstanceBufferData::QSSGRhiInstanceBufferData()
    self._noteCreation(QSSGRhiInstanceBufferData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN25QSSGRhiInstanceBufferDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiInstanceBufferData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiInstanceBufferData::QSSGRhiInstanceBufferData(const
    QSSGRhiInstanceBufferData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhiinstancebufferdata.html

    Parameters
    ----------

    other : QSSGRhiInstanceBufferData
      Passed on as a value: Qt reads the C++ QSSGRhiInstanceBufferData, which
      stays Python's own.
    """
    #  QSSGRhiInstanceBufferData::QSSGRhiInstanceBufferData(const
    #      QSSGRhiInstanceBufferData &other)
    self._noteCreation(QSSGRhiInstanceBufferData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGRhiInstanceBufferDataC1ERKS_',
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


#  Qt's 'QHash<QSSGRenderInstanceTable *, QSSGRhiInstanceBufferData>', which
#  'QHash[QSSGRenderInstanceTable, QSSGRhiInstanceBufferData]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from . import QSSGRenderInstanceTable
QHash.createSpecialization(
    QSSGRenderInstanceTable, QSSGRhiInstanceBufferData, 'value',
    keyCrossing='address',
    make='ritual_map_make_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
    put='ritual_map_put_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
    size='ritual_map_size_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
    key='ritual_map_key_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
    value='ritual_map_value_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
    has='ritual_map_has_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
    get='ritual_map_get_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
    drop='ritual_map_drop_QHash_QSSGRenderInstanceTable_ptr_QSSGRhiInstanceBufferData',
)
