"""
QCanSignalDescriptionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qcansignaldescription_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanSignalDescriptionPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSharedData, QSysInfo
from . import QtCanBus, QCanSignalDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QCanSignalDescriptionPrivate(QSharedData):
  """
  The cute side of Qt's QCanSignalDescriptionPrivate: a plain Python object
  standing in front of one C++ QCanSignalDescriptionPrivate.

  It is built on the cute 'QSharedData', as Qt's QCanSignalDescriptionPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QCanSignalDescriptionPrivate around as a copy, so every C++
  QCanSignalDescriptionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QCanSignalDescriptionPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'muxValueInRange', 'isShared',
  'get'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QCanSignalDescriptionPrivate that Python can read are
  attributes, 15 in all: 'name', 'unit', 'receiver', 'comment', 'source',
  'endian', 'format', 'startBit', 'dataLength', 'factor', 'offset',
  'scaling', 'minimum', 'maximum', 'muxState'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanSignalDescriptionPrivate::~QCanSignalDescriptionPrivate()': the
    destructor: Python removes its C++ QCanSignalDescriptionPrivate by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QCanSignalDescriptionPrivate is created at the first use, not by
    'QCanSignalDescriptionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanSignalDescriptionPrivate back gives a copy the
    ritual made for Python, in a new cute QCanSignalDescriptionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanSignalDescription)
  def get(
      desc: QCanSignalDescription,
  ) -> Optional[QCanSignalDescriptionPrivate]:
    """
    Calls Qt's 'QCanSignalDescriptionPrivate
    *QCanSignalDescriptionPrivate::get(const QCanSignalDescription &desc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcansignaldescriptionprivate.html#get

    Parameters
    ----------

    desc : QCanSignalDescription
      Passed on as a value: Qt reads the C++ QCanSignalDescription, which
      stays Python's own.

    Returns
    -------

    Optional[QCanSignalDescriptionPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanSignalDescriptionPrivate *QCanSignalDescriptionPrivate::get(const
    #      QCanSignalDescription &desc)
    address = Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN28QCanSignalDescriptionPrivate3getERK21QCanSignalDescript'
        'ion',
        CuteMixin._valueOf(desc),
    )
    return QCanSignalDescriptionPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanSignalDescriptionPrivate'

  #  Qt's '~QCanSignalDescriptionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QCanSignalDescriptionPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QCanSignalDescriptionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanSignalDescriptionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  unit = Field()
  receiver = Field()
  comment = Field()
  source = Field()
  endian = Field()
  format = Field()
  startBit = Field()
  dataLength = Field()
  factor = Field()
  offset = Field()
  scaling = Field()
  minimum = Field()
  maximum = Field()
  muxState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QCanSignalDescriptionPrivate::name'.
    """
    #  reads the data member QString QCanSignalDescriptionPrivate::name
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate4name',
    )

  @unit.GET
  def _getUnit(self) -> str:
    """
    Reads Qt's data member 'QString QCanSignalDescriptionPrivate::unit'.
    """
    #  reads the data member QString QCanSignalDescriptionPrivate::unit
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate4unit',
    )

  @receiver.GET
  def _getReceiver(self) -> str:
    """
    Reads Qt's data member 'QString QCanSignalDescriptionPrivate::receiver'.
    """
    #  reads the data member QString QCanSignalDescriptionPrivate::receiver
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate8receiver',
    )

  @comment.GET
  def _getComment(self) -> str:
    """
    Reads Qt's data member 'QString QCanSignalDescriptionPrivate::comment'.
    """
    #  reads the data member QString QCanSignalDescriptionPrivate::comment
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate7comment',
    )

  @source.GET
  def _getSource(self) -> QtCanBus.DataSource:
    """
    Reads Qt's data member 'QtCanBus::DataSource
    QCanSignalDescriptionPrivate::source'.
    """
    #  reads the data member QtCanBus::DataSource
    #      QCanSignalDescriptionPrivate::source
    return QtCanBus.DataSource(self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate6source',
    ))

  @endian.GET
  def _getEndian(self) -> QSysInfo.Endian:
    """
    Reads Qt's data member 'QSysInfo::Endian
    QCanSignalDescriptionPrivate::endian'.
    """
    #  reads the data member QSysInfo::Endian
    #      QCanSignalDescriptionPrivate::endian
    return QSysInfo.Endian(self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate6endian',
    ))

  @format.GET
  def _getFormat(self) -> QtCanBus.DataFormat:
    """
    Reads Qt's data member 'QtCanBus::DataFormat
    QCanSignalDescriptionPrivate::format'.
    """
    #  reads the data member QtCanBus::DataFormat
    #      QCanSignalDescriptionPrivate::format
    return QtCanBus.DataFormat(self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate6format',
    ))

  @startBit.GET
  def _getStartBit(self) -> int:
    """
    Reads Qt's data member 'quint16 QCanSignalDescriptionPrivate::startBit'.
    """
    #  reads the data member quint16 QCanSignalDescriptionPrivate::startBit
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate8startBit',
    )

  @dataLength.GET
  def _getDataLength(self) -> int:
    """
    Reads Qt's data member 'quint16
    QCanSignalDescriptionPrivate::dataLength'.
    """
    #  reads the data member quint16 QCanSignalDescriptionPrivate::dataLength
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate10dataLength',
    )

  @factor.GET
  def _getFactor(self) -> float:
    """
    Reads Qt's data member 'double QCanSignalDescriptionPrivate::factor'.
    """
    #  reads the data member double QCanSignalDescriptionPrivate::factor
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate6factor',
    )

  @offset.GET
  def _getOffset(self) -> float:
    """
    Reads Qt's data member 'double QCanSignalDescriptionPrivate::offset'.
    """
    #  reads the data member double QCanSignalDescriptionPrivate::offset
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate6offset',
    )

  @scaling.GET
  def _getScaling(self) -> float:
    """
    Reads Qt's data member 'double QCanSignalDescriptionPrivate::scaling'.
    """
    #  reads the data member double QCanSignalDescriptionPrivate::scaling
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate7scaling',
    )

  @minimum.GET
  def _getMinimum(self) -> float:
    """
    Reads Qt's data member 'double QCanSignalDescriptionPrivate::minimum'.
    """
    #  reads the data member double QCanSignalDescriptionPrivate::minimum
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate7minimum',
    )

  @maximum.GET
  def _getMaximum(self) -> float:
    """
    Reads Qt's data member 'double QCanSignalDescriptionPrivate::maximum'.
    """
    #  reads the data member double QCanSignalDescriptionPrivate::maximum
    return self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate7maximum',
    )

  @muxState.GET
  def _getMuxState(self) -> QtCanBus.MultiplexState:
    """
    Reads Qt's data member 'QtCanBus::MultiplexState
    QCanSignalDescriptionPrivate::muxState'.
    """
    #  reads the data member QtCanBus::MultiplexState
    #      QCanSignalDescriptionPrivate::muxState
    return QtCanBus.MultiplexState(self.uglySide.call(
        'ritual_get_28QCanSignalDescriptionPrivate8muxState',
    ))

  @overload(QVariant, QList[QCanSignalDescription.MultiplexValueRange])
  def muxValueInRange(
      self,
      value: QVariant,
      ranges: QList[QCanSignalDescription.MultiplexValueRange],
  ) -> bool:
    """
    Calls Qt's 'bool QCanSignalDescriptionPrivate::muxValueInRange(const
    QVariant &value, const QCanSignalDescription::MultiplexValues &ranges)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcansignaldescriptionprivate.html#muxValueInRange

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    ranges : QList[QCanSignalDescription.MultiplexValueRange]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QCanSignalDescriptionPrivate::muxValueInRange(const QVariant
    #      &value, const QCanSignalDescription::MultiplexValues &ranges)
    #      const
    return self.uglySide.call(
        'ritual_ZNK28QCanSignalDescriptionPrivate15muxValueInRangeERK8QVari'
        'antRK5QListIN21QCanSignalDescription19MultiplexValueRangeEE',
        self._valueOf(value), self._valueOf(ranges),
    )

  def isShared(self) -> bool:
    """
    Calls Qt's 'bool QCanSignalDescriptionPrivate::isShared() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcansignaldescriptionprivate.html#isShared
    """
    #  bool QCanSignalDescriptionPrivate::isShared() const
    return self.uglySide.call(
        'ritual_ZNK28QCanSignalDescriptionPrivate8isSharedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanSignalDescriptionPrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QCanSignalDescriptionPrivate::name
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate4name', value,
    )

  @unit.SET
  def _setUnit(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanSignalDescriptionPrivate::unit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('unit', value, str)
    #  writes the data member QString QCanSignalDescriptionPrivate::unit
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate4unit', value,
    )

  @receiver.SET
  def _setReceiver(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanSignalDescriptionPrivate::receiver'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('receiver', value, str)
    #  writes the data member QString QCanSignalDescriptionPrivate::receiver
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate8receiver', value,
    )

  @comment.SET
  def _setComment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanSignalDescriptionPrivate::comment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('comment', value, str)
    #  writes the data member QString QCanSignalDescriptionPrivate::comment
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate7comment', value,
    )

  @source.SET
  def _setSource(self, value: QtCanBus.DataSource) -> None:
    """
    Writes Qt's data member 'QtCanBus::DataSource
    QCanSignalDescriptionPrivate::source'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtCanBus.DataSource):
      raise TypeException('source', value, QtCanBus.DataSource)
    #  writes the data member QtCanBus::DataSource
    #      QCanSignalDescriptionPrivate::source
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate6source', value.value,
    )

  @endian.SET
  def _setEndian(self, value: QSysInfo.Endian) -> None:
    """
    Writes Qt's data member 'QSysInfo::Endian
    QCanSignalDescriptionPrivate::endian'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSysInfo.Endian):
      raise TypeException('endian', value, QSysInfo.Endian)
    #  writes the data member QSysInfo::Endian
    #      QCanSignalDescriptionPrivate::endian
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate6endian', value.value,
    )

  @format.SET
  def _setFormat(self, value: QtCanBus.DataFormat) -> None:
    """
    Writes Qt's data member 'QtCanBus::DataFormat
    QCanSignalDescriptionPrivate::format'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtCanBus.DataFormat):
      raise TypeException('format', value, QtCanBus.DataFormat)
    #  writes the data member QtCanBus::DataFormat
    #      QCanSignalDescriptionPrivate::format
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate6format', value.value,
    )

  @startBit.SET
  def _setStartBit(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCanSignalDescriptionPrivate::startBit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startBit', value, int)
    #  writes the data member quint16 QCanSignalDescriptionPrivate::startBit
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate8startBit', value,
    )

  @dataLength.SET
  def _setDataLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QCanSignalDescriptionPrivate::dataLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataLength', value, int)
    #  writes the data member quint16
    #      QCanSignalDescriptionPrivate::dataLength
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate10dataLength', value,
    )

  @factor.SET
  def _setFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'double QCanSignalDescriptionPrivate::factor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('factor', value, int, float)
    #  writes the data member double QCanSignalDescriptionPrivate::factor
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate6factor', value,
    )

  @offset.SET
  def _setOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'double QCanSignalDescriptionPrivate::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('offset', value, int, float)
    #  writes the data member double QCanSignalDescriptionPrivate::offset
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate6offset', value,
    )

  @scaling.SET
  def _setScaling(self, value: float) -> None:
    """
    Writes Qt's data member 'double QCanSignalDescriptionPrivate::scaling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('scaling', value, int, float)
    #  writes the data member double QCanSignalDescriptionPrivate::scaling
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate7scaling', value,
    )

  @minimum.SET
  def _setMinimum(self, value: float) -> None:
    """
    Writes Qt's data member 'double QCanSignalDescriptionPrivate::minimum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minimum', value, int, float)
    #  writes the data member double QCanSignalDescriptionPrivate::minimum
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate7minimum', value,
    )

  @maximum.SET
  def _setMaximum(self, value: float) -> None:
    """
    Writes Qt's data member 'double QCanSignalDescriptionPrivate::maximum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maximum', value, int, float)
    #  writes the data member double QCanSignalDescriptionPrivate::maximum
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate7maximum', value,
    )

  @muxState.SET
  def _setMuxState(self, value: QtCanBus.MultiplexState) -> None:
    """
    Writes Qt's data member 'QtCanBus::MultiplexState
    QCanSignalDescriptionPrivate::muxState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtCanBus.MultiplexState):
      raise TypeException('muxState', value, QtCanBus.MultiplexState)
    #  writes the data member QtCanBus::MultiplexState
    #      QCanSignalDescriptionPrivate::muxState
    self.uglySide.call(
        'ritual_set_28QCanSignalDescriptionPrivate8muxState', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanSignalDescriptionPrivate:
    """
    Gives a new QCanSignalDescriptionPrivate made by Qt's copy constructor: a
    C++ QCanSignalDescriptionPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QCanSignalDescriptionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanSignalDescriptionPrivate:
    """As '__copy__': C++ copies a QCanSignalDescriptionPrivate whole."""
    return QCanSignalDescriptionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanSignalDescriptionPrivate::QCanSignalDescriptionPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcansignaldescriptionprivate.html
    """
    #  QCanSignalDescriptionPrivate::QCanSignalDescriptionPrivate()
    self._noteCreation(
        QCanSignalDescriptionPrivate, lambda: Rituals.callFrom(
            'QtSerialBus', 'ritual_ZN28QCanSignalDescriptionPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QCanSignalDescriptionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanSignalDescriptionPrivate::QCanSignalDescriptionPrivate(const
    QCanSignalDescriptionPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcansignaldescriptionprivate.html

    Parameters
    ----------

    other : QCanSignalDescriptionPrivate
      Passed on as a value: Qt reads the C++ QCanSignalDescriptionPrivate,
      which stays Python's own.
    """
    #  QCanSignalDescriptionPrivate::QCanSignalDescriptionPrivate(const
    #      QCanSignalDescriptionPrivate &other)
    self._noteCreation(
        QCanSignalDescriptionPrivate, lambda: Rituals.callFrom(
            'QtSerialBus', 'ritual_ZN28QCanSignalDescriptionPrivateC1ERKS_',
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
