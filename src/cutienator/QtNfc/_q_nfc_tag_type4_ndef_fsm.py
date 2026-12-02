"""
QNfcTagType4NdefFsm binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/6.12.0/QtNfc/private/qnfctagtype4ndeffsm_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QNfcTagType4NdefFsm to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QList
from . import QNdefAccessFsm

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray
  from . import QNdefMessage, QResponseApdu
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QNdefMessage = WAIT['QNdefMessage']
  QResponseApdu = WAIT['QResponseApdu']


class QNfcTagType4NdefFsm(QNdefAccessFsm):
  """
  The cute side of Qt's QNfcTagType4NdefFsm: a plain Python object standing
  in front of one C++ QNfcTagType4NdefFsm.

  It is built on the cute 'QNdefAccessFsm', as Qt's QNfcTagType4NdefFsm is
  built on Qt's QNdefAccessFsm, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNfcTagType4NdefFsm that has a ritual and that
  Python can call so far, 8 names in all: 'provideResponse',
  'detectNdefSupport', 'readMessages', 'writeMessages',
  'handleSimpleResponse', 'handleReadFileLengthResponse',
  'handleReadFileResponse', 'handleWriteNdefFileResponse'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QNfcTagType4NdefFsm that Python can read are
  attributes, 10 in all: 'm_currentState', 'm_targetState', 'm_maxReadSize',
  'm_maxUpdateSize', 'm_ndefFileId', 'm_maxNdefSize', 'm_writable',
  'm_fileSize', 'm_fileOffset', 'm_ndefData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QByteArray QNfcTagType4NdefFsm::getCommand(Action &nextAction)':
    names 'QNdefAccessFsm::Action', which has no cute class yet.
  - Qt's 'QNdefMessage QNfcTagType4NdefFsm::getMessage(Action &nextAction)':
    names 'QNdefAccessFsm::Action', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QNfcTagType4NdefFsm.

  What to expect
  --------------

  - The C++ QNfcTagType4NdefFsm is created at the first use, not by
    'QNfcTagType4NdefFsm(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNfcTagType4NdefFsm.
  - Each name of Qt's QNfcTagType4NdefFsm that has no cute function yet,
    '__init__', 'handleReadCCResponse', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QNfcTagType4NdefFsm, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QNfcTagType4NdefFsm::State' of Qt, with the 16 names Qt gives
    in it.
    """

    SelectApplicationForProbe = Kee[int](0)
    SelectCCFile = Kee[int](1)
    ReadCCFile = Kee[int](2)
    NdefSupportDetected = Kee[int](3)
    NdefNotSupported = Kee[int](4)
    SelectApplicationForRead = Kee[int](5)
    SelectNdefFileForRead = Kee[int](6)
    ReadNdefMessageLength = Kee[int](7)
    ReadNdefMessage = Kee[int](8)
    NdefMessageRead = Kee[int](9)
    SelectApplicationForWrite = Kee[int](10)
    SelectNdefFileForWrite = Kee[int](11)
    ClearNdefLength = Kee[int](12)
    WriteNdefFile = Kee[int](13)
    WriteNdefLength = Kee[int](14)
    NdefMessageWritten = Kee[int](15)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNfcTagType4NdefFsm'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNfcTagType4NdefFsm, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_currentState = Field()
  m_targetState = Field()
  m_maxReadSize = Field()
  m_maxUpdateSize = Field()
  m_ndefFileId = Field()
  m_maxNdefSize = Field()
  m_writable = Field()
  m_fileSize = Field()
  m_fileOffset = Field()
  m_ndefData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentState.GET
  def _getM_currentState(self) -> State:
    """
    Reads Qt's data member 'QNfcTagType4NdefFsm::State
    QNfcTagType4NdefFsm::m_currentState'.
    """
    #  reads the data member State QNfcTagType4NdefFsm::m_currentState
    return QNfcTagType4NdefFsm.State(self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm14m_currentState',
    ))

  @m_targetState.GET
  def _getM_targetState(self) -> State:
    """
    Reads Qt's data member 'QNfcTagType4NdefFsm::State
    QNfcTagType4NdefFsm::m_targetState'.
    """
    #  reads the data member State QNfcTagType4NdefFsm::m_targetState
    return QNfcTagType4NdefFsm.State(self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm13m_targetState',
    ))

  @m_maxReadSize.GET
  def _getM_maxReadSize(self) -> int:
    """
    Reads Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_maxReadSize'.
    """
    #  reads the data member uint16_t QNfcTagType4NdefFsm::m_maxReadSize
    return self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm13m_maxReadSize',
    )

  @m_maxUpdateSize.GET
  def _getM_maxUpdateSize(self) -> int:
    """
    Reads Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_maxUpdateSize'.
    """
    #  reads the data member uint16_t QNfcTagType4NdefFsm::m_maxUpdateSize
    return self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm15m_maxUpdateSize',
    )

  @m_ndefFileId.GET
  def _getM_ndefFileId(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNfcTagType4NdefFsm::m_ndefFileId' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNfcTagType4NdefFsm. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QNfcTagType4NdefFsm::m_ndefFileId
    address = self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm12m_ndefFileId',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_maxNdefSize.GET
  def _getM_maxNdefSize(self) -> int:
    """
    Reads Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_maxNdefSize'.
    """
    #  reads the data member uint16_t QNfcTagType4NdefFsm::m_maxNdefSize
    return self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm13m_maxNdefSize',
    )

  @m_writable.GET
  def _getM_writable(self) -> bool:
    """
    Reads Qt's data member 'bool QNfcTagType4NdefFsm::m_writable'.
    """
    #  reads the data member bool QNfcTagType4NdefFsm::m_writable
    return self.uglySide.call('ritual_get_19QNfcTagType4NdefFsm10m_writable')

  @m_fileSize.GET
  def _getM_fileSize(self) -> int:
    """
    Reads Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_fileSize'.
    """
    #  reads the data member uint16_t QNfcTagType4NdefFsm::m_fileSize
    return self.uglySide.call('ritual_get_19QNfcTagType4NdefFsm10m_fileSize')

  @m_fileOffset.GET
  def _getM_fileOffset(self) -> int:
    """
    Reads Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_fileOffset'.
    """
    #  reads the data member uint16_t QNfcTagType4NdefFsm::m_fileOffset
    return self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm12m_fileOffset',
    )

  @m_ndefData.GET
  def _getM_ndefData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNfcTagType4NdefFsm::m_ndefData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNfcTagType4NdefFsm. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QNfcTagType4NdefFsm::m_ndefData
    address = self.uglySide.call(
        'ritual_get_19QNfcTagType4NdefFsm10m_ndefData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentState.SET
  def _setM_currentState(self, value: State) -> None:
    """
    Writes Qt's data member 'QNfcTagType4NdefFsm::State
    QNfcTagType4NdefFsm::m_currentState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QNfcTagType4NdefFsm.State):
      raise TypeException('m_currentState', value, QNfcTagType4NdefFsm.State)
    #  writes the data member State QNfcTagType4NdefFsm::m_currentState
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm14m_currentState', value.value,
    )

  @m_targetState.SET
  def _setM_targetState(self, value: State) -> None:
    """
    Writes Qt's data member 'QNfcTagType4NdefFsm::State
    QNfcTagType4NdefFsm::m_targetState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QNfcTagType4NdefFsm.State):
      raise TypeException('m_targetState', value, QNfcTagType4NdefFsm.State)
    #  writes the data member State QNfcTagType4NdefFsm::m_targetState
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm13m_targetState', value.value,
    )

  @m_maxReadSize.SET
  def _setM_maxReadSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_maxReadSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxReadSize', value, int)
    #  writes the data member uint16_t QNfcTagType4NdefFsm::m_maxReadSize
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm13m_maxReadSize', value,
    )

  @m_maxUpdateSize.SET
  def _setM_maxUpdateSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_maxUpdateSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxUpdateSize', value, int)
    #  writes the data member uint16_t QNfcTagType4NdefFsm::m_maxUpdateSize
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm15m_maxUpdateSize', value,
    )

  @m_ndefFileId.SET
  def _setM_ndefFileId(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNfcTagType4NdefFsm::m_ndefFileId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_ndefFileId', value, QByteArray)
    #  writes the data member QByteArray QNfcTagType4NdefFsm::m_ndefFileId
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm12m_ndefFileId',
        self._valueOf(value),
    )

  @m_maxNdefSize.SET
  def _setM_maxNdefSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_maxNdefSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxNdefSize', value, int)
    #  writes the data member uint16_t QNfcTagType4NdefFsm::m_maxNdefSize
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm13m_maxNdefSize', value,
    )

  @m_writable.SET
  def _setM_writable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNfcTagType4NdefFsm::m_writable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_writable', value, bool)
    #  writes the data member bool QNfcTagType4NdefFsm::m_writable
    self.uglySide.call('ritual_set_19QNfcTagType4NdefFsm10m_writable', value)

  @m_fileSize.SET
  def _setM_fileSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_fileSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fileSize', value, int)
    #  writes the data member uint16_t QNfcTagType4NdefFsm::m_fileSize
    self.uglySide.call('ritual_set_19QNfcTagType4NdefFsm10m_fileSize', value)

  @m_fileOffset.SET
  def _setM_fileOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint16_t QNfcTagType4NdefFsm::m_fileOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fileOffset', value, int)
    #  writes the data member uint16_t QNfcTagType4NdefFsm::m_fileOffset
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm12m_fileOffset', value,
    )

  @m_ndefData.SET
  def _setM_ndefData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNfcTagType4NdefFsm::m_ndefData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_ndefData', value, QByteArray)
    #  writes the data member QByteArray QNfcTagType4NdefFsm::m_ndefData
    self.uglySide.call(
        'ritual_set_19QNfcTagType4NdefFsm10m_ndefData', self._valueOf(value),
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
    Qt's 'QNfcTagType4NdefFsm::QNfcTagType4NdefFsm()': leans on
    'QNfcTagType4NdefFsm::handleReadCCResponse(QResponseApdu const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QNfcTagType4NdefFsm.__init__' has no cute function yet. Qt's "
        "'QNfcTagType4NdefFsm::QNfcTagType4NdefFsm()': leans on "
        "'QNfcTagType4NdefFsm::handleReadCCResponse(QResponseApdu const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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
  def provideResponse(self, response: QByteArray) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action QNfcTagType4NdefFsm::provideResponse(const QByteArray
    &response)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html#provideResponse

    Parameters
    ----------

    response : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::provideResponse(const QByteArray
    #      &response)
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN19QNfcTagType4NdefFsm15provideResponseERK10QByteArray',
        self._valueOf(response),
    ))

  def detectNdefSupport(self) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action QNfcTagType4NdefFsm::detectNdefSupport()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html#detectNdefSupport

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::detectNdefSupport()
    ritual = 'ritual_ZN19QNfcTagType4NdefFsm17detectNdefSupportEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QNfcTagType4NdefFsm17detectNdefSupportEv'
    return QNdefAccessFsm.Action(self.uglySide.call(ritual))

  def readMessages(self) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action QNfcTagType4NdefFsm::readMessages()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html#readMessages

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::readMessages()
    ritual = 'ritual_ZN19QNfcTagType4NdefFsm12readMessagesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QNfcTagType4NdefFsm12readMessagesEv'
    return QNdefAccessFsm.Action(self.uglySide.call(ritual))

  @overload(QList[QNdefMessage])
  def writeMessages(
      self,
      messages: QList[QNdefMessage],
  ) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action QNfcTagType4NdefFsm::writeMessages(const
    QList<QNdefMessage> &messages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html#writeMessages

    Parameters
    ----------

    messages : QList[QNdefMessage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::writeMessages(const QList<QNdefMessage>
    #      &messages)
    ritual = (
        'ritual_ZN19QNfcTagType4NdefFsm13writeMessagesERK5QListI12QNdefMess'
        'ageE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QNfcTagType4NdefFsm13writeMessagesERK5QListI12QNd'
          'efMessageE')
    return QNdefAccessFsm.Action(self.uglySide.call(
        ritual, self._valueOf(messages),
    ))

  @overload(QResponseApdu, State, State)
  @overload(QResponseApdu, State, State, QNdefAccessFsm.Action)
  def handleSimpleResponse(
      self,
      response: QResponseApdu,
      okState: State,
      failedState: State,
      okAction: QNdefAccessFsm.Action = QNdefAccessFsm.Action.SendCommand,
  ) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action QNfcTagType4NdefFsm::handleSimpleResponse(const
    QResponseApdu &response, State okState, State failedState, Action
    okAction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html#handleSimpleResponse

    Parameters
    ----------

    response : QResponseApdu
      Passed on as a value: Qt reads the C++ QResponseApdu, which stays
      Python's own.

    okState : State
      Passed on as its number.

    failedState : State
      Passed on as its number.

    okAction : QNdefAccessFsm.Action
      Passed on as its number. May be left out, as in Qt: it is then
      QNdefAccessFsm.Action.SendCommand.

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::handleSimpleResponse(const QResponseApdu
    #      &response, State okState, State failedState, Action okAction)
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN19QNfcTagType4NdefFsm20handleSimpleResponseERK13QResponse'
        'ApduNS_5StateES3_N14QNdefAccessFsm6ActionE',
        self._valueOf(response), okState.value, failedState.value,
        okAction.value,
    ))

  @overload(QResponseApdu)
  def handleReadFileLengthResponse(
      self,
      response: QResponseApdu,
  ) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action
    QNfcTagType4NdefFsm::handleReadFileLengthResponse(const QResponseApdu
    &response)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html

    Parameters
    ----------

    response : QResponseApdu
      Passed on as a value: Qt reads the C++ QResponseApdu, which stays
      Python's own.

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::handleReadFileLengthResponse(const
    #      QResponseApdu &response)
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN19QNfcTagType4NdefFsm28handleReadFileLengthResponseERK13Q'
        'ResponseApdu',
        self._valueOf(response),
    ))

  @overload(QResponseApdu)
  def handleReadFileResponse(
      self,
      response: QResponseApdu,
  ) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action QNfcTagType4NdefFsm::handleReadFileResponse(const
    QResponseApdu &response)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html#handleReadFileResponse

    Parameters
    ----------

    response : QResponseApdu
      Passed on as a value: Qt reads the C++ QResponseApdu, which stays
      Python's own.

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::handleReadFileResponse(const QResponseApdu
    #      &response)
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN19QNfcTagType4NdefFsm22handleReadFileResponseERK13QRespon'
        'seApdu',
        self._valueOf(response),
    ))

  @overload(QResponseApdu)
  def handleWriteNdefFileResponse(
      self,
      response: QResponseApdu,
  ) -> QNdefAccessFsm.Action:
    """
    Calls Qt's 'Action QNfcTagType4NdefFsm::handleWriteNdefFileResponse(const
    QResponseApdu &response)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnfctagtype4ndeffsm.html

    Parameters
    ----------

    response : QResponseApdu
      Passed on as a value: Qt reads the C++ QResponseApdu, which stays
      Python's own.

    Returns
    -------

    QNdefAccessFsm.Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNdefAccessFsm.Action(number)' gives.
    """
    #  Action QNfcTagType4NdefFsm::handleWriteNdefFileResponse(const
    #      QResponseApdu &response)
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN19QNfcTagType4NdefFsm27handleWriteNdefFileResponseERK13QR'
        'esponseApdu',
        self._valueOf(response),
    ))

  @staticmethod
  def handleReadCCResponse(*__, **_) -> Never:
    """
    Qt's 'Action QNfcTagType4NdefFsm::handleReadCCResponse(const
    QResponseApdu &response)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'QT_NFC_T4T'.
    """
    raise NotImplementedError(
        "'QNfcTagType4NdefFsm.handleReadCCResponse' has no cute function "
        "yet. Qt's 'Action QNfcTagType4NdefFsm::handleReadCCResponse(const "
        "QResponseApdu &response)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'QT_NFC_T4T'.")
