"""
QWebSocketFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocketframe_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWebSocketFrame to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QWebSocketProtocol

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebSocketFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebSocketFrame: a plain Python object standing in
  front of one C++ QWebSocketFrame.

  C++ hands a QWebSocketFrame around as a copy, so every C++ QWebSocketFrame
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWebSocketFrame that has a ritual and that Python
  can call so far, 27 names in all: 'tr', 'setMaxAllowedFrameSize',
  'maxAllowedFrameSize', 'maxFrameSize', 'closeCode', 'closeReason',
  'isFinalFrame', 'isControlFrame', 'isDataFrame', 'isContinuationFrame',
  'hasMask', 'mask', 'rsv1', 'rsv2', 'rsv3', 'opCode', 'payload', 'clear',
  'isValid', 'isDone', 'readFrame', 'readFrameHeader',
  'readFramePayloadLength', 'readFrameMask', 'readFramePayload', 'setError',
  'checkValidity'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QWebSocketFrame that Python can read are attributes,
  12 in all: 'm_closeReason', 'm_payload', 'm_length', 'm_mask',
  'm_closeCode', 'm_opCode', 'm_isFinalFrame', 'm_rsv1', 'm_rsv2', 'm_rsv3',
  'm_isValid', 'm_maxAllowedFrameSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebSocketFrame::~QWebSocketFrame()': the destructor: Python
    removes its C++ QWebSocketFrame by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWebSocketFrame is created at the first use, not by
    'QWebSocketFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebSocketFrame back gives a copy the ritual made for
    Python, in a new cute QWebSocketFrame.
  """

  #  The enums Qt writes inside QWebSocketFrame, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ProcessingState(CuteNum):
    """
    The enum 'QWebSocketFrame::ProcessingState' of Qt, with the 6 names Qt
    gives in it.
    """

    PS_READ_HEADER = Kee[int](0)
    PS_READ_PAYLOAD_LENGTH = Kee[int](1)
    PS_READ_MASK = Kee[int](2)
    PS_READ_PAYLOAD = Kee[int](3)
    PS_DISPATCH_RESULT = Kee[int](4)
    PS_WAIT_FOR_MORE_DATA = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(
      sourceText: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QWebSocketFrame::tr(const char *sourceText, const
    char *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#tr

    Parameters
    ----------

    sourceText : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketFrame::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtWebSockets', 'ritual_ZN15QWebSocketFrame2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  @staticmethod
  def maxFrameSize() -> int:
    """
    Calls Qt's 'quint64 QWebSocketFrame::maxFrameSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#maxFrameSize
    """
    #  quint64 QWebSocketFrame::maxFrameSize()
    return Rituals.callFrom(
        'QtWebSockets', 'ritual_ZN15QWebSocketFrame12maxFrameSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketFrame'

  #  Qt's '~QWebSocketFrame()'. Naming it makes this a value class: Python
  #  owns every C++ QWebSocketFrame behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QWebSocketFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketFrame, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_closeReason = Field()
  m_payload = Field()
  m_length = Field()
  m_mask = Field()
  m_closeCode = Field()
  m_opCode = Field()
  m_isFinalFrame = Field()
  m_rsv1 = Field()
  m_rsv2 = Field()
  m_rsv3 = Field()
  m_isValid = Field()
  m_maxAllowedFrameSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_closeReason.GET
  def _getM_closeReason(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketFrame::m_closeReason'.
    """
    #  reads the data member QString QWebSocketFrame::m_closeReason
    return self.uglySide.call('ritual_get_15QWebSocketFrame13m_closeReason')

  @m_payload.GET
  def _getM_payload(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QWebSocketFrame::m_payload' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWebSocketFrame. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QWebSocketFrame::m_payload
    address = self.uglySide.call('ritual_get_15QWebSocketFrame9m_payload')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_length.GET
  def _getM_length(self) -> int:
    """
    Reads Qt's data member 'quint64 QWebSocketFrame::m_length'.
    """
    #  reads the data member quint64 QWebSocketFrame::m_length
    return self.uglySide.call('ritual_get_15QWebSocketFrame8m_length')

  @m_mask.GET
  def _getM_mask(self) -> int:
    """
    Reads Qt's data member 'quint32 QWebSocketFrame::m_mask'.
    """
    #  reads the data member quint32 QWebSocketFrame::m_mask
    return self.uglySide.call('ritual_get_15QWebSocketFrame6m_mask')

  @m_closeCode.GET
  def _getM_closeCode(self) -> QWebSocketProtocol.CloseCode:
    """
    Reads Qt's data member 'QWebSocketProtocol::CloseCode
    QWebSocketFrame::m_closeCode'.
    """
    #  reads the data member QWebSocketProtocol::CloseCode
    #      QWebSocketFrame::m_closeCode
    return QWebSocketProtocol.CloseCode(self.uglySide.call(
        'ritual_get_15QWebSocketFrame11m_closeCode',
    ))

  @m_opCode.GET
  def _getM_opCode(self) -> QWebSocketProtocol.OpCode:
    """
    Reads Qt's data member 'QWebSocketProtocol::OpCode
    QWebSocketFrame::m_opCode'.
    """
    #  reads the data member QWebSocketProtocol::OpCode
    #      QWebSocketFrame::m_opCode
    return QWebSocketProtocol.OpCode(self.uglySide.call(
        'ritual_get_15QWebSocketFrame8m_opCode',
    ))

  @m_isFinalFrame.GET
  def _getM_isFinalFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketFrame::m_isFinalFrame'.
    """
    #  reads the data member bool QWebSocketFrame::m_isFinalFrame
    return self.uglySide.call('ritual_get_15QWebSocketFrame14m_isFinalFrame')

  @m_rsv1.GET
  def _getM_rsv1(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketFrame::m_rsv1'.
    """
    #  reads the data member bool QWebSocketFrame::m_rsv1
    return self.uglySide.call('ritual_get_15QWebSocketFrame6m_rsv1')

  @m_rsv2.GET
  def _getM_rsv2(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketFrame::m_rsv2'.
    """
    #  reads the data member bool QWebSocketFrame::m_rsv2
    return self.uglySide.call('ritual_get_15QWebSocketFrame6m_rsv2')

  @m_rsv3.GET
  def _getM_rsv3(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketFrame::m_rsv3'.
    """
    #  reads the data member bool QWebSocketFrame::m_rsv3
    return self.uglySide.call('ritual_get_15QWebSocketFrame6m_rsv3')

  @m_isValid.GET
  def _getM_isValid(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketFrame::m_isValid'.
    """
    #  reads the data member bool QWebSocketFrame::m_isValid
    return self.uglySide.call('ritual_get_15QWebSocketFrame9m_isValid')

  @m_maxAllowedFrameSize.GET
  def _getM_maxAllowedFrameSize(self) -> int:
    """
    Reads Qt's data member 'quint64 QWebSocketFrame::m_maxAllowedFrameSize'.
    """
    #  reads the data member quint64 QWebSocketFrame::m_maxAllowedFrameSize
    return self.uglySide.call(
        'ritual_get_15QWebSocketFrame21m_maxAllowedFrameSize',
    )

  def maxAllowedFrameSize(self) -> int:
    """
    Calls Qt's 'quint64 QWebSocketFrame::maxAllowedFrameSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#maxAllowedFrameSize
    """
    #  quint64 QWebSocketFrame::maxAllowedFrameSize() const
    return self.uglySide.call(
        'ritual_ZNK15QWebSocketFrame19maxAllowedFrameSizeEv',
    )

  def closeCode(self) -> QWebSocketProtocol.CloseCode:
    """
    Calls Qt's 'QWebSocketProtocol::CloseCode QWebSocketFrame::closeCode()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#closeCode

    Returns
    -------

    QWebSocketProtocol.CloseCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QWebSocketProtocol.CloseCode(number)' gives.
    """
    #  QWebSocketProtocol::CloseCode QWebSocketFrame::closeCode() const
    return QWebSocketProtocol.CloseCode(self.uglySide.call(
        'ritual_ZNK15QWebSocketFrame9closeCodeEv',
    ))

  def closeReason(self) -> str:
    """
    Calls Qt's 'QString QWebSocketFrame::closeReason() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#closeReason

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketFrame::closeReason() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame11closeReasonEv')

  def isFinalFrame(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::isFinalFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#isFinalFrame
    """
    #  bool QWebSocketFrame::isFinalFrame() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame12isFinalFrameEv')

  def isControlFrame(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::isControlFrame() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#isControlFrame
    """
    #  bool QWebSocketFrame::isControlFrame() const
    return self.uglySide.call(
        'ritual_ZNK15QWebSocketFrame14isControlFrameEv',
    )

  def isDataFrame(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::isDataFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#isDataFrame
    """
    #  bool QWebSocketFrame::isDataFrame() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame11isDataFrameEv')

  def isContinuationFrame(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::isContinuationFrame() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#isContinuationFrame
    """
    #  bool QWebSocketFrame::isContinuationFrame() const
    return self.uglySide.call(
        'ritual_ZNK15QWebSocketFrame19isContinuationFrameEv',
    )

  def hasMask(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::hasMask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#hasMask
    """
    #  bool QWebSocketFrame::hasMask() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame7hasMaskEv')

  def mask(self) -> int:
    """
    Calls Qt's 'quint32 QWebSocketFrame::mask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#mask
    """
    #  quint32 QWebSocketFrame::mask() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame4maskEv')

  def rsv1(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::rsv1() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#rsv1
    """
    #  bool QWebSocketFrame::rsv1() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame4rsv1Ev')

  def rsv2(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::rsv2() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#rsv2
    """
    #  bool QWebSocketFrame::rsv2() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame4rsv2Ev')

  def rsv3(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::rsv3() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#rsv3
    """
    #  bool QWebSocketFrame::rsv3() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame4rsv3Ev')

  def opCode(self) -> QWebSocketProtocol.OpCode:
    """
    Calls Qt's 'QWebSocketProtocol::OpCode QWebSocketFrame::opCode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#opCode

    Returns
    -------

    QWebSocketProtocol.OpCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QWebSocketProtocol.OpCode(number)' gives.
    """
    #  QWebSocketProtocol::OpCode QWebSocketFrame::opCode() const
    return QWebSocketProtocol.OpCode(self.uglySide.call(
        'ritual_ZNK15QWebSocketFrame6opCodeEv',
    ))

  def payload(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QWebSocketFrame::payload() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#payload

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWebSocketFrame::payload() const
    address = self.uglySide.call('ritual_ZNK15QWebSocketFrame7payloadEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#isValid
    """
    #  bool QWebSocketFrame::isValid() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame7isValidEv')

  def isDone(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::isDone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#isDone
    """
    #  bool QWebSocketFrame::isDone() const
    return self.uglySide.call('ritual_ZNK15QWebSocketFrame6isDoneEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_closeReason.SET
  def _setM_closeReason(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketFrame::m_closeReason'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_closeReason', value, str)
    #  writes the data member QString QWebSocketFrame::m_closeReason
    self.uglySide.call('ritual_set_15QWebSocketFrame13m_closeReason', value)

  @m_payload.SET
  def _setM_payload(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QWebSocketFrame::m_payload'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_payload', value, QByteArray)
    #  writes the data member QByteArray QWebSocketFrame::m_payload
    self.uglySide.call(
        'ritual_set_15QWebSocketFrame9m_payload', self._valueOf(value),
    )

  @m_length.SET
  def _setM_length(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QWebSocketFrame::m_length'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_length', value, int)
    #  writes the data member quint64 QWebSocketFrame::m_length
    self.uglySide.call('ritual_set_15QWebSocketFrame8m_length', value)

  @m_mask.SET
  def _setM_mask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QWebSocketFrame::m_mask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mask', value, int)
    #  writes the data member quint32 QWebSocketFrame::m_mask
    self.uglySide.call('ritual_set_15QWebSocketFrame6m_mask', value)

  @m_closeCode.SET
  def _setM_closeCode(self, value: QWebSocketProtocol.CloseCode) -> None:
    """
    Writes Qt's data member 'QWebSocketProtocol::CloseCode
    QWebSocketFrame::m_closeCode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWebSocketProtocol.CloseCode):
      raise TypeException('m_closeCode', value, QWebSocketProtocol.CloseCode)
    #  writes the data member QWebSocketProtocol::CloseCode
    #      QWebSocketFrame::m_closeCode
    self.uglySide.call(
        'ritual_set_15QWebSocketFrame11m_closeCode', value.value,
    )

  @m_opCode.SET
  def _setM_opCode(self, value: QWebSocketProtocol.OpCode) -> None:
    """
    Writes Qt's data member 'QWebSocketProtocol::OpCode
    QWebSocketFrame::m_opCode'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QWebSocketProtocol.OpCode):
      raise TypeException('m_opCode', value, QWebSocketProtocol.OpCode)
    #  writes the data member QWebSocketProtocol::OpCode
    #      QWebSocketFrame::m_opCode
    self.uglySide.call('ritual_set_15QWebSocketFrame8m_opCode', value.value)

  @m_isFinalFrame.SET
  def _setM_isFinalFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketFrame::m_isFinalFrame'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isFinalFrame', value, bool)
    #  writes the data member bool QWebSocketFrame::m_isFinalFrame
    self.uglySide.call('ritual_set_15QWebSocketFrame14m_isFinalFrame', value)

  @m_rsv1.SET
  def _setM_rsv1(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketFrame::m_rsv1'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rsv1', value, bool)
    #  writes the data member bool QWebSocketFrame::m_rsv1
    self.uglySide.call('ritual_set_15QWebSocketFrame6m_rsv1', value)

  @m_rsv2.SET
  def _setM_rsv2(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketFrame::m_rsv2'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rsv2', value, bool)
    #  writes the data member bool QWebSocketFrame::m_rsv2
    self.uglySide.call('ritual_set_15QWebSocketFrame6m_rsv2', value)

  @m_rsv3.SET
  def _setM_rsv3(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketFrame::m_rsv3'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rsv3', value, bool)
    #  writes the data member bool QWebSocketFrame::m_rsv3
    self.uglySide.call('ritual_set_15QWebSocketFrame6m_rsv3', value)

  @m_isValid.SET
  def _setM_isValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketFrame::m_isValid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isValid', value, bool)
    #  writes the data member bool QWebSocketFrame::m_isValid
    self.uglySide.call('ritual_set_15QWebSocketFrame9m_isValid', value)

  @m_maxAllowedFrameSize.SET
  def _setM_maxAllowedFrameSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QWebSocketFrame::m_maxAllowedFrameSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxAllowedFrameSize', value, int)
    #  writes the data member quint64 QWebSocketFrame::m_maxAllowedFrameSize
    self.uglySide.call(
        'ritual_set_15QWebSocketFrame21m_maxAllowedFrameSize', value,
    )

  @overload(int)
  def setMaxAllowedFrameSize(self, maxAllowedFrameSize: int) -> None:
    """
    Calls Qt's 'void QWebSocketFrame::setMaxAllowedFrameSize(quint64
    maxAllowedFrameSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#setMaxAllowedFrameSize

    Parameters
    ----------

    maxAllowedFrameSize : int
      Passed on as it is.
    """
    #  void QWebSocketFrame::setMaxAllowedFrameSize(quint64
    #      maxAllowedFrameSize)
    self.uglySide.call(
        'ritual_ZN15QWebSocketFrame22setMaxAllowedFrameSizeEy',
        maxAllowedFrameSize,
    )

  @overload(QWebSocketProtocol.CloseCode, str)
  def setError(
      self,
      code: QWebSocketProtocol.CloseCode,
      closeReason: str,
  ) -> None:
    """
    Calls Qt's 'void QWebSocketFrame::setError(QWebSocketProtocol::CloseCode
    code, const QString &closeReason)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#setError

    Parameters
    ----------

    code : QWebSocketProtocol.CloseCode
      Passed on as its number.

    closeReason : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketFrame::setError(QWebSocketProtocol::CloseCode code,
    #      const QString &closeReason)
    self.uglySide.call(
        'ritual_ZN15QWebSocketFrame8setErrorEN18QWebSocketProtocol9CloseCod'
        'eERK7QString',
        code.value, closeReason,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebSocketFrame:
    """
    Gives a new QWebSocketFrame made by Qt's copy constructor: a C++
    QWebSocketFrame of its own, which Python owns, holding what this one
    holds.
    """
    return QWebSocketFrame(self)

  def __deepcopy__(self, memo: dict) -> QWebSocketFrame:
    """As '__copy__': C++ copies a QWebSocketFrame whole."""
    return QWebSocketFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QWebSocketFrame::QWebSocketFrame()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#QWebSocketFrame
    """
    #  QWebSocketFrame::QWebSocketFrame()
    self._noteCreation(QWebSocketFrame, lambda: Rituals.callFrom(
        'QtWebSockets', 'ritual_ZN15QWebSocketFrameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWebSocketFrame) -> None:
    """
    Notes what was given, for Qt's 'QWebSocketFrame::QWebSocketFrame(const
    QWebSocketFrame &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#QWebSocketFrame

    Parameters
    ----------

    other : QWebSocketFrame
      Passed on as a value: Qt reads the C++ QWebSocketFrame, which stays
      Python's own.
    """
    #  QWebSocketFrame::QWebSocketFrame(const QWebSocketFrame &other)
    self._noteCreation(QWebSocketFrame, lambda: Rituals.callFrom(
        'QtWebSockets', 'ritual_ZN15QWebSocketFrameC1ERKS_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QWebSocketFrame::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#clear
    """
    #  void QWebSocketFrame::clear()
    self.uglySide.call('ritual_ZN15QWebSocketFrame5clearEv')

  @overload(QIODevice)
  @overload(NoneType)
  def readFrame(self, pIoDevice: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QWebSocketFrame::readFrame(QIODevice *pIoDevice)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#readFrame

    Parameters
    ----------

    pIoDevice : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebSocketFrame::readFrame(QIODevice *pIoDevice)
    self.uglySide.call(
        'ritual_ZN15QWebSocketFrame9readFrameEP9QIODevice',
        self._addressOf(pIoDevice),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def readFrameHeader(
      self,
      pIoDevice: Optional[QIODevice],
  ) -> ProcessingState:
    """
    Calls Qt's 'ProcessingState QWebSocketFrame::readFrameHeader(QIODevice
    *pIoDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#readFrameHeader

    Parameters
    ----------

    pIoDevice : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    ProcessingState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ProcessingState(number)'
      gives.
    """
    #  ProcessingState QWebSocketFrame::readFrameHeader(QIODevice *pIoDevice)
    return QWebSocketFrame.ProcessingState(self.uglySide.call(
        'ritual_ZN15QWebSocketFrame15readFrameHeaderEP9QIODevice',
        self._addressOf(pIoDevice),
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def readFramePayloadLength(
      self,
      pIoDevice: Optional[QIODevice],
  ) -> ProcessingState:
    """
    Calls Qt's 'ProcessingState
    QWebSocketFrame::readFramePayloadLength(QIODevice *pIoDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#readFramePayloadLength

    Parameters
    ----------

    pIoDevice : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    ProcessingState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ProcessingState(number)'
      gives.
    """
    #  ProcessingState QWebSocketFrame::readFramePayloadLength(QIODevice
    #      *pIoDevice)
    return QWebSocketFrame.ProcessingState(self.uglySide.call(
        'ritual_ZN15QWebSocketFrame22readFramePayloadLengthEP9QIODevice',
        self._addressOf(pIoDevice),
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def readFrameMask(self, pIoDevice: Optional[QIODevice]) -> ProcessingState:
    """
    Calls Qt's 'ProcessingState QWebSocketFrame::readFrameMask(QIODevice
    *pIoDevice)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#readFrameMask

    Parameters
    ----------

    pIoDevice : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    ProcessingState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ProcessingState(number)'
      gives.
    """
    #  ProcessingState QWebSocketFrame::readFrameMask(QIODevice *pIoDevice)
    return QWebSocketFrame.ProcessingState(self.uglySide.call(
        'ritual_ZN15QWebSocketFrame13readFrameMaskEP9QIODevice',
        self._addressOf(pIoDevice),
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def readFramePayload(
      self,
      pIoDevice: Optional[QIODevice],
  ) -> ProcessingState:
    """
    Calls Qt's 'ProcessingState QWebSocketFrame::readFramePayload(QIODevice
    *pIoDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketframe.html#readFramePayload

    Parameters
    ----------

    pIoDevice : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    ProcessingState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ProcessingState(number)'
      gives.
    """
    #  ProcessingState QWebSocketFrame::readFramePayload(QIODevice
    #      *pIoDevice)
    return QWebSocketFrame.ProcessingState(self.uglySide.call(
        'ritual_ZN15QWebSocketFrame16readFramePayloadEP9QIODevice',
        self._addressOf(pIoDevice),
    ))

  def checkValidity(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketFrame::checkValidity()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketframe.html#checkValidity
    """
    #  bool QWebSocketFrame::checkValidity()
    return self.uglySide.call('ritual_ZN15QWebSocketFrame13checkValidityEv')
