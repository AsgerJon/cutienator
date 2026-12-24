"""
QAbstractProxyModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractproxymodel.h, Qt 6.12.0. Changes made here are lost, save
#  'bindableSourceModel', 'sourceModelChanged', written by hand on
#  2026-12-04, and '_rowsGo', written by hand on 2026-12-23, and
#  'blockSignals', written by hand on 2026-12-23, and '__trusts_indexes__',
#  '_refuseOtherModelIndex', 'data', 'itemData', 'flags', 'buddy',
#  'canFetchMore', 'span', 'hasChildren', 'sibling', 'canDropMimeData',
#  'setData', 'setItemData', 'clearItemData', 'fetchMore', 'dropMimeData',
#  written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, Signal, WAIT
from ..occult import Rituals, ViewUgly
from . import Qt, QAbstractItemModel, QHash, QList, QMap, QObject
from . import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QItemSelection, QMetaObject, QMimeData
  from . import QBindable, QModelIndex, QSize, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QItemSelection = WAIT['QItemSelection']
  QMimeData = WAIT['QMimeData']
  QModelIndex = WAIT['QModelIndex']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractProxyModel(QAbstractItemModel):
  """
  The cute side of Qt's QAbstractProxyModel: a plain Python object standing
  in front of one C++ QAbstractProxyModel.

  It is built on the cute 'QAbstractItemModel', as Qt's QAbstractProxyModel
  is built on Qt's QAbstractItemModel, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractProxyModel that has a ritual and that
  Python can call so far, 35 names in all: 'metaObject', 'tr',
  'setSourceModel', 'sourceModel', 'mapToSource', 'mapFromSource',
  'mapSelectionToSource', 'mapSelectionFromSource', 'submit', 'revert',
  'data', 'headerData', 'itemData', 'flags', 'setData', 'setItemData',
  'setHeaderData', 'clearItemData', 'buddy', 'canFetchMore', 'fetchMore',
  'sort', 'span', 'hasChildren', 'sibling', 'mimeData', 'canDropMimeData',
  'dropMimeData', 'mimeTypes', 'supportedDragActions',
  'supportedDropActions', 'roleNames', 'sourceModelChanged',
  'createSourceIndex', 'bindableSourceModel'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractProxyModel::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractProxyModel::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractProxyModel::~QAbstractProxyModel()': the destructor:
    Python never removes a C++ QAbstractProxyModel.

  What has no ritual
  ------------------

  4 of the 46 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractProxyModel is created at the first use, not by
    'QAbstractProxyModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QAbstractProxyModel.
  - Qt tells when it has removed the C++ QAbstractProxyModel. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstractProxyModel that has no cute function yet,
    'bindableSourceModel', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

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
    Calls Qt's 'QString QAbstractProxyModel::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#tr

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
    #  QString QAbstractProxyModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN19QAbstractProxyModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractProxyModel'
  #  The signals Qt declares in QAbstractProxyModel, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('sourceModelChanged',)

  #  A C++ QAbstractProxyModel Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractProxyModel'

  #  The functions Qt calls itself that QAbstractProxyModel is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setSourceModel': (
          ('_ZN19QAbstractProxyModel14setSourceModelEP18QAbstractItemModel',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QAbstractItemModel'),
           )),
      ),
      'mapToSource': (
          ('_ZNK19QAbstractProxyModel11mapToSourceERK11QModelIndex',
           ('address', 'value', 'QtCore:QModelIndex'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'mapFromSource': (
          ('_ZNK19QAbstractProxyModel13mapFromSourceERK11QModelIndex',
           ('address', 'value', 'QtCore:QModelIndex'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'mapSelectionToSource': (
          ('_ZNK19QAbstractProxyModel20mapSelectionToSourceERK14QItemSelect'
           'ion',
           ('address', 'value', 'QtCore:QItemSelection'),
           (
               ('address', 'value', 'QtCore:QItemSelection'),
           )),
      ),
      'mapSelectionFromSource': (
          ('_ZNK19QAbstractProxyModel22mapSelectionFromSourceERK14QItemSele'
           'ction',
           ('address', 'value', 'QtCore:QItemSelection'),
           (
               ('address', 'value', 'QtCore:QItemSelection'),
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
    Calls Qt's 'const QMetaObject *QAbstractProxyModel::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractProxyModel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractProxyModel10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(bool)
  def blockSignals(self, b: bool) -> bool:
    """
    As 'QAbstractItemModel.blockSignals'. A proxy changes its rows by itself,
    as its filter or its source changes: while nobody hears it, it is taken
    to do so all the time. Written by hand on 2026-12-23 (the ledger's P248).

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#blockSignals

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    if b:
      ViewUgly.learnCounts()
      Rituals.callFrom(
          'QtCore', 'ritual_cute_rows_close', self.uglySide.getAddress())
    return super().blockSignals(b)

  #  Whether the class of Qt reads what is at the address inside of an index
  #  without a look whose it is; see '_refuseOtherModelIndex'.
  __trusts_indexes__ = False  # type: bool

  def _refuseOtherModelIndex(
      self, index: QModelIndex, function: str) -> None:
    """
    Refuses a valid index of another model, as 'QAbstractItemModel' does,
    where the class of Qt trusts it to be one of its own, as a
    QIdentityProxyModel and a QTransposeProxyModel do: the source model read
    what the other had put into it, and the program ended there. A
    QSortFilterProxyModel looks itself. 'mapFromSource' takes an index of
    the source, and none where there is no source. Written by hand on
    2026-12-24 (the ledger's P274).

    Raises
    ------

    ValueError
      It is one of another model.
    """
    if not self.__trusts_indexes__:
      return QAbstractItemModel._refuseOtherModelIndex(self, index, function)
    if not index.isValid():
      return
    where, word = self.uglySide.getAddress(), "'index' or 'mapFromSource'"
    if function == 'mapFromSource':
      where, word = self.uglySide.call(
          'ritual_ZNK19QAbstractProxyModel11sourceModelEv'), "its 'index'"
    model = index.uglySide.call('ritual_ZNK11QModelIndex5modelEv')
    if model == where:
      return
    infoSpec = """'%s' of this %s was given an index of another model: ask
    %s for one, by %s."""
    asked = 'the source model' if function == 'mapFromSource' else 'this one'
    info = infoSpec % (function, type(self).__name__, asked, word)
    raise ValueError(' '.join(info.split()))

  def _rowsGo(self) -> None:
    """
    As 'QAbstractItemModel._rowsGo', for the model this one shows as well:
    Qt takes the rows out there. Written by hand on 2026-12-23 (the ledger's
    P248).
    """
    super()._rowsGo()
    source = QAbstractProxyModel.sourceModel(self)
    if source is not None:
      source._rowsGo()

  def sourceModel(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'QAbstractItemModel *QAbstractProxyModel::sourceModel()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#sourceModel

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemModel *QAbstractProxyModel::sourceModel() const
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractProxyModel11sourceModelEv',
    )
    return QAbstractItemModel._cuteAt(address)

  @overload(QModelIndex)
  @AbstractCute
  def mapToSource(self, proxyIndex: QModelIndex) -> QModelIndex:
    """
    Qt's 'QModelIndex QAbstractProxyModel::mapToSource(const QModelIndex
    &proxyIndex) const', an abstract method: a class built on
    QAbstractProxyModel writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#mapToSource

    Parameters
    ----------

    proxyIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractProxyModel, as 'super().mapToSource(proxyIndex)': Qt has no
      'mapToSource' of its own to run.
    """
    #  QModelIndex QAbstractProxyModel::mapToSource(const QModelIndex
    #      &proxyIndex) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractProxyModel has no 'mapToSource' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractProxyModel11mapToSourceERK11QModelIndex',
        self._valueOf(proxyIndex),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  @AbstractCute
  def mapFromSource(self, sourceIndex: QModelIndex) -> QModelIndex:
    """
    Qt's 'QModelIndex QAbstractProxyModel::mapFromSource(const QModelIndex
    &sourceIndex) const', an abstract method: a class built on
    QAbstractProxyModel writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#mapFromSource

    Parameters
    ----------

    sourceIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractProxyModel, as 'super().mapFromSource(sourceIndex)': Qt has no
      'mapFromSource' of its own to run.
    """
    #  QModelIndex QAbstractProxyModel::mapFromSource(const QModelIndex
    #      &sourceIndex) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractProxyModel has no 'mapFromSource' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractProxyModel13mapFromSourceERK11QModelIndex',
        self._valueOf(sourceIndex),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QItemSelection)
  def mapSelectionToSource(
      self,
      selection: QItemSelection,
  ) -> QItemSelection:
    """
    Calls Qt's 'QItemSelection
    QAbstractProxyModel::mapSelectionToSource(const QItemSelection
    &selection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#mapSelectionToSource

    Parameters
    ----------

    selection : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    Returns
    -------

    QItemSelection
      A new cute QItemSelection around the copy Qt gave back. Python owns it.
    """
    #  QItemSelection QAbstractProxyModel::mapSelectionToSource(const
    #      QItemSelection &selection) const
    ritual = (
        'ritual_ZNK19QAbstractProxyModel20mapSelectionToSourceERK14QItemSel'
        'ection')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel20mapSelectionToSourceERK14QI'
          'temSelection')
    address = self.uglySide.call(ritual, self._valueOf(selection))
    from . import QItemSelection
    return QItemSelection._cuteOwning(address)

  @overload(QItemSelection)
  def mapSelectionFromSource(
      self,
      selection: QItemSelection,
  ) -> QItemSelection:
    """
    Calls Qt's 'QItemSelection
    QAbstractProxyModel::mapSelectionFromSource(const QItemSelection
    &selection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#mapSelectionFromSource

    Parameters
    ----------

    selection : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    Returns
    -------

    QItemSelection
      A new cute QItemSelection around the copy Qt gave back. Python owns it.
    """
    #  QItemSelection QAbstractProxyModel::mapSelectionFromSource(const
    #      QItemSelection &selection) const
    ritual = (
        'ritual_ZNK19QAbstractProxyModel22mapSelectionFromSourceERK14QItemS'
        'election')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel22mapSelectionFromSourceERK14'
          'QItemSelection')
    address = self.uglySide.call(ritual, self._valueOf(selection))
    from . import QItemSelection
    return QItemSelection._cuteOwning(address)

  @overload(QModelIndex)
  @overload(QModelIndex, int)
  def data(self, proxyIndex: QModelIndex, role: int = 0) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractProxyModel::data(const QModelIndex
    &proxyIndex, int role) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#data

    Parameters
    ----------

    proxyIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'proxyIndex' is a valid index of another model.
    """
    #  QVariant QAbstractProxyModel::data(const QModelIndex &proxyIndex, int
    #      role) const
    self._refuseOtherModelIndex(proxyIndex, 'data')
    ritual = 'ritual_ZNK19QAbstractProxyModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel4dataERK11QModelIndexi'
    address = self.uglySide.call(ritual, self._valueOf(proxyIndex), role)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(int, Qt.Orientation)
  @overload(int, Qt.Orientation, int)
  def headerData(
      self,
      section: int,
      orientation: Qt.Orientation,
      role: int = 0,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractProxyModel::headerData(int section,
    Qt::Orientation orientation, int role) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#headerData

    Parameters
    ----------

    section : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAbstractProxyModel::headerData(int section, Qt::Orientation
    #      orientation, int role) const
    ritual = (
        'ritual_ZNK19QAbstractProxyModel10headerDataEiN2Qt11OrientationEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel10headerDataEiN2Qt11Orientati'
          'onEi')
    address = self.uglySide.call(ritual, section, orientation.value, role)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  def itemData(self, index: QModelIndex) -> QMap[int, QVariant]:
    """
    Calls Qt's 'QMap<int, QVariant> QAbstractProxyModel::itemData(const
    QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#itemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QMap[int, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'index' is a valid index of another model.
    """
    #  QMap<int, QVariant> QAbstractProxyModel::itemData(const QModelIndex
    #      &index) const
    self._refuseOtherModelIndex(index, 'itemData')
    ritual = 'ritual_ZNK19QAbstractProxyModel8itemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel8itemDataERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QVariant
    return QMap[int, QVariant]._cuteOwning(address)

  @overload(QModelIndex)
  def flags(self, index: QModelIndex) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QAbstractProxyModel::flags(const QModelIndex
    &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#flags

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.

    Raises
    ------

    ValueError
      'index' is a valid index of another model.
    """
    #  Qt::ItemFlags QAbstractProxyModel::flags(const QModelIndex &index)
    #      const
    self._refuseOtherModelIndex(index, 'flags')
    ritual = 'ritual_ZNK19QAbstractProxyModel5flagsERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel5flagsERK11QModelIndex'
    return Qt.ItemFlags(self.uglySide.call(ritual, self._valueOf(index)))

  @overload(QModelIndex)
  def buddy(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractProxyModel::buddy(const QModelIndex
    &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#buddy

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'index' is a valid index of another model.
    """
    #  QModelIndex QAbstractProxyModel::buddy(const QModelIndex &index) const
    self._refuseOtherModelIndex(index, 'buddy')
    ritual = 'ritual_ZNK19QAbstractProxyModel5buddyERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel5buddyERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def canFetchMore(self, parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::canFetchMore(const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#canFetchMore

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    ValueError
      'parent' is a valid index of another model.
    """
    #  bool QAbstractProxyModel::canFetchMore(const QModelIndex &parent)
    #      const
    self._refuseOtherModelIndex(parent, 'canFetchMore')
    ritual = 'ritual_ZNK19QAbstractProxyModel12canFetchMoreERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel12canFetchMoreERK11QModelInde'
          'x')
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload(QModelIndex)
  def span(self, index: QModelIndex) -> QSize:
    """
    Calls Qt's 'QSize QAbstractProxyModel::span(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#span

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'index' is a valid index of another model.
    """
    #  QSize QAbstractProxyModel::span(const QModelIndex &index) const
    self._refuseOtherModelIndex(index, 'span')
    ritual = 'ritual_ZNK19QAbstractProxyModel4spanERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel4spanERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QSize
    return QSize._cuteOwning(address)

  @overload()
  @overload(QModelIndex)
  def hasChildren(self, parent: Optional[QModelIndex] = None) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::hasChildren(const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#hasChildren

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.

    Raises
    ------

    ValueError
      'parent' is a valid index of another model.
    """
    #  bool QAbstractProxyModel::hasChildren(const QModelIndex &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    self._refuseOtherModelIndex(parent, 'hasChildren')
    ritual = 'ritual_ZNK19QAbstractProxyModel11hasChildrenERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel11hasChildrenERK11QModelIndex')
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload(int, int, QModelIndex)
  def sibling(self, row: int, column: int, idx: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractProxyModel::sibling(int row, int column,
    const QModelIndex &idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#sibling

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'idx' is a valid index of another model.
    """
    #  QModelIndex QAbstractProxyModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self._refuseOtherModelIndex(idx, 'sibling')
    ritual = 'ritual_ZNK19QAbstractProxyModel7siblingEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel7siblingEiiRK11QModelIndex')
    address = self.uglySide.call(ritual, row, column, self._valueOf(idx))
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QList[QModelIndex])
  def mimeData(self, indexes: QList[QModelIndex]) -> Optional[QMimeData]:
    """
    Calls Qt's 'QMimeData *QAbstractProxyModel::mimeData(const
    QModelIndexList &indexes) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#mimeData

    Parameters
    ----------

    indexes : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QMimeData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMimeData *QAbstractProxyModel::mimeData(const QModelIndexList
    #      &indexes) const
    ritual = (
        'ritual_ZNK19QAbstractProxyModel8mimeDataERK5QListI11QModelIndexE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel8mimeDataERK5QListI11QModelIn'
          'dexE')
    address = self.uglySide.call(ritual, self._valueOf(indexes))
    from . import QMimeData
    return QMimeData._cuteAt(address)

  @overload(QMimeData, Qt.DropAction, int, int, QModelIndex)
  def canDropMimeData(
      self,
      data: QMimeData,
      action: Qt.DropAction,
      row: int,
      column: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::canDropMimeData(const QMimeData
    *data, Qt::DropAction action, int row, int column, const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#canDropMimeData

    Parameters
    ----------

    data : QMimeData
      Passed on as the address of its C++ object.

    action : Qt.DropAction
      Passed on as its number.

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    ValueError
      'parent' is a valid index of another model.
    """
    #  bool QAbstractProxyModel::canDropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent) const
    self._refuseOtherModelIndex(parent, 'canDropMimeData')
    ritual = (
        'ritual_ZNK19QAbstractProxyModel15canDropMimeDataEPK9QMimeDataN2Qt1'
        '0DropActionEiiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QAbstractProxyModel15canDropMimeDataEPK9QMimeDat'
          'aN2Qt10DropActionEiiRK11QModelIndex')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  def mimeTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QAbstractProxyModel::mimeTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#mimeTypes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QAbstractProxyModel::mimeTypes() const
    ritual = 'ritual_ZNK19QAbstractProxyModel9mimeTypesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel9mimeTypesEv'
    address = self.uglySide.call(ritual)
    return QStringList._cuteOwning(address)

  def supportedDragActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QAbstractProxyModel::supportedDragActions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#supportedDragActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QAbstractProxyModel::supportedDragActions() const
    ritual = 'ritual_ZNK19QAbstractProxyModel20supportedDragActionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel20supportedDragActionsEv'
    return Qt.DropActions(self.uglySide.call(ritual))

  def supportedDropActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QAbstractProxyModel::supportedDropActions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#supportedDropActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QAbstractProxyModel::supportedDropActions() const
    ritual = 'ritual_ZNK19QAbstractProxyModel20supportedDropActionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel20supportedDropActionsEv'
    return Qt.DropActions(self.uglySide.call(ritual))

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> QAbstractProxyModel::roleNames()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QAbstractProxyModel::roleNames() const
    ritual = 'ritual_ZNK19QAbstractProxyModel9roleNamesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QAbstractProxyModel9roleNamesEv'
    address = self.uglySide.call(ritual)
    from . import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @overload(int, int, object)
  def createSourceIndex(
      self,
      row: int,
      col: int,
      internalPtr: object,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractProxyModel::createSourceIndex(int row,
    int col, void *internalPtr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#createSourceIndex

    Parameters
    ----------

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.

    internalPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QAbstractProxyModel::createSourceIndex(int row, int col,
    #      void *internalPtr) const
    internalPtr = self._memoryOf(internalPtr, None, True)
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractProxyModel17createSourceIndexEiiPv',
        row, col, internalPtr[0],
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractItemModel)
  @overload(NoneType)
  def setSourceModel(
      self,
      sourceModel: Optional[QAbstractItemModel],
  ) -> None:
    """
    Calls Qt's 'void QAbstractProxyModel::setSourceModel(QAbstractItemModel
    *sourceModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#setSourceModel

    Parameters
    ----------

    sourceModel : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractProxyModel::setSourceModel(QAbstractItemModel
    #      *sourceModel)
    ritual = (
        'ritual_ZN19QAbstractProxyModel14setSourceModelEP18QAbstractItemMod'
        'el')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QAbstractProxyModel14setSourceModelEP18QAbstractI'
          'temModel')
    self.uglySide.call(ritual, self._addressOf(sourceModel))

  @overload(QModelIndex, QVariant)
  @overload(QModelIndex, QVariant, int)
  def setData(
      self,
      index: QModelIndex,
      value: QVariant,
      role: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::setData(const QModelIndex &index,
    const QVariant &value, int role)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#setData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 2.

    Raises
    ------

    ValueError
      'index' is a valid index of another model.
    """
    #  bool QAbstractProxyModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    self._refuseOtherModelIndex(index, 'setData')
    ritual = (
        'ritual_ZN19QAbstractProxyModel7setDataERK11QModelIndexRK8QVarianti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QAbstractProxyModel7setDataERK11QModelIndexRK8QVa'
          'rianti')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(value), role,
    )

  @overload(QModelIndex, QMap[int, QVariant])
  def setItemData(
      self,
      index: QModelIndex,
      roles: QMap[int, QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::setItemData(const QModelIndex
    &index, const QMap<int, QVariant> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#setItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : QMap[int, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Raises
    ------

    ValueError
      'index' is a valid index of another model.
    """
    #  bool QAbstractProxyModel::setItemData(const QModelIndex &index, const
    #      QMap<int, QVariant> &roles)
    self._refuseOtherModelIndex(index, 'setItemData')
    ritual = (
        'ritual_ZN19QAbstractProxyModel11setItemDataERK11QModelIndexRK4QMap'
        'Ii8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QAbstractProxyModel11setItemDataERK11QModelIndexR'
          'K4QMapIi8QVariantE')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(roles),
    )

  @overload(int, Qt.Orientation, QVariant)
  @overload(int, Qt.Orientation, QVariant, int)
  def setHeaderData(
      self,
      section: int,
      orientation: Qt.Orientation,
      value: QVariant,
      role: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::setHeaderData(int section,
    Qt::Orientation orientation, const QVariant &value, int role)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#setHeaderData

    Parameters
    ----------

    section : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 2.
    """
    #  bool QAbstractProxyModel::setHeaderData(int section, Qt::Orientation
    #      orientation, const QVariant &value, int role)
    ritual = (
        'ritual_ZN19QAbstractProxyModel13setHeaderDataEiN2Qt11OrientationER'
        'K8QVarianti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QAbstractProxyModel13setHeaderDataEiN2Qt11Orienta'
          'tionERK8QVarianti')
    return self.uglySide.call(
        ritual, section, orientation.value, self._valueOf(value), role,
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
    Calls Qt's 'QAbstractProxyModel::QAbstractProxyModel(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#QAbstractProxyModel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractProxyModel::QAbstractProxyModel(QObject *parent)
    self._noteCreation(QAbstractProxyModel, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QAbstractProxyModelC1EP7QObject',
        self._addressOf(parent),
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

  def submit(self) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::submit()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#submit
    """
    #  bool QAbstractProxyModel::submit()
    ritual = 'ritual_ZN19QAbstractProxyModel6submitEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QAbstractProxyModel6submitEv'
    return self.uglySide.call(ritual)

  def revert(self) -> None:
    """
    Calls Qt's 'void QAbstractProxyModel::revert()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#revert
    """
    #  void QAbstractProxyModel::revert()
    ritual = 'ritual_ZN19QAbstractProxyModel6revertEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QAbstractProxyModel6revertEv'
    self.uglySide.call(ritual)

  @overload(QModelIndex)
  def clearItemData(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::clearItemData(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#clearItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    ValueError
      'index' is a valid index of another model.
    """
    #  bool QAbstractProxyModel::clearItemData(const QModelIndex &index)
    self._refuseOtherModelIndex(index, 'clearItemData')
    ritual = 'ritual_ZN19QAbstractProxyModel13clearItemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QAbstractProxyModel13clearItemDataERK11QModelInde'
          'x')
    return self.uglySide.call(ritual, self._valueOf(index))

  @overload(QModelIndex)
  def fetchMore(self, parent: QModelIndex) -> None:
    """
    Calls Qt's 'void QAbstractProxyModel::fetchMore(const QModelIndex
    &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#fetchMore

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    ValueError
      'parent' is a valid index of another model.
    """
    #  void QAbstractProxyModel::fetchMore(const QModelIndex &parent)
    self._refuseOtherModelIndex(parent, 'fetchMore')
    ritual = 'ritual_ZN19QAbstractProxyModel9fetchMoreERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QAbstractProxyModel9fetchMoreERK11QModelIndex'
    self.uglySide.call(ritual, self._valueOf(parent))

  @overload(int)
  @overload(int, Qt.SortOrder)
  def sort(
      self,
      column: int,
      order: Qt.SortOrder = Qt.SortOrder.AscendingOrder,
  ) -> None:
    """
    Calls Qt's 'void QAbstractProxyModel::sort(int column, Qt::SortOrder
    order)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractproxymodel.html#sort

    Parameters
    ----------

    column : int
      Passed on as it is.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.AscendingOrder.
    """
    #  void QAbstractProxyModel::sort(int column, Qt::SortOrder order)
    ritual = 'ritual_ZN19QAbstractProxyModel4sortEiN2Qt9SortOrderE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QAbstractProxyModel4sortEiN2Qt9SortOrderE'
    self.uglySide.call(ritual, column, order.value)

  @overload(QMimeData, Qt.DropAction, int, int, QModelIndex)
  @overload(NoneType, Qt.DropAction, int, int, QModelIndex)
  def dropMimeData(
      self,
      data: Optional[QMimeData],
      action: Qt.DropAction,
      row: int,
      column: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractProxyModel::dropMimeData(const QMimeData *data,
    Qt::DropAction action, int row, int column, const QModelIndex &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodel.html#dropMimeData

    Parameters
    ----------

    data : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action : Qt.DropAction
      Passed on as its number.

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    ValueError
      'parent' is a valid index of another model.
    """
    #  bool QAbstractProxyModel::dropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent)
    self._refuseOtherModelIndex(parent, 'dropMimeData')
    ritual = (
        'ritual_ZN19QAbstractProxyModel12dropMimeDataEPK9QMimeDataN2Qt10Dro'
        'pActionEiiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QAbstractProxyModel12dropMimeDataEPK9QMimeDataN2Q'
          't10DropActionEiiRK11QModelIndex')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  def sourceModelChanged(self) -> None:
    """
    Qt's 'void QAbstractProxyModel::sourceModelChanged(QPrivateSignal a0)':
    an eldritch signal. C++ lets the class alone emit it, so no ritual does;
    emitting it from Python goes through Qt's meta-object, see
    'Signal.emitThroughMeta'. A program connects to it as to any signal.
    """
    Signal.emitThroughMeta(self, 'sourceModelChanged')

  def bindableSourceModel(self) -> QBindable:
    """
    Gives the binding of the property 'sourceModel', as Qt's
    'QBindable<QAbstractItemModel *>
    QAbstractProxyModel::bindableSourceModel()' does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'sourceModel')
