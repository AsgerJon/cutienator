"""
QHttpHeaderParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpheaderparser_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttpHeaderParser to be private: it declares the class in a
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QByteArrayView
  from . import QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']


class QHttpHeaderParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpHeaderParser: a plain Python object standing in
  front of one C++ QHttpHeaderParser.

  C++ hands a QHttpHeaderParser around as a copy, so every C++
  QHttpHeaderParser behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHttpHeaderParser that has a ritual and that Python
  can call so far, 26 names in all: 'clear', 'parseHeaders', 'parseStatus',
  'headers', 'setStatusCode', 'getStatusCode', 'getMajorVersion',
  'setMajorVersion', 'getMinorVersion', 'setMinorVersion', 'getReasonPhrase',
  'setReasonPhrase', 'firstHeaderField', 'combinedHeaderValue',
  'headerFieldValues', 'setHeaderField', 'prependHeaderField',
  'appendHeaderField', 'removeHeaderField', 'clearHeaders',
  'setMaxHeaderFieldSize', 'maxHeaderFieldSize', 'setMaxTotalHeaderSize',
  'maxTotalHeaderSize', 'setMaxHeaderFields', 'maxHeaderFields'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QHttpHeaderParser that Python can read are attributes, 8 in all: 'fields',
  'reasonPhrase', 'statusCode', 'majorVersion', 'minorVersion',
  'maxFieldSize', 'maxTotalSize', 'maxFieldCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpHeaderParser::~QHttpHeaderParser()': the destructor: Python
    removes its C++ QHttpHeaderParser by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 30 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QHttpHeaderParser is created at the first use, not by
    'QHttpHeaderParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpHeaderParser back gives a copy the ritual made
    for Python, in a new cute QHttpHeaderParser.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpHeaderParser'

  #  Qt's '~QHttpHeaderParser()'. Naming it makes this a value class: Python
  #  owns every C++ QHttpHeaderParser behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QHttpHeaderParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpHeaderParser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fields = Field()
  reasonPhrase = Field()
  statusCode = Field()
  majorVersion = Field()
  minorVersion = Field()
  maxFieldSize = Field()
  maxTotalSize = Field()
  maxFieldCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fields.GET
  def _getFields(self) -> QHttpHeaders:
    """
    Reads Qt's data member 'QHttpHeaders QHttpHeaderParser::fields' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHttpHeaderParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHttpHeaders QHttpHeaderParser::fields
    address = self.uglySide.call('ritual_get_17QHttpHeaderParser6fields')
    from . import QHttpHeaders
    return QHttpHeaders._cuteInside(address, self)

  @reasonPhrase.GET
  def _getReasonPhrase(self) -> str:
    """
    Reads Qt's data member 'QString QHttpHeaderParser::reasonPhrase'.
    """
    #  reads the data member QString QHttpHeaderParser::reasonPhrase
    return self.uglySide.call('ritual_get_17QHttpHeaderParser12reasonPhrase')

  @statusCode.GET
  def _getStatusCode(self) -> int:
    """
    Reads Qt's data member 'int QHttpHeaderParser::statusCode'.
    """
    #  reads the data member int QHttpHeaderParser::statusCode
    return self.uglySide.call('ritual_get_17QHttpHeaderParser10statusCode')

  @majorVersion.GET
  def _getMajorVersion(self) -> int:
    """
    Reads Qt's data member 'int QHttpHeaderParser::majorVersion'.
    """
    #  reads the data member int QHttpHeaderParser::majorVersion
    return self.uglySide.call('ritual_get_17QHttpHeaderParser12majorVersion')

  @minorVersion.GET
  def _getMinorVersion(self) -> int:
    """
    Reads Qt's data member 'int QHttpHeaderParser::minorVersion'.
    """
    #  reads the data member int QHttpHeaderParser::minorVersion
    return self.uglySide.call('ritual_get_17QHttpHeaderParser12minorVersion')

  @maxFieldSize.GET
  def _getMaxFieldSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpHeaderParser::maxFieldSize'.
    """
    #  reads the data member qsizetype QHttpHeaderParser::maxFieldSize
    return self.uglySide.call('ritual_get_17QHttpHeaderParser12maxFieldSize')

  @maxTotalSize.GET
  def _getMaxTotalSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpHeaderParser::maxTotalSize'.
    """
    #  reads the data member qsizetype QHttpHeaderParser::maxTotalSize
    return self.uglySide.call('ritual_get_17QHttpHeaderParser12maxTotalSize')

  @maxFieldCount.GET
  def _getMaxFieldCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpHeaderParser::maxFieldCount'.
    """
    #  reads the data member qsizetype QHttpHeaderParser::maxFieldCount
    return self.uglySide.call(
        'ritual_get_17QHttpHeaderParser13maxFieldCount',
    )

  def headers(self) -> QHttpHeaders:
    """
    Calls Qt's 'const QHttpHeaders &QHttpHeaderParser::headers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpheaderparser.html#headers

    Returns
    -------

    QHttpHeaders
      A new cute QHttpHeaders around the copy Qt gave back. Python owns it.
    """
    #  const QHttpHeaders &QHttpHeaderParser::headers() const
    address = self.uglySide.call('ritual_ZNKR17QHttpHeaderParser7headersEv')
    from . import QHttpHeaders
    return QHttpHeaders._cuteOwning(address)

  def getStatusCode(self) -> int:
    """
    Calls Qt's 'int QHttpHeaderParser::getStatusCode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#getStatusCode
    """
    #  int QHttpHeaderParser::getStatusCode() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser13getStatusCodeEv',
    )

  def getMajorVersion(self) -> int:
    """
    Calls Qt's 'int QHttpHeaderParser::getMajorVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#getMajorVersion
    """
    #  int QHttpHeaderParser::getMajorVersion() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser15getMajorVersionEv',
    )

  def getMinorVersion(self) -> int:
    """
    Calls Qt's 'int QHttpHeaderParser::getMinorVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#getMinorVersion
    """
    #  int QHttpHeaderParser::getMinorVersion() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser15getMinorVersionEv',
    )

  def getReasonPhrase(self) -> str:
    """
    Calls Qt's 'QString QHttpHeaderParser::getReasonPhrase() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#getReasonPhrase

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHttpHeaderParser::getReasonPhrase() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser15getReasonPhraseEv',
    )

  @overload(QByteArrayView)
  @overload(QByteArrayView, QByteArray)
  def firstHeaderField(
      self,
      name: QByteArrayView,
      defaultValue: Optional[QByteArray] = None,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QHttpHeaderParser::firstHeaderField(QByteArrayView
    name, const QByteArray &defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#firstHeaderField

    Parameters
    ----------

    name : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    defaultValue : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QHttpHeaderParser::firstHeaderField(QByteArrayView name,
    #      const QByteArray &defaultValue) const
    if defaultValue is None:
      from ..QtCore import QByteArray
      defaultValue = QByteArray()
    address = self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser16firstHeaderFieldE14QByteArrayViewRK'
        '10QByteArray',
        self._valueOf(name), self._valueOf(defaultValue),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QByteArrayView)
  @overload(QByteArrayView, QByteArray)
  def combinedHeaderValue(
      self,
      name: QByteArrayView,
      defaultValue: Optional[QByteArray] = None,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QHttpHeaderParser::combinedHeaderValue(QByteArrayView name, const
    QByteArray &defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#combinedHeaderValue

    Parameters
    ----------

    name : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    defaultValue : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QHttpHeaderParser::combinedHeaderValue(QByteArrayView name,
    #      const QByteArray &defaultValue) const
    if defaultValue is None:
      from ..QtCore import QByteArray
      defaultValue = QByteArray()
    address = self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser19combinedHeaderValueE14QByteArrayVie'
        'wRK10QByteArray',
        self._valueOf(name), self._valueOf(defaultValue),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QByteArrayView)
  def headerFieldValues(self, name: QByteArrayView) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray>
    QHttpHeaderParser::headerFieldValues(QByteArrayView name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#headerFieldValues

    Parameters
    ----------

    name : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QHttpHeaderParser::headerFieldValues(QByteArrayView
    #      name) const
    address = self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser17headerFieldValuesE14QByteArrayView',
        self._valueOf(name),
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def maxHeaderFieldSize(self) -> int:
    """
    Calls Qt's 'qsizetype QHttpHeaderParser::maxHeaderFieldSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#maxHeaderFieldSize
    """
    #  qsizetype QHttpHeaderParser::maxHeaderFieldSize() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser18maxHeaderFieldSizeEv',
    )

  def maxTotalHeaderSize(self) -> int:
    """
    Calls Qt's 'qsizetype QHttpHeaderParser::maxTotalHeaderSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#maxTotalHeaderSize
    """
    #  qsizetype QHttpHeaderParser::maxTotalHeaderSize() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser18maxTotalHeaderSizeEv',
    )

  def maxHeaderFields(self) -> int:
    """
    Calls Qt's 'qsizetype QHttpHeaderParser::maxHeaderFields() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#maxHeaderFields
    """
    #  qsizetype QHttpHeaderParser::maxHeaderFields() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpHeaderParser15maxHeaderFieldsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fields.SET
  def _setFields(self, value: QHttpHeaders) -> None:
    """
    Writes Qt's data member 'QHttpHeaders QHttpHeaderParser::fields'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QHttpHeaders
    if not isinstance(value, QHttpHeaders):
      raise TypeException('fields', value, QHttpHeaders)
    #  writes the data member QHttpHeaders QHttpHeaderParser::fields
    self.uglySide.call(
        'ritual_set_17QHttpHeaderParser6fields', self._valueOf(value),
    )

  @reasonPhrase.SET
  def _setReasonPhrase(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHttpHeaderParser::reasonPhrase'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('reasonPhrase', value, str)
    #  writes the data member QString QHttpHeaderParser::reasonPhrase
    self.uglySide.call('ritual_set_17QHttpHeaderParser12reasonPhrase', value)

  @statusCode.SET
  def _setStatusCode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpHeaderParser::statusCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('statusCode', value, int)
    #  writes the data member int QHttpHeaderParser::statusCode
    self.uglySide.call('ritual_set_17QHttpHeaderParser10statusCode', value)

  @majorVersion.SET
  def _setMajorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpHeaderParser::majorVersion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('majorVersion', value, int)
    #  writes the data member int QHttpHeaderParser::majorVersion
    self.uglySide.call('ritual_set_17QHttpHeaderParser12majorVersion', value)

  @minorVersion.SET
  def _setMinorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpHeaderParser::minorVersion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minorVersion', value, int)
    #  writes the data member int QHttpHeaderParser::minorVersion
    self.uglySide.call('ritual_set_17QHttpHeaderParser12minorVersion', value)

  @maxFieldSize.SET
  def _setMaxFieldSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpHeaderParser::maxFieldSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxFieldSize', value, int)
    #  writes the data member qsizetype QHttpHeaderParser::maxFieldSize
    self.uglySide.call('ritual_set_17QHttpHeaderParser12maxFieldSize', value)

  @maxTotalSize.SET
  def _setMaxTotalSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpHeaderParser::maxTotalSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxTotalSize', value, int)
    #  writes the data member qsizetype QHttpHeaderParser::maxTotalSize
    self.uglySide.call('ritual_set_17QHttpHeaderParser12maxTotalSize', value)

  @maxFieldCount.SET
  def _setMaxFieldCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpHeaderParser::maxFieldCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxFieldCount', value, int)
    #  writes the data member qsizetype QHttpHeaderParser::maxFieldCount
    self.uglySide.call(
        'ritual_set_17QHttpHeaderParser13maxFieldCount', value,
    )

  @overload(int)
  def setStatusCode(self, code: int) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setStatusCode(int code)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setStatusCode

    Parameters
    ----------

    code : int
      Passed on as it is.
    """
    #  void QHttpHeaderParser::setStatusCode(int code)
    self.uglySide.call('ritual_ZN17QHttpHeaderParser13setStatusCodeEi', code)

  @overload(int)
  def setMajorVersion(self, version: int) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setMajorVersion(int version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setMajorVersion

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  void QHttpHeaderParser::setMajorVersion(int version)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser15setMajorVersionEi', version,
    )

  @overload(int)
  def setMinorVersion(self, version: int) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setMinorVersion(int version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setMinorVersion

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  void QHttpHeaderParser::setMinorVersion(int version)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser15setMinorVersionEi', version,
    )

  @overload(str)
  def setReasonPhrase(self, reason: str) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setReasonPhrase(const QString
    &reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setReasonPhrase

    Parameters
    ----------

    reason : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QHttpHeaderParser::setReasonPhrase(const QString &reason)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser15setReasonPhraseERK7QString', reason,
    )

  @overload(QByteArray, QByteArray)
  def setHeaderField(self, name: QByteArray, data: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setHeaderField(const QByteArray
    &name, const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setHeaderField

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpHeaderParser::setHeaderField(const QByteArray &name, const
    #      QByteArray &data)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser14setHeaderFieldERK10QByteArrayS2_',
        self._valueOf(name), self._valueOf(data),
    )

  @overload(int)
  def setMaxHeaderFieldSize(self, size: int) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setMaxHeaderFieldSize(qsizetype
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setMaxHeaderFieldSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QHttpHeaderParser::setMaxHeaderFieldSize(qsizetype size)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser21setMaxHeaderFieldSizeEx', size,
    )

  @overload(int)
  def setMaxTotalHeaderSize(self, size: int) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setMaxTotalHeaderSize(qsizetype
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setMaxTotalHeaderSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QHttpHeaderParser::setMaxTotalHeaderSize(qsizetype size)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser21setMaxTotalHeaderSizeEx', size,
    )

  @overload(int)
  def setMaxHeaderFields(self, size: int) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::setMaxHeaderFields(qsizetype size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#setMaxHeaderFields

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QHttpHeaderParser::setMaxHeaderFields(qsizetype size)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser18setMaxHeaderFieldsEx', size,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpHeaderParser:
    """
    Gives a new QHttpHeaderParser made by Qt's copy constructor: a C++
    QHttpHeaderParser of its own, which Python owns, holding what this one
    holds.
    """
    return QHttpHeaderParser(self)

  def __deepcopy__(self, memo: dict) -> QHttpHeaderParser:
    """As '__copy__': C++ copies a QHttpHeaderParser whole."""
    return QHttpHeaderParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHttpHeaderParser::QHttpHeaderParser()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#QHttpHeaderParser
    """
    #  QHttpHeaderParser::QHttpHeaderParser()
    self._noteCreation(QHttpHeaderParser, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QHttpHeaderParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttpHeaderParser) -> None:
    """
    Notes what was given, for Qt's
    'QHttpHeaderParser::QHttpHeaderParser(const QHttpHeaderParser &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#QHttpHeaderParser

    Parameters
    ----------

    other : QHttpHeaderParser
      Passed on as a value: Qt reads the C++ QHttpHeaderParser, which stays
      Python's own.
    """
    #  QHttpHeaderParser::QHttpHeaderParser(const QHttpHeaderParser &other)
    self._noteCreation(QHttpHeaderParser, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QHttpHeaderParserC1ERKS_',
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
    Calls Qt's 'void QHttpHeaderParser::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpheaderparser.html#clear
    """
    #  void QHttpHeaderParser::clear()
    self.uglySide.call('ritual_ZN17QHttpHeaderParser5clearEv')

  @overload(QByteArrayView)
  def parseHeaders(self, headers: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QHttpHeaderParser::parseHeaders(QByteArrayView
    headers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#parseHeaders

    Parameters
    ----------

    headers : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QHttpHeaderParser::parseHeaders(QByteArrayView headers)
    return self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser12parseHeadersE14QByteArrayView',
        self._valueOf(headers),
    )

  @overload(QByteArrayView)
  def parseStatus(self, status: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QHttpHeaderParser::parseStatus(QByteArrayView status)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpheaderparser.html#parseStatus

    Parameters
    ----------

    status : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QHttpHeaderParser::parseStatus(QByteArrayView status)
    return self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser11parseStatusE14QByteArrayView',
        self._valueOf(status),
    )

  @overload(QByteArray, QByteArray)
  def prependHeaderField(self, name: QByteArray, data: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::prependHeaderField(const QByteArray
    &name, const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#prependHeaderField

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpHeaderParser::prependHeaderField(const QByteArray &name,
    #      const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser18prependHeaderFieldERK10QByteArrayS2_',
        self._valueOf(name), self._valueOf(data),
    )

  @overload(QByteArray, QByteArray)
  def appendHeaderField(self, name: QByteArray, data: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::appendHeaderField(const QByteArray
    &name, const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#appendHeaderField

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpHeaderParser::appendHeaderField(const QByteArray &name,
    #      const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser17appendHeaderFieldERK10QByteArrayS2_',
        self._valueOf(name), self._valueOf(data),
    )

  @overload(QByteArrayView)
  def removeHeaderField(self, name: QByteArrayView) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::removeHeaderField(QByteArrayView
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#removeHeaderField

    Parameters
    ----------

    name : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QHttpHeaderParser::removeHeaderField(QByteArrayView name)
    self.uglySide.call(
        'ritual_ZN17QHttpHeaderParser17removeHeaderFieldE14QByteArrayView',
        self._valueOf(name),
    )

  def clearHeaders(self) -> None:
    """
    Calls Qt's 'void QHttpHeaderParser::clearHeaders()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderparser.html#clearHeaders
    """
    #  void QHttpHeaderParser::clearHeaders()
    self.uglySide.call('ritual_ZN17QHttpHeaderParser12clearHeadersEv')
