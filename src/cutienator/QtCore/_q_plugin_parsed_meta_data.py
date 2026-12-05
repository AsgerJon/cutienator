"""
QPluginParsedMetaData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qplugin_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPluginParsedMetaData to be private: it declares the class in a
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
from . import QtPluginMetaDataKeys

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QByteArrayView, QCborMap, QCborValue, QJsonObject
  from . import QPluginMetaData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QPluginMetaData = WAIT['QPluginMetaData']


class QPluginParsedMetaData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPluginParsedMetaData: a plain Python object standing
  in front of one C++ QPluginParsedMetaData.

  C++ hands a QPluginParsedMetaData around as a copy, so every C++
  QPluginParsedMetaData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPluginParsedMetaData that has a ritual and that
  Python can call so far, 7 names in all: 'setError', 'isError',
  'errorString', 'parse', 'toJson', 'toCbor', 'value'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QPluginParsedMetaData that Python can read are attributes, 1 in all:
  'data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPluginParsedMetaData::~QPluginParsedMetaData()': the destructor:
    Python removes its C++ QPluginParsedMetaData by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QPluginParsedMetaData is created at the first use, not by
    'QPluginParsedMetaData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPluginParsedMetaData back gives a copy the ritual
    made for Python, in a new cute QPluginParsedMetaData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPluginParsedMetaData'

  #  What C++ makes a QPluginParsedMetaData of, unasked, where a
  #  QPluginParsedMetaData is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QPluginParsedMetaData is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArrayView',)

  #  Qt's '~QPluginParsedMetaData()'. Naming it makes this a value class:
  #  Python owns every C++ QPluginParsedMetaData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPluginParsedMetaDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPluginParsedMetaData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QCborValue:
    """
    Reads Qt's data member 'QCborValue QPluginParsedMetaData::data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPluginParsedMetaData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QCborValue QPluginParsedMetaData::data
    address = self.uglySide.call('ritual_get_21QPluginParsedMetaData4data')
    from . import QCborValue
    return QCborValue._cuteInside(address, self)

  def isError(self) -> bool:
    """
    Calls Qt's 'bool QPluginParsedMetaData::isError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginparsedmetadata.html#isError
    """
    #  bool QPluginParsedMetaData::isError() const
    return self.uglySide.call('ritual_ZNK21QPluginParsedMetaData7isErrorEv')

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QPluginParsedMetaData::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginparsedmetadata.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPluginParsedMetaData::errorString() const
    return self.uglySide.call(
        'ritual_ZNK21QPluginParsedMetaData11errorStringEv',
    )

  def toJson(self) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QPluginParsedMetaData::toJson() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginparsedmetadata.html#toJson

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QPluginParsedMetaData::toJson() const
    address = self.uglySide.call(
        'ritual_ZNK21QPluginParsedMetaData6toJsonEv',
    )
    from . import QJsonObject
    return QJsonObject._cuteOwning(address)

  def toCbor(self) -> QCborMap:
    """
    Calls Qt's 'QCborMap QPluginParsedMetaData::toCbor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginparsedmetadata.html#toCbor

    Returns
    -------

    QCborMap
      A new cute QCborMap around the copy Qt gave back. Python owns it.
    """
    #  QCborMap QPluginParsedMetaData::toCbor() const
    address = self.uglySide.call(
        'ritual_ZNK21QPluginParsedMetaData6toCborEv',
    )
    from . import QCborMap
    return QCborMap._cuteOwning(address)

  @overload(QtPluginMetaDataKeys)
  def value(self, k: QtPluginMetaDataKeys) -> QCborValue:
    """
    Calls Qt's 'QCborValue QPluginParsedMetaData::value(QtPluginMetaDataKeys
    k) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginparsedmetadata.html#value

    Parameters
    ----------

    k : QtPluginMetaDataKeys
      Passed on as its number.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QPluginParsedMetaData::value(QtPluginMetaDataKeys k) const
    address = self.uglySide.call(
        'ritual_ZNK21QPluginParsedMetaData5valueE20QtPluginMetaDataKeys',
        k.value,
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QCborValue) -> None:
    """
    Writes Qt's data member 'QCborValue QPluginParsedMetaData::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCborValue
    if not isinstance(value, QCborValue):
      raise TypeException('data', value, QCborValue)
    #  writes the data member QCborValue QPluginParsedMetaData::data
    self.uglySide.call(
        'ritual_set_21QPluginParsedMetaData4data', self._valueOf(value),
    )

  @overload(str)
  def setError(self, errorString: str) -> bool:
    """
    Calls Qt's 'bool QPluginParsedMetaData::setError(const QString
    &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginparsedmetadata.html#setError

    Parameters
    ----------

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QPluginParsedMetaData::setError(const QString &errorString)
    return self.uglySide.call(
        'ritual_ZN21QPluginParsedMetaData8setErrorERK7QString', errorString,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPluginParsedMetaData:
    """
    Gives a new QPluginParsedMetaData made by Qt's copy constructor: a C++
    QPluginParsedMetaData of its own, which Python owns, holding what this
    one holds.
    """
    return QPluginParsedMetaData(self)

  def __deepcopy__(self, memo: dict) -> QPluginParsedMetaData:
    """As '__copy__': C++ copies a QPluginParsedMetaData whole."""
    return QPluginParsedMetaData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPluginParsedMetaData::QPluginParsedMetaData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginparsedmetadata.html#QPluginParsedMetaData
    """
    #  QPluginParsedMetaData::QPluginParsedMetaData()
    self._noteCreation(QPluginParsedMetaData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPluginParsedMetaDataC1Ev',
    ))

  @overload(QByteArrayView)
  def __init__(self, input: QByteArrayView) -> None:
    """
    Notes what was given, for Qt's
    'QPluginParsedMetaData::QPluginParsedMetaData(QByteArrayView input)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginparsedmetadata.html#QPluginParsedMetaData

    Parameters
    ----------

    input : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  QPluginParsedMetaData::QPluginParsedMetaData(QByteArrayView input)
    self._noteCreation(QPluginParsedMetaData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPluginParsedMetaDataC1E14QByteArrayView',
        self._valueOf(input),
    ))

  @overload(THIS)
  def __init__(self, other: QPluginParsedMetaData) -> None:
    """
    Notes what was given, for Qt's
    'QPluginParsedMetaData::QPluginParsedMetaData(const QPluginParsedMetaData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginparsedmetadata.html#QPluginParsedMetaData

    Parameters
    ----------

    other : QPluginParsedMetaData
      Passed on as a value: Qt reads the C++ QPluginParsedMetaData, which
      stays Python's own.
    """
    #  QPluginParsedMetaData::QPluginParsedMetaData(const
    #      QPluginParsedMetaData &other)
    self._noteCreation(QPluginParsedMetaData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPluginParsedMetaDataC1ERKS_',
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

  @overload(QPluginMetaData)
  def parse(self, metaData: QPluginMetaData) -> bool:
    """
    Calls Qt's 'bool QPluginParsedMetaData::parse(QPluginMetaData metaData)'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginparsedmetadata.html#parse

    Parameters
    ----------

    metaData : QPluginMetaData
      Passed on as a value: Qt reads the C++ QPluginMetaData, which stays
      Python's own.
    """
    #  bool QPluginParsedMetaData::parse(QPluginMetaData metaData)
    return self.uglySide.call(
        'ritual_ZN21QPluginParsedMetaData5parseE15QPluginMetaData',
        self._valueOf(metaData),
    )
