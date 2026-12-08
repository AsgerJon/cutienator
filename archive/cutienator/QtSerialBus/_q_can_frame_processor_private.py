"""
QCanFrameProcessorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qcanframeprocessor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCanFrameProcessorPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QCanFrameProcessor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QCanBusFrame, QCanSignalDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanBusFrame = WAIT['QCanBusFrame']
  QCanSignalDescription = WAIT['QCanSignalDescription']
  QVariant = WAIT['QVariant']


class QCanFrameProcessorPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanFrameProcessorPrivate: a plain Python object
  standing in front of one C++ QCanFrameProcessorPrivate.

  C++ hands a QCanFrameProcessorPrivate around as a copy, so every C++
  QCanFrameProcessorPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanFrameProcessorPrivate that has a ritual and that
  Python can call so far, 7 names in all: 'resetErrors', 'setError',
  'addWarning', 'decodeSignal', 'parseData', 'encodeSignal', 'get'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanFrameProcessorPrivate that Python can read are attributes, 4 in all:
  'error', 'errorString', 'warnings', 'uidDescription'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'std::optional<QtCanBus::UniqueId>
    QCanFrameProcessorPrivate::extractUniqueId(const QCanBusFrame &frame)
    const': gives the enum 'QtCanBus::UniqueId', whose class cannot be named
    here.
  - Qt's 'bool QCanFrameProcessorPrivate::fillUniqueId(unsigned char *data,
    quint16 sizeInBits, QtCanBus::UniqueId uniqueId)': names the enum
    'QtCanBus::UniqueId', whose class cannot be named here.
  - Qt's 'QCanFrameProcessorPrivate::~QCanFrameProcessorPrivate()': the
    destructor: Python removes its C++ QCanFrameProcessorPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCanFrameProcessorPrivate is created at the first use, not by
    'QCanFrameProcessorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanFrameProcessorPrivate back gives a copy the
    ritual made for Python, in a new cute QCanFrameProcessorPrivate.
  - Each name of Qt's QCanFrameProcessorPrivate that has no cute function
    yet, 'extractUniqueId', 'fillUniqueId', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanFrameProcessor)
  def get(
      processor: QCanFrameProcessor,
  ) -> Optional[QCanFrameProcessorPrivate]:
    """
    Calls Qt's 'QCanFrameProcessorPrivate
    *QCanFrameProcessorPrivate::get(const QCanFrameProcessor &processor)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanframeprocessorprivate.html#get

    Parameters
    ----------

    processor : QCanFrameProcessor
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QCanFrameProcessorPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanFrameProcessorPrivate *QCanFrameProcessorPrivate::get(const
    #      QCanFrameProcessor &processor)
    address = Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN25QCanFrameProcessorPrivate3getERK18QCanFrameProcessor',
        CuteMixin._addressOf(processor),
    )
    return QCanFrameProcessorPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanFrameProcessorPrivate'

  #  Qt's '~QCanFrameProcessorPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCanFrameProcessorPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QCanFrameProcessorPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanFrameProcessorPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  error = Field()
  errorString = Field()
  warnings = Field()
  uidDescription = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.GET
  def _getError(self) -> QCanFrameProcessor.Error:
    """
    Reads Qt's data member 'QCanFrameProcessor::Error
    QCanFrameProcessorPrivate::error'.
    """
    #  reads the data member QCanFrameProcessor::Error
    #      QCanFrameProcessorPrivate::error
    return QCanFrameProcessor.Error(self.uglySide.call(
        'ritual_get_25QCanFrameProcessorPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QCanFrameProcessorPrivate::errorString'.
    """
    #  reads the data member QString QCanFrameProcessorPrivate::errorString
    return self.uglySide.call(
        'ritual_get_25QCanFrameProcessorPrivate11errorString',
    )

  @warnings.GET
  def _getWarnings(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QCanFrameProcessorPrivate::warnings'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCanFrameProcessorPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QCanFrameProcessorPrivate::warnings
    address = self.uglySide.call(
        'ritual_get_25QCanFrameProcessorPrivate8warnings',
    )
    return QStringList._cuteInside(address, self)

  @uidDescription.GET
  def _getUidDescription(self) -> QCanUniqueIdDescription:
    """
    Reads Qt's data member 'QCanUniqueIdDescription
    QCanFrameProcessorPrivate::uidDescription' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCanFrameProcessorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCanUniqueIdDescription
    #      QCanFrameProcessorPrivate::uidDescription
    address = self.uglySide.call(
        'ritual_get_25QCanFrameProcessorPrivate14uidDescription',
    )
    from . import QCanUniqueIdDescription
    return QCanUniqueIdDescription._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.SET
  def _setError(self, value: QCanFrameProcessor.Error) -> None:
    """
    Writes Qt's data member 'QCanFrameProcessor::Error
    QCanFrameProcessorPrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCanFrameProcessor.Error):
      raise TypeException('error', value, QCanFrameProcessor.Error)
    #  writes the data member QCanFrameProcessor::Error
    #      QCanFrameProcessorPrivate::error
    self.uglySide.call(
        'ritual_set_25QCanFrameProcessorPrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanFrameProcessorPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QCanFrameProcessorPrivate::errorString
    self.uglySide.call(
        'ritual_set_25QCanFrameProcessorPrivate11errorString', value,
    )

  @warnings.SET
  def _setWarnings(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QCanFrameProcessorPrivate::warnings'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('warnings', value, QStringList)
    #  writes the data member QStringList QCanFrameProcessorPrivate::warnings
    self.uglySide.call(
        'ritual_set_25QCanFrameProcessorPrivate8warnings',
        self._valueOf(value),
    )

  @uidDescription.SET
  def _setUidDescription(self, value: QCanUniqueIdDescription) -> None:
    """
    Writes Qt's data member 'QCanUniqueIdDescription
    QCanFrameProcessorPrivate::uidDescription'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCanUniqueIdDescription
    if not isinstance(value, QCanUniqueIdDescription):
      raise TypeException('uidDescription', value, QCanUniqueIdDescription)
    #  writes the data member QCanUniqueIdDescription
    #      QCanFrameProcessorPrivate::uidDescription
    self.uglySide.call(
        'ritual_set_25QCanFrameProcessorPrivate14uidDescription',
        self._valueOf(value),
    )

  @overload(QCanFrameProcessor.Error, str)
  def setError(self, err: QCanFrameProcessor.Error, desc: str) -> None:
    """
    Calls Qt's 'void
    QCanFrameProcessorPrivate::setError(QCanFrameProcessor::Error err, const
    QString &desc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html#setError

    Parameters
    ----------

    err : QCanFrameProcessor.Error
      Passed on as its number.

    desc : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCanFrameProcessorPrivate::setError(QCanFrameProcessor::Error
    #      err, const QString &desc)
    self.uglySide.call(
        'ritual_ZN25QCanFrameProcessorPrivate8setErrorEN18QCanFrameProcesso'
        'r5ErrorERK7QString',
        err.value, desc,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanFrameProcessorPrivate:
    """
    Gives a new QCanFrameProcessorPrivate made by Qt's copy constructor: a
    C++ QCanFrameProcessorPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QCanFrameProcessorPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanFrameProcessorPrivate:
    """As '__copy__': C++ copies a QCanFrameProcessorPrivate whole."""
    return QCanFrameProcessorPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanFrameProcessorPrivate::QCanFrameProcessorPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html
    """
    #  QCanFrameProcessorPrivate::QCanFrameProcessorPrivate()
    self._noteCreation(QCanFrameProcessorPrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN25QCanFrameProcessorPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCanFrameProcessorPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanFrameProcessorPrivate::QCanFrameProcessorPrivate(const
    QCanFrameProcessorPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html

    Parameters
    ----------

    other : QCanFrameProcessorPrivate
      Passed on as a value: Qt reads the C++ QCanFrameProcessorPrivate, which
      stays Python's own.
    """
    #  QCanFrameProcessorPrivate::QCanFrameProcessorPrivate(const
    #      QCanFrameProcessorPrivate &other)
    self._noteCreation(QCanFrameProcessorPrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN25QCanFrameProcessorPrivateC1ERKS_',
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

  def resetErrors(self) -> None:
    """
    Calls Qt's 'void QCanFrameProcessorPrivate::resetErrors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html#resetErrors
    """
    #  void QCanFrameProcessorPrivate::resetErrors()
    self.uglySide.call('ritual_ZN25QCanFrameProcessorPrivate11resetErrorsEv')

  @overload(str)
  def addWarning(self, warning: str) -> None:
    """
    Calls Qt's 'void QCanFrameProcessorPrivate::addWarning(const QString
    &warning)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html#addWarning

    Parameters
    ----------

    warning : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCanFrameProcessorPrivate::addWarning(const QString &warning)
    self.uglySide.call(
        'ritual_ZN25QCanFrameProcessorPrivate10addWarningERK7QString',
        warning,
    )

  @overload(QCanBusFrame, QCanSignalDescription)
  def decodeSignal(
      self,
      frame: QCanBusFrame,
      signalDesc: QCanSignalDescription,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QCanFrameProcessorPrivate::decodeSignal(const
    QCanBusFrame &frame, const QCanSignalDescription &signalDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html#decodeSignal

    Parameters
    ----------

    frame : QCanBusFrame
      Passed on as a value: Qt reads the C++ QCanBusFrame, which stays
      Python's own.

    signalDesc : QCanSignalDescription
      Passed on as a value: Qt reads the C++ QCanSignalDescription, which
      stays Python's own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QCanFrameProcessorPrivate::decodeSignal(const QCanBusFrame
    #      &frame, const QCanSignalDescription &signalDesc)
    address = self.uglySide.call(
        'ritual_ZN25QCanFrameProcessorPrivate12decodeSignalERK12QCanBusFram'
        'eRK21QCanSignalDescription',
        self._valueOf(frame), self._valueOf(signalDesc),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(object, QCanSignalDescription)
  def parseData(
      self,
      data: object,
      signalDesc: QCanSignalDescription,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QCanFrameProcessorPrivate::parseData(const unsigned
    char *data, const QCanSignalDescription &signalDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html#parseData

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    signalDesc : QCanSignalDescription
      Passed on as a value: Qt reads the C++ QCanSignalDescription, which
      stays Python's own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QCanFrameProcessorPrivate::parseData(const unsigned char
    #      *data, const QCanSignalDescription &signalDesc)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    address = self.uglySide.call(
        'ritual_ZN25QCanFrameProcessorPrivate9parseDataEPKhRK21QCanSignalDe'
        'scription',
        data[0], self._valueOf(signalDesc),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant, QCanSignalDescription)
  def encodeSignal(
      self,
      value: QVariant,
      signalDesc: QCanSignalDescription,
  ) -> int:
    """
    Calls Qt's 'void QCanFrameProcessorPrivate::encodeSignal(unsigned char
    *data, const QVariant &value, const QCanSignalDescription &signalDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessorprivate.html#encodeSignal

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    signalDesc : QCanSignalDescription
      Passed on as a value: Qt reads the C++ QCanSignalDescription, which
      stays Python's own.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QCanFrameProcessorPrivate::encodeSignal(unsigned char *data,
    #      const QVariant &value, const QCanSignalDescription &signalDesc)
    data = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN25QCanFrameProcessorPrivate12encodeSignalEPhRK8QVariantRK'
        '21QCanSignalDescription',
        ctypes.addressof(data), self._valueOf(value),
        self._valueOf(signalDesc),
    )
    return data.value

  @staticmethod
  def extractUniqueId(*__, **_) -> Never:
    """
    Qt's 'std::optional<QtCanBus::UniqueId>
    QCanFrameProcessorPrivate::extractUniqueId(const QCanBusFrame &frame)
    const': gives the enum 'QtCanBus::UniqueId', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QCanFrameProcessorPrivate.extractUniqueId' has no cute function "
        "yet. Qt's 'std::optional<QtCanBus::UniqueId> "
        "QCanFrameProcessorPrivate::extractUniqueId(const QCanBusFrame "
        "&frame) const': gives the enum 'QtCanBus::UniqueId', whose class "
        "cannot be named here.")

  @staticmethod
  def fillUniqueId(*__, **_) -> Never:
    """
    Qt's 'bool QCanFrameProcessorPrivate::fillUniqueId(unsigned char *data,
    quint16 sizeInBits, QtCanBus::UniqueId uniqueId)': names the enum
    'QtCanBus::UniqueId', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QCanFrameProcessorPrivate.fillUniqueId' has no cute function yet. "
        "Qt's 'bool QCanFrameProcessorPrivate::fillUniqueId(unsigned char "
        "*data, quint16 sizeInBits, QtCanBus::UniqueId uniqueId)': names "
        "the enum 'QtCanBus::UniqueId', whose class cannot be named here.")
