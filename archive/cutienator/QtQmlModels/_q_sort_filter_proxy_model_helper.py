"""
QSortFilterProxyModelHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSortFilterProxyModelHelper to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QAbstractProxyModel, QModelIndex, QVariant
  from . import QQmlSortFilterProxyModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QQmlSortFilterProxyModel = WAIT['QQmlSortFilterProxyModel']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSortFilterProxyModelHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSortFilterProxyModelHelper: a plain Python object
  standing in front of one C++ QSortFilterProxyModelHelper.

  What exists
  -----------

  Every function of Qt's QSortFilterProxyModelHelper that has a ritual and
  that Python can call so far, 37 names in all: 'setProperties',
  'qListToSet', 'can_create_mapping', 'remove_from_mapping',
  'clearSourceIndexMapping', 'source_to_proxy',
  'build_source_to_proxy_mapping', 'proxy_to_source',
  'updateChildrenMapping', 'proxy_item_range', 'filter_changed',
  'handle_filter_changed', 'insert_source_items', 'source_items_inserted',
  'source_items_about_to_be_removed', 'source_items_removed',
  'remove_source_items', 'remove_proxy_interval', 'sort', 'proxyModel',
  'beginInsertRows', 'beginInsertColumns', 'endInsertRows',
  'endInsertColumns', 'beginRemoveRows', 'beginRemoveColumns',
  'endRemoveRows', 'endRemoveColumns', 'beginResetModel', 'endResetModel',
  'changePersistentIndexList', 'filterAcceptsRowInternal',
  'filterAcceptsRow', 'filterAcceptsColumnInternal', 'filterAcceptsColumn',
  'sort_source_rows', 'lessThan'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSortFilterProxyModelHelper::~QSortFilterProxyModelHelper()': the
    destructor: Python never removes a C++ QSortFilterProxyModelHelper.
  - Qt's 'QModelIndexPairList
    QSortFilterProxyModelHelper::store_persistent_indexes() const': gives a
    type Python has no way to take yet.
  - Qt's 'void QSortFilterProxyModelHelper::update_persistent_indexes(const
    QModelIndexPairList &source_indexes)': names 'QModelIndexPairList', which
    has no cute class yet.
  - Qt's 'QList<std::pair<int, int>>
    QSortFilterProxyModelHelper::proxy_intervals_for_source_items(const
    QList<int> &source_to_proxy, const QList<int> &source_items) const':
    gives a type Python has no way to take yet.
  - Qt's 'QList<std::pair<int, QList<int>>>
    QSortFilterProxyModelHelper::proxy_intervals_for_source_items_to_add(
    const QList<int> &a0, const QList<int> &a1, const QModelIndex &a2,
    Direction a3) const': gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  4 of the 47 functions Qt declares: 4 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QSortFilterProxyModelHelper is created at the first use, not by
    'QSortFilterProxyModelHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSortFilterProxyModelHelper.
  - Each name of Qt's QSortFilterProxyModelHelper that has no cute function
    yet, 'createIndex', 'create_mapping', 'create_mapping_recursive',
    'index_to_iterator', 'proxy_intervals_for_source_items',
    'proxy_intervals_for_source_items_to_add', 'store_persistent_indexes',
    'update_persistent_indexes', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSortFilterProxyModelHelper, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Direction(CuteNum):
    """
    The enum 'QSortFilterProxyModelHelper::Direction' of Qt, with the 3 names
    Qt gives in it.
    """

    Rows = Kee[int](1)
    Columns = Kee[int](2)
    Both = Kee[int](3)

  #  The classes Qt writes inside QSortFilterProxyModelHelper, each a class
  #  in here as in C++.

  class Mapping(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSortFilterProxyModelHelper::Mapping: a plain
    Python object standing in front of one C++
    QSortFilterProxyModelHelper::Mapping.

    C++ hands a QSortFilterProxyModelHelper::Mapping around as a copy, so
    every C++ QSortFilterProxyModelHelper::Mapping behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSortFilterProxyModelHelper::Mapping yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSortFilterProxyModelHelper::Mapping that Python can read are attributes,
    6 in all: 'source_rows', 'source_columns', 'proxy_rows', 'proxy_columns',
    'mapped_children', 'source_parent'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSortFilterProxyModelHelper::Mapping::~Mapping()': the
      destructor: Python removes its C++ QSortFilterProxyModelHelper::Mapping
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSortFilterProxyModelHelper::Mapping is created at the first
      use, not by 'QSortFilterProxyModelHelper::Mapping(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSortFilterProxyModelHelper::Mapping back gives a
      copy the ritual made for Python, in a new cute
      QSortFilterProxyModelHelper::Mapping.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSortFilterProxyModelHelper::Mapping'

    #  Qt's '~QSortFilterProxyModelHelper::Mapping()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QSortFilterProxyModelHelper::Mapping behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN27QSortFilterProxyModelHelper7MappingD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSortFilterProxyModelHelper::Mapping, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    source_rows = Field()
    source_columns = Field()
    proxy_rows = Field()
    proxy_columns = Field()
    mapped_children = Field()
    source_parent = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @source_rows.GET
    def _getSource_rows(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::source_rows' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSortFilterProxyModelHelper::Mapping. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::source_rows
      address = self.uglySide.call(
          'ritual_get_27QSortFilterProxyModelHelper7Mapping11source_rows',
      )
      return QList[int]._cuteInside(address, self)

    @source_columns.GET
    def _getSource_columns(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::source_columns' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSortFilterProxyModelHelper::Mapping. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::source_columns
      address = self.uglySide.call(
          'ritual_get_27QSortFilterProxyModelHelper7Mapping14source_columns',
      )
      return QList[int]._cuteInside(address, self)

    @proxy_rows.GET
    def _getProxy_rows(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::proxy_rows' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSortFilterProxyModelHelper::Mapping. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::proxy_rows
      address = self.uglySide.call(
          'ritual_get_27QSortFilterProxyModelHelper7Mapping10proxy_rows',
      )
      return QList[int]._cuteInside(address, self)

    @proxy_columns.GET
    def _getProxy_columns(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::proxy_columns' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSortFilterProxyModelHelper::Mapping. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::proxy_columns
      address = self.uglySide.call(
          'ritual_get_27QSortFilterProxyModelHelper7Mapping13proxy_columns',
      )
      return QList[int]._cuteInside(address, self)

    @mapped_children.GET
    def _getMapped_children(self) -> QList[QModelIndex]:
      """
      Reads Qt's data member 'QList<QModelIndex>
      QSortFilterProxyModelHelper::Mapping::mapped_children' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSortFilterProxyModelHelper::Mapping. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<QModelIndex>
      #      QSortFilterProxyModelHelper::Mapping::mapped_children
      address = self.uglySide.call(
          'ritual_get_27QSortFilterProxyModelHelper7Mapping15mapped_childre'
          'n',
      )
      from ..QtCore import QModelIndex
      return QList[QModelIndex]._cuteInside(address, self)

    @source_parent.GET
    def _getSource_parent(self) -> QModelIndex:
      """
      Reads Qt's data member 'QModelIndex
      QSortFilterProxyModelHelper::Mapping::source_parent' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSortFilterProxyModelHelper::Mapping. It keeps this object
      alive while it is held.
      """
      #  reads the data member QModelIndex
      #      QSortFilterProxyModelHelper::Mapping::source_parent
      address = self.uglySide.call(
          'ritual_get_27QSortFilterProxyModelHelper7Mapping13source_parent',
      )
      from ..QtCore import QModelIndex
      return QModelIndex._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @source_rows.SET
    def _setSource_rows(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::source_rows'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('source_rows', value, QList[int])
      #  writes the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::source_rows
      self.uglySide.call(
          'ritual_set_27QSortFilterProxyModelHelper7Mapping11source_rows',
          self._valueOf(value),
      )

    @source_columns.SET
    def _setSource_columns(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::source_columns'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('source_columns', value, QList[int])
      #  writes the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::source_columns
      self.uglySide.call(
          'ritual_set_27QSortFilterProxyModelHelper7Mapping14source_columns',
          self._valueOf(value),
      )

    @proxy_rows.SET
    def _setProxy_rows(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::proxy_rows'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('proxy_rows', value, QList[int])
      #  writes the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::proxy_rows
      self.uglySide.call(
          'ritual_set_27QSortFilterProxyModelHelper7Mapping10proxy_rows',
          self._valueOf(value),
      )

    @proxy_columns.SET
    def _setProxy_columns(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QSortFilterProxyModelHelper::Mapping::proxy_columns'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('proxy_columns', value, QList[int])
      #  writes the data member QList<int>
      #      QSortFilterProxyModelHelper::Mapping::proxy_columns
      self.uglySide.call(
          'ritual_set_27QSortFilterProxyModelHelper7Mapping13proxy_columns',
          self._valueOf(value),
      )

    @mapped_children.SET
    def _setMapped_children(self, value: QList[QModelIndex]) -> None:
      """
      Writes Qt's data member 'QList<QModelIndex>
      QSortFilterProxyModelHelper::Mapping::mapped_children'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QModelIndex
      if isinstance(value, (list, tuple)):
        value = QList[QModelIndex](value)
      if not isinstance(value, QList[QModelIndex]):
        raise TypeException('mapped_children', value, QList[QModelIndex])
      #  writes the data member QList<QModelIndex>
      #      QSortFilterProxyModelHelper::Mapping::mapped_children
      self.uglySide.call(
          'ritual_set_27QSortFilterProxyModelHelper7Mapping15mapped_childre'
          'n',
          self._valueOf(value),
      )

    @source_parent.SET
    def _setSource_parent(self, value: QModelIndex) -> None:
      """
      Writes Qt's data member 'QModelIndex
      QSortFilterProxyModelHelper::Mapping::source_parent'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QModelIndex
      if not isinstance(value, QModelIndex):
        raise TypeException('source_parent', value, QModelIndex)
      #  writes the data member QModelIndex
      #      QSortFilterProxyModelHelper::Mapping::source_parent
      self.uglySide.call(
          'ritual_set_27QSortFilterProxyModelHelper7Mapping13source_parent',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Mapping:
      """
      Gives a new QSortFilterProxyModelHelper::Mapping made by Qt's copy
      constructor: a C++ QSortFilterProxyModelHelper::Mapping of its own,
      which Python owns, holding what this one holds.
      """
      return QSortFilterProxyModelHelper.Mapping(self)

    def __deepcopy__(self, memo: dict) -> Mapping:
      """As '__copy__': C++ copies a QSortFilterProxyModelHelper::Mapping whole."""
      return QSortFilterProxyModelHelper.Mapping(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSortFilterProxyModelHelper::Mapping::Mapping()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsortfilterproxymodelhelper-mapping.html#Mapping
      """
      #  QSortFilterProxyModelHelper::Mapping::Mapping()
      self._noteCreation(
          QSortFilterProxyModelHelper.Mapping, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN27QSortFilterProxyModelHelper7MappingC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSortFilterProxyModelHelper.Mapping) -> None:
      """
      Notes what was given, for Qt's
      'QSortFilterProxyModelHelper::Mapping::Mapping(const
      QSortFilterProxyModelHelper::Mapping &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsortfilterproxymodelhelper-mapping.html#Mapping

      Parameters
      ----------

      other : QSortFilterProxyModelHelper.Mapping
        Passed on as a value: Qt reads the C++
        QSortFilterProxyModelHelper::Mapping, which stays Python's own.
      """
      #  QSortFilterProxyModelHelper::Mapping::Mapping(const
      #      QSortFilterProxyModelHelper::Mapping &other)
      self._noteCreation(
          QSortFilterProxyModelHelper.Mapping, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN27QSortFilterProxyModelHelper7MappingC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVariant, QQmlSortFilterProxyModel, QModelIndex)
  @overload(QVariant, NoneType, QModelIndex)
  @overload(NoneType, QQmlSortFilterProxyModel, QModelIndex)
  @overload(NoneType, NoneType, QModelIndex)
  def setProperties(
      target: Optional[QVariant],
      proxyModel: Optional[QQmlSortFilterProxyModel],
      sourceIndex: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::setProperties(QVariant
    *target, const QQmlSortFilterProxyModel *proxyModel, const QModelIndex
    &sourceIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#setProperties

    Parameters
    ----------

    target : Optional[QVariant]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    proxyModel : Optional[QQmlSortFilterProxyModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sourceIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QSortFilterProxyModelHelper::setProperties(QVariant *target,
    #      const QQmlSortFilterProxyModel *proxyModel, const QModelIndex
    #      &sourceIndex)
    Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN27QSortFilterProxyModelHelper13setPropertiesEP8QVariantPK'
        '24QQmlSortFilterProxyModelRK11QModelIndex',
        CuteMixin._addressOf(target), CuteMixin._addressOf(proxyModel),
        CuteMixin._valueOf(sourceIndex),
    )

  @staticmethod
  @overload(QList[int])
  def qListToSet(vector: QList[int]) -> QSet[int]:
    """
    Calls Qt's 'QSet<int> QSortFilterProxyModelHelper::qListToSet(const
    QList<int> &vector)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#qListToSet

    Parameters
    ----------

    vector : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QSet[int]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<int> QSortFilterProxyModelHelper::qListToSet(const QList<int>
    #      &vector)
    address = Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN27QSortFilterProxyModelHelper10qListToSetERK5QListIiE',
        CuteMixin._valueOf(vector),
    )
    return QSet[int]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSortFilterProxyModelHelper'

  #  A C++ QSortFilterProxyModelHelper Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSortFilterProxyModelHelper'

  #  The functions Qt calls itself that QSortFilterProxyModelHelper is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'handle_filter_changed': (
          'QSet<int> '
          'QSortFilterProxyModelHelper::handle_filter_changed(QList<int> '
          '&, QList<int> &, const QModelIndex &, Direction)',
      ),
      'insert_source_items': (
          'void '
          'QSortFilterProxyModelHelper::insert_source_items(QList<int> &, '
          'QList<int> &, const QList<int> &, const QModelIndex &, '
          'Direction, bool)',
      ),
      'remove_source_items': (
          'void '
          'QSortFilterProxyModelHelper::remove_source_items(QList<int> &, '
          'QList<int> &, const QList<int> &, const QModelIndex &, '
          'Direction, bool)',
      ),
      'remove_proxy_interval': (
          'void '
          'QSortFilterProxyModelHelper::remove_proxy_interval(QList<int> '
          '&, QList<int> &, int, int, const QModelIndex &, Direction, bool)',
      ),
      'proxy_intervals_for_source_items': (
          'QList<std::pair<int, int>> '
          'QSortFilterProxyModelHelper::proxy_intervals_for_source_items(co'
          'nst QList<int> &, const QList<int> &) const',
      ),
      'proxy_intervals_for_source_items_to_add': (
          'QList<std::pair<int, QList<int>>> '
          'QSortFilterProxyModelHelper::proxy_intervals_for_source_items_to'
          '_add(const QList<int> &, const QList<int> &, const QModelIndex '
          '&, Direction) const',
      ),
      'createIndex': (
          'QModelIndex QSortFilterProxyModelHelper::createIndex(int, int, '
          'IndexMap::const_iterator) const',
      ),
      'sort_source_rows': (
          'void QSortFilterProxyModelHelper::sort_source_rows(QList<int> '
          '&, const QModelIndex &) const',
      ),
  }

  #  The functions Qt calls itself that QSortFilterProxyModelHelper is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'filter_changed': (
          ('_ZN27QSortFilterProxyModelHelper14filter_changedENS_9DirectionE'
           'RK11QModelIndex',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtQmlModels:QSortFilterProxyModelHelper.Direction'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'source_items_inserted': (
          ('_ZN27QSortFilterProxyModelHelper21source_items_insertedERK11QMo'
           'delIndexiiNS_9DirectionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'enum',
                'QtQmlModels:QSortFilterProxyModelHelper.Direction'),
           )),
      ),
      'source_items_about_to_be_removed': (
          ('_ZN27QSortFilterProxyModelHelper32source_items_about_to_be_remo'
           'vedERK11QModelIndexiiNS_9DirectionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'enum',
                'QtQmlModels:QSortFilterProxyModelHelper.Direction'),
           )),
      ),
      'source_items_removed': (
          ('_ZN27QSortFilterProxyModelHelper20source_items_removedERK11QMod'
           'elIndexiiNS_9DirectionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'enum',
                'QtQmlModels:QSortFilterProxyModelHelper.Direction'),
           )),
      ),
      'sort': (
          ('_ZN27QSortFilterProxyModelHelper4sortEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'proxyModel': (
          ('_ZNK27QSortFilterProxyModelHelper10proxyModelEv',
           ('address', 'address', 'QtCore:QAbstractProxyModel'),
           ()),
      ),
      'beginInsertRows': (
          ('_ZN27QSortFilterProxyModelHelper15beginInsertRowsERK11QModelInd'
           'exii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'beginInsertColumns': (
          ('_ZN27QSortFilterProxyModelHelper18beginInsertColumnsERK11QModel'
           'Indexii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'endInsertRows': (
          ('_ZN27QSortFilterProxyModelHelper13endInsertRowsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'endInsertColumns': (
          ('_ZN27QSortFilterProxyModelHelper16endInsertColumnsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'beginRemoveRows': (
          ('_ZN27QSortFilterProxyModelHelper15beginRemoveRowsERK11QModelInd'
           'exii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'beginRemoveColumns': (
          ('_ZN27QSortFilterProxyModelHelper18beginRemoveColumnsERK11QModel'
           'Indexii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'endRemoveRows': (
          ('_ZN27QSortFilterProxyModelHelper13endRemoveRowsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'endRemoveColumns': (
          ('_ZN27QSortFilterProxyModelHelper16endRemoveColumnsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'beginResetModel': (
          ('_ZN27QSortFilterProxyModelHelper15beginResetModelEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'endResetModel': (
          ('_ZN27QSortFilterProxyModelHelper13endResetModelEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'changePersistentIndexList': (
          ('_ZN27QSortFilterProxyModelHelper25changePersistentIndexListERK5'
           'QListI11QModelIndexES4_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|QtCore:QModelIndex'),
               ('address', 'list', 'QList|QtCore:QModelIndex'),
           )),
      ),
      'filterAcceptsRowInternal': (
          ('_ZNK27QSortFilterProxyModelHelper24filterAcceptsRowInternalEiRK'
           '11QModelIndex',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'filterAcceptsRow': (
          ('_ZNK27QSortFilterProxyModelHelper16filterAcceptsRowEiRK11QModel'
           'Index',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'filterAcceptsColumnInternal': (
          ('_ZNK27QSortFilterProxyModelHelper27filterAcceptsColumnInternalE'
           'iRK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'filterAcceptsColumn': (
          ('_ZNK27QSortFilterProxyModelHelper19filterAcceptsColumnEiRK11QMo'
           'delIndex',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'lessThan': (
          ('_ZNK27QSortFilterProxyModelHelper8lessThanERK11QModelIndexS2_',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'value', 'QtCore:QModelIndex'),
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

  @overload(QModelIndex)
  def can_create_mapping(self, source_parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QSortFilterProxyModelHelper::can_create_mapping(const
    QModelIndex &source_parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QSortFilterProxyModelHelper::can_create_mapping(const QModelIndex
    #      &source_parent) const
    return self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZNK27QSortFilterProxyModelHelper18can_create_mappingERK11QM'
        'odelIndex',
        self._valueOf(source_parent),
    )

  @overload(QModelIndex)
  def source_to_proxy(self, source_index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex
    QSortFilterProxyModelHelper::source_to_proxy(const QModelIndex
    &source_index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#source_to_proxy

    Parameters
    ----------

    source_index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QSortFilterProxyModelHelper::source_to_proxy(const
    #      QModelIndex &source_index) const
    address = self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZNK27QSortFilterProxyModelHelper15source_to_proxyERK11QMode'
        'lIndex',
        self._valueOf(source_index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def proxy_to_source(self, proxy_index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex
    QSortFilterProxyModelHelper::proxy_to_source(const QModelIndex
    &proxy_index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#proxy_to_source

    Parameters
    ----------

    proxy_index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QSortFilterProxyModelHelper::proxy_to_source(const
    #      QModelIndex &proxy_index) const
    address = self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZNK27QSortFilterProxyModelHelper15proxy_to_sourceERK11QMode'
        'lIndex',
        self._valueOf(proxy_index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @abstract
  def proxyModel(self) -> Optional[QAbstractProxyModel]:
    """
    Qt's 'const QAbstractProxyModel
    *QSortFilterProxyModelHelper::proxyModel() const', an abstract method: a
    class built on QSortFilterProxyModelHelper writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#proxyModel

    Returns
    -------

    Optional[QAbstractProxyModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(int, QModelIndex)
  def filterAcceptsRowInternal(
      self,
      row: int,
      sourceIndex: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool
    QSortFilterProxyModelHelper::filterAcceptsRowInternal(int a0, const
    QModelIndex &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    row : int
      Passed on as it is.

    sourceIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QSortFilterProxyModelHelper::filterAcceptsRowInternal(int a0,
    #      const QModelIndex &a1) const
    ritual = (
        'ritual_ZNK27QSortFilterProxyModelHelper24filterAcceptsRowInternalE'
        'iRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QSortFilterProxyModelHelper24filterAcceptsRowInt'
          'ernalEiRK11QModelIndex')
    return self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        row, self._valueOf(sourceIndex),
    )

  @overload(int, QModelIndex)
  def filterAcceptsRow(self, a0: int, a1: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QSortFilterProxyModelHelper::filterAcceptsRow(int a0,
    const QModelIndex &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#filterAcceptsRow

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    a1 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QSortFilterProxyModelHelper::filterAcceptsRow(int a0, const
    #      QModelIndex &a1) const
    ritual = (
        'ritual_ZNK27QSortFilterProxyModelHelper16filterAcceptsRowEiRK11QMo'
        'delIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QSortFilterProxyModelHelper16filterAcceptsRowEiR'
          'K11QModelIndex')
    return self._callAs(
        'QSortFilterProxyModelHelper', ritual, a0, self._valueOf(a1),
    )

  @overload(int, QModelIndex)
  def filterAcceptsColumnInternal(
      self,
      row: int,
      sourceIndex: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool
    QSortFilterProxyModelHelper::filterAcceptsColumnInternal(int a0, const
    QModelIndex &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    row : int
      Passed on as it is.

    sourceIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QSortFilterProxyModelHelper::filterAcceptsColumnInternal(int a0,
    #      const QModelIndex &a1) const
    ritual = (
        'ritual_ZNK27QSortFilterProxyModelHelper27filterAcceptsColumnIntern'
        'alEiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QSortFilterProxyModelHelper27filterAcceptsColumn'
          'InternalEiRK11QModelIndex')
    return self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        row, self._valueOf(sourceIndex),
    )

  @overload(int, QModelIndex)
  def filterAcceptsColumn(self, a0: int, a1: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QSortFilterProxyModelHelper::filterAcceptsColumn(int a0,
    const QModelIndex &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    a1 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QSortFilterProxyModelHelper::filterAcceptsColumn(int a0, const
    #      QModelIndex &a1) const
    ritual = (
        'ritual_ZNK27QSortFilterProxyModelHelper19filterAcceptsColumnEiRK11'
        'QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QSortFilterProxyModelHelper19filterAcceptsColumn'
          'EiRK11QModelIndex')
    return self._callAs(
        'QSortFilterProxyModelHelper', ritual, a0, self._valueOf(a1),
    )

  @overload(QModelIndex, QModelIndex)
  def lessThan(self, a0: QModelIndex, a1: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QSortFilterProxyModelHelper::lessThan(const QModelIndex
    &a0, const QModelIndex &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#lessThan

    Parameters
    ----------

    a0 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    a1 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QSortFilterProxyModelHelper::lessThan(const QModelIndex &a0,
    #      const QModelIndex &a1) const
    ritual = (
        'ritual_ZNK27QSortFilterProxyModelHelper8lessThanERK11QModelIndexS2'
        '_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QSortFilterProxyModelHelper8lessThanERK11QModelI'
          'ndexS2_')
    return self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(a0), self._valueOf(a1),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSortFilterProxyModelHelper::QSortFilterProxyModelHelper()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html
    """
    #  QSortFilterProxyModelHelper::QSortFilterProxyModelHelper()
    self._noteCreation(QSortFilterProxyModelHelper, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN27QSortFilterProxyModelHelperC1Ev',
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

  @overload(QModelIndex)
  def remove_from_mapping(self, source_parent: QModelIndex) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::remove_from_mapping(const
    QModelIndex &source_parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QSortFilterProxyModelHelper::remove_from_mapping(const
    #      QModelIndex &source_parent)
    self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZN27QSortFilterProxyModelHelper19remove_from_mappingERK11QM'
        'odelIndex',
        self._valueOf(source_parent),
    )

  def clearSourceIndexMapping(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::clearSourceIndexMapping()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html
    """
    #  void QSortFilterProxyModelHelper::clearSourceIndexMapping()
    self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZN27QSortFilterProxyModelHelper23clearSourceIndexMappingEv',
    )

  @overload(QList[int], QList[int])
  @overload(QList[int], QList[int], int)
  def build_source_to_proxy_mapping(
      self,
      proxy_to_source: QList[int],
      source_to_proxy: QList[int],
      start: int = 0,
  ) -> Tuple[QList[int], QList[int]]:
    """
    Calls Qt's 'void
    QSortFilterProxyModelHelper::build_source_to_proxy_mapping(QList<int>
    &proxy_to_source, QList<int> &source_to_proxy, int start) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    proxy_to_source : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    source_to_proxy : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    start : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    Tuple[QList[int], QList[int]]
      What Qt left in 'proxy_to_source' and 'source_to_proxy', in that order.
    """
    #  void QSortFilterProxyModelHelper::build_source_to_proxy_mapping(
    #      QList<int> &proxy_to_source, QList<int> &source_to_proxy, int
    #      start) const
    self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZNK27QSortFilterProxyModelHelper29build_source_to_proxy_map'
        'pingER5QListIiES2_i',
        self._valueOf(proxy_to_source), self._valueOf(source_to_proxy),
        start,
    )
    return proxy_to_source, source_to_proxy

  @overload(QModelIndex, Mapping, Direction, int, int, int, bool)
  @overload(QModelIndex, NoneType, Direction, int, int, int, bool)
  def updateChildrenMapping(
      self,
      source_parent: QModelIndex,
      parent_mapping: Optional[Mapping],
      direction: Direction,
      start: int,
      end: int,
      delta_item_count: int,
      remove: bool,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::updateChildrenMapping(const
    QModelIndex &source_parent, Mapping *parent_mapping, Direction direction,
    int start, int end, int delta_item_count, bool remove)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    parent_mapping : Optional[Mapping]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    direction : Direction
      Passed on as its number.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    delta_item_count : int
      Passed on as it is.

    remove : bool
      Passed on as it is.
    """
    #  void QSortFilterProxyModelHelper::updateChildrenMapping(const
    #      QModelIndex &source_parent, Mapping *parent_mapping, Direction
    #      direction, int start, int end, int delta_item_count, bool remove)
    self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZN27QSortFilterProxyModelHelper21updateChildrenMappingERK11'
        'QModelIndexPNS_7MappingENS_9DirectionEiiib',
        self._valueOf(source_parent), self._addressOf(parent_mapping),
        direction.value, start, end, delta_item_count, remove,
    )

  @overload(QList[int], QList[int], int, int)
  def proxy_item_range(
      self,
      source_to_proxy: QList[int],
      source_items: QList[int],
      proxy_low: int,
      proxy_high: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::proxy_item_range(const
    QList<int> &source_to_proxy, const QList<int> &source_items, int
    &proxy_low, int &proxy_high) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#proxy_item_range

    Parameters
    ----------

    source_to_proxy : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    source_items : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    proxy_low : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    proxy_high : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'proxy_low' and 'proxy_high', in that order.
    """
    #  void QSortFilterProxyModelHelper::proxy_item_range(const QList<int>
    #      &source_to_proxy, const QList<int> &source_items, int &proxy_low,
    #      int &proxy_high) const
    proxy_low = ctypes.c_int(proxy_low)
    proxy_high = ctypes.c_int(proxy_high)
    self._callAs(
        'QSortFilterProxyModelHelper',
        'ritual_ZNK27QSortFilterProxyModelHelper16proxy_item_rangeERK5QList'
        'IiES3_RiS4_',
        self._valueOf(source_to_proxy), self._valueOf(source_items),
        ctypes.addressof(proxy_low), ctypes.addressof(proxy_high),
    )
    return proxy_low.value, proxy_high.value

  @overload()
  @overload(Direction)
  @overload(Direction, QModelIndex)
  def filter_changed(
      self,
      dir: Direction = Direction.Both,
      source_parent: Optional[QModelIndex] = None,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::filter_changed(Direction
    dir, const QModelIndex &source_parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#filter_changed

    Parameters
    ----------

    dir : Direction
      Passed on as its number. May be left out, as in Qt: it is then
      Direction.Both.

    source_parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  void QSortFilterProxyModelHelper::filter_changed(Direction dir, const
    #      QModelIndex &source_parent)
    if source_parent is None:
      from ..QtCore import QModelIndex
      source_parent = QModelIndex()
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper14filter_changedENS_9Directi'
        'onERK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper14filter_changedENS_9D'
          'irectionERK11QModelIndex')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        dir.value, self._valueOf(source_parent),
    )

  @overload(QList[int], QList[int], QModelIndex, Direction)
  def handle_filter_changed(
      self,
      source_to_proxy: QList[int],
      proxy_to_source: QList[int],
      source_parent: QModelIndex,
      direction: Direction,
  ) -> Tuple[QSet[int], QList[int], QList[int]]:
    """
    Calls Qt's 'QSet<int>
    QSortFilterProxyModelHelper::handle_filter_changed(QList<int>
    &source_to_proxy, QList<int> &proxy_to_source, const QModelIndex
    &source_parent, Direction direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_to_proxy : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    proxy_to_source : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    direction : Direction
      Passed on as its number.

    Returns
    -------

    Tuple[QSet[int], QList[int], QList[int]]
      A new cute set around the copy Qt gave back. Python owns it. Then what
      Qt left in 'source_to_proxy' and 'proxy_to_source'.
    """
    #  QSet<int>
    #      QSortFilterProxyModelHelper::handle_filter_changed(QList<int>
    #      &source_to_proxy, QList<int> &proxy_to_source, const QModelIndex
    #      &source_parent, Direction direction)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper21handle_filter_changedER5QL'
        'istIiES2_RK11QModelIndexNS_9DirectionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper21handle_filter_change'
          'dER5QListIiES2_RK11QModelIndexNS_9DirectionE')
    address = self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_to_proxy), self._valueOf(proxy_to_source),
        self._valueOf(source_parent), direction.value,
    )
    given = QSet[int]._cuteOwning(address)
    return given, source_to_proxy, proxy_to_source

  @overload(QList[int], QList[int], QList[int], QModelIndex, Direction)
  @overload(QList[int], QList[int], QList[int], QModelIndex, Direction, bool)
  def insert_source_items(
      self,
      source_to_proxy: QList[int],
      proxy_to_source: QList[int],
      source_items: QList[int],
      source_parent: QModelIndex,
      direction: Direction,
      emit_signal: bool = True,
  ) -> Tuple[QList[int], QList[int]]:
    """
    Calls Qt's 'void
    QSortFilterProxyModelHelper::insert_source_items(QList<int>
    &source_to_proxy, QList<int> &proxy_to_source, const QList<int>
    &source_items, const QModelIndex &source_parent, Direction direction,
    bool emit_signal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_to_proxy : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    proxy_to_source : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    source_items : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    direction : Direction
      Passed on as its number.

    emit_signal : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    Tuple[QList[int], QList[int]]
      What Qt left in 'source_to_proxy' and 'proxy_to_source', in that order.
    """
    #  void QSortFilterProxyModelHelper::insert_source_items(QList<int>
    #      &source_to_proxy, QList<int> &proxy_to_source, const QList<int>
    #      &source_items, const QModelIndex &source_parent, Direction
    #      direction, bool emit_signal)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper19insert_source_itemsER5QLis'
        'tIiES2_RKS1_RK11QModelIndexNS_9DirectionEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper19insert_source_itemsE'
          'R5QListIiES2_RKS1_RK11QModelIndexNS_9DirectionEb')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_to_proxy), self._valueOf(proxy_to_source),
        self._valueOf(source_items), self._valueOf(source_parent),
        direction.value, emit_signal,
    )
    return source_to_proxy, proxy_to_source

  @overload(QModelIndex, int, int, Direction)
  def source_items_inserted(
      self,
      source_parent: QModelIndex,
      start: int,
      end: int,
      direction: Direction,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::source_items_inserted(const
    QModelIndex &source_parent, int start, int end, Direction direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    direction : Direction
      Passed on as its number.
    """
    #  void QSortFilterProxyModelHelper::source_items_inserted(const
    #      QModelIndex &source_parent, int start, int end, Direction
    #      direction)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper21source_items_insertedERK11'
        'QModelIndexiiNS_9DirectionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper21source_items_inserte'
          'dERK11QModelIndexiiNS_9DirectionE')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_parent), start, end, direction.value,
    )

  @overload(QModelIndex, int, int, Direction)
  def source_items_about_to_be_removed(
      self,
      source_parent: QModelIndex,
      start: int,
      end: int,
      direction: Direction,
  ) -> None:
    """
    Calls Qt's 'void
    QSortFilterProxyModelHelper::source_items_about_to_be_removed(const
    QModelIndex &source_parent, int start, int end, Direction direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    direction : Direction
      Passed on as its number.
    """
    #  void QSortFilterProxyModelHelper::source_items_about_to_be_removed(
    #      const QModelIndex &source_parent, int start, int end, Direction
    #      direction)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper32source_items_about_to_be_r'
        'emovedERK11QModelIndexiiNS_9DirectionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper32source_items_about_t'
          'o_be_removedERK11QModelIndexiiNS_9DirectionE')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_parent), start, end, direction.value,
    )

  @overload(QModelIndex, int, int, Direction)
  def source_items_removed(
      self,
      source_parent: QModelIndex,
      start: int,
      end: int,
      direction: Direction,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::source_items_removed(const
    QModelIndex &source_parent, int start, int end, Direction direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    direction : Direction
      Passed on as its number.
    """
    #  void QSortFilterProxyModelHelper::source_items_removed(const
    #      QModelIndex &source_parent, int start, int end, Direction
    #      direction)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper20source_items_removedERK11Q'
        'ModelIndexiiNS_9DirectionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper20source_items_removed'
          'ERK11QModelIndexiiNS_9DirectionE')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_parent), start, end, direction.value,
    )

  @overload(QList[int], QList[int], QList[int], QModelIndex, Direction)
  @overload(QList[int], QList[int], QList[int], QModelIndex, Direction, bool)
  def remove_source_items(
      self,
      source_to_proxy: QList[int],
      proxy_to_source: QList[int],
      source_items: QList[int],
      source_parent: QModelIndex,
      direction: Direction,
      emit_signal: bool = True,
  ) -> Tuple[QList[int], QList[int]]:
    """
    Calls Qt's 'void
    QSortFilterProxyModelHelper::remove_source_items(QList<int>
    &source_to_proxy, QList<int> &proxy_to_source, const QList<int>
    &source_items, const QModelIndex &source_parent, Direction direction,
    bool emit_signal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_to_proxy : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    proxy_to_source : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    source_items : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    direction : Direction
      Passed on as its number.

    emit_signal : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    Tuple[QList[int], QList[int]]
      What Qt left in 'source_to_proxy' and 'proxy_to_source', in that order.
    """
    #  void QSortFilterProxyModelHelper::remove_source_items(QList<int>
    #      &source_to_proxy, QList<int> &proxy_to_source, const QList<int>
    #      &source_items, const QModelIndex &source_parent, Direction
    #      direction, bool emit_signal)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper19remove_source_itemsER5QLis'
        'tIiES2_RKS1_RK11QModelIndexNS_9DirectionEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper19remove_source_itemsE'
          'R5QListIiES2_RKS1_RK11QModelIndexNS_9DirectionEb')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_to_proxy), self._valueOf(proxy_to_source),
        self._valueOf(source_items), self._valueOf(source_parent),
        direction.value, emit_signal,
    )
    return source_to_proxy, proxy_to_source

  @overload(QList[int], QList[int], int, int, QModelIndex, Direction)
  @overload(QList[int], QList[int], int, int, QModelIndex, Direction, bool)
  def remove_proxy_interval(
      self,
      source_to_proxy: QList[int],
      proxy_to_source: QList[int],
      proxy_start: int,
      proxy_end: int,
      proxy_parent: QModelIndex,
      direction: Direction,
      emit_signal: bool = True,
  ) -> Tuple[QList[int], QList[int]]:
    """
    Calls Qt's 'void
    QSortFilterProxyModelHelper::remove_proxy_interval(QList<int>
    &source_to_proxy, QList<int> &proxy_to_source, int proxy_start, int
    proxy_end, const QModelIndex &proxy_parent, Direction direction, bool
    emit_signal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    source_to_proxy : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    proxy_to_source : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    proxy_start : int
      Passed on as it is.

    proxy_end : int
      Passed on as it is.

    proxy_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    direction : Direction
      Passed on as its number.

    emit_signal : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    Tuple[QList[int], QList[int]]
      What Qt left in 'source_to_proxy' and 'proxy_to_source', in that order.
    """
    #  void QSortFilterProxyModelHelper::remove_proxy_interval(QList<int>
    #      &source_to_proxy, QList<int> &proxy_to_source, int proxy_start,
    #      int proxy_end, const QModelIndex &proxy_parent, Direction
    #      direction, bool emit_signal)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper21remove_proxy_intervalER5QL'
        'istIiES2_iiRK11QModelIndexNS_9DirectionEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper21remove_proxy_interva'
          'lER5QListIiES2_iiRK11QModelIndexNS_9DirectionEb')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_to_proxy), self._valueOf(proxy_to_source),
        proxy_start, proxy_end, self._valueOf(proxy_parent), direction.value,
        emit_signal,
    )
    return source_to_proxy, proxy_to_source

  def sort(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::sort()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#sort
    """
    #  void QSortFilterProxyModelHelper::sort()
    ritual = 'ritual_ZN27QSortFilterProxyModelHelper4sortEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QSortFilterProxyModelHelper4sortEv'
    self._callAs('QSortFilterProxyModelHelper', ritual)

  @overload(QModelIndex, int, int)
  def beginInsertRows(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::beginInsertRows(const
    QModelIndex &a0, int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#beginInsertRows

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QSortFilterProxyModelHelper::beginInsertRows(const QModelIndex
    #      &a0, int a1, int a2)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper15beginInsertRowsERK11QModel'
        'Indexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper15beginInsertRowsERK11'
          'QModelIndexii')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(parent), first, last,
    )

  @overload(QModelIndex, int, int)
  def beginInsertColumns(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::beginInsertColumns(const
    QModelIndex &a0, int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QSortFilterProxyModelHelper::beginInsertColumns(const QModelIndex
    #      &a0, int a1, int a2)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper18beginInsertColumnsERK11QMo'
        'delIndexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper18beginInsertColumnsER'
          'K11QModelIndexii')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(parent), first, last,
    )

  def endInsertRows(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::endInsertRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#endInsertRows
    """
    #  void QSortFilterProxyModelHelper::endInsertRows()
    ritual = 'ritual_ZN27QSortFilterProxyModelHelper13endInsertRowsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QSortFilterProxyModelHelper13endInsertRowsEv'
    self._callAs('QSortFilterProxyModelHelper', ritual)

  def endInsertColumns(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::endInsertColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#endInsertColumns
    """
    #  void QSortFilterProxyModelHelper::endInsertColumns()
    ritual = 'ritual_ZN27QSortFilterProxyModelHelper16endInsertColumnsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper16endInsertColumnsEv')
    self._callAs('QSortFilterProxyModelHelper', ritual)

  @overload(QModelIndex, int, int)
  def beginRemoveRows(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::beginRemoveRows(const
    QModelIndex &a0, int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#beginRemoveRows

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QSortFilterProxyModelHelper::beginRemoveRows(const QModelIndex
    #      &a0, int a1, int a2)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper15beginRemoveRowsERK11QModel'
        'Indexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper15beginRemoveRowsERK11'
          'QModelIndexii')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(parent), first, last,
    )

  @overload(QModelIndex, int, int)
  def beginRemoveColumns(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::beginRemoveColumns(const
    QModelIndex &a0, int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QSortFilterProxyModelHelper::beginRemoveColumns(const QModelIndex
    #      &a0, int a1, int a2)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper18beginRemoveColumnsERK11QMo'
        'delIndexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper18beginRemoveColumnsER'
          'K11QModelIndexii')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(parent), first, last,
    )

  def endRemoveRows(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::endRemoveRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#endRemoveRows
    """
    #  void QSortFilterProxyModelHelper::endRemoveRows()
    ritual = 'ritual_ZN27QSortFilterProxyModelHelper13endRemoveRowsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QSortFilterProxyModelHelper13endRemoveRowsEv'
    self._callAs('QSortFilterProxyModelHelper', ritual)

  def endRemoveColumns(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::endRemoveColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#endRemoveColumns
    """
    #  void QSortFilterProxyModelHelper::endRemoveColumns()
    ritual = 'ritual_ZN27QSortFilterProxyModelHelper16endRemoveColumnsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper16endRemoveColumnsEv')
    self._callAs('QSortFilterProxyModelHelper', ritual)

  def beginResetModel(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::beginResetModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#beginResetModel
    """
    #  void QSortFilterProxyModelHelper::beginResetModel()
    ritual = 'ritual_ZN27QSortFilterProxyModelHelper15beginResetModelEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper15beginResetModelEv')
    self._callAs('QSortFilterProxyModelHelper', ritual)

  def endResetModel(self) -> None:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::endResetModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#endResetModel
    """
    #  void QSortFilterProxyModelHelper::endResetModel()
    ritual = 'ritual_ZN27QSortFilterProxyModelHelper13endResetModelEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QSortFilterProxyModelHelper13endResetModelEv'
    self._callAs('QSortFilterProxyModelHelper', ritual)

  @overload(QList[QModelIndex], QList[QModelIndex])
  def changePersistentIndexList(
      self,
      from_: QList[QModelIndex],
      to: QList[QModelIndex],
  ) -> None:
    """
    Calls Qt's 'void
    QSortFilterProxyModelHelper::changePersistentIndexList(const
    QModelIndexList &a0, const QModelIndexList &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html

    Parameters
    ----------

    from_ : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    to : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSortFilterProxyModelHelper::changePersistentIndexList(const
    #      QModelIndexList &a0, const QModelIndexList &a1)
    ritual = (
        'ritual_ZN27QSortFilterProxyModelHelper25changePersistentIndexListE'
        'RK5QListI11QModelIndexES4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QSortFilterProxyModelHelper25changePersistentInde'
          'xListERK5QListI11QModelIndexES4_')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(from_), self._valueOf(to),
    )

  @overload(QList[int], QModelIndex)
  def sort_source_rows(
      self,
      source_rows: QList[int],
      source_parent: QModelIndex,
  ) -> QList[int]:
    """
    Calls Qt's 'void QSortFilterProxyModelHelper::sort_source_rows(QList<int>
    &a0, const QModelIndex &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodelhelper.html#sort_source_rows

    Parameters
    ----------

    source_rows : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    source_parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QList[int]
      What Qt left in 'source_rows', in that order.
    """
    #  void QSortFilterProxyModelHelper::sort_source_rows(QList<int> &a0,
    #      const QModelIndex &a1) const
    ritual = (
        'ritual_ZNK27QSortFilterProxyModelHelper16sort_source_rowsER5QListI'
        'iERK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QSortFilterProxyModelHelper16sort_source_rowsER5'
          'QListIiERK11QModelIndex')
    self._callAs(
        'QSortFilterProxyModelHelper', ritual,
        self._valueOf(source_rows), self._valueOf(source_parent),
    )
    return source_rows

  @staticmethod
  def createIndex(*__, **_) -> Never:
    """
    Qt's 'QModelIndex QSortFilterProxyModelHelper::createIndex(int a0, int
    a1, IndexMap::const_iterator a2) const': the compiler refuses its ritual
    as it would be written here: use of undeclared identifier 'IndexMap'; did
    you mean 'CuteQSortFilterProxyModelHelper::IndexMap'?.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.createIndex' has no cute function "
        "yet. Qt's 'QModelIndex "
        "QSortFilterProxyModelHelper::createIndex(int a0, int a1, "
        "IndexMap::const_iterator a2) const': the compiler refuses its "
        "ritual as it would be written here: use of undeclared identifier "
        "'IndexMap'; did you mean "
        "'CuteQSortFilterProxyModelHelper::IndexMap'?.")

  @staticmethod
  def create_mapping(*__, **_) -> Never:
    """
    Qt's 'IndexMap::const_iterator
    QSortFilterProxyModelHelper::create_mapping(const QModelIndex
    &source_parent) const': the compiler refuses its ritual as it would be
    written here: use of undeclared identifier 'IndexMap'; did you mean
    'CuteQSortFilterProxyModelHelper::IndexMap'?.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.create_mapping' has no cute function "
        "yet. Qt's 'IndexMap::const_iterator "
        "QSortFilterProxyModelHelper::create_mapping(const QModelIndex "
        "&source_parent) const': the compiler refuses its ritual as it "
        "would be written here: use of undeclared identifier 'IndexMap'; "
        "did you mean 'CuteQSortFilterProxyModelHelper::IndexMap'?.")

  @staticmethod
  def create_mapping_recursive(*__, **_) -> Never:
    """
    Qt's 'IndexMap::const_iterator
    QSortFilterProxyModelHelper::create_mapping_recursive(const QModelIndex
    &source_parent) const': the compiler refuses its ritual as it would be
    written here: use of undeclared identifier 'IndexMap'; did you mean
    'CuteQSortFilterProxyModelHelper::IndexMap'?.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.create_mapping_recursive' has no cute "
        "function yet. Qt's 'IndexMap::const_iterator "
        "QSortFilterProxyModelHelper::create_mapping_recursive(const "
        "QModelIndex &source_parent) const': the compiler refuses its "
        "ritual as it would be written here: use of undeclared identifier "
        "'IndexMap'; did you mean "
        "'CuteQSortFilterProxyModelHelper::IndexMap'?.")

  @staticmethod
  def index_to_iterator(*__, **_) -> Never:
    """
    Qt's 'IndexMap::const_iterator
    QSortFilterProxyModelHelper::index_to_iterator(const QModelIndex
    &proxy_index) const': the compiler refuses its ritual as it would be
    written here: use of undeclared identifier 'IndexMap'; did you mean
    'CuteQSortFilterProxyModelHelper::IndexMap'?.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.index_to_iterator' has no cute "
        "function yet. Qt's 'IndexMap::const_iterator "
        "QSortFilterProxyModelHelper::index_to_iterator(const QModelIndex "
        "&proxy_index) const': the compiler refuses its ritual as it would "
        "be written here: use of undeclared identifier 'IndexMap'; did you "
        "mean 'CuteQSortFilterProxyModelHelper::IndexMap'?.")

  @staticmethod
  def proxy_intervals_for_source_items(*__, **_) -> Never:
    """
    Qt's 'QList<std::pair<int, int>>
    QSortFilterProxyModelHelper::proxy_intervals_for_source_items(const
    QList<int> &source_to_proxy, const QList<int> &source_items) const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.proxy_intervals_for_source_items' has "
        "no cute function yet. Qt's 'QList<std::pair<int, int>> "
        "QSortFilterProxyModelHelper::proxy_intervals_for_source_items(const"
        " QList<int> &source_to_proxy, const QList<int> &source_items) "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def proxy_intervals_for_source_items_to_add(*__, **_) -> Never:
    """
    Qt's 'QList<std::pair<int, QList<int>>>
    QSortFilterProxyModelHelper::proxy_intervals_for_source_items_to_add(
    const QList<int> &a0, const QList<int> &a1, const QModelIndex &a2,
    Direction a3) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.proxy_intervals_for_source_items_to_ad"
        "d' has no cute function yet. Qt's 'QList<std::pair<int, "
        "QList<int>>> "
        "QSortFilterProxyModelHelper::proxy_intervals_for_source_items_to_ad"
        "d(const QList<int> &a0, const QList<int> &a1, const QModelIndex "
        "&a2, Direction a3) const': gives a type Python has no way to take "
        "yet.")

  @staticmethod
  def store_persistent_indexes(*__, **_) -> Never:
    """
    Qt's 'QModelIndexPairList
    QSortFilterProxyModelHelper::store_persistent_indexes() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.store_persistent_indexes' has no cute "
        "function yet. Qt's 'QModelIndexPairList "
        "QSortFilterProxyModelHelper::store_persistent_indexes() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def update_persistent_indexes(*__, **_) -> Never:
    """
    Qt's 'void QSortFilterProxyModelHelper::update_persistent_indexes(const
    QModelIndexPairList &source_indexes)': names 'QModelIndexPairList', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QSortFilterProxyModelHelper.update_persistent_indexes' has no "
        "cute function yet. Qt's 'void "
        "QSortFilterProxyModelHelper::update_persistent_indexes(const "
        "QModelIndexPairList &source_indexes)': names "
        "'QModelIndexPairList', which has no cute class yet.")
