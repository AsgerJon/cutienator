"""
QWebSocketDataProcessor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocketdataprocessor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QWebSocketDataProcessor to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QWebSocketProtocol

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebSocketDataProcessor(QObject):
  """
  The cute side of Qt's QWebSocketDataProcessor: a plain Python object
  standing in front of one C++ QWebSocketDataProcessor.

  It is built on the cute 'QObject', as Qt's QWebSocketDataProcessor is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebSocketDataProcessor that has a ritual and that
  Python can call so far, 18 names in all: 'metaObject',
  'setMaxAllowedFrameSize', 'maxAllowedFrameSize',
  'setMaxAllowedMessageSize', 'maxAllowedMessageSize', 'maxMessageSize',
  'maxFrameSize', 'setIdleTimeout', 'idleTimeout', 'pingReceived',
  'pongReceived', 'closeReceived', 'textFrameReceived',
  'binaryFrameReceived', 'textMessageReceived', 'binaryMessageReceived',
  'errorEncountered', 'clear'. None can be made from Python: one comes out of
  a function of another class that gives one back. The data members of Qt's
  QWebSocketDataProcessor that Python can read are attributes, 13 in all:
  'm_isFinalFrame', 'm_isFragmented', 'm_opCode', 'm_isControlFrame',
  'm_hasMask', 'm_mask', 'm_binaryMessage', 'm_textMessage',
  'm_payloadLength', 'frame', 'm_waitTimer', 'm_maxAllowedMessageSize',
  'm_hasFailed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebSocketDataProcessor::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWebSocketDataProcessor::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QWebSocketDataProcessor::~QWebSocketDataProcessor()': the
    destructor: Python never removes a C++ QWebSocketDataProcessor.

  What has no ritual
  ------------------

  10 of the 31 functions Qt declares: 6 leans on 'QWebSocketDataProcessor; 2
  not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWebSocketDataProcessor is created at the first use, not by
    'QWebSocketDataProcessor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebSocketDataProcessor.
  - Qt tells when it has removed the C++ QWebSocketDataProcessor. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QWebSocketDataProcessor that has no cute function yet,
    '__init__', 'process', 'processControlFrame', 'reportError', 'timeout',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def maxMessageSize() -> int:
    """
    Calls Qt's 'quint64 QWebSocketDataProcessor::maxMessageSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#maxMessageSize
    """
    #  quint64 QWebSocketDataProcessor::maxMessageSize()
    return Rituals.callFrom(
        'QtWebSockets',
        'ritual_ZN23QWebSocketDataProcessor14maxMessageSizeEv',
    )

  @staticmethod
  def maxFrameSize() -> int:
    """
    Calls Qt's 'quint64 QWebSocketDataProcessor::maxFrameSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#maxFrameSize
    """
    #  quint64 QWebSocketDataProcessor::maxFrameSize()
    return Rituals.callFrom(
        'QtWebSockets', 'ritual_ZN23QWebSocketDataProcessor12maxFrameSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketDataProcessor'
  #  The signals Qt declares in QWebSocketDataProcessor, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'pingReceived', 'pongReceived', 'closeReceived', 'textFrameReceived',
      'binaryFrameReceived', 'textMessageReceived', 'binaryMessageReceived',
      'errorEncountered',
  )

  #  A C++ QWebSocketDataProcessor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebSocketDataProcessor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketDataProcessor, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_isFinalFrame = Field()
  m_isFragmented = Field()
  m_opCode = Field()
  m_isControlFrame = Field()
  m_hasMask = Field()
  m_mask = Field()
  m_binaryMessage = Field()
  m_textMessage = Field()
  m_payloadLength = Field()
  frame = Field()
  m_waitTimer = Field()
  m_maxAllowedMessageSize = Field()
  m_hasFailed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_isFinalFrame.GET
  def _getM_isFinalFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketDataProcessor::m_isFinalFrame'.
    """
    #  reads the data member bool QWebSocketDataProcessor::m_isFinalFrame
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor14m_isFinalFrame',
    )

  @m_isFragmented.GET
  def _getM_isFragmented(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketDataProcessor::m_isFragmented'.
    """
    #  reads the data member bool QWebSocketDataProcessor::m_isFragmented
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor14m_isFragmented',
    )

  @m_opCode.GET
  def _getM_opCode(self) -> QWebSocketProtocol.OpCode:
    """
    Reads Qt's data member 'QWebSocketProtocol::OpCode
    QWebSocketDataProcessor::m_opCode'.
    """
    #  reads the data member QWebSocketProtocol::OpCode
    #      QWebSocketDataProcessor::m_opCode
    return QWebSocketProtocol.OpCode(self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor8m_opCode',
    ))

  @m_isControlFrame.GET
  def _getM_isControlFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketDataProcessor::m_isControlFrame'.
    """
    #  reads the data member bool QWebSocketDataProcessor::m_isControlFrame
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor16m_isControlFrame',
    )

  @m_hasMask.GET
  def _getM_hasMask(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketDataProcessor::m_hasMask'.
    """
    #  reads the data member bool QWebSocketDataProcessor::m_hasMask
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor9m_hasMask',
    )

  @m_mask.GET
  def _getM_mask(self) -> int:
    """
    Reads Qt's data member 'quint32 QWebSocketDataProcessor::m_mask'.
    """
    #  reads the data member quint32 QWebSocketDataProcessor::m_mask
    return self.uglySide.call('ritual_get_23QWebSocketDataProcessor6m_mask')

  @m_binaryMessage.GET
  def _getM_binaryMessage(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QWebSocketDataProcessor::m_binaryMessage' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWebSocketDataProcessor. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QWebSocketDataProcessor::m_binaryMessage
    address = self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor15m_binaryMessage',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_textMessage.GET
  def _getM_textMessage(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketDataProcessor::m_textMessage'.
    """
    #  reads the data member QString QWebSocketDataProcessor::m_textMessage
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor13m_textMessage',
    )

  @m_payloadLength.GET
  def _getM_payloadLength(self) -> int:
    """
    Reads Qt's data member 'quint64
    QWebSocketDataProcessor::m_payloadLength'.
    """
    #  reads the data member quint64 QWebSocketDataProcessor::m_payloadLength
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor15m_payloadLength',
    )

  @frame.GET
  def _getFrame(self) -> QWebSocketFrame:
    """
    Reads Qt's data member 'QWebSocketFrame QWebSocketDataProcessor::frame'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWebSocketDataProcessor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QWebSocketFrame QWebSocketDataProcessor::frame
    address = self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor5frame',
    )
    from . import QWebSocketFrame
    return QWebSocketFrame._cuteInside(address, self)

  @m_waitTimer.GET
  def _getM_waitTimer(self) -> Optional[QChronoTimer]:
    """
    Reads Qt's data member 'QChronoTimer *
    QWebSocketDataProcessor::m_waitTimer'.
    """
    #  reads the data member QChronoTimer *
    #      QWebSocketDataProcessor::m_waitTimer
    address = self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor11m_waitTimer',
    )
    from ..QtCore import QChronoTimer
    return QChronoTimer._cuteAt(address)

  @m_maxAllowedMessageSize.GET
  def _getM_maxAllowedMessageSize(self) -> int:
    """
    Reads Qt's data member 'quint64
    QWebSocketDataProcessor::m_maxAllowedMessageSize'.
    """
    #  reads the data member quint64
    #      QWebSocketDataProcessor::m_maxAllowedMessageSize
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor23m_maxAllowedMessageSize',
    )

  @m_hasFailed.GET
  def _getM_hasFailed(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketDataProcessor::m_hasFailed'.
    """
    #  reads the data member bool QWebSocketDataProcessor::m_hasFailed
    return self.uglySide.call(
        'ritual_get_23QWebSocketDataProcessor11m_hasFailed',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWebSocketDataProcessor::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebSocketDataProcessor::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QWebSocketDataProcessor10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def maxAllowedFrameSize(self) -> int:
    """
    Calls Qt's 'quint64 QWebSocketDataProcessor::maxAllowedFrameSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#maxAllowedFrameSize
    """
    #  quint64 QWebSocketDataProcessor::maxAllowedFrameSize() const
    return self.uglySide.call(
        'ritual_ZNK23QWebSocketDataProcessor19maxAllowedFrameSizeEv',
    )

  def maxAllowedMessageSize(self) -> int:
    """
    Calls Qt's 'quint64 QWebSocketDataProcessor::maxAllowedMessageSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#maxAllowedMessageSize
    """
    #  quint64 QWebSocketDataProcessor::maxAllowedMessageSize() const
    return self.uglySide.call(
        'ritual_ZNK23QWebSocketDataProcessor21maxAllowedMessageSizeEv',
    )

  def idleTimeout(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds
    QWebSocketDataProcessor::idleTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#idleTimeout

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QWebSocketDataProcessor::idleTimeout() const
    return self.uglySide.call(
        'ritual_ZNK23QWebSocketDataProcessor11idleTimeoutEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_isFinalFrame.SET
  def _setM_isFinalFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketDataProcessor::m_isFinalFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isFinalFrame', value, bool)
    #  writes the data member bool QWebSocketDataProcessor::m_isFinalFrame
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor14m_isFinalFrame', value,
    )

  @m_isFragmented.SET
  def _setM_isFragmented(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketDataProcessor::m_isFragmented'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isFragmented', value, bool)
    #  writes the data member bool QWebSocketDataProcessor::m_isFragmented
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor14m_isFragmented', value,
    )

  @m_opCode.SET
  def _setM_opCode(self, value: QWebSocketProtocol.OpCode) -> None:
    """
    Writes Qt's data member 'QWebSocketProtocol::OpCode
    QWebSocketDataProcessor::m_opCode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWebSocketProtocol.OpCode):
      raise TypeException('m_opCode', value, QWebSocketProtocol.OpCode)
    #  writes the data member QWebSocketProtocol::OpCode
    #      QWebSocketDataProcessor::m_opCode
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor8m_opCode', value.value,
    )

  @m_isControlFrame.SET
  def _setM_isControlFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketDataProcessor::m_isControlFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isControlFrame', value, bool)
    #  writes the data member bool QWebSocketDataProcessor::m_isControlFrame
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor16m_isControlFrame', value,
    )

  @m_hasMask.SET
  def _setM_hasMask(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketDataProcessor::m_hasMask'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasMask', value, bool)
    #  writes the data member bool QWebSocketDataProcessor::m_hasMask
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor9m_hasMask', value,
    )

  @m_mask.SET
  def _setM_mask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QWebSocketDataProcessor::m_mask'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mask', value, int)
    #  writes the data member quint32 QWebSocketDataProcessor::m_mask
    self.uglySide.call('ritual_set_23QWebSocketDataProcessor6m_mask', value)

  @m_binaryMessage.SET
  def _setM_binaryMessage(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QWebSocketDataProcessor::m_binaryMessage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_binaryMessage', value, QByteArray)
    #  writes the data member QByteArray
    #      QWebSocketDataProcessor::m_binaryMessage
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor15m_binaryMessage',
        self._valueOf(value),
    )

  @m_textMessage.SET
  def _setM_textMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketDataProcessor::m_textMessage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_textMessage', value, str)
    #  writes the data member QString QWebSocketDataProcessor::m_textMessage
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor13m_textMessage', value,
    )

  @m_payloadLength.SET
  def _setM_payloadLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    QWebSocketDataProcessor::m_payloadLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_payloadLength', value, int)
    #  writes the data member quint64
    #      QWebSocketDataProcessor::m_payloadLength
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor15m_payloadLength', value,
    )

  @frame.SET
  def _setFrame(self, value: QWebSocketFrame) -> None:
    """
    Writes Qt's data member 'QWebSocketFrame QWebSocketDataProcessor::frame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWebSocketFrame
    if not isinstance(value, QWebSocketFrame):
      raise TypeException('frame', value, QWebSocketFrame)
    #  writes the data member QWebSocketFrame QWebSocketDataProcessor::frame
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor5frame', self._valueOf(value),
    )

  @m_waitTimer.SET
  def _setM_waitTimer(self, value: QChronoTimer) -> None:
    """
    Writes Qt's data member 'QChronoTimer *
    QWebSocketDataProcessor::m_waitTimer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QChronoTimer
    if not isinstance(value, (QChronoTimer, NoneType)):
      raise TypeException('m_waitTimer', value, QChronoTimer, NoneType)
    #  writes the data member QChronoTimer *
    #      QWebSocketDataProcessor::m_waitTimer
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor11m_waitTimer',
        self._addressOf(value),
    )

  @m_maxAllowedMessageSize.SET
  def _setM_maxAllowedMessageSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    QWebSocketDataProcessor::m_maxAllowedMessageSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxAllowedMessageSize', value, int)
    #  writes the data member quint64
    #      QWebSocketDataProcessor::m_maxAllowedMessageSize
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor23m_maxAllowedMessageSize',
        value,
    )

  @m_hasFailed.SET
  def _setM_hasFailed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketDataProcessor::m_hasFailed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasFailed', value, bool)
    #  writes the data member bool QWebSocketDataProcessor::m_hasFailed
    self.uglySide.call(
        'ritual_set_23QWebSocketDataProcessor11m_hasFailed', value,
    )

  @overload(int)
  def setMaxAllowedFrameSize(self, maxAllowedFrameSize: int) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::setMaxAllowedFrameSize(quint64
    maxAllowedFrameSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html

    Parameters
    ----------

    maxAllowedFrameSize : int
      Passed on as it is.
    """
    #  void QWebSocketDataProcessor::setMaxAllowedFrameSize(quint64
    #      maxAllowedFrameSize)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor22setMaxAllowedFrameSizeEy',
        maxAllowedFrameSize,
    )

  @overload(int)
  def setMaxAllowedMessageSize(self, maxAllowedMessageSize: int) -> None:
    """
    Calls Qt's 'void
    QWebSocketDataProcessor::setMaxAllowedMessageSize(quint64
    maxAllowedMessageSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html

    Parameters
    ----------

    maxAllowedMessageSize : int
      Passed on as it is.
    """
    #  void QWebSocketDataProcessor::setMaxAllowedMessageSize(quint64
    #      maxAllowedMessageSize)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor24setMaxAllowedMessageSizeEy',
        maxAllowedMessageSize,
    )

  @overload(int)
  def setIdleTimeout(self, timeout: int) -> None:
    """
    Calls Qt's 'void
    QWebSocketDataProcessor::setIdleTimeout(std::chrono::milliseconds
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#setIdleTimeout

    Parameters
    ----------

    timeout : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QWebSocketDataProcessor::setIdleTimeout(std::chrono::milliseconds
    #      timeout)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor14setIdleTimeoutENSt6chrono8dura'
        'tionIlSt5ratioILl1ELl1000EEEE',
        timeout,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QWebSocketDataProcessor::QWebSocketDataProcessor(QObject *parent)':
    leans on 'QWebSocketDataProcessor::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketDataProcessor.__init__' has no cute function yet. Qt's "
        "'QWebSocketDataProcessor::QWebSocketDataProcessor(QObject "
        "*parent)': leans on "
        "'QWebSocketDataProcessor::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QByteArray)
  def pingReceived(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::pingReceived(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#pingReceived

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QWebSocketDataProcessor::pingReceived(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor12pingReceivedERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QByteArray)
  def pongReceived(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::pongReceived(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#pongReceived

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QWebSocketDataProcessor::pongReceived(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor12pongReceivedERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QWebSocketProtocol.CloseCode, str)
  def closeReceived(
      self,
      closeCode: QWebSocketProtocol.CloseCode,
      closeReason: str,
  ) -> None:
    """
    Calls Qt's 'void
    QWebSocketDataProcessor::closeReceived(QWebSocketProtocol::CloseCode
    closeCode, const QString &closeReason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#closeReceived

    Parameters
    ----------

    closeCode : QWebSocketProtocol.CloseCode
      Passed on as its number.

    closeReason : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketDataProcessor::closeReceived(QWebSocketProtocol::
    #      CloseCode closeCode, const QString &closeReason)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor13closeReceivedEN18QWebSocketPro'
        'tocol9CloseCodeERK7QString',
        closeCode.value, closeReason,
    )

  @overload(str, bool)
  def textFrameReceived(self, frame: str, lastFrame: bool) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::textFrameReceived(const QString
    &frame, bool lastFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#textFrameReceived

    Parameters
    ----------

    frame : str
      Passed on as it is: a QString is made of it for the call.

    lastFrame : bool
      Passed on as it is.
    """
    #  void QWebSocketDataProcessor::textFrameReceived(const QString &frame,
    #      bool lastFrame)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor17textFrameReceivedERK7QStringb',
        frame, lastFrame,
    )

  @overload(QByteArray, bool)
  def binaryFrameReceived(self, frame: QByteArray, lastFrame: bool) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::binaryFrameReceived(const
    QByteArray &frame, bool lastFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#binaryFrameReceived

    Parameters
    ----------

    frame : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    lastFrame : bool
      Passed on as it is.
    """
    #  void QWebSocketDataProcessor::binaryFrameReceived(const QByteArray
    #      &frame, bool lastFrame)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor19binaryFrameReceivedERK10QByteA'
        'rrayb',
        self._valueOf(frame), lastFrame,
    )

  @overload(str)
  def textMessageReceived(self, message: str) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::textMessageReceived(const
    QString &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#textMessageReceived

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketDataProcessor::textMessageReceived(const QString
    #      &message)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor19textMessageReceivedERK7QString',
        message,
    )

  @overload(QByteArray)
  def binaryMessageReceived(self, message: QByteArray) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::binaryMessageReceived(const
    QByteArray &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#binaryMessageReceived

    Parameters
    ----------

    message : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QWebSocketDataProcessor::binaryMessageReceived(const QByteArray
    #      &message)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor21binaryMessageReceivedERK10QByt'
        'eArray',
        self._valueOf(message),
    )

  @overload(QWebSocketProtocol.CloseCode, str)
  def errorEncountered(
      self,
      code: QWebSocketProtocol.CloseCode,
      description: str,
  ) -> None:
    """
    Calls Qt's 'void
    QWebSocketDataProcessor::errorEncountered(QWebSocketProtocol::CloseCode
    code, const QString &description)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#errorEncountered

    Parameters
    ----------

    code : QWebSocketProtocol.CloseCode
      Passed on as its number.

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketDataProcessor::errorEncountered(QWebSocketProtocol::
    #      CloseCode code, const QString &description)
    self.uglySide.call(
        'ritual_ZN23QWebSocketDataProcessor16errorEncounteredEN18QWebSocket'
        'Protocol9CloseCodeERK7QString',
        code.value, description,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QWebSocketDataProcessor::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketdataprocessor.html#clear
    """
    #  void QWebSocketDataProcessor::clear()
    self.uglySide.call('ritual_ZN23QWebSocketDataProcessor5clearEv')

  @staticmethod
  def process(*__, **_) -> Never:
    """
    Qt's 'bool QWebSocketDataProcessor::process(QIODevice *pIoDevice)': leans
    on 'QWebSocketDataProcessor::pingReceived(QByteArray const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketDataProcessor.process' has no cute function yet. Qt's "
        "'bool QWebSocketDataProcessor::process(QIODevice *pIoDevice)': "
        "leans on 'QWebSocketDataProcessor::pingReceived(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def processControlFrame(*__, **_) -> Never:
    """
    Qt's 'bool QWebSocketDataProcessor::processControlFrame(const
    QWebSocketFrame &frame)': leans on
    'QWebSocketDataProcessor::pingReceived(QByteArray const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketDataProcessor.processControlFrame' has no cute function "
        "yet. Qt's 'bool QWebSocketDataProcessor::processControlFrame(const "
        "QWebSocketFrame &frame)': leans on "
        "'QWebSocketDataProcessor::pingReceived(QByteArray const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def reportError(*__, **_) -> Never:
    """
    Qt's 'void
    QWebSocketDataProcessor::reportError(QWebSocketProtocol::CloseCode code,
    const QString &description)': leans on
    'QWebSocketDataProcessor::errorEncountered(QWebSocketProtocol::CloseCode,
    QString const&)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketDataProcessor.reportError' has no cute function yet. "
        "Qt's 'void "
        "QWebSocketDataProcessor::reportError(QWebSocketProtocol::CloseCode "
        "code, const QString &description)': leans on "
        "'QWebSocketDataProcessor::errorEncountered(QWebSocketProtocol::Clos"
        "eCode, QString const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def timeout(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketDataProcessor::timeout()': leans on
    'QWebSocketDataProcessor::errorEncountered(QWebSocketProtocol::CloseCode,
    QString const&)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketDataProcessor.timeout' has no cute function yet. Qt's "
        "'void QWebSocketDataProcessor::timeout()': leans on "
        "'QWebSocketDataProcessor::errorEncountered(QWebSocketProtocol::Clos"
        "eCode, QString const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")
