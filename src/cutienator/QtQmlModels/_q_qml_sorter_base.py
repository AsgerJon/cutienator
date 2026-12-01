"""
QQmlSorterBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlsorterbase_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlSorterBase to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QModelIndex, QPartialOrdering
  from . import QQmlSortFilterProxyModel, QQmlSorterBasePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QQmlSortFilterProxyModel = WAIT['QQmlSortFilterProxyModel']
  QQmlSorterBasePrivate = WAIT['QQmlSorterBasePrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlSorterBase(QObject):
  """
  The cute side of Qt's QQmlSorterBase: a plain Python object standing in
  front of one C++ QQmlSorterBase.

  It is built on the cute 'QObject', as Qt's QQmlSorterBase is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlSorterBase that has a ritual and that Python can
  call so far, 19 names in all: 'metaObject', 'tr', 'enabled', 'setEnabled',
  'sortOrder', 'priority', 'setPriority', 'column', 'setColumn', 'compare',
  'update', 'enabledChanged', 'sortOrderChanged', 'priorityChanged',
  'columnChanged', 'invalidateModel', 'invalidateCache', 'invalidate',
  'd_func'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlSorterBase::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQmlSorterBase::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQmlSorterBase::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.
  - Qt's 'QQmlSorterBase::~QQmlSorterBase()': the destructor: Python never
    removes a C++ QQmlSorterBase.
  - Qt's 'void QQmlSorterBase::setSortOrder(const Qt::SortOrder sortOrder)':
    takes a type Python has no way to hand over yet.
  - Qt's 'const QQmlSorterBasePrivate *QQmlSorterBase::d_func() const': takes
    in Python what 'QQmlSorterBasePrivate *QQmlSorterBase::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQmlSorterBase is created at the first use, not by
    'QQmlSorterBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlSorterBase.
  - Qt tells when it has removed the C++ QQmlSorterBase. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlSorterBase that has no cute function yet,
    'setSortOrder', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QQmlSorterBase, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQmlSorterBase::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QQmlSorterBase::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#tr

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
    #  QString QQmlSorterBase::tr(const char *s, const char *c, int n)
    return Rituals.call(
        'ritual_ZN14QQmlSorterBase2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSorterBase'
  #  The signals Qt declares in QQmlSorterBase, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'enabledChanged', 'sortOrderChanged', 'priorityChanged',
      'columnChanged', 'invalidateModel', 'invalidateCache',
  )

  #  A C++ QQmlSorterBase Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlSorterBase'

  #  The functions Qt calls itself that QQmlSorterBase is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'compare': (
          ('_ZNK14QQmlSorterBase7compareERK11QModelIndexS2_PK24QQmlSortFilt'
           'erProxyModel',
           ('address', 'value', 'QtCore:QPartialOrdering'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'address',
                'QtQmlModels:QQmlSortFilterProxyModel'),
           )),
      ),
      'update': (
          ('_ZN14QQmlSorterBase6updateEPK24QQmlSortFilterProxyModel',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQmlModels:QQmlSortFilterProxyModel'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlSorterBase::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlSorterBase::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QQmlSorterBase10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QQmlSorterBase::enabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#enabled
    """
    #  bool QQmlSorterBase::enabled() const
    return self.uglySide.call('ritual_ZNK14QQmlSorterBase7enabledEv')

  def sortOrder(self) -> Qt.SortOrder:
    """
    Calls Qt's 'Qt::SortOrder QQmlSorterBase::sortOrder() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#sortOrder

    Returns
    -------

    Qt.SortOrder
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.SortOrder(number)'
      gives.
    """
    #  Qt::SortOrder QQmlSorterBase::sortOrder() const
    return Qt.SortOrder(self.uglySide.call(
        'ritual_ZNK14QQmlSorterBase9sortOrderEv',
    ))

  def priority(self) -> int:
    """
    Calls Qt's 'int QQmlSorterBase::priority() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#priority
    """
    #  int QQmlSorterBase::priority() const
    return self.uglySide.call('ritual_ZNK14QQmlSorterBase8priorityEv')

  def column(self) -> int:
    """
    Calls Qt's 'int QQmlSorterBase::column() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#column
    """
    #  int QQmlSorterBase::column() const
    return self.uglySide.call('ritual_ZNK14QQmlSorterBase6columnEv')

  @overload(QModelIndex, QModelIndex, QQmlSortFilterProxyModel)
  @overload(QModelIndex, QModelIndex, NoneType)
  def compare(
      self,
      sourceLeft: QModelIndex,
      sourceRight: QModelIndex,
      proxyModel: Optional[QQmlSortFilterProxyModel],
  ) -> QPartialOrdering:
    """
    Calls Qt's 'QPartialOrdering QQmlSorterBase::compare(const QModelIndex
    &a0, const QModelIndex &a1, const QQmlSortFilterProxyModel *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#compare

    Parameters
    ----------

    sourceLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    proxyModel : Optional[QQmlSortFilterProxyModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QPartialOrdering
      A new cute QPartialOrdering around the copy Qt gave back. Python owns
      it.
    """
    #  QPartialOrdering QQmlSorterBase::compare(const QModelIndex &a0, const
    #      QModelIndex &a1, const QQmlSortFilterProxyModel *a2) const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlSorterBase7compareERK11QModelIndexS2_PK24QQmlSortF'
        'ilterProxyModel',
        self._valueOf(sourceLeft), self._valueOf(sourceRight),
        self._addressOf(proxyModel),
    )
    from ..QtCore import QPartialOrdering
    return QPartialOrdering._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::setEnabled(const bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQmlSorterBase::setEnabled(const bool enabled)
    self.uglySide.call('ritual_ZN14QQmlSorterBase10setEnabledEb', enabled)

  @overload(int)
  def setPriority(self, priority: int) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::setPriority(const int priority)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#setPriority

    Parameters
    ----------

    priority : int
      Passed on as it is.
    """
    #  void QQmlSorterBase::setPriority(const int priority)
    self.uglySide.call('ritual_ZN14QQmlSorterBase11setPriorityEi', priority)

  @overload(int)
  def setColumn(self, column: int) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::setColumn(const int column)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#setColumn

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  void QQmlSorterBase::setColumn(const int column)
    self.uglySide.call('ritual_ZN14QQmlSorterBase9setColumnEi', column)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlSorterBasePrivate)
  @overload(NoneType)
  @overload(QQmlSorterBasePrivate, QObject)
  @overload(QQmlSorterBasePrivate, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      privObj: Optional[QQmlSorterBasePrivate],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSorterBase::QQmlSorterBase(QQmlSorterBasePrivate *privObj, QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#QQmlSorterBase

    Parameters
    ----------

    privObj : Optional[QQmlSorterBasePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlSorterBase::QQmlSorterBase(QQmlSorterBasePrivate *privObj, QObject
    #      *parent)
    self._noteCreation(QQmlSorterBase, lambda: Rituals.call(
        'ritual_ZN14QQmlSorterBaseC1EP21QQmlSorterBasePrivateP7QObject',
        self._addressOf(privObj), self._addressOf(parent, 'QObject'),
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

  @overload(QQmlSortFilterProxyModel)
  @overload(NoneType)
  def update(self, proxyModel: Optional[QQmlSortFilterProxyModel]) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::update(const QQmlSortFilterProxyModel
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#update

    Parameters
    ----------

    proxyModel : Optional[QQmlSortFilterProxyModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlSorterBase::update(const QQmlSortFilterProxyModel *a0)
    ritual = 'ritual_ZN14QQmlSorterBase6updateEPK24QQmlSortFilterProxyModel'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QQmlSorterBase6updateEPK24QQmlSortFilterProxyMode'
          'l')
    self.uglySide.call(ritual, self._addressOf(proxyModel))

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::enabledChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#enabledChanged
    """
    #  void QQmlSorterBase::enabledChanged()
    self.uglySide.call('ritual_ZN14QQmlSorterBase14enabledChangedEv')

  def sortOrderChanged(self) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::sortOrderChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsorterbase.html#sortOrderChanged
    """
    #  void QQmlSorterBase::sortOrderChanged()
    self.uglySide.call('ritual_ZN14QQmlSorterBase16sortOrderChangedEv')

  def priorityChanged(self) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::priorityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsorterbase.html#priorityChanged
    """
    #  void QQmlSorterBase::priorityChanged()
    self.uglySide.call('ritual_ZN14QQmlSorterBase15priorityChangedEv')

  def columnChanged(self) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::columnChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#columnChanged
    """
    #  void QQmlSorterBase::columnChanged()
    self.uglySide.call('ritual_ZN14QQmlSorterBase13columnChangedEv')

  def invalidateModel(self) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::invalidateModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsorterbase.html#invalidateModel
    """
    #  void QQmlSorterBase::invalidateModel()
    self.uglySide.call('ritual_ZN14QQmlSorterBase15invalidateModelEv')

  @overload(THIS)
  @overload(NoneType)
  def invalidateCache(self, filter: Optional[QQmlSorterBase]) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::invalidateCache(QQmlSorterBase
    *filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsorterbase.html#invalidateCache

    Parameters
    ----------

    filter : Optional[QQmlSorterBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlSorterBase::invalidateCache(QQmlSorterBase *filter)
    self.uglySide.call(
        'ritual_ZN14QQmlSorterBase15invalidateCacheEPS_',
        self._addressOf(filter),
    )

  @overload()
  @overload(bool)
  def invalidate(self, updateCache: bool = True) -> None:
    """
    Calls Qt's 'void QQmlSorterBase::invalidate(bool updateCache)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#invalidate

    Parameters
    ----------

    updateCache : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlSorterBase::invalidate(bool updateCache)
    self.uglySide.call(
        'ritual_ZN14QQmlSorterBase10invalidateEb', updateCache,
    )

  def d_func(self) -> Optional[QQmlSorterBasePrivate]:
    """
    Calls Qt's 'QQmlSorterBasePrivate *QQmlSorterBase::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbase.html#d_func

    Returns
    -------

    Optional[QQmlSorterBasePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlSorterBasePrivate *QQmlSorterBase::d_func()
    address = self.uglySide.call('ritual_ZN14QQmlSorterBase6d_funcEv')
    from . import QQmlSorterBasePrivate
    return QQmlSorterBasePrivate._cuteAt(address)

  @staticmethod
  def setSortOrder(*__, **_) -> Never:
    """
    Qt's 'void QQmlSorterBase::setSortOrder(const Qt::SortOrder sortOrder)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlSorterBase.setSortOrder' has no cute function yet. Qt's 'void "
        "QQmlSorterBase::setSortOrder(const Qt::SortOrder sortOrder)': "
        "takes a type Python has no way to hand over yet.")


#  Qt's 'QList<QQmlSorterBase *>': the list of QQmlSorterBase, which
#  'QList[QQmlSorterBase]' gives. It is made here, so that there is one as
#  soon as there can be a QQmlSorterBase.
QList.createKind(
    QQmlSorterBase, 'address',
    make='ritual_list_make_QQmlSorterBase_ptr',
    add='ritual_list_add_QQmlSorterBase_ptr',
    size='ritual_list_size_QQmlSorterBase_ptr',
    at='ritual_list_at_QQmlSorterBase_ptr',
    drop='ritual_list_drop_QQmlSorterBase_ptr',
)
