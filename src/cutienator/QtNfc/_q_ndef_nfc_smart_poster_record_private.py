"""
QNdefNfcSmartPosterRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/6.12.0/QtNfc/private/qndefnfcsmartposterrecord_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNdefNfcSmartPosterRecordPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNdefNfcSmartPosterRecordPrivate(QSharedData):
  """
  The cute side of Qt's QNdefNfcSmartPosterRecordPrivate: a plain Python
  object standing in front of one C++ QNdefNfcSmartPosterRecordPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QNdefNfcSmartPosterRecordPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QNdefNfcSmartPosterRecordPrivate around as a copy, so every C++
  QNdefNfcSmartPosterRecordPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QNdefNfcSmartPosterRecordPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'cleanup'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QNdefNfcSmartPosterRecordPrivate that Python can read are attributes, 6 in
  all: 'm_titleList', 'm_uri', 'm_action', 'm_iconList', 'm_size', 'm_type';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QNdefNfcSmartPosterRecordPrivate::~QNdefNfcSmartPosterRecordPrivate()':
    the destructor: Python removes its C++ QNdefNfcSmartPosterRecordPrivate
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QNdefNfcSmartPosterRecordPrivate is created at the first use, not
    by 'QNdefNfcSmartPosterRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNdefNfcSmartPosterRecordPrivate back gives a copy
    the ritual made for Python, in a new cute
    QNdefNfcSmartPosterRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNdefNfcSmartPosterRecordPrivate'

  #  Qt's '~QNdefNfcSmartPosterRecordPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QNdefNfcSmartPosterRecordPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QNdefNfcSmartPosterRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNdefNfcSmartPosterRecordPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_titleList = Field()
  m_uri = Field()
  m_action = Field()
  m_iconList = Field()
  m_size = Field()
  m_type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_titleList.GET
  def _getM_titleList(self) -> QList[QNdefNfcTextRecord]:
    """
    Reads Qt's data member 'QList<QNdefNfcTextRecord>
    QNdefNfcSmartPosterRecordPrivate::m_titleList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNdefNfcSmartPosterRecordPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QNdefNfcTextRecord>
    #      QNdefNfcSmartPosterRecordPrivate::m_titleList
    address = self.uglySide.call(
        'ritual_get_32QNdefNfcSmartPosterRecordPrivate11m_titleList',
    )
    from . import QNdefNfcTextRecord
    return QList[QNdefNfcTextRecord]._cuteInside(address, self)

  @m_uri.GET
  def _getM_uri(self) -> Optional[QNdefNfcUriRecord]:
    """
    Reads Qt's data member 'QNdefNfcUriRecord *
    QNdefNfcSmartPosterRecordPrivate::m_uri'.
    """
    #  reads the data member QNdefNfcUriRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_uri
    address = self.uglySide.call(
        'ritual_get_32QNdefNfcSmartPosterRecordPrivate5m_uri',
    )
    from . import QNdefNfcUriRecord
    return QNdefNfcUriRecord._cuteAt(address)

  @m_action.GET
  def _getM_action(self) -> Optional[QNdefNfcActRecord]:
    """
    Reads Qt's data member 'QNdefNfcActRecord *
    QNdefNfcSmartPosterRecordPrivate::m_action'.
    """
    #  reads the data member QNdefNfcActRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_action
    address = self.uglySide.call(
        'ritual_get_32QNdefNfcSmartPosterRecordPrivate8m_action',
    )
    from . import QNdefNfcActRecord
    return QNdefNfcActRecord._cuteAt(address)

  @m_iconList.GET
  def _getM_iconList(self) -> QList[QNdefNfcIconRecord]:
    """
    Reads Qt's data member 'QList<QNdefNfcIconRecord>
    QNdefNfcSmartPosterRecordPrivate::m_iconList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNdefNfcSmartPosterRecordPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QNdefNfcIconRecord>
    #      QNdefNfcSmartPosterRecordPrivate::m_iconList
    address = self.uglySide.call(
        'ritual_get_32QNdefNfcSmartPosterRecordPrivate10m_iconList',
    )
    from . import QNdefNfcIconRecord
    return QList[QNdefNfcIconRecord]._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> Optional[QNdefNfcSizeRecord]:
    """
    Reads Qt's data member 'QNdefNfcSizeRecord *
    QNdefNfcSmartPosterRecordPrivate::m_size'.
    """
    #  reads the data member QNdefNfcSizeRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_size
    address = self.uglySide.call(
        'ritual_get_32QNdefNfcSmartPosterRecordPrivate6m_size',
    )
    from . import QNdefNfcSizeRecord
    return QNdefNfcSizeRecord._cuteAt(address)

  @m_type.GET
  def _getM_type(self) -> Optional[QNdefNfcTypeRecord]:
    """
    Reads Qt's data member 'QNdefNfcTypeRecord *
    QNdefNfcSmartPosterRecordPrivate::m_type'.
    """
    #  reads the data member QNdefNfcTypeRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_type
    address = self.uglySide.call(
        'ritual_get_32QNdefNfcSmartPosterRecordPrivate6m_type',
    )
    from . import QNdefNfcTypeRecord
    return QNdefNfcTypeRecord._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_titleList.SET
  def _setM_titleList(self, value: QList[QNdefNfcTextRecord]) -> None:
    """
    Writes Qt's data member 'QList<QNdefNfcTextRecord>
    QNdefNfcSmartPosterRecordPrivate::m_titleList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNdefNfcTextRecord
    if isinstance(value, (list, tuple)):
      value = QList[QNdefNfcTextRecord](value)
    if not isinstance(value, QList[QNdefNfcTextRecord]):
      raise TypeException('m_titleList', value, QList[QNdefNfcTextRecord])
    #  writes the data member QList<QNdefNfcTextRecord>
    #      QNdefNfcSmartPosterRecordPrivate::m_titleList
    self.uglySide.call(
        'ritual_set_32QNdefNfcSmartPosterRecordPrivate11m_titleList',
        self._valueOf(value),
    )

  @m_uri.SET
  def _setM_uri(self, value: QNdefNfcUriRecord) -> None:
    """
    Writes Qt's data member 'QNdefNfcUriRecord *
    QNdefNfcSmartPosterRecordPrivate::m_uri'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNdefNfcUriRecord
    if not isinstance(value, (QNdefNfcUriRecord, NoneType)):
      raise TypeException('m_uri', value, QNdefNfcUriRecord, NoneType)
    #  writes the data member QNdefNfcUriRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_uri
    self.uglySide.call(
        'ritual_set_32QNdefNfcSmartPosterRecordPrivate5m_uri',
        self._addressOf(value),
    )

  @m_action.SET
  def _setM_action(self, value: QNdefNfcActRecord) -> None:
    """
    Writes Qt's data member 'QNdefNfcActRecord *
    QNdefNfcSmartPosterRecordPrivate::m_action'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNdefNfcActRecord
    if not isinstance(value, (QNdefNfcActRecord, NoneType)):
      raise TypeException('m_action', value, QNdefNfcActRecord, NoneType)
    #  writes the data member QNdefNfcActRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_action
    self.uglySide.call(
        'ritual_set_32QNdefNfcSmartPosterRecordPrivate8m_action',
        self._addressOf(value),
    )

  @m_iconList.SET
  def _setM_iconList(self, value: QList[QNdefNfcIconRecord]) -> None:
    """
    Writes Qt's data member 'QList<QNdefNfcIconRecord>
    QNdefNfcSmartPosterRecordPrivate::m_iconList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNdefNfcIconRecord
    if isinstance(value, (list, tuple)):
      value = QList[QNdefNfcIconRecord](value)
    if not isinstance(value, QList[QNdefNfcIconRecord]):
      raise TypeException('m_iconList', value, QList[QNdefNfcIconRecord])
    #  writes the data member QList<QNdefNfcIconRecord>
    #      QNdefNfcSmartPosterRecordPrivate::m_iconList
    self.uglySide.call(
        'ritual_set_32QNdefNfcSmartPosterRecordPrivate10m_iconList',
        self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QNdefNfcSizeRecord) -> None:
    """
    Writes Qt's data member 'QNdefNfcSizeRecord *
    QNdefNfcSmartPosterRecordPrivate::m_size'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNdefNfcSizeRecord
    if not isinstance(value, (QNdefNfcSizeRecord, NoneType)):
      raise TypeException('m_size', value, QNdefNfcSizeRecord, NoneType)
    #  writes the data member QNdefNfcSizeRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_size
    self.uglySide.call(
        'ritual_set_32QNdefNfcSmartPosterRecordPrivate6m_size',
        self._addressOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: QNdefNfcTypeRecord) -> None:
    """
    Writes Qt's data member 'QNdefNfcTypeRecord *
    QNdefNfcSmartPosterRecordPrivate::m_type'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNdefNfcTypeRecord
    if not isinstance(value, (QNdefNfcTypeRecord, NoneType)):
      raise TypeException('m_type', value, QNdefNfcTypeRecord, NoneType)
    #  writes the data member QNdefNfcTypeRecord *
    #      QNdefNfcSmartPosterRecordPrivate::m_type
    self.uglySide.call(
        'ritual_set_32QNdefNfcSmartPosterRecordPrivate6m_type',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNdefNfcSmartPosterRecordPrivate:
    """
    Gives a new QNdefNfcSmartPosterRecordPrivate made by Qt's copy
    constructor: a C++ QNdefNfcSmartPosterRecordPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QNdefNfcSmartPosterRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QNdefNfcSmartPosterRecordPrivate:
    """As '__copy__': C++ copies a QNdefNfcSmartPosterRecordPrivate whole."""
    return QNdefNfcSmartPosterRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNdefNfcSmartPosterRecordPrivate::QNdefNfcSmartPosterRecordPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefnfcsmartposterrecordprivate.html
    """
    #  QNdefNfcSmartPosterRecordPrivate::QNdefNfcSmartPosterRecordPrivate()
    self._noteCreation(
        QNdefNfcSmartPosterRecordPrivate, lambda: Rituals.callFrom(
            'QtNfc', 'ritual_ZN32QNdefNfcSmartPosterRecordPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QNdefNfcSmartPosterRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QNdefNfcSmartPosterRecordPrivate::QNdefNfcSmartPosterRecordPrivate(const
    QNdefNfcSmartPosterRecordPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefnfcsmartposterrecordprivate.html

    Parameters
    ----------

    other : QNdefNfcSmartPosterRecordPrivate
      Passed on as a value: Qt reads the C++
      QNdefNfcSmartPosterRecordPrivate, which stays Python's own.
    """
    #  QNdefNfcSmartPosterRecordPrivate::
    #      QNdefNfcSmartPosterRecordPrivate(const
    #      QNdefNfcSmartPosterRecordPrivate &other)
    self._noteCreation(
        QNdefNfcSmartPosterRecordPrivate, lambda: Rituals.callFrom(
            'QtNfc', 'ritual_ZN32QNdefNfcSmartPosterRecordPrivateC1ERKS_',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QNdefNfcSmartPosterRecordPrivate::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefnfcsmartposterrecordprivate.html#cleanup
    """
    #  void QNdefNfcSmartPosterRecordPrivate::cleanup()
    self.uglySide.call(
        'ritual_ZN32QNdefNfcSmartPosterRecordPrivate7cleanupEv',
    )
