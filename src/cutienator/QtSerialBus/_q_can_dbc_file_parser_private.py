"""
QCanDbcFileParserPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qcandbcfileparser_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCanDbcFileParserPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QCanDbcFileParser

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QRegularExpressionMatch
  from . import QCanMessageDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRegularExpressionMatch = WAIT['QRegularExpressionMatch']


class QCanDbcFileParserPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanDbcFileParserPrivate: a plain Python object
  standing in front of one C++ QCanDbcFileParserPrivate.

  C++ hands a QCanDbcFileParserPrivate around as a copy, so every C++
  QCanDbcFileParserPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanDbcFileParserPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'reset', 'parseFile',
  'extractMessage', 'parseSignal', 'addCurrentMessage', 'getMessages'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanDbcFileParserPrivate that Python can read are attributes, 8 in all:
  'm_fileName', 'm_error', 'm_errorString', 'm_warnings', 'm_lineOffset',
  'm_isProcessingMessage', 'm_seenExtraData', 'm_currentMessage'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QCanDbcFileParserPrivate::addWarning(QString &&warning)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QCanDbcFileParserPrivate::~QCanDbcFileParserPrivate()': the
    destructor: Python removes its C++ QCanDbcFileParserPrivate by it, and
    has no other use for it.

  What has no ritual
  ------------------

  9 of the 19 functions Qt declares: 9 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QCanDbcFileParserPrivate is created at the first use, not by
    'QCanDbcFileParserPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanDbcFileParserPrivate back gives a copy the ritual
    made for Python, in a new cute QCanDbcFileParserPrivate.
  - Each name of Qt's QCanDbcFileParserPrivate that has no cute function yet,
    'addWarning', 'extractSignal', 'parseComment', 'parseData',
    'parseExtendedMux', 'parseMessage', 'parseSignalType',
    'parseValueDescriptions', 'postProcessSignalMultiplexing', 'processLine',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanDbcFileParserPrivate'

  #  Qt's '~QCanDbcFileParserPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCanDbcFileParserPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QCanDbcFileParserPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanDbcFileParserPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_fileName = Field()
  m_error = Field()
  m_errorString = Field()
  m_warnings = Field()
  m_lineOffset = Field()
  m_isProcessingMessage = Field()
  m_seenExtraData = Field()
  m_currentMessage = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileName.GET
  def _getM_fileName(self) -> str:
    """
    Reads Qt's data member 'QString QCanDbcFileParserPrivate::m_fileName'.
    """
    #  reads the data member QString QCanDbcFileParserPrivate::m_fileName
    return self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate10m_fileName',
    )

  @m_error.GET
  def _getM_error(self) -> QCanDbcFileParser.Error:
    """
    Reads Qt's data member 'QCanDbcFileParser::Error
    QCanDbcFileParserPrivate::m_error'.
    """
    #  reads the data member QCanDbcFileParser::Error
    #      QCanDbcFileParserPrivate::m_error
    return QCanDbcFileParser.Error(self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate7m_error',
    ))

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString QCanDbcFileParserPrivate::m_errorString'.
    """
    #  reads the data member QString QCanDbcFileParserPrivate::m_errorString
    return self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate13m_errorString',
    )

  @m_warnings.GET
  def _getM_warnings(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QCanDbcFileParserPrivate::m_warnings'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCanDbcFileParserPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QCanDbcFileParserPrivate::m_warnings
    address = self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate10m_warnings',
    )
    return QStringList._cuteInside(address, self)

  @m_lineOffset.GET
  def _getM_lineOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QCanDbcFileParserPrivate::m_lineOffset'.
    """
    #  reads the data member qsizetype QCanDbcFileParserPrivate::m_lineOffset
    return self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate12m_lineOffset',
    )

  @m_isProcessingMessage.GET
  def _getM_isProcessingMessage(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCanDbcFileParserPrivate::m_isProcessingMessage'.
    """
    #  reads the data member bool
    #      QCanDbcFileParserPrivate::m_isProcessingMessage
    return self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate21m_isProcessingMessage',
    )

  @m_seenExtraData.GET
  def _getM_seenExtraData(self) -> bool:
    """
    Reads Qt's data member 'bool QCanDbcFileParserPrivate::m_seenExtraData'.
    """
    #  reads the data member bool QCanDbcFileParserPrivate::m_seenExtraData
    return self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate15m_seenExtraData',
    )

  @m_currentMessage.GET
  def _getM_currentMessage(self) -> QCanMessageDescription:
    """
    Reads Qt's data member 'QCanMessageDescription
    QCanDbcFileParserPrivate::m_currentMessage' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCanDbcFileParserPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCanMessageDescription
    #      QCanDbcFileParserPrivate::m_currentMessage
    address = self.uglySide.call(
        'ritual_get_24QCanDbcFileParserPrivate16m_currentMessage',
    )
    from . import QCanMessageDescription
    return QCanMessageDescription._cuteInside(address, self)

  def getMessages(self) -> QList[QCanMessageDescription]:
    """
    Calls Qt's 'QList<QCanMessageDescription>
    QCanDbcFileParserPrivate::getMessages() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html#getMessages

    Returns
    -------

    QList[QCanMessageDescription]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCanMessageDescription> QCanDbcFileParserPrivate::getMessages()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QCanDbcFileParserPrivate11getMessagesEv',
    )
    from . import QCanMessageDescription
    return QList[QCanMessageDescription]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileName.SET
  def _setM_fileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanDbcFileParserPrivate::m_fileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fileName', value, str)
    #  writes the data member QString QCanDbcFileParserPrivate::m_fileName
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate10m_fileName', value,
    )

  @m_error.SET
  def _setM_error(self, value: QCanDbcFileParser.Error) -> None:
    """
    Writes Qt's data member 'QCanDbcFileParser::Error
    QCanDbcFileParserPrivate::m_error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCanDbcFileParser.Error):
      raise TypeException('m_error', value, QCanDbcFileParser.Error)
    #  writes the data member QCanDbcFileParser::Error
    #      QCanDbcFileParserPrivate::m_error
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate7m_error', value.value,
    )

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QCanDbcFileParserPrivate::m_errorString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString QCanDbcFileParserPrivate::m_errorString
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate13m_errorString', value,
    )

  @m_warnings.SET
  def _setM_warnings(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QCanDbcFileParserPrivate::m_warnings'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_warnings', value, QStringList)
    #  writes the data member QStringList
    #      QCanDbcFileParserPrivate::m_warnings
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate10m_warnings',
        self._valueOf(value),
    )

  @m_lineOffset.SET
  def _setM_lineOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QCanDbcFileParserPrivate::m_lineOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lineOffset', value, int)
    #  writes the data member qsizetype
    #      QCanDbcFileParserPrivate::m_lineOffset
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate12m_lineOffset', value,
    )

  @m_isProcessingMessage.SET
  def _setM_isProcessingMessage(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCanDbcFileParserPrivate::m_isProcessingMessage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isProcessingMessage', value, bool)
    #  writes the data member bool
    #      QCanDbcFileParserPrivate::m_isProcessingMessage
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate21m_isProcessingMessage',
        value,
    )

  @m_seenExtraData.SET
  def _setM_seenExtraData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCanDbcFileParserPrivate::m_seenExtraData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_seenExtraData', value, bool)
    #  writes the data member bool QCanDbcFileParserPrivate::m_seenExtraData
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate15m_seenExtraData', value,
    )

  @m_currentMessage.SET
  def _setM_currentMessage(self, value: QCanMessageDescription) -> None:
    """
    Writes Qt's data member 'QCanMessageDescription
    QCanDbcFileParserPrivate::m_currentMessage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCanMessageDescription
    if not isinstance(value, QCanMessageDescription):
      raise TypeException('m_currentMessage', value, QCanMessageDescription)
    #  writes the data member QCanMessageDescription
    #      QCanDbcFileParserPrivate::m_currentMessage
    self.uglySide.call(
        'ritual_set_24QCanDbcFileParserPrivate16m_currentMessage',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanDbcFileParserPrivate:
    """
    Gives a new QCanDbcFileParserPrivate made by Qt's copy constructor: a C++
    QCanDbcFileParserPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QCanDbcFileParserPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanDbcFileParserPrivate:
    """As '__copy__': C++ copies a QCanDbcFileParserPrivate whole."""
    return QCanDbcFileParserPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanDbcFileParserPrivate::QCanDbcFileParserPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html
    """
    #  QCanDbcFileParserPrivate::QCanDbcFileParserPrivate()
    self._noteCreation(QCanDbcFileParserPrivate, lambda: Rituals.call(
        'ritual_ZN24QCanDbcFileParserPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCanDbcFileParserPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanDbcFileParserPrivate::QCanDbcFileParserPrivate(const
    QCanDbcFileParserPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html

    Parameters
    ----------

    other : QCanDbcFileParserPrivate
      Passed on as a value: Qt reads the C++ QCanDbcFileParserPrivate, which
      stays Python's own.
    """
    #  QCanDbcFileParserPrivate::QCanDbcFileParserPrivate(const
    #      QCanDbcFileParserPrivate &other)
    self._noteCreation(QCanDbcFileParserPrivate, lambda: Rituals.call(
        'ritual_ZN24QCanDbcFileParserPrivateC1ERKS_', self._valueOf(other),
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QCanDbcFileParserPrivate::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html#reset
    """
    #  void QCanDbcFileParserPrivate::reset()
    self.uglySide.call('ritual_ZN24QCanDbcFileParserPrivate5resetEv')

  @overload(str)
  def parseFile(self, fileName: str) -> bool:
    """
    Calls Qt's 'bool QCanDbcFileParserPrivate::parseFile(const QString
    &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html#parseFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QCanDbcFileParserPrivate::parseFile(const QString &fileName)
    return self.uglySide.call(
        'ritual_ZN24QCanDbcFileParserPrivate9parseFileERK7QString', fileName,
    )

  @overload(QRegularExpressionMatch)
  def extractMessage(
      self,
      match: QRegularExpressionMatch,
  ) -> QCanMessageDescription:
    """
    Calls Qt's 'QCanMessageDescription
    QCanDbcFileParserPrivate::extractMessage(const QRegularExpressionMatch
    &match)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html#extractMessage

    Parameters
    ----------

    match : QRegularExpressionMatch
      Passed on as a value: Qt reads the C++ QRegularExpressionMatch, which
      stays Python's own.

    Returns
    -------

    QCanMessageDescription
      A new cute QCanMessageDescription around the copy Qt gave back. Python
      owns it.
    """
    #  QCanMessageDescription QCanDbcFileParserPrivate::extractMessage(const
    #      QRegularExpressionMatch &match)
    address = self.uglySide.call(
        'ritual_ZN24QCanDbcFileParserPrivate14extractMessageERK23QRegularEx'
        'pressionMatch',
        self._valueOf(match),
    )
    from . import QCanMessageDescription
    return QCanMessageDescription._cuteOwning(address)

  @overload(str)
  def parseSignal(self, data: str) -> bool:
    """
    Calls Qt's 'bool QCanDbcFileParserPrivate::parseSignal(const QStringView
    data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html#parseSignal

    Parameters
    ----------

    data : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QCanDbcFileParserPrivate::parseSignal(const QStringView data)
    return self.uglySide.call(
        'ritual_ZN24QCanDbcFileParserPrivate11parseSignalE11QStringView',
        data,
    )

  def addCurrentMessage(self) -> None:
    """
    Calls Qt's 'void QCanDbcFileParserPrivate::addCurrentMessage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandbcfileparserprivate.html#addCurrentMessage
    """
    #  void QCanDbcFileParserPrivate::addCurrentMessage()
    self.uglySide.call(
        'ritual_ZN24QCanDbcFileParserPrivate17addCurrentMessageEv',
    )

  @staticmethod
  def addWarning(*__, **_) -> Never:
    """
    Qt's 'void QCanDbcFileParserPrivate::addWarning(QString &&warning)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.addWarning' has no cute function yet. "
        "Qt's 'void QCanDbcFileParserPrivate::addWarning(QString "
        "&&warning)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def extractSignal(*__, **_) -> Never:
    """
    Qt's 'QCanSignalDescription QCanDbcFileParserPrivate::extractSignal(const
    QRegularExpressionMatch &match)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'kQtDummySignal'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.extractSignal' has no cute function yet. "
        "Qt's 'QCanSignalDescription "
        "QCanDbcFileParserPrivate::extractSignal(const "
        "QRegularExpressionMatch &match)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'kQtDummySignal'.")

  @staticmethod
  def parseComment(*__, **_) -> Never:
    """
    Qt's 'void QCanDbcFileParserPrivate::parseComment(const QStringView
    data)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'kMessageDef'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.parseComment' has no cute function yet. "
        "Qt's 'void QCanDbcFileParserPrivate::parseComment(const "
        "QStringView data)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'kMessageDef'.")

  @staticmethod
  def parseData(*__, **_) -> Never:
    """
    Qt's 'bool QCanDbcFileParserPrivate::parseData(QStringView data)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'readUntilNewline'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.parseData' has no cute function yet. "
        "Qt's 'bool QCanDbcFileParserPrivate::parseData(QStringView data)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'readUntilNewline'.")

  @staticmethod
  def parseExtendedMux(*__, **_) -> Never:
    """
    Qt's 'void QCanDbcFileParserPrivate::parseExtendedMux(const QStringView
    data)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'kQtDummySignal'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.parseExtendedMux' has no cute function "
        "yet. Qt's 'void QCanDbcFileParserPrivate::parseExtendedMux(const "
        "QStringView data)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'kQtDummySignal'.")

  @staticmethod
  def parseMessage(*__, **_) -> Never:
    """
    Qt's 'bool QCanDbcFileParserPrivate::parseMessage(const QStringView
    data)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'kMessageDef'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.parseMessage' has no cute function yet. "
        "Qt's 'bool QCanDbcFileParserPrivate::parseMessage(const "
        "QStringView data)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'kMessageDef'.")

  @staticmethod
  def parseSignalType(*__, **_) -> Never:
    """
    Qt's 'void QCanDbcFileParserPrivate::parseSignalType(const QStringView
    data)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'kMaybeSpaceRegExp'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.parseSignalType' has no cute function "
        "yet. Qt's 'void QCanDbcFileParserPrivate::parseSignalType(const "
        "QStringView data)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'kMaybeSpaceRegExp'.")

  @staticmethod
  def parseValueDescriptions(*__, **_) -> Never:
    """
    Qt's 'void QCanDbcFileParserPrivate::parseValueDescriptions(const
    QStringView data)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'kDbcIdentRegExp'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.parseValueDescriptions' has no cute "
        "function yet. Qt's 'void "
        "QCanDbcFileParserPrivate::parseValueDescriptions(const QStringView "
        "data)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'kDbcIdentRegExp'.")

  @staticmethod
  def postProcessSignalMultiplexing(*__, **_) -> Never:
    """
    Qt's 'void QCanDbcFileParserPrivate::postProcessSignalMultiplexing()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'kQtDummySignal'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.postProcessSignalMultiplexing' has no "
        "cute function yet. Qt's 'void "
        "QCanDbcFileParserPrivate::postProcessSignalMultiplexing()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'kQtDummySignal'.")

  @staticmethod
  def processLine(*__, **_) -> Never:
    """
    Qt's 'bool QCanDbcFileParserPrivate::processLine(const QStringView
    line)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'kMessageDef'.
    """
    raise NotImplementedError(
        "'QCanDbcFileParserPrivate.processLine' has no cute function yet. "
        "Qt's 'bool QCanDbcFileParserPrivate::processLine(const QStringView "
        "line)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'kMessageDef'.")
