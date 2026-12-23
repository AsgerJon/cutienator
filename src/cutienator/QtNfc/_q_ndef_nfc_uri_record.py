"""
QNdefNfcUriRecord binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/qndefnfcurirecord.h, Qt 6.12.0. Changes made here are lost, save
#  '__implicit_from__', written by hand on 2026-12-22, and '__init__',
#  written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QNdefRecord

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']


class QNdefNfcUriRecord(QNdefRecord):
  """
  The cute side of Qt's QNdefNfcUriRecord: a plain Python object standing in
  front of one C++ QNdefNfcUriRecord.

  It is built on the cute 'QNdefRecord', as Qt's QNdefNfcUriRecord is built
  on Qt's QNdefRecord, and has everything that class has.

  C++ hands a QNdefNfcUriRecord around as a copy, so every C++
  QNdefNfcUriRecord behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNdefNfcUriRecord that has a ritual and that Python
  can call so far, 2 names in all: 'uri', 'setUri'. It can be made from
  Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNdefNfcUriRecord::~QNdefNfcUriRecord()': the destructor: Python
    removes its C++ QNdefNfcUriRecord by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QNdefNfcUriRecord is created by 'QNdefNfcUriRecord(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNdefNfcUriRecord back gives a copy the ritual made
    for Python, in a new cute QNdefNfcUriRecord.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNdefNfcUriRecord'

  #  What C++ makes a QNdefNfcUriRecord of, unasked, where a
  #  QNdefNfcUriRecord is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QNdefNfcUriRecord is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QNdefRecord',)

  #  Qt's '~QNdefNfcUriRecord()'. Naming it makes this a value class: Python
  #  owns every C++ QNdefNfcUriRecord behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QNdefNfcUriRecordD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def uri(self) -> QUrl:
    """
    Calls Qt's 'QUrl QNdefNfcUriRecord::uri() const'.

    Qt's own words: https://doc.qt.io/qt-6/qndefnfcurirecord.html#uri

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QNdefNfcUriRecord::uri() const
    address = self.uglySide.call('ritual_ZNK17QNdefNfcUriRecord3uriEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl)
  def setUri(self, uri: QUrl) -> None:
    """
    Calls Qt's 'void QNdefNfcUriRecord::setUri(const QUrl &uri)'.

    Qt's own words: https://doc.qt.io/qt-6/qndefnfcurirecord.html#setUri

    Parameters
    ----------

    uri : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QNdefNfcUriRecord::setUri(const QUrl &uri)
    self.uglySide.call(
        'ritual_ZN17QNdefNfcUriRecord6setUriERK4QUrl', self._valueOf(uri),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNdefNfcUriRecord:
    """
    Gives a new QNdefNfcUriRecord made by Qt's copy constructor: a C++
    QNdefNfcUriRecord of its own, which Python owns, holding what this one
    holds.
    """
    return QNdefNfcUriRecord(self)

  def __deepcopy__(self, memo: dict) -> QNdefNfcUriRecord:
    """As '__copy__': C++ copies a QNdefNfcUriRecord whole."""
    return QNdefNfcUriRecord(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QNdefNfcUriRecord::QNdefNfcUriRecord()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefnfcurirecord.html#QNdefNfcUriRecord
    """
    #  QNdefNfcUriRecord::QNdefNfcUriRecord()
    self._noteCreation(QNdefNfcUriRecord, lambda: Rituals.callFrom(
        'QtNfc', 'ritual_ZN17QNdefNfcUriRecordC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNdefNfcUriRecord) -> None:
    """
    Calls Qt's 'QNdefNfcUriRecord::QNdefNfcUriRecord(const QNdefNfcUriRecord
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefnfcurirecord.html#QNdefNfcUriRecord

    Parameters
    ----------

    other : QNdefNfcUriRecord
      Passed on as a value: Qt reads the C++ QNdefNfcUriRecord, which stays
      Python's own.
    """
    #  QNdefNfcUriRecord::QNdefNfcUriRecord(const QNdefNfcUriRecord &other)
    self._noteCreation(QNdefNfcUriRecord, lambda: Rituals.callFrom(
        'QtNfc', 'ritual_ZN17QNdefNfcUriRecordC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QNdefRecord)
  def __init__(self, other: QNdefRecord) -> None:
    """
    Calls Qt's 'QNdefNfcUriRecord::QNdefNfcUriRecord(const QNdefRecord
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefnfcurirecord.html#QNdefNfcUriRecord

    Parameters
    ----------

    other : QNdefRecord
      Passed on as a value: Qt reads the C++ QNdefRecord, which stays
      Python's own.
    """
    #  QNdefNfcUriRecord::QNdefNfcUriRecord(const QNdefRecord &other)
    other = QNdefRecord._filled(other)
    self._noteCreation(QNdefNfcUriRecord, lambda: Rituals.callFrom(
        'QtNfc', 'ritual_ZN17QNdefNfcUriRecordC1ERK11QNdefRecord',
        self._valueOf(other),
    ))
    self._getUglySide()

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
