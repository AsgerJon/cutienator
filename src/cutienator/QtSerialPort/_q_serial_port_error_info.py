"""
QSerialPortErrorInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialPort/6.12.0/QtSerialPort/private/qserialport_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSerialPortErrorInfo to be private: it declares the class in a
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
from . import QSerialPort


class QSerialPortErrorInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSerialPortErrorInfo: a plain Python object standing
  in front of one C++ QSerialPortErrorInfo.

  C++ hands a QSerialPortErrorInfo around as a copy, so every C++
  QSerialPortErrorInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSerialPortErrorInfo yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSerialPortErrorInfo
  that Python can read are attributes, 2 in all: 'errorCode', 'errorString';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSerialPortErrorInfo::~QSerialPortErrorInfo()': the destructor:
    Python removes its C++ QSerialPortErrorInfo by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSerialPortErrorInfo is created at the first use, not by
    'QSerialPortErrorInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSerialPortErrorInfo back gives a copy the ritual
    made for Python, in a new cute QSerialPortErrorInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSerialPortErrorInfo'

  #  What C++ makes a QSerialPortErrorInfo of, unasked, where a
  #  QSerialPortErrorInfo is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSerialPortErrorInfo is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSerialPort.SerialPortError',)

  #  Qt's '~QSerialPortErrorInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QSerialPortErrorInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSerialPortErrorInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSerialPortErrorInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  errorCode = Field()
  errorString = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @errorCode.GET
  def _getErrorCode(self) -> QSerialPort.SerialPortError:
    """
    Reads Qt's data member 'QSerialPort::SerialPortError
    QSerialPortErrorInfo::errorCode'.
    """
    #  reads the data member QSerialPort::SerialPortError
    #      QSerialPortErrorInfo::errorCode
    return QSerialPort.SerialPortError(self.uglySide.call(
        'ritual_get_20QSerialPortErrorInfo9errorCode',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QSerialPortErrorInfo::errorString'.
    """
    #  reads the data member QString QSerialPortErrorInfo::errorString
    return self.uglySide.call(
        'ritual_get_20QSerialPortErrorInfo11errorString',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @errorCode.SET
  def _setErrorCode(self, value: QSerialPort.SerialPortError) -> None:
    """
    Writes Qt's data member 'QSerialPort::SerialPortError
    QSerialPortErrorInfo::errorCode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSerialPort.SerialPortError):
      raise TypeException('errorCode', value, QSerialPort.SerialPortError)
    #  writes the data member QSerialPort::SerialPortError
    #      QSerialPortErrorInfo::errorCode
    self.uglySide.call(
        'ritual_set_20QSerialPortErrorInfo9errorCode', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSerialPortErrorInfo::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QSerialPortErrorInfo::errorString
    self.uglySide.call(
        'ritual_set_20QSerialPortErrorInfo11errorString', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSerialPortErrorInfo:
    """
    Gives a new QSerialPortErrorInfo made by Qt's copy constructor: a C++
    QSerialPortErrorInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QSerialPortErrorInfo(self)

  def __deepcopy__(self, memo: dict) -> QSerialPortErrorInfo:
    """As '__copy__': C++ copies a QSerialPortErrorInfo whole."""
    return QSerialPortErrorInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QSerialPort.SerialPortError)
  @overload(QSerialPort.SerialPortError, str)
  def __init__(
      self,
      newErrorCode: QSerialPort.SerialPortError = (
          QSerialPort.SerialPortError.UnknownError),
      newErrorString: str = '',
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSerialPortErrorInfo::QSerialPortErrorInfo(QSerialPort::SerialPortError
    newErrorCode, const QString &newErrorString)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialporterrorinfo.html#QSerialPortErrorInfo

    Parameters
    ----------

    newErrorCode : QSerialPort.SerialPortError
      Passed on as its number. May be left out, as in Qt: it is then
      QSerialPort.SerialPortError.UnknownError.

    newErrorString : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QSerialPortErrorInfo::QSerialPortErrorInfo(QSerialPort::
    #      SerialPortError newErrorCode, const QString &newErrorString)
    self._noteCreation(QSerialPortErrorInfo, lambda: Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN20QSerialPortErrorInfoC1EN11QSerialPort15SerialPortErrorE'
        'RK7QString',
        newErrorCode.value, newErrorString,
    ))

  @overload(THIS)
  def __init__(self, other: QSerialPortErrorInfo) -> None:
    """
    Notes what was given, for Qt's
    'QSerialPortErrorInfo::QSerialPortErrorInfo(const QSerialPortErrorInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialporterrorinfo.html#QSerialPortErrorInfo

    Parameters
    ----------

    other : QSerialPortErrorInfo
      Passed on as a value: Qt reads the C++ QSerialPortErrorInfo, which
      stays Python's own.
    """
    #  QSerialPortErrorInfo::QSerialPortErrorInfo(const QSerialPortErrorInfo
    #      &other)
    self._noteCreation(QSerialPortErrorInfo, lambda: Rituals.callFrom(
        'QtSerialPort', 'ritual_ZN20QSerialPortErrorInfoC1ERKS_',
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
