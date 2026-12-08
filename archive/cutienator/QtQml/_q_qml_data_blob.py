"""
QQmlDataBlob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldatablob_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlDataBlob to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlJS, QQmlPrivate
from ..QtNetwork import QNetworkReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QDateTime, QString, QUrl
  from . import QQmlError, QQmlTypeLoader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlError = WAIT['QQmlError']
  QQmlTypeLoader = WAIT['QQmlTypeLoader']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDataBlob(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDataBlob: a plain Python object standing in front
  of one C++ QQmlDataBlob.

  What exists
  -----------

  Every function of Qt's QQmlDataBlob that has a ritual and that Python can
  call so far, 32 names in all: 'startLoading', 'typeLoader',
  'resetTypeLoader', 'type', 'status', 'isNull', 'isLoading', 'isWaiting',
  'isComplete', 'isError', 'isCompleteOrError', 'isAsync', 'progress', 'url',
  'urlString', 'finalUrl', 'finalUrlString', 'errors', 'setError',
  'dataReceived', 'initializeFromCachedUnit', 'done', 'networkError',
  'allDependenciesDone', 'downloadProgressChanged', 'completed', 'tryDone',
  'cancelAllWaitingFor', 'notifyAllWaitingOnMe', 'setStatus', 'setIsAsync',
  'setProgress'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQmlDataBlob that Python can read are attributes, 12
  in all: 'm_typeLoader', 'm_data', 'm_errors', 'm_type', 'm_url',
  'm_finalUrl', 'm_urlString', 'm_finalUrlString', 'm_waitingOnMe',
  'm_redirectCount', 'm_inCallback', 'm_isDone'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlDataBlob::~QQmlDataBlob()': the destructor: Python never
    removes a C++ QQmlDataBlob.
  - Qt's 'void QQmlDataBlob::addDependency(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'void QQmlDataBlob::dependencyError(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'void QQmlDataBlob::dependencyComplete(const QQmlDataBlob::Ptr
    &a0)': names 'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'void QQmlDataBlob::notifyComplete(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.

  What has no ritual
  ------------------

  4 of the 45 functions Qt declares: 4 a template.

  What to expect
  --------------

  - The C++ QQmlDataBlob is created at the first use, not by
    'QQmlDataBlob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlDataBlob.
  - Each name of Qt's QQmlDataBlob that has no cute function yet,
    'addDependency', 'assertEngineThread', 'assertEngineThreadIfRunning',
    'assertTypeLoaderThread', 'assertTypeLoaderThreadIfRunning',
    'dependencyComplete', 'dependencyError', 'notifyComplete', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlDataBlob, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'QQmlDataBlob::Status' of Qt, with the 6 names Qt gives in it.
    """

    Null = Kee[int](0)
    Loading = Kee[int](1)
    WaitingForDependencies = Kee[int](2)
    ResolvingDependencies = Kee[int](3)
    Complete = Kee[int](4)
    Error = Kee[int](5)

  class Type(CuteNum):
    """
    The enum 'QQmlDataBlob::Type' of Qt, with the 3 names Qt gives in it.
    """

    QmlFile = Kee[int](0)
    JavaScriptFile = Kee[int](1)
    QmldirFile = Kee[int](2)

  #  The classes Qt writes inside QQmlDataBlob, each a class in here as in
  #  C++.

  class SourceCodeData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDataBlob::SourceCodeData: a plain Python object
    standing in front of one C++ QQmlDataBlob::SourceCodeData.

    C++ hands a QQmlDataBlob::SourceCodeData around as a copy, so every C++
    QQmlDataBlob::SourceCodeData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQmlDataBlob::SourceCodeData that has a ritual and
    that Python can call so far, 6 names in all: 'readAll',
    'sourceTimeStamp', 'checksum', 'exists', 'isCacheable', 'isValid'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlDataBlob::SourceCodeData that Python can read are attributes, 5 in
    all: 'inlineSourceCode', 'fileInfo', 'hasInlineSourceCode',
    'hasStaticData', 'fileExists'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDataBlob::SourceCodeData::~SourceCodeData()': the destructor:
      Python removes its C++ QQmlDataBlob::SourceCodeData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlDataBlob::SourceCodeData is created at the first use, not
      by 'QQmlDataBlob::SourceCodeData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlDataBlob::SourceCodeData back gives a copy the
      ritual made for Python, in a new cute QQmlDataBlob::SourceCodeData.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QString = WAIT['QString']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDataBlob::SourceCodeData'

    #  Qt's '~QQmlDataBlob::SourceCodeData()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlDataBlob::SourceCodeData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QQmlDataBlob14SourceCodeDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDataBlob::SourceCodeData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    inlineSourceCode = Field()
    fileInfo = Field()
    hasInlineSourceCode = Field()
    hasStaticData = Field()
    fileExists = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @inlineSourceCode.GET
    def _getInlineSourceCode(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlDataBlob::SourceCodeData::inlineSourceCode'.
      """
      #  reads the data member QString
      #      QQmlDataBlob::SourceCodeData::inlineSourceCode
      return self.uglySide.call(
          'ritual_get_12QQmlDataBlob14SourceCodeData16inlineSourceCode',
      )

    @fileInfo.GET
    def _getFileInfo(self) -> QFileInfo:
      """
      Reads Qt's data member 'QFileInfo
      QQmlDataBlob::SourceCodeData::fileInfo' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlDataBlob::SourceCodeData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QFileInfo
      #      QQmlDataBlob::SourceCodeData::fileInfo
      address = self.uglySide.call(
          'ritual_get_12QQmlDataBlob14SourceCodeData8fileInfo',
      )
      from ..QtCore import QFileInfo
      return QFileInfo._cuteInside(address, self)

    @hasInlineSourceCode.GET
    def _getHasInlineSourceCode(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlDataBlob::SourceCodeData::hasInlineSourceCode'.
      """
      #  reads the data member bool
      #      QQmlDataBlob::SourceCodeData::hasInlineSourceCode
      return self.uglySide.call(
          'ritual_get_12QQmlDataBlob14SourceCodeData19hasInlineSourceCode',
      )

    @hasStaticData.GET
    def _getHasStaticData(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlDataBlob::SourceCodeData::hasStaticData'.
      """
      #  reads the data member bool
      #      QQmlDataBlob::SourceCodeData::hasStaticData
      return self.uglySide.call(
          'ritual_get_12QQmlDataBlob14SourceCodeData13hasStaticData',
      )

    @fileExists.GET
    def _getFileExists(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlDataBlob::SourceCodeData::fileExists'.
      """
      #  reads the data member bool QQmlDataBlob::SourceCodeData::fileExists
      return self.uglySide.call(
          'ritual_get_12QQmlDataBlob14SourceCodeData10fileExists',
      )

    @overload(QString)
    @overload(NoneType)
    def readAll(self, error: Optional[QString]) -> str:
      """
      Calls Qt's 'QString QQmlDataBlob::SourceCodeData::readAll(QString
      *error) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#readAll

      Parameters
      ----------

      error : Optional[QString]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QQmlDataBlob::SourceCodeData::readAll(QString *error) const
      return self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob14SourceCodeData7readAllEP7QString',
          self._addressOf(error),
      )

    def sourceTimeStamp(self) -> QDateTime:
      """
      Calls Qt's 'QDateTime QQmlDataBlob::SourceCodeData::sourceTimeStamp()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#sourceTimeStamp

      Returns
      -------

      QDateTime
        A new cute QDateTime around the copy Qt gave back. Python owns it.
      """
      #  QDateTime QQmlDataBlob::SourceCodeData::sourceTimeStamp() const
      address = self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob14SourceCodeData15sourceTimeStampEv',
      )
      from ..QtCore import QDateTime
      return QDateTime._cuteOwning(address)

    def checksum(self) -> QByteArray:
      """
      Calls Qt's 'QByteArray QQmlDataBlob::SourceCodeData::checksum() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#checksum

      Returns
      -------

      QByteArray
        A new cute QByteArray around the copy Qt gave back. Python owns it.
      """
      #  QByteArray QQmlDataBlob::SourceCodeData::checksum() const
      address = self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob14SourceCodeData8checksumEv',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteOwning(address)

    def exists(self) -> bool:
      """
      Calls Qt's 'bool QQmlDataBlob::SourceCodeData::exists() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#exists
      """
      #  bool QQmlDataBlob::SourceCodeData::exists() const
      return self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob14SourceCodeData6existsEv',
      )

    def isCacheable(self) -> bool:
      """
      Calls Qt's 'bool QQmlDataBlob::SourceCodeData::isCacheable() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#isCacheable
      """
      #  bool QQmlDataBlob::SourceCodeData::isCacheable() const
      return self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob14SourceCodeData11isCacheableEv',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QQmlDataBlob::SourceCodeData::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#isValid
      """
      #  bool QQmlDataBlob::SourceCodeData::isValid() const
      return self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob14SourceCodeData7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @inlineSourceCode.SET
    def _setInlineSourceCode(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlDataBlob::SourceCodeData::inlineSourceCode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('inlineSourceCode', value, str)
      #  writes the data member QString
      #      QQmlDataBlob::SourceCodeData::inlineSourceCode
      self.uglySide.call(
          'ritual_set_12QQmlDataBlob14SourceCodeData16inlineSourceCode',
          value,
      )

    @fileInfo.SET
    def _setFileInfo(self, value: QFileInfo) -> None:
      """
      Writes Qt's data member 'QFileInfo
      QQmlDataBlob::SourceCodeData::fileInfo'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QFileInfo
      if not isinstance(value, QFileInfo):
        raise TypeException('fileInfo', value, QFileInfo)
      #  writes the data member QFileInfo
      #      QQmlDataBlob::SourceCodeData::fileInfo
      self.uglySide.call(
          'ritual_set_12QQmlDataBlob14SourceCodeData8fileInfo',
          self._valueOf(value),
      )

    @hasInlineSourceCode.SET
    def _setHasInlineSourceCode(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlDataBlob::SourceCodeData::hasInlineSourceCode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasInlineSourceCode', value, bool)
      #  writes the data member bool
      #      QQmlDataBlob::SourceCodeData::hasInlineSourceCode
      self.uglySide.call(
          'ritual_set_12QQmlDataBlob14SourceCodeData19hasInlineSourceCode',
          value,
      )

    @hasStaticData.SET
    def _setHasStaticData(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlDataBlob::SourceCodeData::hasStaticData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasStaticData', value, bool)
      #  writes the data member bool
      #      QQmlDataBlob::SourceCodeData::hasStaticData
      self.uglySide.call(
          'ritual_set_12QQmlDataBlob14SourceCodeData13hasStaticData', value,
      )

    @fileExists.SET
    def _setFileExists(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlDataBlob::SourceCodeData::fileExists'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('fileExists', value, bool)
      #  writes the data member bool QQmlDataBlob::SourceCodeData::fileExists
      self.uglySide.call(
          'ritual_set_12QQmlDataBlob14SourceCodeData10fileExists', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SourceCodeData:
      """
      Gives a new QQmlDataBlob::SourceCodeData made by Qt's copy constructor:
      a C++ QQmlDataBlob::SourceCodeData of its own, which Python owns,
      holding what this one holds.
      """
      return QQmlDataBlob.SourceCodeData(self)

    def __deepcopy__(self, memo: dict) -> SourceCodeData:
      """As '__copy__': C++ copies a QQmlDataBlob::SourceCodeData whole."""
      return QQmlDataBlob.SourceCodeData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDataBlob::SourceCodeData::SourceCodeData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#SourceCodeData
      """
      #  QQmlDataBlob::SourceCodeData::SourceCodeData()
      self._noteCreation(
          QQmlDataBlob.SourceCodeData, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN12QQmlDataBlob14SourceCodeDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlDataBlob.SourceCodeData) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDataBlob::SourceCodeData::SourceCodeData(const
      QQmlDataBlob::SourceCodeData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-sourcecodedata.html#SourceCodeData

      Parameters
      ----------

      other : QQmlDataBlob.SourceCodeData
        Passed on as a value: Qt reads the C++ QQmlDataBlob::SourceCodeData,
        which stays Python's own.
      """
      #  QQmlDataBlob::SourceCodeData::SourceCodeData(const
      #      QQmlDataBlob::SourceCodeData &other)
      self._noteCreation(
          QQmlDataBlob.SourceCodeData, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN12QQmlDataBlob14SourceCodeDataC1ERKS0_',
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

  class ThreadData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDataBlob::ThreadData: a plain Python object
    standing in front of one C++ QQmlDataBlob::ThreadData.

    C++ hands a QQmlDataBlob::ThreadData around as a copy, so every C++
    QQmlDataBlob::ThreadData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQmlDataBlob::ThreadData that has a ritual and
    that Python can call so far, 4 names in all: 'isAsync', 'progress',
    'setIsAsync', 'setProgress'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QQmlDataBlob::ThreadData that Python
    can read are attributes, 1 in all: '_p'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDataBlob::Status QQmlDataBlob::ThreadData::status() const':
      gives the enum 'QQmlDataBlob::Status', whose class cannot be named
      here.
    - Qt's 'bool QQmlDataBlob::ThreadData::setStatus(QQmlDataBlob::Status
      status)': names the enum 'QQmlDataBlob::Status', whose class cannot be
      named here.
    - Qt's 'QQmlDataBlob::ThreadData::~ThreadData()': the destructor: Python
      removes its C++ QQmlDataBlob::ThreadData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlDataBlob::ThreadData is created at the first use, not by
      'QQmlDataBlob::ThreadData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlDataBlob::ThreadData back gives a copy the
      ritual made for Python, in a new cute QQmlDataBlob::ThreadData.
    - Each name of Qt's QQmlDataBlob::ThreadData that has no cute function
      yet, 'setStatus', 'status', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDataBlob::ThreadData'

    #  Qt's '~QQmlDataBlob::ThreadData()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlDataBlob::ThreadData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QQmlDataBlob10ThreadDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDataBlob::ThreadData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    _p = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_p.GET
    def _getP(self) -> QAtomicInt:
      """
      Reads Qt's data member 'QAtomicInt QQmlDataBlob::ThreadData::_p' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQmlDataBlob::ThreadData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QAtomicInt QQmlDataBlob::ThreadData::_p
      address = self.uglySide.call(
          'ritual_get_12QQmlDataBlob10ThreadData2_p',
      )
      from ..QtCore import QAtomicInt
      return QAtomicInt._cuteInside(address, self)

    def isAsync(self) -> bool:
      """
      Calls Qt's 'bool QQmlDataBlob::ThreadData::isAsync() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-threaddata.html#isAsync
      """
      #  bool QQmlDataBlob::ThreadData::isAsync() const
      return self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob10ThreadData7isAsyncEv',
      )

    def progress(self) -> float:
      """
      Calls Qt's 'qreal QQmlDataBlob::ThreadData::progress() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-threaddata.html#progress
      """
      #  qreal QQmlDataBlob::ThreadData::progress() const
      return self.uglySide.call(
          'ritual_ZNK12QQmlDataBlob10ThreadData8progressEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_p.SET
    def _setP(self, value: QAtomicInt) -> None:
      """
      Writes Qt's data member 'QAtomicInt QQmlDataBlob::ThreadData::_p'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QAtomicInt
      if not isinstance(value, QAtomicInt):
        raise TypeException('_p', value, QAtomicInt)
      #  writes the data member QAtomicInt QQmlDataBlob::ThreadData::_p
      self.uglySide.call(
          'ritual_set_12QQmlDataBlob10ThreadData2_p', self._valueOf(value),
      )

    @overload(bool)
    def setIsAsync(self, v: bool) -> bool:
      """
      Calls Qt's 'bool QQmlDataBlob::ThreadData::setIsAsync(bool v)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-threaddata.html#setIsAsync

      Parameters
      ----------

      v : bool
        Passed on as it is.
      """
      #  bool QQmlDataBlob::ThreadData::setIsAsync(bool v)
      return self.uglySide.call(
          'ritual_ZN12QQmlDataBlob10ThreadData10setIsAsyncEb', v,
      )

    @overload(float)
    def setProgress(self, progress: float) -> bool:
      """
      Calls Qt's 'bool QQmlDataBlob::ThreadData::setProgress(qreal
      progress)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-threaddata.html#setProgress

      Parameters
      ----------

      progress : float
        Passed on as it is.
      """
      #  bool QQmlDataBlob::ThreadData::setProgress(qreal progress)
      return self.uglySide.call(
          'ritual_ZN12QQmlDataBlob10ThreadData11setProgressEd', progress,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ThreadData:
      """
      Gives a new QQmlDataBlob::ThreadData made by Qt's copy constructor: a
      C++ QQmlDataBlob::ThreadData of its own, which Python owns, holding
      what this one holds.
      """
      return QQmlDataBlob.ThreadData(self)

    def __deepcopy__(self, memo: dict) -> ThreadData:
      """As '__copy__': C++ copies a QQmlDataBlob::ThreadData whole."""
      return QQmlDataBlob.ThreadData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDataBlob::ThreadData::ThreadData()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-threaddata.html#ThreadData
      """
      #  QQmlDataBlob::ThreadData::ThreadData()
      self._noteCreation(QQmlDataBlob.ThreadData, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN12QQmlDataBlob10ThreadDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlDataBlob.ThreadData) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDataBlob::ThreadData::ThreadData(const QQmlDataBlob::ThreadData
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldatablob-threaddata.html#ThreadData

      Parameters
      ----------

      other : QQmlDataBlob.ThreadData
        Passed on as a value: Qt reads the C++ QQmlDataBlob::ThreadData,
        which stays Python's own.
      """
      #  QQmlDataBlob::ThreadData::ThreadData(const QQmlDataBlob::ThreadData
      #      &other)
      self._noteCreation(QQmlDataBlob.ThreadData, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN12QQmlDataBlob10ThreadDataC1ERKS0_',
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

    @staticmethod
    def setStatus(*__, **_) -> Never:
      """
      Qt's 'bool QQmlDataBlob::ThreadData::setStatus(QQmlDataBlob::Status
      status)': names the enum 'QQmlDataBlob::Status', whose class cannot be
      named here.
      """
      raise NotImplementedError(
          "'QQmlDataBlob.ThreadData.setStatus' has no cute function yet. "
          "Qt's 'bool "
          "QQmlDataBlob::ThreadData::setStatus(QQmlDataBlob::Status "
          "status)': names the enum 'QQmlDataBlob::Status', whose class "
          "cannot be named here.")

    @staticmethod
    def status(*__, **_) -> Never:
      """
      Qt's 'QQmlDataBlob::Status QQmlDataBlob::ThreadData::status() const':
      gives the enum 'QQmlDataBlob::Status', whose class cannot be named
      here.
      """
      raise NotImplementedError(
          "'QQmlDataBlob.ThreadData.status' has no cute function yet. Qt's "
          "'QQmlDataBlob::Status QQmlDataBlob::ThreadData::status() const': "
          "gives the enum 'QQmlDataBlob::Status', whose class cannot be "
          "named here.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDataBlob'

  #  A C++ QQmlDataBlob Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlDataBlob'

  #  The functions Qt calls itself that QQmlDataBlob is the first to declare
  #  and that cannot be handed to Python yet, each as Qt declares it. A class
  #  of a program that writes one of them anew is refused, since Qt would
  #  never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'dependencyError': (
          'void QQmlDataBlob::dependencyError(const QQmlDataBlob::Ptr &)',
      ),
      'dependencyComplete': (
          'void QQmlDataBlob::dependencyComplete(const QQmlDataBlob::Ptr &)',
      ),
  }

  #  The functions Qt calls itself that QQmlDataBlob is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'dataReceived': (
          ('_ZN12QQmlDataBlob12dataReceivedERKNS_14SourceCodeDataE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtQml:QQmlDataBlob.SourceCodeData'),
           )),
      ),
      'initializeFromCachedUnit': (
          ('_ZN12QQmlDataBlob24initializeFromCachedUnitEPKN11QQmlPrivate13C'
           'achedQmlUnitE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlPrivate.CachedQmlUnit'),
           )),
      ),
      'done': (
          ('_ZN12QQmlDataBlob4doneEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'networkError': (
          ('_ZN12QQmlDataBlob12networkErrorEN13QNetworkReply12NetworkErrorE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtNetwork:QNetworkReply.NetworkError'),
           )),
      ),
      'allDependenciesDone': (
          ('_ZN12QQmlDataBlob19allDependenciesDoneEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'downloadProgressChanged': (
          ('_ZN12QQmlDataBlob23downloadProgressChangedEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'completed': (
          ('_ZN12QQmlDataBlob9completedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDataBlob, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_typeLoader = Field()
  m_data = Field()
  m_errors = Field()
  m_type = Field()
  m_url = Field()
  m_finalUrl = Field()
  m_urlString = Field()
  m_finalUrlString = Field()
  m_waitingOnMe = Field()
  m_redirectCount = Field()
  m_inCallback = Field()
  m_isDone = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_typeLoader.GET
  def _getM_typeLoader(self) -> Optional[QQmlTypeLoader]:
    """
    Reads Qt's data member 'QQmlTypeLoader * QQmlDataBlob::m_typeLoader'.
    """
    #  reads the data member QQmlTypeLoader * QQmlDataBlob::m_typeLoader
    address = self.uglySide.call('ritual_get_12QQmlDataBlob12m_typeLoader')
    from . import QQmlTypeLoader
    return QQmlTypeLoader._cuteAt(address)

  @m_data.GET
  def _getM_data(self) -> ThreadData:
    """
    Reads Qt's data member 'QQmlDataBlob::ThreadData QQmlDataBlob::m_data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlDataBlob. It keeps this object alive while it
    is held.
    """
    #  reads the data member ThreadData QQmlDataBlob::m_data
    address = self.uglySide.call('ritual_get_12QQmlDataBlob6m_data')
    return QQmlDataBlob.ThreadData._cuteInside(address, self)

  @m_errors.GET
  def _getM_errors(self) -> QList[QQmlError]:
    """
    Reads Qt's data member 'QList<QQmlError> QQmlDataBlob::m_errors' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlDataBlob. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QQmlError> QQmlDataBlob::m_errors
    address = self.uglySide.call('ritual_get_12QQmlDataBlob8m_errors')
    from . import QQmlError
    return QList[QQmlError]._cuteInside(address, self)

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QQmlDataBlob::Type QQmlDataBlob::m_type'.
    """
    #  reads the data member Type QQmlDataBlob::m_type
    return QQmlDataBlob.Type(self.uglySide.call(
        'ritual_get_12QQmlDataBlob6m_type',
    ))

  @m_url.GET
  def _getM_url(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlDataBlob::m_url' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlDataBlob. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQmlDataBlob::m_url
    address = self.uglySide.call('ritual_get_12QQmlDataBlob5m_url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_finalUrl.GET
  def _getM_finalUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlDataBlob::m_finalUrl' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlDataBlob. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQmlDataBlob::m_finalUrl
    address = self.uglySide.call('ritual_get_12QQmlDataBlob10m_finalUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_urlString.GET
  def _getM_urlString(self) -> str:
    """
    Reads Qt's data member 'QString QQmlDataBlob::m_urlString'.
    """
    #  reads the data member QString QQmlDataBlob::m_urlString
    return self.uglySide.call('ritual_get_12QQmlDataBlob11m_urlString')

  @m_finalUrlString.GET
  def _getM_finalUrlString(self) -> str:
    """
    Reads Qt's data member 'QString QQmlDataBlob::m_finalUrlString'.
    """
    #  reads the data member QString QQmlDataBlob::m_finalUrlString
    return self.uglySide.call('ritual_get_12QQmlDataBlob16m_finalUrlString')

  @m_waitingOnMe.GET
  def _getM_waitingOnMe(self) -> QList[QQmlDataBlob]:
    """
    Reads Qt's data member 'QList<QQmlDataBlob *>
    QQmlDataBlob::m_waitingOnMe' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlDataBlob. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlDataBlob *>
    #      QQmlDataBlob::m_waitingOnMe
    address = self.uglySide.call('ritual_get_12QQmlDataBlob13m_waitingOnMe')
    return QList[QQmlDataBlob]._cuteInside(address, self)

  @m_redirectCount.GET
  def _getM_redirectCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlDataBlob::m_redirectCount'.
    """
    #  reads the data member int QQmlDataBlob::m_redirectCount
    return self.uglySide.call('ritual_get_12QQmlDataBlob15m_redirectCount')

  @m_inCallback.GET
  def _getM_inCallback(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDataBlob::m_inCallback'.
    """
    #  reads the data member bool QQmlDataBlob::m_inCallback
    return self.uglySide.call('ritual_get_12QQmlDataBlob12m_inCallback')

  @m_isDone.GET
  def _getM_isDone(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDataBlob::m_isDone'.
    """
    #  reads the data member bool QQmlDataBlob::m_isDone
    return self.uglySide.call('ritual_get_12QQmlDataBlob8m_isDone')

  def typeLoader(self) -> Optional[QQmlTypeLoader]:
    """
    Calls Qt's 'QQmlTypeLoader *QQmlDataBlob::typeLoader() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#typeLoader

    Returns
    -------

    Optional[QQmlTypeLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlTypeLoader *QQmlDataBlob::typeLoader() const
    address = self.uglySide.call('ritual_ZNK12QQmlDataBlob10typeLoaderEv')
    from . import QQmlTypeLoader
    return QQmlTypeLoader._cuteAt(address)

  def type(self) -> Type:
    """
    Calls Qt's 'Type QQmlDataBlob::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QQmlDataBlob::type() const
    return QQmlDataBlob.Type(self.uglySide.call(
        'ritual_ZNK12QQmlDataBlob4typeEv',
    ))

  def status(self) -> Status:
    """
    Calls Qt's 'Status QQmlDataBlob::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QQmlDataBlob::status() const
    return QQmlDataBlob.Status(self.uglySide.call(
        'ritual_ZNK12QQmlDataBlob6statusEv',
    ))

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#isNull
    """
    #  bool QQmlDataBlob::isNull() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob6isNullEv')

  def isLoading(self) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::isLoading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#isLoading
    """
    #  bool QQmlDataBlob::isLoading() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob9isLoadingEv')

  def isWaiting(self) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::isWaiting() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#isWaiting
    """
    #  bool QQmlDataBlob::isWaiting() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob9isWaitingEv')

  def isComplete(self) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::isComplete() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#isComplete
    """
    #  bool QQmlDataBlob::isComplete() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob10isCompleteEv')

  def isError(self) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::isError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#isError
    """
    #  bool QQmlDataBlob::isError() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob7isErrorEv')

  def isCompleteOrError(self) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::isCompleteOrError() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldatablob.html#isCompleteOrError
    """
    #  bool QQmlDataBlob::isCompleteOrError() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlDataBlob17isCompleteOrErrorEv',
    )

  def isAsync(self) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::isAsync() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#isAsync
    """
    #  bool QQmlDataBlob::isAsync() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob7isAsyncEv')

  def progress(self) -> float:
    """
    Calls Qt's 'qreal QQmlDataBlob::progress() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#progress
    """
    #  qreal QQmlDataBlob::progress() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob8progressEv')

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlDataBlob::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlDataBlob::url() const
    address = self.uglySide.call('ritual_ZNK12QQmlDataBlob3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def urlString(self) -> str:
    """
    Calls Qt's 'QString QQmlDataBlob::urlString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#urlString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlDataBlob::urlString() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob9urlStringEv')

  def finalUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlDataBlob::finalUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#finalUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlDataBlob::finalUrl() const
    address = self.uglySide.call('ritual_ZNK12QQmlDataBlob8finalUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def finalUrlString(self) -> str:
    """
    Calls Qt's 'QString QQmlDataBlob::finalUrlString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#finalUrlString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlDataBlob::finalUrlString() const
    return self.uglySide.call('ritual_ZNK12QQmlDataBlob14finalUrlStringEv')

  def errors(self) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlDataBlob::errors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#errors

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlDataBlob::errors() const
    address = self.uglySide.call('ritual_ZNK12QQmlDataBlob6errorsEv')
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_typeLoader.SET
  def _setM_typeLoader(self, value: QQmlTypeLoader) -> None:
    """
    Writes Qt's data member 'QQmlTypeLoader * QQmlDataBlob::m_typeLoader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlTypeLoader
    if not isinstance(value, (QQmlTypeLoader, NoneType)):
      raise TypeException('m_typeLoader', value, QQmlTypeLoader, NoneType)
    #  writes the data member QQmlTypeLoader * QQmlDataBlob::m_typeLoader
    self.uglySide.call(
        'ritual_set_12QQmlDataBlob12m_typeLoader', self._addressOf(value),
    )

  @m_data.SET
  def _setM_data(self, value: ThreadData) -> None:
    """
    Writes Qt's data member 'QQmlDataBlob::ThreadData QQmlDataBlob::m_data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDataBlob.ThreadData):
      raise TypeException('m_data', value, QQmlDataBlob.ThreadData)
    #  writes the data member ThreadData QQmlDataBlob::m_data
    self.uglySide.call(
        'ritual_set_12QQmlDataBlob6m_data', self._valueOf(value),
    )

  @m_errors.SET
  def _setM_errors(self, value: QList[QQmlError]) -> None:
    """
    Writes Qt's data member 'QList<QQmlError> QQmlDataBlob::m_errors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlError
    if isinstance(value, (list, tuple)):
      value = QList[QQmlError](value)
    if not isinstance(value, QList[QQmlError]):
      raise TypeException('m_errors', value, QList[QQmlError])
    #  writes the data member QList<QQmlError> QQmlDataBlob::m_errors
    self.uglySide.call(
        'ritual_set_12QQmlDataBlob8m_errors', self._valueOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQmlDataBlob::Type QQmlDataBlob::m_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDataBlob.Type):
      raise TypeException('m_type', value, QQmlDataBlob.Type)
    #  writes the data member Type QQmlDataBlob::m_type
    self.uglySide.call('ritual_set_12QQmlDataBlob6m_type', value.value)

  @m_url.SET
  def _setM_url(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlDataBlob::m_url'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_url', value, QUrl)
    #  writes the data member QUrl QQmlDataBlob::m_url
    self.uglySide.call(
        'ritual_set_12QQmlDataBlob5m_url', self._valueOf(value),
    )

  @m_finalUrl.SET
  def _setM_finalUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlDataBlob::m_finalUrl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_finalUrl', value, QUrl)
    #  writes the data member QUrl QQmlDataBlob::m_finalUrl
    self.uglySide.call(
        'ritual_set_12QQmlDataBlob10m_finalUrl', self._valueOf(value),
    )

  @m_urlString.SET
  def _setM_urlString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlDataBlob::m_urlString'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_urlString', value, str)
    #  writes the data member QString QQmlDataBlob::m_urlString
    self.uglySide.call('ritual_set_12QQmlDataBlob11m_urlString', value)

  @m_finalUrlString.SET
  def _setM_finalUrlString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlDataBlob::m_finalUrlString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_finalUrlString', value, str)
    #  writes the data member QString QQmlDataBlob::m_finalUrlString
    self.uglySide.call('ritual_set_12QQmlDataBlob16m_finalUrlString', value)

  @m_waitingOnMe.SET
  def _setM_waitingOnMe(self, value: QList[QQmlDataBlob]) -> None:
    """
    Writes Qt's data member 'QList<QQmlDataBlob *>
    QQmlDataBlob::m_waitingOnMe'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDataBlob](value)
    if not isinstance(value, QList[QQmlDataBlob]):
      raise TypeException('m_waitingOnMe', value, QList[QQmlDataBlob])
    #  writes the data member QList<QQmlDataBlob *>
    #      QQmlDataBlob::m_waitingOnMe
    self.uglySide.call(
        'ritual_set_12QQmlDataBlob13m_waitingOnMe', self._valueOf(value),
    )

  @m_redirectCount.SET
  def _setM_redirectCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDataBlob::m_redirectCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_redirectCount', value, int)
    #  writes the data member int QQmlDataBlob::m_redirectCount
    self.uglySide.call('ritual_set_12QQmlDataBlob15m_redirectCount', value)

  @m_inCallback.SET
  def _setM_inCallback(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDataBlob::m_inCallback'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inCallback', value, bool)
    #  writes the data member bool QQmlDataBlob::m_inCallback
    self.uglySide.call('ritual_set_12QQmlDataBlob12m_inCallback', value)

  @m_isDone.SET
  def _setM_isDone(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDataBlob::m_isDone'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDone', value, bool)
    #  writes the data member bool QQmlDataBlob::m_isDone
    self.uglySide.call('ritual_set_12QQmlDataBlob8m_isDone', value)

  @overload(QQmlError)
  def setError(self, a0: QQmlError) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::setError(const QQmlError &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#setError

    Parameters
    ----------

    a0 : QQmlError
      Passed on as a value: Qt reads the C++ QQmlError, which stays Python's
      own.
    """
    #  void QQmlDataBlob::setError(const QQmlError &a0)
    self.uglySide.call(
        'ritual_ZN12QQmlDataBlob8setErrorERK9QQmlError', self._valueOf(a0),
    )

  @overload(QList[QQmlError])
  def setError(self, errors: QList[QQmlError]) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::setError(const QList<QQmlError> &errors)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#setError

    Parameters
    ----------

    errors : QList[QQmlError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlDataBlob::setError(const QList<QQmlError> &errors)
    self.uglySide.call(
        'ritual_ZN12QQmlDataBlob8setErrorERK5QListI9QQmlErrorE',
        self._valueOf(errors),
    )

  @overload(WAIT['QQmlJS.DiagnosticMessage'])
  def setError(self, error: QQmlJS.DiagnosticMessage) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::setError(const QQmlJS::DiagnosticMessage
    &error)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#setError

    Parameters
    ----------

    error : QQmlJS.DiagnosticMessage
      Passed on as a value: Qt reads the C++ QQmlJS::DiagnosticMessage, which
      stays Python's own.
    """
    #  void QQmlDataBlob::setError(const QQmlJS::DiagnosticMessage &error)
    self.uglySide.call(
        'ritual_ZN12QQmlDataBlob8setErrorERKN6QQmlJS17DiagnosticMessageE',
        self._valueOf(error),
    )

  @overload(str)
  def setError(self, description: str) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::setError(const QString &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#setError

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlDataBlob::setError(const QString &description)
    self.uglySide.call(
        'ritual_ZN12QQmlDataBlob8setErrorERK7QString', description,
    )

  @overload(Status)
  def setStatus(self, status: Status) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::setStatus(Status status)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#setStatus

    Parameters
    ----------

    status : Status
      Passed on as its number.
    """
    #  bool QQmlDataBlob::setStatus(Status status)
    return self.uglySide.call(
        'ritual_ZN12QQmlDataBlob9setStatusENS_6StatusE', status.value,
    )

  @overload(bool)
  def setIsAsync(self, async_: bool) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::setIsAsync(bool async)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#setIsAsync

    Parameters
    ----------

    async_ : bool
      Passed on as it is.
    """
    #  bool QQmlDataBlob::setIsAsync(bool async)
    return self.uglySide.call(
        'ritual_ZN12QQmlDataBlob10setIsAsyncEb', async_,
    )

  @overload(float)
  def setProgress(self, progress: float) -> bool:
    """
    Calls Qt's 'bool QQmlDataBlob::setProgress(qreal progress)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#setProgress

    Parameters
    ----------

    progress : float
      Passed on as it is.
    """
    #  bool QQmlDataBlob::setProgress(qreal progress)
    return self.uglySide.call(
        'ritual_ZN12QQmlDataBlob11setProgressEd', progress,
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

  @overload(QUrl, Type, QQmlTypeLoader)
  @overload(QUrl, Type, NoneType)
  def __init__(
      self,
      url: QUrl,
      type: Type,
      manager: Optional[QQmlTypeLoader],
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlDataBlob::QQmlDataBlob(const QUrl
    &a0, Type a1, QQmlTypeLoader *manager)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#QQmlDataBlob

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    type : Type
      Passed on as its number.

    manager : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlDataBlob::QQmlDataBlob(const QUrl &a0, Type a1, QQmlTypeLoader
    #      *manager)
    self._noteCreation(QQmlDataBlob, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN12QQmlDataBlobC1ERK4QUrlNS_4TypeEP14QQmlTypeLoader',
        self._valueOf(url), type.value, self._addressOf(manager),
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

  def startLoading(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::startLoading()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#startLoading
    """
    #  void QQmlDataBlob::startLoading()
    self.uglySide.call('ritual_ZN12QQmlDataBlob12startLoadingEv')

  def resetTypeLoader(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::resetTypeLoader()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#resetTypeLoader
    """
    #  void QQmlDataBlob::resetTypeLoader()
    self.uglySide.call('ritual_ZN12QQmlDataBlob15resetTypeLoaderEv')

  @overload(SourceCodeData)
  @abstract
  def dataReceived(self, data: SourceCodeData) -> None:
    """
    Qt's 'void QQmlDataBlob::dataReceived(const SourceCodeData &a0)', an
    abstract method: a class built on QQmlDataBlob writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#dataReceived

    Parameters
    ----------

    data : SourceCodeData
      Passed on as a value: Qt reads the C++ QQmlDataBlob::SourceCodeData,
      which stays Python's own.
    """

  @overload(WAIT['QQmlPrivate.CachedQmlUnit'])
  @overload(NoneType)
  @abstract
  def initializeFromCachedUnit(
      self,
      a0: Optional[QQmlPrivate.CachedQmlUnit],
  ) -> None:
    """
    Qt's 'void QQmlDataBlob::initializeFromCachedUnit(const
    QQmlPrivate::CachedQmlUnit *a0)', an abstract method: a class built on
    QQmlDataBlob writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldatablob.html#initializeFromCachedUnit

    Parameters
    ----------

    a0 : Optional[QQmlPrivate.CachedQmlUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  def done(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::done()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#done
    """
    #  void QQmlDataBlob::done()
    ritual = 'ritual_ZN12QQmlDataBlob4doneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlDataBlob4doneEv'
    self.uglySide.call(ritual)

  @overload(QNetworkReply.NetworkError)
  def networkError(self, networkError: QNetworkReply.NetworkError) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::networkError(QNetworkReply::NetworkError
    a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#networkError

    Parameters
    ----------

    networkError : QNetworkReply.NetworkError
      Passed on as its number.
    """
    #  void QQmlDataBlob::networkError(QNetworkReply::NetworkError a0)
    ritual = (
        'ritual_ZN12QQmlDataBlob12networkErrorEN13QNetworkReply12NetworkErr'
        'orE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QQmlDataBlob12networkErrorEN13QNetworkReply12Netw'
          'orkErrorE')
    self.uglySide.call(ritual, networkError.value)

  def allDependenciesDone(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::allDependenciesDone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldatablob.html#allDependenciesDone
    """
    #  void QQmlDataBlob::allDependenciesDone()
    ritual = 'ritual_ZN12QQmlDataBlob19allDependenciesDoneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlDataBlob19allDependenciesDoneEv'
    self.uglySide.call(ritual)

  @overload(float)
  def downloadProgressChanged(self, progress: float) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::downloadProgressChanged(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldatablob.html#downloadProgressChanged

    Parameters
    ----------

    progress : float
      Passed on as it is.
    """
    #  void QQmlDataBlob::downloadProgressChanged(qreal a0)
    ritual = 'ritual_ZN12QQmlDataBlob23downloadProgressChangedEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlDataBlob23downloadProgressChangedEd'
    self.uglySide.call(ritual, progress)

  def completed(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::completed()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#completed
    """
    #  void QQmlDataBlob::completed()
    ritual = 'ritual_ZN12QQmlDataBlob9completedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlDataBlob9completedEv'
    self.uglySide.call(ritual)

  def tryDone(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::tryDone()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldatablob.html#tryDone
    """
    #  void QQmlDataBlob::tryDone()
    self.uglySide.call('ritual_ZN12QQmlDataBlob7tryDoneEv')

  def cancelAllWaitingFor(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::cancelAllWaitingFor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldatablob.html#cancelAllWaitingFor
    """
    #  void QQmlDataBlob::cancelAllWaitingFor()
    self.uglySide.call('ritual_ZN12QQmlDataBlob19cancelAllWaitingForEv')

  def notifyAllWaitingOnMe(self) -> None:
    """
    Calls Qt's 'void QQmlDataBlob::notifyAllWaitingOnMe()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldatablob.html#notifyAllWaitingOnMe
    """
    #  void QQmlDataBlob::notifyAllWaitingOnMe()
    self.uglySide.call('ritual_ZN12QQmlDataBlob20notifyAllWaitingOnMeEv')

  @staticmethod
  def addDependency(*__, **_) -> Never:
    """
    Qt's 'void QQmlDataBlob::addDependency(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.addDependency' has no cute function yet. Qt's 'void "
        "QQmlDataBlob::addDependency(const QQmlDataBlob::Ptr &a0)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def assertEngineThread(*__, **_) -> Never:
    """
    Qt's 'QQmlDataBlob::assertEngineThread': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.assertEngineThread' has no cute function yet. Qt's "
        "'QQmlDataBlob::assertEngineThread': a template: a pattern and no "
        "single function.")

  @staticmethod
  def assertEngineThreadIfRunning(*__, **_) -> Never:
    """
    Qt's 'QQmlDataBlob::assertEngineThreadIfRunning': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.assertEngineThreadIfRunning' has no cute function "
        "yet. Qt's 'QQmlDataBlob::assertEngineThreadIfRunning': a template: "
        "a pattern and no single function.")

  @staticmethod
  def assertTypeLoaderThread(*__, **_) -> Never:
    """
    Qt's 'QQmlDataBlob::assertTypeLoaderThread': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.assertTypeLoaderThread' has no cute function yet. "
        "Qt's 'QQmlDataBlob::assertTypeLoaderThread': a template: a pattern "
        "and no single function.")

  @staticmethod
  def assertTypeLoaderThreadIfRunning(*__, **_) -> Never:
    """
    Qt's 'QQmlDataBlob::assertTypeLoaderThreadIfRunning': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.assertTypeLoaderThreadIfRunning' has no cute "
        "function yet. Qt's "
        "'QQmlDataBlob::assertTypeLoaderThreadIfRunning': a template: a "
        "pattern and no single function.")

  @staticmethod
  def dependencyComplete(*__, **_) -> Never:
    """
    Qt's 'void QQmlDataBlob::dependencyComplete(const QQmlDataBlob::Ptr
    &a0)': names 'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.dependencyComplete' has no cute function yet. Qt's "
        "'void QQmlDataBlob::dependencyComplete(const QQmlDataBlob::Ptr "
        "&a0)': names 'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def dependencyError(*__, **_) -> Never:
    """
    Qt's 'void QQmlDataBlob::dependencyError(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.dependencyError' has no cute function yet. Qt's "
        "'void QQmlDataBlob::dependencyError(const QQmlDataBlob::Ptr &a0)': "
        "names 'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def notifyComplete(*__, **_) -> Never:
    """
    Qt's 'void QQmlDataBlob::notifyComplete(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDataBlob.notifyComplete' has no cute function yet. Qt's 'void "
        "QQmlDataBlob::notifyComplete(const QQmlDataBlob::Ptr &a0)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")


#  Qt's 'QList<QQmlDataBlob *>': the list of QQmlDataBlob, which
#  'QList[QQmlDataBlob]' gives. It is made here, so that there is one as soon
#  as there can be a QQmlDataBlob.
QList.createSpecialization(
    QQmlDataBlob, 'address',
    make='ritual_list_make_QQmlDataBlob_ptr',
    add='ritual_list_add_QQmlDataBlob_ptr',
    size='ritual_list_size_QQmlDataBlob_ptr',
    at='ritual_list_at_QQmlDataBlob_ptr',
    drop='ritual_list_drop_QQmlDataBlob_ptr',
)
