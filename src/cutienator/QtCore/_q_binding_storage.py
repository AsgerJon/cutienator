"""
QBindingStorage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbindingstorage.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QBindingStatus, QUntypedPropertyData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUntypedPropertyData = WAIT['QUntypedPropertyData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBindingStorage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBindingStorage: a plain Python object standing in
  front of one C++ QBindingStorage.

  C++ hands a QBindingStorage around as a copy, so every C++ QBindingStorage
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBindingStorage that has a ritual and that Python
  can call so far, 9 names in all: 'isEmpty', 'isValid', 'status',
  'registerDependency', 'bindingData', 'reinitAfterThreadMove', 'clear',
  'registerDependency_helper', 'bindingData_helper'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QBindingStorage
  that Python can read are attributes, 2 in all: 'd', 'bindingStatus'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBindingStorage::~QBindingStorage()': the destructor: Python
    removes its C++ QBindingStorage by it, and has no other use for it.
  - Qt's 'writes the data member QBindingStorageData * QBindingStorage::d': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QBindingStorage is created at the first use, not by
    'QBindingStorage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBindingStorage back gives a copy the ritual made for
    Python, in a new cute QBindingStorage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBindingStorage'

  #  Qt's '~QBindingStorage()'. Naming it makes this a value class: Python
  #  owns every C++ QBindingStorage behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QBindingStorageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBindingStorage, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()
  bindingStatus = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QBindingStorageData * QBindingStorage::d'.
    """
    #  reads the data member QBindingStorageData * QBindingStorage::d
    return self.uglySide.call('ritual_get_15QBindingStorage1d')

  @bindingStatus.GET
  def _getBindingStatus(self) -> Optional[QBindingStatus]:
    """
    Reads Qt's data member 'QBindingStatus * QBindingStorage::bindingStatus'.
    """
    #  reads the data member QBindingStatus * QBindingStorage::bindingStatus
    address = self.uglySide.call(
        'ritual_get_15QBindingStorage13bindingStatus',
    )
    from . import QBindingStatus
    return QBindingStatus._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QBindingStorage::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#isValid
    """
    #  bool QBindingStorage::isValid() const
    return self.uglySide.call('ritual_ZNK15QBindingStorage7isValidEv')

  @overload(WAIT['QtPrivate.QBindingStatusAccessToken'])
  def status(
      self,
      QBindingStatusAccessToken: QtPrivate.QBindingStatusAccessToken,
  ) -> Optional[QBindingStatus]:
    """
    Calls Qt's 'const QBindingStatus
    *QBindingStorage::status(QtPrivate::QBindingStatusAccessToken a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#status

    Parameters
    ----------

    QBindingStatusAccessToken : QtPrivate.QBindingStatusAccessToken
      Passed on as a value: Qt reads the C++
      QtPrivate::QBindingStatusAccessToken, which stays Python's own.

    Returns
    -------

    Optional[QBindingStatus]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QBindingStatus
    #      *QBindingStorage::status(QtPrivate::QBindingStatusAccessToken a0)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK15QBindingStorage6statusEN9QtPrivate25QBindingStatusAcce'
        'ssTokenE',
        self._valueOf(QBindingStatusAccessToken),
    )
    from . import QBindingStatus
    return QBindingStatus._cuteAt(address)

  @overload(QUntypedPropertyData)
  @overload(NoneType)
  def bindingData(
      self,
      data: Optional[QUntypedPropertyData],
  ) -> Optional[QtPrivate.QPropertyBindingData]:
    """
    Calls Qt's 'QtPrivate::QPropertyBindingData
    *QBindingStorage::bindingData(const QUntypedPropertyData *data) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#bindingData

    Parameters
    ----------

    data : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QtPrivate.QPropertyBindingData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtPrivate::QPropertyBindingData *QBindingStorage::bindingData(const
    #      QUntypedPropertyData *data) const
    address = self.uglySide.call(
        'ritual_ZNK15QBindingStorage11bindingDataEPK20QUntypedPropertyData',
        self._addressOf(data),
    )
    return QtPrivate.QPropertyBindingData._cuteAt(address)

  @overload(QUntypedPropertyData, bool)
  @overload(NoneType, bool)
  def bindingData(
      self,
      data: Optional[QUntypedPropertyData],
      create: bool,
  ) -> Optional[QtPrivate.QPropertyBindingData]:
    """
    Calls Qt's 'QtPrivate::QPropertyBindingData
    *QBindingStorage::bindingData(QUntypedPropertyData *data, bool create)'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#bindingData

    Parameters
    ----------

    data : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    create : bool
      Passed on as it is.

    Returns
    -------

    Optional[QtPrivate.QPropertyBindingData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtPrivate::QPropertyBindingData
    #      *QBindingStorage::bindingData(QUntypedPropertyData *data, bool
    #      create)
    address = self.uglySide.call(
        'ritual_ZN15QBindingStorage11bindingDataEP20QUntypedPropertyDatab',
        self._addressOf(data), create,
    )
    return QtPrivate.QPropertyBindingData._cuteAt(address)

  @overload(QUntypedPropertyData)
  @overload(NoneType)
  def bindingData_helper(
      self,
      data: Optional[QUntypedPropertyData],
  ) -> Optional[QtPrivate.QPropertyBindingData]:
    """
    Calls Qt's 'QtPrivate::QPropertyBindingData
    *QBindingStorage::bindingData_helper(const QUntypedPropertyData *data)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#bindingData_helper

    Parameters
    ----------

    data : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QtPrivate.QPropertyBindingData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtPrivate::QPropertyBindingData
    #      *QBindingStorage::bindingData_helper(const QUntypedPropertyData
    #      *data) const
    address = self.uglySide.call(
        'ritual_ZNK15QBindingStorage18bindingData_helperEPK20QUntypedProper'
        'tyData',
        self._addressOf(data),
    )
    return QtPrivate.QPropertyBindingData._cuteAt(address)

  @overload(QUntypedPropertyData, bool)
  @overload(NoneType, bool)
  def bindingData_helper(
      self,
      data: Optional[QUntypedPropertyData],
      create: bool,
  ) -> Optional[QtPrivate.QPropertyBindingData]:
    """
    Calls Qt's 'QtPrivate::QPropertyBindingData
    *QBindingStorage::bindingData_helper(QUntypedPropertyData *data, bool
    create)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#bindingData_helper

    Parameters
    ----------

    data : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    create : bool
      Passed on as it is.

    Returns
    -------

    Optional[QtPrivate.QPropertyBindingData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtPrivate::QPropertyBindingData
    #      *QBindingStorage::bindingData_helper(QUntypedPropertyData *data,
    #      bool create)
    address = self.uglySide.call(
        'ritual_ZN15QBindingStorage18bindingData_helperEP20QUntypedProperty'
        'Datab',
        self._addressOf(data), create,
    )
    return QtPrivate.QPropertyBindingData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bindingStatus.SET
  def _setBindingStatus(self, value: QBindingStatus) -> None:
    """
    Writes Qt's data member 'QBindingStatus *
    QBindingStorage::bindingStatus'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QBindingStatus
    if not isinstance(value, (QBindingStatus, NoneType)):
      raise TypeException('bindingStatus', value, QBindingStatus, NoneType)
    #  writes the data member QBindingStatus * QBindingStorage::bindingStatus
    self.uglySide.call(
        'ritual_set_15QBindingStorage13bindingStatus',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBindingStorage:
    """
    Gives a new QBindingStorage made by Qt's copy constructor: a C++
    QBindingStorage of its own, which Python owns, holding what this one
    holds.
    """
    return QBindingStorage(self)

  def __deepcopy__(self, memo: dict) -> QBindingStorage:
    """As '__copy__': C++ copies a QBindingStorage whole."""
    return QBindingStorage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBindingStorage::QBindingStorage()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#QBindingStorage
    """
    #  QBindingStorage::QBindingStorage()
    self._noteCreation(QBindingStorage, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QBindingStorageC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBindingStorage) -> None:
    """
    Notes what was given, for Qt's 'QBindingStorage::QBindingStorage(const
    QBindingStorage &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#QBindingStorage

    Parameters
    ----------

    other : QBindingStorage
      Passed on as a value: Qt reads the C++ QBindingStorage, which stays
      Python's own.
    """
    #  QBindingStorage::QBindingStorage(const QBindingStorage &other)
    self._noteCreation(QBindingStorage, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QBindingStorageC1ERKS_', self._valueOf(other),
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

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QBindingStorage::isEmpty()'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#isEmpty
    """
    #  bool QBindingStorage::isEmpty()
    return self.uglySide.call('ritual_ZN15QBindingStorage7isEmptyEv')

  @overload(QUntypedPropertyData)
  @overload(NoneType)
  def registerDependency(self, data: Optional[QUntypedPropertyData]) -> None:
    """
    Calls Qt's 'void QBindingStorage::registerDependency(const
    QUntypedPropertyData *data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#registerDependency

    Parameters
    ----------

    data : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBindingStorage::registerDependency(const QUntypedPropertyData
    #      *data) const
    self.uglySide.call(
        'ritual_ZNK15QBindingStorage18registerDependencyEPK20QUntypedProper'
        'tyData',
        self._addressOf(data),
    )

  def reinitAfterThreadMove(self) -> None:
    """
    Calls Qt's 'void QBindingStorage::reinitAfterThreadMove()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#reinitAfterThreadMove
    """
    #  void QBindingStorage::reinitAfterThreadMove()
    self.uglySide.call('ritual_ZN15QBindingStorage21reinitAfterThreadMoveEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QBindingStorage::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#clear
    """
    #  void QBindingStorage::clear()
    self.uglySide.call('ritual_ZN15QBindingStorage5clearEv')

  @overload(QUntypedPropertyData)
  @overload(NoneType)
  def registerDependency_helper(
      self,
      data: Optional[QUntypedPropertyData],
  ) -> None:
    """
    Calls Qt's 'void QBindingStorage::registerDependency_helper(const
    QUntypedPropertyData *data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#registerDependency_helper

    Parameters
    ----------

    data : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBindingStorage::registerDependency_helper(const
    #      QUntypedPropertyData *data) const
    self.uglySide.call(
        'ritual_ZNK15QBindingStorage25registerDependency_helperEPK20QUntype'
        'dPropertyData',
        self._addressOf(data),
    )
