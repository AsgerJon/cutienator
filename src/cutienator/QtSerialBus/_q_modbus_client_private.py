"""
QModbusClientPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusclient_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QModbusClientPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QModbusDataUnit, QModbusDevicePrivate, QModbusReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QModbusClient, QModbusPdu, QModbusRequest, QModbusResponse
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModbusPdu = WAIT['QModbusPdu']
  QModbusRequest = WAIT['QModbusRequest']
  QModbusResponse = WAIT['QModbusResponse']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QModbusClientPrivate(QModbusDevicePrivate):
  """
  The cute side of Qt's QModbusClientPrivate: a plain Python object standing
  in front of one C++ QModbusClientPrivate.

  It is built on the cute 'QModbusDevicePrivate', as Qt's
  QModbusClientPrivate is built on Qt's QModbusDevicePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QModbusClientPrivate that has a ritual and that
  Python can call so far, 21 names in all: 'q_func', 'createReadRequest',
  'createWriteRequest', 'createRWRequest', 'processResponse',
  'processReadCoilsResponse', 'processReadDiscreteInputsResponse',
  'collateBits', 'processReadHoldingRegistersResponse',
  'processReadInputRegistersResponse', 'collateBytes',
  'processWriteSingleCoilResponse', 'processWriteSingleRegisterResponse',
  'collateSingleValue', 'processWriteMultipleCoilsResponse',
  'processWriteMultipleRegistersResponse', 'collateMultipleValues',
  'processReadWriteMultipleRegistersResponse', 'enqueueRequest', 'isOpen',
  'processQueueElement'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QModbusClientPrivate that Python can
  read are attributes, 2 in all: 'm_numberOfRetries',
  'm_responseTimeoutDuration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QModbusClient *QModbusClientPrivate::q_func() const': takes
    in Python what 'QModbusClient *QModbusClientPrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 24 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QModbusClientPrivate is created at the first use, not by
    'QModbusClientPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QModbusClientPrivate.
  - Each name of Qt's QModbusClientPrivate that has no cute function yet,
    'sendRequest', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QModbusClientPrivate, each a class in here
  #  as in C++.

  class QueueElement(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QModbusClientPrivate::QueueElement: a plain Python
    object standing in front of one C++ QModbusClientPrivate::QueueElement.

    C++ hands a QModbusClientPrivate::QueueElement around as a copy, so every
    C++ QModbusClientPrivate::QueueElement behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QModbusClientPrivate::QueueElement that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QModbusClientPrivate::QueueElement that Python can read are attributes, 8
    in all: 'reply', 'requestPdu', 'unit', 'numberOfRetries', 'timer', 'adu',
    'bytesWritten', 'm_timerId'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QModbusClientPrivate::QueueElement::~QueueElement()': the
      destructor: Python removes its C++ QModbusClientPrivate::QueueElement
      by it, and has no other use for it.
    - Qt's 'writes the data member QPointer<QModbusReply>
      QModbusClientPrivate::QueueElement::reply': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member QSharedPointer<QTimer>
      QModbusClientPrivate::QueueElement::timer': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QModbusClientPrivate::QueueElement is created at the first use,
      not by 'QModbusClientPrivate::QueueElement(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QModbusClientPrivate::QueueElement back gives a
      copy the ritual made for Python, in a new cute
      QModbusClientPrivate::QueueElement.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QModbusDataUnit = WAIT['QModbusDataUnit']
      QModbusReply = WAIT['QModbusReply']
      QModbusRequest = WAIT['QModbusRequest']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QModbusClientPrivate::QueueElement'

    #  Qt's '~QModbusClientPrivate::QueueElement()'. Naming it makes this a
    #  value class: Python owns every C++ QModbusClientPrivate::QueueElement
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QModbusClientPrivate12QueueElementD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QModbusClientPrivate::QueueElement, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    reply = Field()
    requestPdu = Field()
    unit = Field()
    numberOfRetries = Field()
    timer = Field()
    adu = Field()
    bytesWritten = Field()
    m_timerId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @reply.GET
    def _getReply(self) -> Optional[QModbusReply]:
      """
      Reads Qt's data member 'QPointer<QModbusReply>
      QModbusClientPrivate::QueueElement::reply'.
      """
      #  reads the data member QPointer<QModbusReply>
      #      QModbusClientPrivate::QueueElement::reply
      address = self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement5reply',
      )
      from . import QModbusReply
      return QModbusReply._cuteAt(address)

    @requestPdu.GET
    def _getRequestPdu(self) -> QModbusRequest:
      """
      Reads Qt's data member 'QModbusRequest
      QModbusClientPrivate::QueueElement::requestPdu' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QModbusClientPrivate::QueueElement. It keeps this object alive while it
      is held.
      """
      #  reads the data member QModbusRequest
      #      QModbusClientPrivate::QueueElement::requestPdu
      address = self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement10requestPdu',
      )
      from . import QModbusRequest
      return QModbusRequest._cuteInside(address, self)

    @unit.GET
    def _getUnit(self) -> QModbusDataUnit:
      """
      Reads Qt's data member 'QModbusDataUnit
      QModbusClientPrivate::QueueElement::unit' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QModbusClientPrivate::QueueElement. It keeps this object alive while it
      is held.
      """
      #  reads the data member QModbusDataUnit
      #      QModbusClientPrivate::QueueElement::unit
      address = self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement4unit',
      )
      from . import QModbusDataUnit
      return QModbusDataUnit._cuteInside(address, self)

    @numberOfRetries.GET
    def _getNumberOfRetries(self) -> int:
      """
      Reads Qt's data member 'int
      QModbusClientPrivate::QueueElement::numberOfRetries'.
      """
      #  reads the data member int
      #      QModbusClientPrivate::QueueElement::numberOfRetries
      return self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement15numberOfRetries',
      )

    @timer.GET
    def _getTimer(self) -> Optional[QTimer]:
      """
      Reads Qt's data member 'QSharedPointer<QTimer>
      QModbusClientPrivate::QueueElement::timer'.
      """
      #  reads the data member QSharedPointer<QTimer>
      #      QModbusClientPrivate::QueueElement::timer
      address = self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement5timer',
      )
      from ..QtCore import QTimer
      return QTimer._cuteShared(
          address,
          'QtSerialBus',
          'QModbusClientPrivate_QueueElement__qsp_QTimer')

    @adu.GET
    def _getAdu(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QModbusClientPrivate::QueueElement::adu' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QModbusClientPrivate::QueueElement. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QModbusClientPrivate::QueueElement::adu
      address = self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement3adu',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @bytesWritten.GET
    def _getBytesWritten(self) -> int:
      """
      Reads Qt's data member 'qint64
      QModbusClientPrivate::QueueElement::bytesWritten'.
      """
      #  reads the data member qint64
      #      QModbusClientPrivate::QueueElement::bytesWritten
      return self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement12bytesWritten',
      )

    @m_timerId.GET
    def _getM_timerId(self) -> int:
      """
      Reads Qt's data member 'qint32
      QModbusClientPrivate::QueueElement::m_timerId'.
      """
      #  reads the data member qint32
      #      QModbusClientPrivate::QueueElement::m_timerId
      return self.uglySide.call(
          'ritual_get_20QModbusClientPrivate12QueueElement9m_timerId',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @requestPdu.SET
    def _setRequestPdu(self, value: QModbusRequest) -> None:
      """
      Writes Qt's data member 'QModbusRequest
      QModbusClientPrivate::QueueElement::requestPdu'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QModbusRequest
      if not isinstance(value, QModbusRequest):
        raise TypeException('requestPdu', value, QModbusRequest)
      #  writes the data member QModbusRequest
      #      QModbusClientPrivate::QueueElement::requestPdu
      self.uglySide.call(
          'ritual_set_20QModbusClientPrivate12QueueElement10requestPdu',
          self._valueOf(value),
      )

    @unit.SET
    def _setUnit(self, value: QModbusDataUnit) -> None:
      """
      Writes Qt's data member 'QModbusDataUnit
      QModbusClientPrivate::QueueElement::unit'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QModbusDataUnit
      if not isinstance(value, QModbusDataUnit):
        raise TypeException('unit', value, QModbusDataUnit)
      #  writes the data member QModbusDataUnit
      #      QModbusClientPrivate::QueueElement::unit
      self.uglySide.call(
          'ritual_set_20QModbusClientPrivate12QueueElement4unit',
          self._valueOf(value),
      )

    @numberOfRetries.SET
    def _setNumberOfRetries(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QModbusClientPrivate::QueueElement::numberOfRetries'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('numberOfRetries', value, int)
      #  writes the data member int
      #      QModbusClientPrivate::QueueElement::numberOfRetries
      self.uglySide.call(
          'ritual_set_20QModbusClientPrivate12QueueElement15numberOfRetries',
          value,
      )

    @adu.SET
    def _setAdu(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QModbusClientPrivate::QueueElement::adu'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('adu', value, QByteArray)
      #  writes the data member QByteArray
      #      QModbusClientPrivate::QueueElement::adu
      self.uglySide.call(
          'ritual_set_20QModbusClientPrivate12QueueElement3adu',
          self._valueOf(value),
      )

    @bytesWritten.SET
    def _setBytesWritten(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QModbusClientPrivate::QueueElement::bytesWritten'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bytesWritten', value, int)
      #  writes the data member qint64
      #      QModbusClientPrivate::QueueElement::bytesWritten
      self.uglySide.call(
          'ritual_set_20QModbusClientPrivate12QueueElement12bytesWritten',
          value,
      )

    @m_timerId.SET
    def _setM_timerId(self, value: int) -> None:
      """
      Writes Qt's data member 'qint32
      QModbusClientPrivate::QueueElement::m_timerId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_timerId', value, int)
      #  writes the data member qint32
      #      QModbusClientPrivate::QueueElement::m_timerId
      self.uglySide.call(
          'ritual_set_20QModbusClientPrivate12QueueElement9m_timerId', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QueueElement:
      """
      Gives a new QModbusClientPrivate::QueueElement made by Qt's copy
      constructor: a C++ QModbusClientPrivate::QueueElement of its own, which
      Python owns, holding what this one holds.
      """
      return QModbusClientPrivate.QueueElement(self)

    def __deepcopy__(self, memo: dict) -> QueueElement:
      """As '__copy__': C++ copies a QModbusClientPrivate::QueueElement whole."""
      return QModbusClientPrivate.QueueElement(self)

    @overload(THIS)
    def __eq__(self, other: QModbusClientPrivate.QueueElement) -> bool:
      """
      Calls Qt's 'bool QModbusClientPrivate::QueueElement::operator==(const
      QueueElement &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmodbusclientprivate-queueelement.html

      Parameters
      ----------

      other : QModbusClientPrivate.QueueElement
        Passed on as a value: Qt reads the C++
        QModbusClientPrivate::QueueElement, which stays Python's own.
      """
      #  bool QModbusClientPrivate::QueueElement::operator==(const
      #      QueueElement &other) const
      return self.uglySide.call(
          'ritual_ZNK20QModbusClientPrivate12QueueElementeqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QModbusClientPrivate::QueueElement::QueueElement()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmodbusclientprivate-queueelement.html
      """
      #  QModbusClientPrivate::QueueElement::QueueElement()
      self._noteCreation(
          QModbusClientPrivate.QueueElement, lambda: Rituals.callFrom(
              'QtSerialBus',
              'ritual_ZN20QModbusClientPrivate12QueueElementC1Ev',
          ))

    @overload(QModbusReply, QModbusRequest, QModbusDataUnit, int)
    @overload(NoneType, QModbusRequest, QModbusDataUnit, int)
    @overload(QModbusReply, QModbusRequest, QModbusDataUnit, int, int)
    @overload(NoneType, QModbusRequest, QModbusDataUnit, int, int)
    def __init__(
        self,
        r: Optional[QModbusReply],
        req: QModbusRequest,
        u: QModbusDataUnit,
        num: int,
        timeout: int = -1,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QModbusClientPrivate::QueueElement::QueueElement(QModbusReply *r,
      const QModbusRequest &req, const QModbusDataUnit &u, int num, int
      timeout)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmodbusclientprivate-queueelement.html

      Parameters
      ----------

      r : Optional[QModbusReply]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      req : QModbusRequest
        Passed on as a value: Qt reads the C++ QModbusRequest, which stays
        Python's own.

      u : QModbusDataUnit
        Passed on as a value: Qt reads the C++ QModbusDataUnit, which stays
        Python's own.

      num : int
        Passed on as it is.

      timeout : int
        Passed on as it is. May be left out, as in Qt: it is then -1.
      """
      #  QModbusClientPrivate::QueueElement::QueueElement(QModbusReply *r,
      #      const QModbusRequest &req, const QModbusDataUnit &u, int num,
      #      int timeout)
      self._noteCreation(
          QModbusClientPrivate.QueueElement, lambda: Rituals.callFrom(
              'QtSerialBus',
              'ritual_ZN20QModbusClientPrivate12QueueElementC1EP12QModbusRe'
              'plyRK14QModbusRequestRK15QModbusDataUnitii',
              self._addressOf(r), self._valueOf(req), self._valueOf(u), num,
              timeout,
          ))

    @overload(THIS)
    def __init__(self, other: QModbusClientPrivate.QueueElement) -> None:
      """
      Notes what was given, for Qt's
      'QModbusClientPrivate::QueueElement::QueueElement(const
      QModbusClientPrivate::QueueElement &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmodbusclientprivate-queueelement.html

      Parameters
      ----------

      other : QModbusClientPrivate.QueueElement
        Passed on as a value: Qt reads the C++
        QModbusClientPrivate::QueueElement, which stays Python's own.
      """
      #  QModbusClientPrivate::QueueElement::QueueElement(const
      #      QModbusClientPrivate::QueueElement &other)
      self._noteCreation(
          QModbusClientPrivate.QueueElement, lambda: Rituals.callFrom(
              'QtSerialBus',
              'ritual_ZN20QModbusClientPrivate12QueueElementC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusClientPrivate'

  #  A C++ QModbusClientPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusClientPrivate'

  #  The functions Qt calls itself that QModbusClientPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'enqueueRequest': (
          ('_ZN20QModbusClientPrivate14enqueueRequestERK14QModbusRequestiRK'
           '15QModbusDataUnitN12QModbusReply9ReplyTypeE',
           ('address', 'address', 'QtSerialBus:QModbusReply'),
           (
               ('address', 'value', 'QtSerialBus:QModbusRequest'),
               ('int', 'number', ''),
               ('address', 'value', 'QtSerialBus:QModbusDataUnit'),
               ('int', 'enum', 'QtSerialBus:QModbusReply.ReplyType'),
           )),
      ),
      'isOpen': (
          ('_ZNK20QModbusClientPrivate6isOpenEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QModbusClientPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_numberOfRetries = Field()
  m_responseTimeoutDuration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_numberOfRetries.GET
  def _getM_numberOfRetries(self) -> int:
    """
    Reads Qt's data member 'int QModbusClientPrivate::m_numberOfRetries'.
    """
    #  reads the data member int QModbusClientPrivate::m_numberOfRetries
    return self.uglySide.call(
        'ritual_get_20QModbusClientPrivate17m_numberOfRetries',
    )

  @m_responseTimeoutDuration.GET
  def _getM_responseTimeoutDuration(self) -> int:
    """
    Reads Qt's data member 'int
    QModbusClientPrivate::m_responseTimeoutDuration'.
    """
    #  reads the data member int
    #      QModbusClientPrivate::m_responseTimeoutDuration
    return self.uglySide.call(
        'ritual_get_20QModbusClientPrivate25m_responseTimeoutDuration',
    )

  @overload(QModbusDataUnit)
  def createReadRequest(self, data: QModbusDataUnit) -> QModbusRequest:
    """
    Calls Qt's 'QModbusRequest QModbusClientPrivate::createReadRequest(const
    QModbusDataUnit &data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#createReadRequest

    Parameters
    ----------

    data : QModbusDataUnit
      Passed on as a value: Qt reads the C++ QModbusDataUnit, which stays
      Python's own.

    Returns
    -------

    QModbusRequest
      A new cute QModbusRequest around the copy Qt gave back. Python owns it.
    """
    #  QModbusRequest QModbusClientPrivate::createReadRequest(const
    #      QModbusDataUnit &data) const
    address = self.uglySide.call(
        'ritual_ZNK20QModbusClientPrivate17createReadRequestERK15QModbusDat'
        'aUnit',
        self._valueOf(data),
    )
    from . import QModbusRequest
    return QModbusRequest._cuteOwning(address)

  @overload(QModbusDataUnit)
  def createWriteRequest(self, data: QModbusDataUnit) -> QModbusRequest:
    """
    Calls Qt's 'QModbusRequest QModbusClientPrivate::createWriteRequest(const
    QModbusDataUnit &data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#createWriteRequest

    Parameters
    ----------

    data : QModbusDataUnit
      Passed on as a value: Qt reads the C++ QModbusDataUnit, which stays
      Python's own.

    Returns
    -------

    QModbusRequest
      A new cute QModbusRequest around the copy Qt gave back. Python owns it.
    """
    #  QModbusRequest QModbusClientPrivate::createWriteRequest(const
    #      QModbusDataUnit &data) const
    address = self.uglySide.call(
        'ritual_ZNK20QModbusClientPrivate18createWriteRequestERK15QModbusDa'
        'taUnit',
        self._valueOf(data),
    )
    from . import QModbusRequest
    return QModbusRequest._cuteOwning(address)

  @overload(QModbusDataUnit, QModbusDataUnit)
  def createRWRequest(
      self,
      read: QModbusDataUnit,
      write: QModbusDataUnit,
  ) -> QModbusRequest:
    """
    Calls Qt's 'QModbusRequest QModbusClientPrivate::createRWRequest(const
    QModbusDataUnit &read, const QModbusDataUnit &write) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#createRWRequest

    Parameters
    ----------

    read : QModbusDataUnit
      Passed on as a value: Qt reads the C++ QModbusDataUnit, which stays
      Python's own.

    write : QModbusDataUnit
      Passed on as a value: Qt reads the C++ QModbusDataUnit, which stays
      Python's own.

    Returns
    -------

    QModbusRequest
      A new cute QModbusRequest around the copy Qt gave back. Python owns it.
    """
    #  QModbusRequest QModbusClientPrivate::createRWRequest(const
    #      QModbusDataUnit &read, const QModbusDataUnit &write) const
    address = self.uglySide.call(
        'ritual_ZNK20QModbusClientPrivate15createRWRequestERK15QModbusDataU'
        'nitS2_',
        self._valueOf(read), self._valueOf(write),
    )
    from . import QModbusRequest
    return QModbusRequest._cuteOwning(address)

  def isOpen(self) -> bool:
    """
    Calls Qt's 'bool QModbusClientPrivate::isOpen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusclientprivate.html#isOpen
    """
    #  bool QModbusClientPrivate::isOpen() const
    ritual = 'ritual_ZNK20QModbusClientPrivate6isOpenEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QModbusClientPrivate6isOpenEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_numberOfRetries.SET
  def _setM_numberOfRetries(self, value: int) -> None:
    """
    Writes Qt's data member 'int QModbusClientPrivate::m_numberOfRetries'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numberOfRetries', value, int)
    #  writes the data member int QModbusClientPrivate::m_numberOfRetries
    self.uglySide.call(
        'ritual_set_20QModbusClientPrivate17m_numberOfRetries', value,
    )

  @m_responseTimeoutDuration.SET
  def _setM_responseTimeoutDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QModbusClientPrivate::m_responseTimeoutDuration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_responseTimeoutDuration', value, int)
    #  writes the data member int
    #      QModbusClientPrivate::m_responseTimeoutDuration
    self.uglySide.call(
        'ritual_set_20QModbusClientPrivate25m_responseTimeoutDuration',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QModbusClientPrivate::QModbusClientPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#QModbusClientPrivate
    """
    #  QModbusClientPrivate::QModbusClientPrivate()
    self._noteCreation(QModbusClientPrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN20QModbusClientPrivateC1Ev',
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

  def q_func(self) -> Optional[QModbusClient]:
    """
    Calls Qt's 'QModbusClient *QModbusClientPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusclientprivate.html#q_func

    Returns
    -------

    Optional[QModbusClient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModbusClient *QModbusClientPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QModbusClientPrivate6q_funcEv')
    from . import QModbusClient
    return QModbusClient._cuteAt(address)

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool QModbusClientPrivate::processResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#processResponse

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processResponse(const QModbusResponse
    #      &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate15processResponseERK15QModbusRespon'
        'seP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processReadCoilsResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool QModbusClientPrivate::processReadCoilsResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#processReadCoilsResponse

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processReadCoilsResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate24processReadCoilsResponseERK15QMod'
        'busResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processReadDiscreteInputsResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processReadDiscreteInputsResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processReadDiscreteInputsResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate33processReadDiscreteInputsResponse'
        'ERK15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusPdu, QModbusDataUnit.RegisterType, QModbusDataUnit)
  @overload(QModbusPdu, QModbusDataUnit.RegisterType, NoneType)
  def collateBits(
      self,
      pdu: QModbusPdu,
      type: QModbusDataUnit.RegisterType,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool QModbusClientPrivate::collateBits(const QModbusPdu &pdu,
    QModbusDataUnit::RegisterType type, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#collateBits

    Parameters
    ----------

    pdu : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    type : QModbusDataUnit.RegisterType
      Passed on as its number.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::collateBits(const QModbusPdu &pdu,
    #      QModbusDataUnit::RegisterType type, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate11collateBitsERK10QModbusPduN15QMod'
        'busDataUnit12RegisterTypeEPS3_',
        self._valueOf(pdu), type.value, self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processReadHoldingRegistersResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processReadHoldingRegistersResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processReadHoldingRegistersResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate35processReadHoldingRegistersRespon'
        'seERK15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processReadInputRegistersResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processReadInputRegistersResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processReadInputRegistersResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate33processReadInputRegistersResponse'
        'ERK15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusPdu, QModbusDataUnit.RegisterType, QModbusDataUnit)
  @overload(QModbusPdu, QModbusDataUnit.RegisterType, NoneType)
  def collateBytes(
      self,
      pdu: QModbusPdu,
      type: QModbusDataUnit.RegisterType,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool QModbusClientPrivate::collateBytes(const QModbusPdu
    &pdu, QModbusDataUnit::RegisterType type, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#collateBytes

    Parameters
    ----------

    pdu : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    type : QModbusDataUnit.RegisterType
      Passed on as its number.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::collateBytes(const QModbusPdu &pdu,
    #      QModbusDataUnit::RegisterType type, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate12collateBytesERK10QModbusPduN15QMo'
        'dbusDataUnit12RegisterTypeEPS3_',
        self._valueOf(pdu), type.value, self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processWriteSingleCoilResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processWriteSingleCoilResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processWriteSingleCoilResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate30processWriteSingleCoilResponseERK'
        '15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processWriteSingleRegisterResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processWriteSingleRegisterResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processWriteSingleRegisterResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate34processWriteSingleRegisterRespons'
        'eERK15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusPdu, QModbusDataUnit.RegisterType, QModbusDataUnit)
  @overload(QModbusPdu, QModbusDataUnit.RegisterType, NoneType)
  def collateSingleValue(
      self,
      pdu: QModbusPdu,
      type: QModbusDataUnit.RegisterType,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool QModbusClientPrivate::collateSingleValue(const
    QModbusPdu &pdu, QModbusDataUnit::RegisterType type, QModbusDataUnit
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#collateSingleValue

    Parameters
    ----------

    pdu : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    type : QModbusDataUnit.RegisterType
      Passed on as its number.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::collateSingleValue(const QModbusPdu &pdu,
    #      QModbusDataUnit::RegisterType type, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate18collateSingleValueERK10QModbusPdu'
        'N15QModbusDataUnit12RegisterTypeEPS3_',
        self._valueOf(pdu), type.value, self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processWriteMultipleCoilsResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processWriteMultipleCoilsResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processWriteMultipleCoilsResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate33processWriteMultipleCoilsResponse'
        'ERK15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processWriteMultipleRegistersResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processWriteMultipleRegistersResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processWriteMultipleRegistersResponse(const
    #      QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate37processWriteMultipleRegistersResp'
        'onseERK15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusPdu, QModbusDataUnit.RegisterType, QModbusDataUnit)
  @overload(QModbusPdu, QModbusDataUnit.RegisterType, NoneType)
  def collateMultipleValues(
      self,
      pdu: QModbusPdu,
      type: QModbusDataUnit.RegisterType,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool QModbusClientPrivate::collateMultipleValues(const
    QModbusPdu &pdu, QModbusDataUnit::RegisterType type, QModbusDataUnit
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#collateMultipleValues

    Parameters
    ----------

    pdu : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    type : QModbusDataUnit.RegisterType
      Passed on as its number.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::collateMultipleValues(const QModbusPdu
    #      &pdu, QModbusDataUnit::RegisterType type, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate21collateMultipleValuesERK10QModbus'
        'PduN15QModbusDataUnit12RegisterTypeEPS3_',
        self._valueOf(pdu), type.value, self._addressOf(data),
    )

  @overload(QModbusResponse, QModbusDataUnit)
  @overload(QModbusResponse, NoneType)
  def processReadWriteMultipleRegistersResponse(
      self,
      response: QModbusResponse,
      data: Optional[QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool
    QModbusClientPrivate::processReadWriteMultipleRegistersResponse(const
    QModbusResponse &response, QModbusDataUnit *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html

    Parameters
    ----------

    response : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    data : Optional[QModbusDataUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QModbusClientPrivate::processReadWriteMultipleRegistersResponse(
    #      const QModbusResponse &response, QModbusDataUnit *data)
    return self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate41processReadWriteMultipleRegisters'
        'ResponseERK15QModbusResponseP15QModbusDataUnit',
        self._valueOf(response), self._addressOf(data),
    )

  @overload(QModbusRequest, int, QModbusDataUnit, QModbusReply.ReplyType)
  def enqueueRequest(
      self,
      a0: QModbusRequest,
      a1: int,
      a2: QModbusDataUnit,
      a3: QModbusReply.ReplyType,
  ) -> Optional[QModbusReply]:
    """
    Calls Qt's 'QModbusReply *QModbusClientPrivate::enqueueRequest(const
    QModbusRequest &a0, int a1, const QModbusDataUnit &a2,
    QModbusReply::ReplyType a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#enqueueRequest

    Parameters
    ----------

    a0 : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    a1 : int
      Passed on as it is.

    a2 : QModbusDataUnit
      Passed on as a value: Qt reads the C++ QModbusDataUnit, which stays
      Python's own.

    a3 : QModbusReply.ReplyType
      Passed on as its number.

    Returns
    -------

    Optional[QModbusReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModbusReply *QModbusClientPrivate::enqueueRequest(const
    #      QModbusRequest &a0, int a1, const QModbusDataUnit &a2,
    #      QModbusReply::ReplyType a3)
    ritual = (
        'ritual_ZN20QModbusClientPrivate14enqueueRequestERK14QModbusRequest'
        'iRK15QModbusDataUnitN12QModbusReply9ReplyTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QModbusClientPrivate14enqueueRequestERK14QModbusR'
          'equestiRK15QModbusDataUnitN12QModbusReply9ReplyTypeE')
    address = self.uglySide.call(
        ritual, self._valueOf(a0), a1, self._valueOf(a2), a3.value,
    )
    return QModbusReply._cuteAt(address)

  @overload(QModbusResponse, QueueElement)
  def processQueueElement(
      self,
      pdu: QModbusResponse,
      element: QueueElement,
  ) -> None:
    """
    Calls Qt's 'void QModbusClientPrivate::processQueueElement(const
    QModbusResponse &pdu, const QueueElement &element)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusclientprivate.html#processQueueElement

    Parameters
    ----------

    pdu : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.

    element : QueueElement
      Passed on as a value: Qt reads the C++
      QModbusClientPrivate::QueueElement, which stays Python's own.
    """
    #  void QModbusClientPrivate::processQueueElement(const QModbusResponse
    #      &pdu, const QueueElement &element)
    self.uglySide.call(
        'ritual_ZN20QModbusClientPrivate19processQueueElementERK15QModbusRe'
        'sponseRKNS_12QueueElementE',
        self._valueOf(pdu), self._valueOf(element),
    )

  @staticmethod
  def sendRequest(*__, **_) -> Never:
    """
    Qt's 'QModbusReply *QModbusClientPrivate::sendRequest(const
    QModbusRequest &request, int serverAddress, const QModbusDataUnit *const
    unit)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'QT_MODBUS'.
    """
    raise NotImplementedError(
        "'QModbusClientPrivate.sendRequest' has no cute function yet. Qt's "
        "'QModbusReply *QModbusClientPrivate::sendRequest(const "
        "QModbusRequest &request, int serverAddress, const QModbusDataUnit "
        "*const unit)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QT_MODBUS'.")
