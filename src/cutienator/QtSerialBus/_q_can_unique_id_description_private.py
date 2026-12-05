"""
QCanUniqueIdDescriptionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qcanuniqueiddescription_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanUniqueIdDescriptionPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData, QSysInfo
from . import QtCanBus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCanUniqueIdDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanUniqueIdDescription = WAIT['QCanUniqueIdDescription']


class QCanUniqueIdDescriptionPrivate(QSharedData):
  """
  The cute side of Qt's QCanUniqueIdDescriptionPrivate: a plain Python object
  standing in front of one C++ QCanUniqueIdDescriptionPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QCanUniqueIdDescriptionPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QCanUniqueIdDescriptionPrivate around as a copy, so every C++
  QCanUniqueIdDescriptionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QCanUniqueIdDescriptionPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'isShared', 'get'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanUniqueIdDescriptionPrivate that Python can read are attributes, 4 in
  all: 'source', 'endian', 'startBit', 'bitLength'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanUniqueIdDescriptionPrivate::~QCanUniqueIdDescriptionPrivate()':
    the destructor: Python removes its C++ QCanUniqueIdDescriptionPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCanUniqueIdDescriptionPrivate is created at the first use, not
    by 'QCanUniqueIdDescriptionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanUniqueIdDescriptionPrivate back gives a copy the
    ritual made for Python, in a new cute QCanUniqueIdDescriptionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanUniqueIdDescription)
  def get(
      desc: QCanUniqueIdDescription,
  ) -> Optional[QCanUniqueIdDescriptionPrivate]:
    """
    Calls Qt's 'QCanUniqueIdDescriptionPrivate
    *QCanUniqueIdDescriptionPrivate::get(const QCanUniqueIdDescription
    &desc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanuniqueiddescriptionprivate.html#get

    Parameters
    ----------

    desc : QCanUniqueIdDescription
      Passed on as a value: Qt reads the C++ QCanUniqueIdDescription, which
      stays Python's own.

    Returns
    -------

    Optional[QCanUniqueIdDescriptionPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanUniqueIdDescriptionPrivate
    #      *QCanUniqueIdDescriptionPrivate::get(const QCanUniqueIdDescription
    #      &desc)
    address = Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN30QCanUniqueIdDescriptionPrivate3getERK23QCanUniqueIdDesc'
        'ription',
        CuteMixin._valueOf(desc),
    )
    return QCanUniqueIdDescriptionPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanUniqueIdDescriptionPrivate'

  #  Qt's '~QCanUniqueIdDescriptionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QCanUniqueIdDescriptionPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QCanUniqueIdDescriptionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanUniqueIdDescriptionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  source = Field()
  endian = Field()
  startBit = Field()
  bitLength = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> QtCanBus.DataSource:
    """
    Reads Qt's data member 'QtCanBus::DataSource
    QCanUniqueIdDescriptionPrivate::source'.
    """
    #  reads the data member QtCanBus::DataSource
    #      QCanUniqueIdDescriptionPrivate::source
    return QtCanBus.DataSource(self.uglySide.call(
        'ritual_get_30QCanUniqueIdDescriptionPrivate6source',
    ))

  @endian.GET
  def _getEndian(self) -> QSysInfo.Endian:
    """
    Reads Qt's data member 'QSysInfo::Endian
    QCanUniqueIdDescriptionPrivate::endian'.
    """
    #  reads the data member QSysInfo::Endian
    #      QCanUniqueIdDescriptionPrivate::endian
    return QSysInfo.Endian(self.uglySide.call(
        'ritual_get_30QCanUniqueIdDescriptionPrivate6endian',
    ))

  @startBit.GET
  def _getStartBit(self) -> int:
    """
    Reads Qt's data member 'quint16
    QCanUniqueIdDescriptionPrivate::startBit'.
    """
    #  reads the data member quint16 QCanUniqueIdDescriptionPrivate::startBit
    return self.uglySide.call(
        'ritual_get_30QCanUniqueIdDescriptionPrivate8startBit',
    )

  @bitLength.GET
  def _getBitLength(self) -> int:
    """
    Reads Qt's data member 'quint8
    QCanUniqueIdDescriptionPrivate::bitLength'.
    """
    #  reads the data member quint8 QCanUniqueIdDescriptionPrivate::bitLength
    return self.uglySide.call(
        'ritual_get_30QCanUniqueIdDescriptionPrivate9bitLength',
    )

  def isShared(self) -> bool:
    """
    Calls Qt's 'bool QCanUniqueIdDescriptionPrivate::isShared() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanuniqueiddescriptionprivate.html#isShared
    """
    #  bool QCanUniqueIdDescriptionPrivate::isShared() const
    return self.uglySide.call(
        'ritual_ZNK30QCanUniqueIdDescriptionPrivate8isSharedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: QtCanBus.DataSource) -> None:
    """
    Writes Qt's data member 'QtCanBus::DataSource
    QCanUniqueIdDescriptionPrivate::source'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtCanBus.DataSource):
      raise TypeException('source', value, QtCanBus.DataSource)
    #  writes the data member QtCanBus::DataSource
    #      QCanUniqueIdDescriptionPrivate::source
    self.uglySide.call(
        'ritual_set_30QCanUniqueIdDescriptionPrivate6source', value.value,
    )

  @endian.SET
  def _setEndian(self, value: QSysInfo.Endian) -> None:
    """
    Writes Qt's data member 'QSysInfo::Endian
    QCanUniqueIdDescriptionPrivate::endian'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSysInfo.Endian):
      raise TypeException('endian', value, QSysInfo.Endian)
    #  writes the data member QSysInfo::Endian
    #      QCanUniqueIdDescriptionPrivate::endian
    self.uglySide.call(
        'ritual_set_30QCanUniqueIdDescriptionPrivate6endian', value.value,
    )

  @startBit.SET
  def _setStartBit(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QCanUniqueIdDescriptionPrivate::startBit'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startBit', value, int)
    #  writes the data member quint16
    #      QCanUniqueIdDescriptionPrivate::startBit
    self.uglySide.call(
        'ritual_set_30QCanUniqueIdDescriptionPrivate8startBit', value,
    )

  @bitLength.SET
  def _setBitLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QCanUniqueIdDescriptionPrivate::bitLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bitLength', value, int)
    #  writes the data member quint8
    #      QCanUniqueIdDescriptionPrivate::bitLength
    self.uglySide.call(
        'ritual_set_30QCanUniqueIdDescriptionPrivate9bitLength', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanUniqueIdDescriptionPrivate:
    """
    Gives a new QCanUniqueIdDescriptionPrivate made by Qt's copy constructor:
    a C++ QCanUniqueIdDescriptionPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QCanUniqueIdDescriptionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanUniqueIdDescriptionPrivate:
    """As '__copy__': C++ copies a QCanUniqueIdDescriptionPrivate whole."""
    return QCanUniqueIdDescriptionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanUniqueIdDescriptionPrivate::QCanUniqueIdDescriptionPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanuniqueiddescriptionprivate.html
    """
    #  QCanUniqueIdDescriptionPrivate::QCanUniqueIdDescriptionPrivate()
    self._noteCreation(
        QCanUniqueIdDescriptionPrivate, lambda: Rituals.callFrom(
            'QtSerialBus', 'ritual_ZN30QCanUniqueIdDescriptionPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QCanUniqueIdDescriptionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanUniqueIdDescriptionPrivate::QCanUniqueIdDescriptionPrivate(const
    QCanUniqueIdDescriptionPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanuniqueiddescriptionprivate.html

    Parameters
    ----------

    other : QCanUniqueIdDescriptionPrivate
      Passed on as a value: Qt reads the C++ QCanUniqueIdDescriptionPrivate,
      which stays Python's own.
    """
    #  QCanUniqueIdDescriptionPrivate::QCanUniqueIdDescriptionPrivate(const
    #      QCanUniqueIdDescriptionPrivate &other)
    self._noteCreation(
        QCanUniqueIdDescriptionPrivate, lambda: Rituals.callFrom(
            'QtSerialBus',
            'ritual_ZN30QCanUniqueIdDescriptionPrivateC1ERKS_',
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
