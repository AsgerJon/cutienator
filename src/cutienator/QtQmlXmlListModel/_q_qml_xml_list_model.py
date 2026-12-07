"""
QQmlXmlListModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlXmlListModel to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QAbstractListModel, QHash, QList, QObject, QStringList
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QModelIndex, QUrl, QVariant
  from . import QQmlXmlListModelQueryJob, QQmlXmlListModelQueryResult
  from . import QQmlXmlListModelRole
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QModelIndex = WAIT['QModelIndex']
  QQmlXmlListModelQueryResult = WAIT['QQmlXmlListModelQueryResult']
  QQmlXmlListModelRole = WAIT['QQmlXmlListModelRole']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlXmlListModel(QAbstractListModel, QQmlParserStatus):
  """
  The cute side of Qt's QQmlXmlListModel: a plain Python object standing in
  front of one C++ QQmlXmlListModel.

  It is built on the cute 'QAbstractListModel', as Qt's QQmlXmlListModel is
  built on Qt's QAbstractListModel, and has everything that class has. It is
  built on the cute 'QQmlParserStatus' as well, as Qt's QQmlXmlListModel is
  built on Qt's QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlXmlListModel that has a ritual and that Python
  can call so far, 34 names in all: 'metaObject', 'tr', 'index', 'rowCount',
  'data', 'roleNames', 'count', 'source', 'setSource', 'query', 'setQuery',
  'appendRole', 'clearRole', 'status', 'progress', 'errorString',
  'classBegin', 'componentComplete', 'statusChanged', 'progressChanged',
  'countChanged', 'sourceChanged', 'queryChanged', 'reload',
  'requestFinished', 'requestProgress', 'dataCleared', 'queryCompleted',
  'queryError', 'notifyQueryStarted', 'tryExecuteQuery', 'createJob',
  'nextQueryId', 'deleteReply'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlXmlListModel that Python can read
  are attributes, 14 in all: 'm_reply', 'm_size', 'm_source', 'm_query',
  'm_roleNames', 'm_roles', 'm_roleObjects', 'm_isComponentComplete',
  'm_status', 'm_errorString', 'm_progress', 'm_queryId',
  'm_nextQueryIdGenerator', 'm_highestRole'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlXmlListModel::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQmlXmlListModel::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlXmlListModel::~QQmlXmlListModel()': the destructor: Python
    never removes a C++ QQmlXmlListModel.
  - Qt's 'QQmlListProperty<QQmlXmlListModelRole>
    QQmlXmlListModel::roleObjects()': gives a type Python has no way to take
    yet.

  What has no ritual
  ------------------

  4 of the 45 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQmlXmlListModel is created at the first use, not by
    'QQmlXmlListModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlXmlListModel.
  - Qt tells when it has removed the C++ QQmlXmlListModel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlXmlListModel that has no cute function yet,
    'roleObjects', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  - Qt's QQmlXmlListModel has static functions beside functions of the object
    at 'appendRole', 'clearRole'. Through an object, as in C++, a call only a
    static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QQmlXmlListModel, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'QQmlXmlListModel::Status' of Qt, with the 4 names Qt gives in
    it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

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
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQmlXmlListModel::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlXmlListModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQmlXmlListModel', 'ritual_ZN16QQmlXmlListModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlXmlListModel'
  #  The signals Qt declares in QQmlXmlListModel, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'statusChanged', 'progressChanged', 'countChanged', 'sourceChanged',
      'queryChanged',
  )

  #  Qt's QQmlXmlListModel is built on more than one class. The part of a C++
  #  QQmlXmlListModel that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QQmlXmlListModel_QQmlParserStatus',
  }

  #  What C++ makes a QQmlXmlListModel of, unasked, where a QQmlXmlListModel
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQmlXmlListModel is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQmlXmlListModel Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlXmlListModel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlXmlListModel, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_reply = Field()
  m_size = Field()
  m_source = Field()
  m_query = Field()
  m_roleNames = Field()
  m_roles = Field()
  m_roleObjects = Field()
  m_isComponentComplete = Field()
  m_status = Field()
  m_errorString = Field()
  m_progress = Field()
  m_queryId = Field()
  m_nextQueryIdGenerator = Field()
  m_highestRole = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_reply.GET
  def _getM_reply(self) -> Optional[QNetworkReply]:
    """
    Reads Qt's data member 'QNetworkReply * QQmlXmlListModel::m_reply'.
    """
    #  reads the data member QNetworkReply * QQmlXmlListModel::m_reply
    address = self.uglySide.call('ritual_get_16QQmlXmlListModel7m_reply')
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'int QQmlXmlListModel::m_size'.
    """
    #  reads the data member int QQmlXmlListModel::m_size
    return self.uglySide.call('ritual_get_16QQmlXmlListModel6m_size')

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlXmlListModel::m_source' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlXmlListModel. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQmlXmlListModel::m_source
    address = self.uglySide.call('ritual_get_16QQmlXmlListModel8m_source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_query.GET
  def _getM_query(self) -> str:
    """
    Reads Qt's data member 'QString QQmlXmlListModel::m_query'.
    """
    #  reads the data member QString QQmlXmlListModel::m_query
    return self.uglySide.call('ritual_get_16QQmlXmlListModel7m_query')

  @m_roleNames.GET
  def _getM_roleNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlXmlListModel::m_roleNames' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlXmlListModel. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QQmlXmlListModel::m_roleNames
    address = self.uglySide.call(
        'ritual_get_16QQmlXmlListModel11m_roleNames',
    )
    return QStringList._cuteInside(address, self)

  @m_roles.GET
  def _getM_roles(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QQmlXmlListModel::m_roles' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlXmlListModel. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int> QQmlXmlListModel::m_roles
    address = self.uglySide.call('ritual_get_16QQmlXmlListModel7m_roles')
    return QList[int]._cuteInside(address, self)

  @m_roleObjects.GET
  def _getM_roleObjects(self) -> QList[QQmlXmlListModelRole]:
    """
    Reads Qt's data member 'QList<QQmlXmlListModelRole *>
    QQmlXmlListModel::m_roleObjects' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlXmlListModel. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlXmlListModelRole *>
    #      QQmlXmlListModel::m_roleObjects
    address = self.uglySide.call(
        'ritual_get_16QQmlXmlListModel13m_roleObjects',
    )
    from . import QQmlXmlListModelRole
    return QList[QQmlXmlListModelRole]._cuteInside(address, self)

  @m_isComponentComplete.GET
  def _getM_isComponentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlXmlListModel::m_isComponentComplete'.
    """
    #  reads the data member bool QQmlXmlListModel::m_isComponentComplete
    return self.uglySide.call(
        'ritual_get_16QQmlXmlListModel21m_isComponentComplete',
    )

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'QQmlXmlListModel::Status
    QQmlXmlListModel::m_status'.
    """
    #  reads the data member Status QQmlXmlListModel::m_status
    return QQmlXmlListModel.Status(self.uglySide.call(
        'ritual_get_16QQmlXmlListModel8m_status',
    ))

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString QQmlXmlListModel::m_errorString'.
    """
    #  reads the data member QString QQmlXmlListModel::m_errorString
    return self.uglySide.call('ritual_get_16QQmlXmlListModel13m_errorString')

  @m_progress.GET
  def _getM_progress(self) -> float:
    """
    Reads Qt's data member 'qreal QQmlXmlListModel::m_progress'.
    """
    #  reads the data member qreal QQmlXmlListModel::m_progress
    return self.uglySide.call('ritual_get_16QQmlXmlListModel10m_progress')

  @m_queryId.GET
  def _getM_queryId(self) -> int:
    """
    Reads Qt's data member 'int QQmlXmlListModel::m_queryId'.
    """
    #  reads the data member int QQmlXmlListModel::m_queryId
    return self.uglySide.call('ritual_get_16QQmlXmlListModel9m_queryId')

  @m_nextQueryIdGenerator.GET
  def _getM_nextQueryIdGenerator(self) -> int:
    """
    Reads Qt's data member 'int QQmlXmlListModel::m_nextQueryIdGenerator'.
    """
    #  reads the data member int QQmlXmlListModel::m_nextQueryIdGenerator
    return self.uglySide.call(
        'ritual_get_16QQmlXmlListModel22m_nextQueryIdGenerator',
    )

  @m_highestRole.GET
  def _getM_highestRole(self) -> int:
    """
    Reads Qt's data member 'int QQmlXmlListModel::m_highestRole'.
    """
    #  reads the data member int QQmlXmlListModel::m_highestRole
    return self.uglySide.call('ritual_get_16QQmlXmlListModel13m_highestRole')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlXmlListModel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlXmlListModel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlXmlListModel10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(int, int, QModelIndex)
  def index(self, row: int, column: int, parent: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QQmlXmlListModel::index(int row, int column,
    const QModelIndex &parent) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#index

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QQmlXmlListModel::index(int row, int column, const
    #      QModelIndex &parent) const
    ritual = 'ritual_ZNK16QQmlXmlListModel5indexEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQmlXmlListModel5indexEiiRK11QModelIndex'
    address = self.uglySide.call(ritual, row, column, self._valueOf(parent))
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def rowCount(self, parent: QModelIndex) -> int:
    """
    Calls Qt's 'int QQmlXmlListModel::rowCount(const QModelIndex &parent)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#rowCount

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QQmlXmlListModel::rowCount(const QModelIndex &parent) const
    ritual = 'ritual_ZNK16QQmlXmlListModel8rowCountERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQmlXmlListModel8rowCountERK11QModelIndex'
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload(QModelIndex, int)
  def data(self, index: QModelIndex, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlXmlListModel::data(const QModelIndex &index, int
    role) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#data

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlXmlListModel::data(const QModelIndex &index, int role)
    #      const
    ritual = 'ritual_ZNK16QQmlXmlListModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQmlXmlListModel4dataERK11QModelIndexi'
    address = self.uglySide.call(ritual, self._valueOf(index), role)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> QQmlXmlListModel::roleNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QQmlXmlListModel::roleNames() const
    ritual = 'ritual_ZNK16QQmlXmlListModel9roleNamesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQmlXmlListModel9roleNamesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QQmlXmlListModel::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#count
    """
    #  int QQmlXmlListModel::count() const
    return self.uglySide.call('ritual_ZNK16QQmlXmlListModel5countEv')

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlXmlListModel::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlXmlListModel::source() const
    address = self.uglySide.call('ritual_ZNK16QQmlXmlListModel6sourceEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def query(self) -> str:
    """
    Calls Qt's 'QString QQmlXmlListModel::query() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#query

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlXmlListModel::query() const
    return self.uglySide.call('ritual_ZNK16QQmlXmlListModel5queryEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status QQmlXmlListModel::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QQmlXmlListModel::status() const
    return QQmlXmlListModel.Status(self.uglySide.call(
        'ritual_ZNK16QQmlXmlListModel6statusEv',
    ))

  def progress(self) -> float:
    """
    Calls Qt's 'qreal QQmlXmlListModel::progress() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#progress
    """
    #  qreal QQmlXmlListModel::progress() const
    return self.uglySide.call('ritual_ZNK16QQmlXmlListModel8progressEv')

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QQmlXmlListModel::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlXmlListModel::errorString() const
    return self.uglySide.call('ritual_ZNK16QQmlXmlListModel11errorStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_reply.SET
  def _setM_reply(self, value: QNetworkReply) -> None:
    """
    Writes Qt's data member 'QNetworkReply * QQmlXmlListModel::m_reply'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QNetworkReply
    if not isinstance(value, (QNetworkReply, NoneType)):
      raise TypeException('m_reply', value, QNetworkReply, NoneType)
    #  writes the data member QNetworkReply * QQmlXmlListModel::m_reply
    self.uglySide.call(
        'ritual_set_16QQmlXmlListModel7m_reply', self._addressOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlXmlListModel::m_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member int QQmlXmlListModel::m_size
    self.uglySide.call('ritual_set_16QQmlXmlListModel6m_size', value)

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlXmlListModel::m_source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QQmlXmlListModel::m_source
    self.uglySide.call(
        'ritual_set_16QQmlXmlListModel8m_source', self._valueOf(value),
    )

  @m_query.SET
  def _setM_query(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlXmlListModel::m_query'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_query', value, str)
    #  writes the data member QString QQmlXmlListModel::m_query
    self.uglySide.call('ritual_set_16QQmlXmlListModel7m_query', value)

  @m_roleNames.SET
  def _setM_roleNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlXmlListModel::m_roleNames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_roleNames', value, QStringList)
    #  writes the data member QStringList QQmlXmlListModel::m_roleNames
    self.uglySide.call(
        'ritual_set_16QQmlXmlListModel11m_roleNames', self._valueOf(value),
    )

  @m_roles.SET
  def _setM_roles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QQmlXmlListModel::m_roles'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_roles', value, QList[int])
    #  writes the data member QList<int> QQmlXmlListModel::m_roles
    self.uglySide.call(
        'ritual_set_16QQmlXmlListModel7m_roles', self._valueOf(value),
    )

  @m_roleObjects.SET
  def _setM_roleObjects(self, value: QList[QQmlXmlListModelRole]) -> None:
    """
    Writes Qt's data member 'QList<QQmlXmlListModelRole *>
    QQmlXmlListModel::m_roleObjects'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlXmlListModelRole
    if isinstance(value, (list, tuple)):
      value = QList[QQmlXmlListModelRole](value)
    if not isinstance(value, QList[QQmlXmlListModelRole]):
      raise TypeException(
          'm_roleObjects', value, QList[QQmlXmlListModelRole])
    #  writes the data member QList<QQmlXmlListModelRole *>
    #      QQmlXmlListModel::m_roleObjects
    self.uglySide.call(
        'ritual_set_16QQmlXmlListModel13m_roleObjects', self._valueOf(value),
    )

  @m_isComponentComplete.SET
  def _setM_isComponentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlXmlListModel::m_isComponentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isComponentComplete', value, bool)
    #  writes the data member bool QQmlXmlListModel::m_isComponentComplete
    self.uglySide.call(
        'ritual_set_16QQmlXmlListModel21m_isComponentComplete', value,
    )

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'QQmlXmlListModel::Status
    QQmlXmlListModel::m_status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlXmlListModel.Status):
      raise TypeException('m_status', value, QQmlXmlListModel.Status)
    #  writes the data member Status QQmlXmlListModel::m_status
    self.uglySide.call('ritual_set_16QQmlXmlListModel8m_status', value.value)

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlXmlListModel::m_errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString QQmlXmlListModel::m_errorString
    self.uglySide.call('ritual_set_16QQmlXmlListModel13m_errorString', value)

  @m_progress.SET
  def _setM_progress(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQmlXmlListModel::m_progress'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_progress', value, int, float)
    #  writes the data member qreal QQmlXmlListModel::m_progress
    self.uglySide.call('ritual_set_16QQmlXmlListModel10m_progress', value)

  @m_queryId.SET
  def _setM_queryId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlXmlListModel::m_queryId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_queryId', value, int)
    #  writes the data member int QQmlXmlListModel::m_queryId
    self.uglySide.call('ritual_set_16QQmlXmlListModel9m_queryId', value)

  @m_nextQueryIdGenerator.SET
  def _setM_nextQueryIdGenerator(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlXmlListModel::m_nextQueryIdGenerator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nextQueryIdGenerator', value, int)
    #  writes the data member int QQmlXmlListModel::m_nextQueryIdGenerator
    self.uglySide.call(
        'ritual_set_16QQmlXmlListModel22m_nextQueryIdGenerator', value,
    )

  @m_highestRole.SET
  def _setM_highestRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlXmlListModel::m_highestRole'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_highestRole', value, int)
    #  writes the data member int QQmlXmlListModel::m_highestRole
    self.uglySide.call('ritual_set_16QQmlXmlListModel13m_highestRole', value)

  @overload(QUrl)
  def setSource(self, src: QUrl) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::setSource(const QUrl &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#setSource

    Parameters
    ----------

    src : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQmlXmlListModel::setSource(const QUrl &a0)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel9setSourceERK4QUrl', self._valueOf(src),
    )

  @overload(str)
  def setQuery(self, query: str) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::setQuery(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#setQuery

    Parameters
    ----------

    query : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlXmlListModel::setQuery(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel8setQueryERK7QString', query,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQmlXmlListModel::QQmlXmlListModel(QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#QQmlXmlListModel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlXmlListModel::QQmlXmlListModel(QObject *parent)
    self._noteCreation(QQmlXmlListModel, lambda: Rituals.callFrom(
        'QtQmlXmlListModel', 'ritual_ZN16QQmlXmlListModelC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QQmlXmlListModelRole)
  @overload(NoneType)
  def appendRole(self, role: Optional[QQmlXmlListModelRole]) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::appendRole(QQmlXmlListModelRole *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#appendRole

    Parameters
    ----------

    role : Optional[QQmlXmlListModelRole]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlXmlListModel::appendRole(QQmlXmlListModelRole *a0)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel10appendRoleEP20QQmlXmlListModelRole',
        self._addressOf(role),
    )

  @staticmethod
  @overload(int, QQmlXmlListModelRole)
  @overload(int, NoneType)
  @overload(NoneType, QQmlXmlListModelRole)
  @overload(NoneType, NoneType)
  def appendRole(
      list: Optional[int],
      role: Optional[QQmlXmlListModelRole],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlXmlListModel::appendRole(QQmlListProperty<QQmlXmlListModelRole> *a0,
    QQmlXmlListModelRole *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#appendRole

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQmlXmlListModelRole>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    role : Optional[QQmlXmlListModelRole]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlXmlListModel::appendRole(
    #      QQmlListProperty<QQmlXmlListModelRole> *a0, QQmlXmlListModelRole
    #      *a1)
    Rituals.callFrom(
        'QtQmlXmlListModel',
        'ritual_ZN16QQmlXmlListModel10appendRoleEP16QQmlListPropertyI20QQml'
        'XmlListModelRoleEPS1_',
        list, CuteMixin._addressOf(role),
    )

  @overload(int, QQmlXmlListModelRole)
  @overload(int, NoneType)
  @overload(NoneType, QQmlXmlListModelRole)
  @overload(NoneType, NoneType)
  def appendRole(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQmlXmlListModel.appendRole(...)',
    which calls Qt's 'static void
    QQmlXmlListModel::appendRole(QQmlListProperty<QQmlXmlListModelRole> *a0,
    QQmlXmlListModelRole *a1)'.
    """
    return QQmlXmlListModel.appendRole(*args, **kwargs)

  @overload()
  def clearRole(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::clearRole()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#clearRole
    """
    #  void QQmlXmlListModel::clearRole()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel9clearRoleEv')

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearRole(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQmlXmlListModel::clearRole(QQmlListProperty<QQmlXmlListModelRole> *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#clearRole

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQmlXmlListModelRole>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void
    #      QQmlXmlListModel::clearRole(QQmlListProperty<QQmlXmlListModelRole>
    #      *a0)
    Rituals.callFrom(
        'QtQmlXmlListModel',
        'ritual_ZN16QQmlXmlListModel9clearRoleEP16QQmlListPropertyI20QQmlXm'
        'lListModelRoleE',
        list,
    )

  @overload(int)
  @overload(NoneType)
  def clearRole(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQmlXmlListModel.clearRole(...)',
    which calls Qt's 'static void
    QQmlXmlListModel::clearRole(QQmlListProperty<QQmlXmlListModelRole> *a0)'.
    """
    return QQmlXmlListModel.clearRole(*args, **kwargs)

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#classBegin
    """
    #  void QQmlXmlListModel::classBegin()
    ritual = 'ritual_ZN16QQmlXmlListModel10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQmlXmlListModel10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#componentComplete
    """
    #  void QQmlXmlListModel::componentComplete()
    ritual = 'ritual_ZN16QQmlXmlListModel17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQmlXmlListModel17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(Status)
  def statusChanged(self, a0: Status) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::statusChanged(QQmlXmlListModel::Status
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#statusChanged

    Parameters
    ----------

    a0 : Status
      Passed on as its number.
    """
    #  void QQmlXmlListModel::statusChanged(QQmlXmlListModel::Status a0)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel13statusChangedENS_6StatusE', a0.value,
    )

  @overload(float)
  def progressChanged(self, progress: float) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::progressChanged(qreal progress)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#progressChanged

    Parameters
    ----------

    progress : float
      Passed on as it is.
    """
    #  void QQmlXmlListModel::progressChanged(qreal progress)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel15progressChangedEd', progress,
    )

  def countChanged(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::countChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#countChanged
    """
    #  void QQmlXmlListModel::countChanged()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel12countChangedEv')

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::sourceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#sourceChanged
    """
    #  void QQmlXmlListModel::sourceChanged()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel13sourceChangedEv')

  def queryChanged(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::queryChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#queryChanged
    """
    #  void QQmlXmlListModel::queryChanged()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel12queryChangedEv')

  def reload(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::reload()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#reload
    """
    #  void QQmlXmlListModel::reload()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel6reloadEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::requestFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#requestFinished
    """
    #  void QQmlXmlListModel::requestFinished()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel15requestFinishedEv')

  @overload(int, int)
  def requestProgress(self, received: int, total: int) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::requestProgress(qint64 a0, qint64
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#requestProgress

    Parameters
    ----------

    received : int
      Passed on as it is.

    total : int
      Passed on as it is.
    """
    #  void QQmlXmlListModel::requestProgress(qint64 a0, qint64 a1)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel15requestProgressExx', received, total,
    )

  def dataCleared(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::dataCleared()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#dataCleared
    """
    #  void QQmlXmlListModel::dataCleared()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel11dataClearedEv')

  @overload(QQmlXmlListModelQueryResult)
  def queryCompleted(self, result: QQmlXmlListModelQueryResult) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::queryCompleted(const
    QQmlXmlListModelQueryResult &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#queryCompleted

    Parameters
    ----------

    result : QQmlXmlListModelQueryResult
      Passed on as a value: Qt reads the C++ QQmlXmlListModelQueryResult,
      which stays Python's own.
    """
    #  void QQmlXmlListModel::queryCompleted(const
    #      QQmlXmlListModelQueryResult &a0)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel14queryCompletedERK27QQmlXmlListModelQu'
        'eryResult',
        self._valueOf(result),
    )

  @overload(object, str)
  def queryError(self, object: object, error: str) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::queryError(void *object, const QString
    &error)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#queryError

    Parameters
    ----------

    object : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    error : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlXmlListModel::queryError(void *object, const QString &error)
    object = self._memoryOf(object, None, True)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel10queryErrorEPvRK7QString',
        object[0], error,
    )

  @overload(bool)
  def notifyQueryStarted(self, remoteSource: bool) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::notifyQueryStarted(bool
    remoteSource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#notifyQueryStarted

    Parameters
    ----------

    remoteSource : bool
      Passed on as it is.
    """
    #  void QQmlXmlListModel::notifyQueryStarted(bool remoteSource)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel18notifyQueryStartedEb', remoteSource,
    )

  @overload(QByteArray)
  def tryExecuteQuery(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::tryExecuteQuery(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodel.html#tryExecuteQuery

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QQmlXmlListModel::tryExecuteQuery(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel15tryExecuteQueryERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QByteArray)
  def createJob(self, data: QByteArray) -> QQmlXmlListModelQueryJob:
    """
    Calls Qt's 'QQmlXmlListModelQueryJob QQmlXmlListModel::createJob(const
    QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#createJob

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QQmlXmlListModelQueryJob
      A new cute QQmlXmlListModelQueryJob around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlXmlListModelQueryJob QQmlXmlListModel::createJob(const QByteArray
    #      &data)
    address = self.uglySide.call(
        'ritual_ZN16QQmlXmlListModel9createJobERK10QByteArray',
        self._valueOf(data),
    )
    from . import QQmlXmlListModelQueryJob
    return QQmlXmlListModelQueryJob._cuteOwning(address)

  def nextQueryId(self) -> int:
    """
    Calls Qt's 'int QQmlXmlListModel::nextQueryId()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#nextQueryId
    """
    #  int QQmlXmlListModel::nextQueryId()
    return self.uglySide.call('ritual_ZN16QQmlXmlListModel11nextQueryIdEv')

  def deleteReply(self) -> None:
    """
    Calls Qt's 'void QQmlXmlListModel::deleteReply()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlxmllistmodel.html#deleteReply
    """
    #  void QQmlXmlListModel::deleteReply()
    self.uglySide.call('ritual_ZN16QQmlXmlListModel11deleteReplyEv')

  @staticmethod
  def roleObjects(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQmlXmlListModelRole>
    QQmlXmlListModel::roleObjects()': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QQmlXmlListModel.roleObjects' has no cute function yet. Qt's "
        "'QQmlListProperty<QQmlXmlListModelRole> "
        "QQmlXmlListModel::roleObjects()': gives a type Python has no way "
        "to take yet.")
