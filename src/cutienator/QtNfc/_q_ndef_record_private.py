"""
QNdefRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/6.12.0/QtNfc/private/qndefrecord_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QNdefRecordPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QNdefRecordPrivate(QSharedData):
  """
  The cute side of Qt's QNdefRecordPrivate: a plain Python object standing in
  front of one C++ QNdefRecordPrivate.

  It is built on the cute 'QSharedData', as Qt's QNdefRecordPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QNdefRecordPrivate around as a copy, so every C++
  QNdefRecordPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QNdefRecordPrivate yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QNdefRecordPrivate that
  Python can read are attributes, 4 in all: 'typeNameFormat', 'type', 'id',
  'payload'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNdefRecordPrivate::~QNdefRecordPrivate()': the destructor: Python
    removes its C++ QNdefRecordPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QNdefRecordPrivate is created at the first use, not by
    'QNdefRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNdefRecordPrivate back gives a copy the ritual made
    for Python, in a new cute QNdefRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNdefRecordPrivate'

  #  Qt's '~QNdefRecordPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QNdefRecordPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QNdefRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNdefRecordPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  typeNameFormat = Field()
  type = Field()
  id = Field()
  payload = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeNameFormat.GET
  def _getTypeNameFormat(self) -> int:
    """
    Reads Qt's data member 'unsigned int QNdefRecordPrivate::typeNameFormat'.
    """
    #  reads the data member unsigned int QNdefRecordPrivate::typeNameFormat
    return self.uglySide.call(
        'ritual_get_18QNdefRecordPrivate14typeNameFormat',
    )

  @type.GET
  def _getType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNdefRecordPrivate::type' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QNdefRecordPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QNdefRecordPrivate::type
    address = self.uglySide.call('ritual_get_18QNdefRecordPrivate4type')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @id.GET
  def _getId(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNdefRecordPrivate::id' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QNdefRecordPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QNdefRecordPrivate::id
    address = self.uglySide.call('ritual_get_18QNdefRecordPrivate2id')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @payload.GET
  def _getPayload(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNdefRecordPrivate::payload' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QNdefRecordPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QNdefRecordPrivate::payload
    address = self.uglySide.call('ritual_get_18QNdefRecordPrivate7payload')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeNameFormat.SET
  def _setTypeNameFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QNdefRecordPrivate::typeNameFormat'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('typeNameFormat', value, int)
    #  writes the data member unsigned int QNdefRecordPrivate::typeNameFormat
    self.uglySide.call(
        'ritual_set_18QNdefRecordPrivate14typeNameFormat', value,
    )

  @type.SET
  def _setType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNdefRecordPrivate::type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('type', value, QByteArray)
    #  writes the data member QByteArray QNdefRecordPrivate::type
    self.uglySide.call(
        'ritual_set_18QNdefRecordPrivate4type', self._valueOf(value),
    )

  @id.SET
  def _setId(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNdefRecordPrivate::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('id', value, QByteArray)
    #  writes the data member QByteArray QNdefRecordPrivate::id
    self.uglySide.call(
        'ritual_set_18QNdefRecordPrivate2id', self._valueOf(value),
    )

  @payload.SET
  def _setPayload(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNdefRecordPrivate::payload'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('payload', value, QByteArray)
    #  writes the data member QByteArray QNdefRecordPrivate::payload
    self.uglySide.call(
        'ritual_set_18QNdefRecordPrivate7payload', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNdefRecordPrivate:
    """
    Gives a new QNdefRecordPrivate made by Qt's copy constructor: a C++
    QNdefRecordPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QNdefRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QNdefRecordPrivate:
    """As '__copy__': C++ copies a QNdefRecordPrivate whole."""
    return QNdefRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNdefRecordPrivate::QNdefRecordPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefrecordprivate.html#QNdefRecordPrivate
    """
    #  QNdefRecordPrivate::QNdefRecordPrivate()
    self._noteCreation(QNdefRecordPrivate, lambda: Rituals.callFrom(
        'QtNfc', 'ritual_ZN18QNdefRecordPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNdefRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QNdefRecordPrivate::QNdefRecordPrivate(const QNdefRecordPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefrecordprivate.html#QNdefRecordPrivate

    Parameters
    ----------

    other : QNdefRecordPrivate
      Passed on as a value: Qt reads the C++ QNdefRecordPrivate, which stays
      Python's own.
    """
    #  QNdefRecordPrivate::QNdefRecordPrivate(const QNdefRecordPrivate
    #      &other)
    self._noteCreation(QNdefRecordPrivate, lambda: Rituals.callFrom(
        'QtNfc', 'ritual_ZN18QNdefRecordPrivateC1ERKS_',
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
