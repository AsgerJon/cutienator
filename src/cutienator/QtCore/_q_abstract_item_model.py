"""
QAbstractItemModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost, save
#  'parent', written by hand on 2026-12-17, and 'rowsAboutToBeInserted',
#  'rowsInserted', 'rowsAboutToBeRemoved', 'rowsRemoved',
#  'columnsAboutToBeInserted', 'columnsInserted', 'columnsAboutToBeRemoved',
#  'columnsRemoved', 'modelAboutToBeReset', 'modelReset',
#  'rowsAboutToBeMoved', 'rowsMoved', 'columnsAboutToBeMoved',
#  'columnsMoved', written by hand on 2026-12-17, and 'index', 'rowCount',
#  'columnCount', 'data', written by hand on 2026-12-17, and 'insertRows',
#  'insertColumns', 'removeRows', 'removeColumns', 'removeRow',
#  'removeColumn', 'moveRows', 'moveColumns', written by hand on 2026-12-18,
#  and 'beginInsertRows', 'endInsertRows', 'beginRemoveRows',
#  'endRemoveRows', 'beginMoveRows', 'endMoveRows', 'beginInsertColumns',
#  'endInsertColumns', 'beginRemoveColumns', 'endRemoveColumns',
#  'beginMoveColumns', 'endMoveColumns', '_openChange', '_closeChange',
#  '__open_changes__', written by hand on 2026-12-22, and 'createIndex',
#  written by hand on 2026-12-22, and 'createIndex', written by hand on
#  2026-12-23, and '_checkPlaces', '_announce', '_sendChange',
#  '__sent_changes__', 'layoutChanged', 'layoutAboutToBeChanged',
#  'headerDataChanged', written by hand on 2026-12-23, and 'blockSignals',
#  '_rowsGo', '_rowsWent', written by hand on 2026-12-23, and 'removeRow',
#  'removeColumn', written by hand on 2026-12-23, and 'beginRemoveRows',
#  'beginRemoveColumns', 'beginResetModel', written by hand on 2026-12-23,
#  and '_refuseOtherModelIndex', 'hasIndex', 'index', 'parent', 'sibling',
#  'rowCount', 'columnCount', 'hasChildren', 'data', 'itemData',
#  'canFetchMore', 'flags', 'buddy', 'match', 'span', 'setData',
#  'setItemData', 'clearItemData', 'fetchMore', 'multiData', 'insertRows',
#  'insertColumns', 'removeRows', 'removeColumns', 'moveRows', 'moveColumns',
#  'canDropMimeData', 'dropMimeData', 'mimeData', written by hand on
#  2026-12-23, and 'changePersistentIndexList', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
import re
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, BytesLike, CuteMixin, CuteFlags, CuteNum
from ..cute import IndexObjects, Signal, WAIT
from ..occult import IndexUgly, Rituals, ViewUgly
from . import Qt, QHash, QList, QMap, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional

  from . import QByteArray, QCollator, QDataStream, QMetaObject, QMimeData
  from . import QModelIndex, QModelRoleDataSpan, QPersistentModelIndex, QSize
  from . import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCollator = WAIT['QCollator']
  QDataStream = WAIT['QDataStream']
  QMimeData = WAIT['QMimeData']
  QModelIndex = WAIT['QModelIndex']
  QModelRoleDataSpan = WAIT['QModelRoleDataSpan']
  QPersistentModelIndex = WAIT['QPersistentModelIndex']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractItemModel(QObject):
  """
  The cute side of Qt's QAbstractItemModel: a plain Python object standing in
  front of one C++ QAbstractItemModel.

  It is built on the cute 'QObject', as Qt's QAbstractItemModel is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractItemModel that has a ritual and that Python
  can call so far, 72 names in all: 'metaObject', 'tr', 'hasIndex', 'index',
  'parent', 'sibling', 'rowCount', 'columnCount', 'hasChildren', 'data',
  'setData', 'headerData', 'setHeaderData', 'itemData', 'setItemData',
  'clearItemData', 'mimeTypes', 'mimeData', 'canDropMimeData',
  'dropMimeData', 'supportedDropActions', 'supportedDragActions',
  'insertRows', 'insertColumns', 'removeRows', 'removeColumns', 'moveRows',
  'moveColumns', 'insertRow', 'insertColumn', 'removeRow', 'removeColumn',
  'moveRow', 'moveColumn', 'fetchMore', 'canFetchMore', 'flags', 'sort',
  'buddy', 'match', 'span', 'roleNames', 'checkIndex', 'multiData',
  'dataChanged', 'headerDataChanged', 'layoutChanged',
  'layoutAboutToBeChanged', 'submit', 'revert', 'resetInternalData',
  'createIndex', 'encodeData', 'decodeData', 'beginInsertRows',
  'endInsertRows', 'beginRemoveRows', 'endRemoveRows', 'beginMoveRows',
  'endMoveRows', 'beginInsertColumns', 'endInsertColumns',
  'beginRemoveColumns', 'endRemoveColumns', 'beginMoveColumns',
  'endMoveColumns', 'beginResetModel', 'endResetModel',
  'changePersistentIndex', 'changePersistentIndexList',
  'persistentIndexList', 'compareData'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractItemModel::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QAbstractItemModel::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractItemModel::~QAbstractItemModel()': the destructor: Python
    never removes a C++ QAbstractItemModel.

  What has no ritual
  ------------------

  22 of the 100 functions Qt declares: 20 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractItemModel is created by 'QAbstractItemModel(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QAbstractItemModel.
  - Qt tells when it has removed the C++ QAbstractItemModel. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QAbstractItemModel, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CheckIndexOption(CuteFlags, scoped=True):
    """
    The flags enum 'QAbstractItemModel::CheckIndexOption' of Qt, with the 4
    names Qt gives in it. Qt names the type of its combinations
    'QAbstractItemModel::CheckIndexOptions'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    NoOption = 0x0
    IndexIsValid = 0x1
    DoNotUseParent = 0x2
    ParentIsInvalid = 0x4

  CheckIndexOptions = CheckIndexOption

  class LayoutChangeHint(CuteNum):
    """
    The enum 'QAbstractItemModel::LayoutChangeHint' of Qt, with the 3 names
    Qt gives in it.
    """

    NoLayoutChangeHint = Kee[int](0)
    VerticalSortHint = Kee[int](1)
    HorizontalSortHint = Kee[int](2)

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
    Calls Qt's 'QString QAbstractItemModel::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#tr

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
    #  QString QAbstractItemModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN18QAbstractItemModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QVariant, QVariant)
  def compareData(left: QVariant, right: QVariant) -> Qt.weak_ordering:
    """
    Calls Qt's 'Qt::weak_ordering QAbstractItemModel::compareData(const
    QVariant &left, const QVariant &right)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#compareData

    Parameters
    ----------

    left : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    right : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    Qt.weak_ordering
      A new cute Qt::weak_ordering around the copy Qt gave back. Python owns
      it.
    """
    #  Qt::weak_ordering QAbstractItemModel::compareData(const QVariant
    #      &left, const QVariant &right)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QAbstractItemModel11compareDataERK8QVariantS2_',
        CuteMixin._valueOf(left), CuteMixin._valueOf(right),
    )
    return Qt.weak_ordering._cuteOwning(address)

  @staticmethod
  @overload(QVariant, QVariant, QCollator)
  def compareData(
      left: QVariant,
      right: QVariant,
      collator: QCollator,
  ) -> Qt.weak_ordering:
    """
    Calls Qt's 'Qt::weak_ordering QAbstractItemModel::compareData(const
    QVariant &left, const QVariant &right, const QCollator &collator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#compareData

    Parameters
    ----------

    left : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    right : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    collator : QCollator
      Passed on as a value: Qt reads the C++ QCollator, which stays Python's
      own.

    Returns
    -------

    Qt.weak_ordering
      A new cute Qt::weak_ordering around the copy Qt gave back. Python owns
      it.
    """
    #  Qt::weak_ordering QAbstractItemModel::compareData(const QVariant
    #      &left, const QVariant &right, const QCollator &collator)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QAbstractItemModel11compareDataERK8QVariantS2_RK9QColla'
        'tor',
        CuteMixin._valueOf(left), CuteMixin._valueOf(right),
        CuteMixin._valueOf(collator),
    )
    return Qt.weak_ordering._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractItemModel'
  #  The signals Qt declares in QAbstractItemModel, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'dataChanged', 'headerDataChanged', 'layoutChanged',
      'layoutAboutToBeChanged', 'rowsAboutToBeInserted', 'rowsInserted',
      'rowsAboutToBeRemoved', 'rowsRemoved', 'columnsAboutToBeInserted',
      'columnsInserted', 'columnsAboutToBeRemoved', 'columnsRemoved',
      'modelAboutToBeReset', 'modelReset', 'rowsAboutToBeMoved', 'rowsMoved',
      'columnsAboutToBeMoved', 'columnsMoved',
  )

  #  A C++ QAbstractItemModel Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractItemModel'

  #  The functions Qt calls itself that QAbstractItemModel is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'index': (
          ('_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex',
           ('address', 'value', 'QtCore:QModelIndex'),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'parent': (
          ('_ZNK18QAbstractItemModel6parentERK11QModelIndex',
           ('address', 'value', 'QtCore:QModelIndex'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'sibling': (
          ('_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex',
           ('address', 'value', 'QtCore:QModelIndex'),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'rowCount': (
          ('_ZNK18QAbstractItemModel8rowCountERK11QModelIndex',
           ('int', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'columnCount': (
          ('_ZNK18QAbstractItemModel11columnCountERK11QModelIndex',
           ('int', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'hasChildren': (
          ('_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'data': (
          ('_ZNK18QAbstractItemModel4dataERK11QModelIndexi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
           )),
      ),
      'setData': (
          ('_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'value', 'QtCore:QVariant'),
               ('int', 'number', ''),
           )),
      ),
      'headerData': (
          ('_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
               ('int', 'enum', 'QtCore:Qt.Orientation'),
               ('int', 'number', ''),
           )),
      ),
      'setHeaderData': (
          ('_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QV'
           'arianti',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'enum', 'QtCore:Qt.Orientation'),
               ('address', 'value', 'QtCore:QVariant'),
               ('int', 'number', ''),
           )),
      ),
      'itemData': (
          ('_ZNK18QAbstractItemModel8itemDataERK11QModelIndex',
           ('address', 'map', 'QMap|number:int|QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'setItemData': (
          ('_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8Q'
           'VariantE',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'map', 'QMap|number:int|QtCore:QVariant'),
           )),
      ),
      'clearItemData': (
          ('_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'mimeTypes': (
          ('_ZNK18QAbstractItemModel9mimeTypesEv',
           ('address', 'list', 'QList|text'),
           ()),
      ),
      'mimeData': (
          ('_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE',
           ('address', 'address', 'QtCore:QMimeData'),
           (
               ('address', 'list', 'QList|QtCore:QModelIndex'),
           )),
      ),
      'canDropMimeData': (
          ('_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10Dro'
           'pActionEiiRK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QMimeData'),
               ('int', 'enum', 'QtCore:Qt.DropAction'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'dropMimeData': (
          ('_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropAct'
           'ionEiiRK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QMimeData'),
               ('int', 'enum', 'QtCore:Qt.DropAction'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'supportedDropActions': (
          ('_ZNK18QAbstractItemModel20supportedDropActionsEv',
           ('int', 'flags', 'QtCore:Qt.DropAction'),
           ()),
      ),
      'supportedDragActions': (
          ('_ZNK18QAbstractItemModel20supportedDragActionsEv',
           ('int', 'flags', 'QtCore:Qt.DropAction'),
           ()),
      ),
      'insertRows': (
          ('_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'insertColumns': (
          ('_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'removeRows': (
          ('_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'removeColumns': (
          ('_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'moveRows': (
          ('_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
           )),
      ),
      'moveColumns': (
          ('_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
           )),
      ),
      'fetchMore': (
          ('_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'canFetchMore': (
          ('_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'flags': (
          ('_ZNK18QAbstractItemModel5flagsERK11QModelIndex',
           ('int', 'flags', 'QtCore:Qt.ItemFlag'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'sort': (
          ('_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'enum', 'QtCore:Qt.SortOrder'),
           )),
      ),
      'buddy': (
          ('_ZNK18QAbstractItemModel5buddyERK11QModelIndex',
           ('address', 'value', 'QtCore:QModelIndex'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'match': (
          ('_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFl'
           'agsIN2Qt9MatchFlagEE',
           ('address', 'list', 'QList|QtCore:QModelIndex'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QVariant'),
               ('int', 'number', ''),
               ('int', 'flags', 'QtCore:Qt.MatchFlag'),
           )),
      ),
      'span': (
          ('_ZNK18QAbstractItemModel4spanERK11QModelIndex',
           ('address', 'value', 'QtCore:QSize'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'roleNames': (
          ('_ZNK18QAbstractItemModel9roleNamesEv',
           ('address', 'map', 'QHash|number:int|QtCore:QByteArray'),
           ()),
      ),
      'multiData': (
          ('_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleD'
           'ataSpan',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'value', 'QtCore:QModelRoleDataSpan'),
           )),
      ),
      'submit': (
          ('_ZN18QAbstractItemModel6submitEv',
           ('bool', 'number', ''),
           ()),
      ),
      'revert': (
          ('_ZN18QAbstractItemModel6revertEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resetInternalData': (
          ('_ZN18QAbstractItemModel17resetInternalDataEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables
  #  The changes a program has begun and not ended, the last one at the end;
  #  see '_closeChange'.
  __open_changes__ = None  # type: Optional[List[str]]
  #  The changes it said are about to come, by a signal it sent itself, and
  #  not yet that they have; see '_announce'.
  __sent_changes__ = None  # type: Optional[List[Any]]
  #  The signal each change ends with.
  __begun_signals__ = {
      'InsertRows': 'rowsInserted', 'InsertColumns': 'columnsInserted',
      'RemoveRows': 'rowsRemoved', 'RemoveColumns': 'columnsRemoved',
      'MoveRows': 'rowsMoved', 'MoveColumns': 'columnsMoved',
  }

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractItemModel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractItemModel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def _refuseOtherModelIndex(
      self, index: QModelIndex, function: str) -> None:
    """
    Refuses a valid index of another model where Qt made this one, of a
    class of its own, as 'QTreeWidget.model()' gives. Such a model reads
    what is at the address inside of an index without a look, and the program
    ended there, or was told what is not so. A model a program made of a
    class of Qt looks itself; the few that do not write this function anew.
    By hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    ValueError
      It is one of another model.
    """
    if self.uglySide.isOurs() or not index.isValid():
      return
    model = index.uglySide.call('ritual_ZNK11QModelIndex5modelEv')
    if model == self.uglySide.getAddress():
      return
    infoSpec = """'%s' of this %s was given an index of another model: ask
    this one for an index, by 'index'."""
    info = infoSpec % (function, type(self).__name__)
    raise ValueError(' '.join(info.split()))

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def hasIndex(
      self,
      row: int,
      column: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::hasIndex(int row, int column, const
    QModelIndex &parent) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#hasIndex

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::hasIndex(int row, int column, const
    #      QModelIndex &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    self._refuseOtherModelIndex(parent, 'hasIndex')
    return self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel8hasIndexEiiRK11QModelIndex',
        row, column, self._valueOf(parent),
    )

  @overload(int, int, QModelIndex)
  @AbstractCute
  def index(self, row: int, column: int, parent: QModelIndex) -> QModelIndex:
    """
    Qt's 'QModelIndex QAbstractItemModel::index(int row, int column, const
    QModelIndex &parent) const', an abstract method: a class built on
    QAbstractItemModel writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#index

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractItemModel, as 'super().index(row, column, parent)': Qt has no
      'index' of its own to run.
    """
    #  QModelIndex QAbstractItemModel::index(int row, int column, const
    #      QModelIndex &parent) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractItemModel has no 'index' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._refuseOtherModelIndex(parent, 'index')
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex',
        row, column, self._valueOf(parent),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  def index(
      self,
      row: int,
      column: int,
      parent: Optional[QModelIndex] = None,
  ) -> QModelIndex:
    """
    Calls 'index' with 'parent' left out, as Qt's header lets a program do.
    In a class of a program it calls what the class wrote: a class writes the
    longest form alone.

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'index': Qt's
      QAbstractItemModel has none of its own to run.
    """
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self._callFilled(QAbstractItemModel, 'index', row, column, parent)

  @overload(QModelIndex)
  @AbstractCute
  def parent(self, child: QModelIndex) -> QModelIndex:
    """
    Qt's 'QModelIndex QAbstractItemModel::parent(const QModelIndex &child)
    const', an abstract method: a class built on QAbstractItemModel writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#parent

    Parameters
    ----------

    child : QModelIndex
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
      QAbstractItemModel, as 'super().parent(child)': Qt has no 'parent' of
      its own to run.
    """
    #  QModelIndex QAbstractItemModel::parent(const QModelIndex &child) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractItemModel has no 'parent' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._refuseOtherModelIndex(child, 'parent')
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel6parentERK11QModelIndex',
        self._valueOf(child),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload()
  def parent(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QObject::parent() const', which the models of Qt
    take on by 'using QObject::parent': the object this model belongs to. In
    a class of a program that writes 'parent(self, child)' that one stands
    alone, and 'QObject.parent(model)' is this one.
    """
    #  QObject *QObject::parent() const
    return QObject.parent(self)

  @overload(int, int, QModelIndex)
  def sibling(self, row: int, column: int, idx: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractItemModel::sibling(int row, int column,
    const QModelIndex &idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#sibling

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
    """
    #  QModelIndex QAbstractItemModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self._refuseOtherModelIndex(idx, 'sibling')
    ritual = 'ritual_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex'
    address = self.uglySide.call(ritual, row, column, self._valueOf(idx))
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  @AbstractCute
  def rowCount(self, parent: QModelIndex) -> int:
    """
    Qt's 'int QAbstractItemModel::rowCount(const QModelIndex &parent) const',
    an abstract method: a class built on QAbstractItemModel writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#rowCount

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractItemModel, as 'super().rowCount(parent)': Qt has no 'rowCount'
      of its own to run.
    """
    #  int QAbstractItemModel::rowCount(const QModelIndex &parent) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractItemModel has no 'rowCount' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._refuseOtherModelIndex(parent, 'rowCount')
    return self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel8rowCountERK11QModelIndex',
        self._valueOf(parent),
    )

  @overload()
  def rowCount(self, parent: Optional[QModelIndex] = None) -> int:
    """
    Calls 'rowCount' with 'parent' left out, as Qt's header lets a program
    do. In a class of a program it calls what the class wrote: a class writes
    the longest form alone.

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'rowCount':
      Qt's QAbstractItemModel has none of its own to run.
    """
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self._callFilled(QAbstractItemModel, 'rowCount', parent)

  @overload(QModelIndex)
  @AbstractCute
  def columnCount(self, parent: QModelIndex) -> int:
    """
    Qt's 'int QAbstractItemModel::columnCount(const QModelIndex &parent)
    const', an abstract method: a class built on QAbstractItemModel writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#columnCount

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractItemModel, as 'super().columnCount(parent)': Qt has no
      'columnCount' of its own to run.
    """
    #  int QAbstractItemModel::columnCount(const QModelIndex &parent) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractItemModel has no 'columnCount' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._refuseOtherModelIndex(parent, 'columnCount')
    return self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel11columnCountERK11QModelIndex',
        self._valueOf(parent),
    )

  @overload()
  def columnCount(self, parent: Optional[QModelIndex] = None) -> int:
    """
    Calls 'columnCount' with 'parent' left out, as Qt's header lets a program
    do. In a class of a program it calls what the class wrote: a class writes
    the longest form alone.

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'columnCount':
      Qt's QAbstractItemModel has none of its own to run.
    """
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self._callFilled(QAbstractItemModel, 'columnCount', parent)

  @overload()
  @overload(QModelIndex)
  def hasChildren(self, parent: Optional[QModelIndex] = None) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::hasChildren(const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#hasChildren

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    self._refuseOtherModelIndex(parent, 'hasChildren')
    ritual = 'ritual_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex')
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload(QModelIndex, int)
  @AbstractCute
  def data(self, index: QModelIndex, role: int) -> QVariant:
    """
    Qt's 'QVariant QAbstractItemModel::data(const QModelIndex &index, int
    role) const', an abstract method: a class built on QAbstractItemModel
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#data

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractItemModel, as 'super().data(index, role)': Qt has no 'data' of
      its own to run.
    """
    #  QVariant QAbstractItemModel::data(const QModelIndex &index, int role)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractItemModel has no 'data' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._refuseOtherModelIndex(index, 'data')
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel4dataERK11QModelIndexi',
        self._valueOf(index), role,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  def data(self, index: QModelIndex, role: int = 0) -> QVariant:
    """
    Calls 'data' with 'role' left out, as Qt's header lets a program do. In a
    class of a program it calls what the class wrote: a class writes the
    longest form alone.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 0, the number
      of 'Qt.ItemDataRole.DisplayRole'.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'data': Qt's
      QAbstractItemModel has none of its own to run.
    """
    return self._callFilled(QAbstractItemModel, 'data', index, role)

  @overload(int, Qt.Orientation)
  @overload(int, Qt.Orientation, int)
  def headerData(
      self,
      section: int,
      orientation: Qt.Orientation,
      role: int = 0,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractItemModel::headerData(int section,
    Qt::Orientation orientation, int role) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#headerData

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
    #  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
    #      orientation, int role) const
    ritual = (
        'ritual_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAbstractItemModel10headerDataEiN2Qt11Orientatio'
          'nEi')
    address = self.uglySide.call(ritual, section, orientation.value, role)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  def itemData(self, index: QModelIndex) -> QMap[int, QVariant]:
    """
    Calls Qt's 'QMap<int, QVariant> QAbstractItemModel::itemData(const
    QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#itemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QMap[int, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMap<int, QVariant> QAbstractItemModel::itemData(const QModelIndex
    #      &index) const
    self._refuseOtherModelIndex(index, 'itemData')
    ritual = 'ritual_ZNK18QAbstractItemModel8itemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel8itemDataERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QVariant
    return QMap[int, QVariant]._cuteOwning(address)

  def mimeTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QAbstractItemModel::mimeTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#mimeTypes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QAbstractItemModel::mimeTypes() const
    ritual = 'ritual_ZNK18QAbstractItemModel9mimeTypesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel9mimeTypesEv'
    address = self.uglySide.call(ritual)
    return QStringList._cuteOwning(address)

  @overload(QList[QModelIndex])
  def mimeData(self, indexes: QList[QModelIndex]) -> Optional[QMimeData]:
    """
    Calls Qt's 'QMimeData *QAbstractItemModel::mimeData(const QModelIndexList
    &indexes) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#mimeData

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
    #  QMimeData *QAbstractItemModel::mimeData(const QModelIndexList
    #      &indexes) const
    if not self.uglySide.isOurs():
      for index in indexes:
        self._refuseOtherModelIndex(index, 'mimeData')
    ritual = (
        'ritual_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelInd'
          'exE')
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
    Calls Qt's 'bool QAbstractItemModel::canDropMimeData(const QMimeData
    *data, Qt::DropAction action, int row, int column, const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#canDropMimeData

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
    """
    #  bool QAbstractItemModel::canDropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent) const
    self._refuseOtherModelIndex(parent, 'canDropMimeData')
    ritual = (
        'ritual_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10'
        'DropActionEiiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeData'
          'N2Qt10DropActionEiiRK11QModelIndex')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  def supportedDropActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QAbstractItemModel::supportedDropActions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#supportedDropActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QAbstractItemModel::supportedDropActions() const
    ritual = 'ritual_ZNK18QAbstractItemModel20supportedDropActionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel20supportedDropActionsEv'
    return Qt.DropActions(self.uglySide.call(ritual))

  def supportedDragActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QAbstractItemModel::supportedDragActions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#supportedDragActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QAbstractItemModel::supportedDragActions() const
    ritual = 'ritual_ZNK18QAbstractItemModel20supportedDragActionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel20supportedDragActionsEv'
    return Qt.DropActions(self.uglySide.call(ritual))

  @overload(QModelIndex)
  def canFetchMore(self, parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::canFetchMore(const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#canFetchMore

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemModel::canFetchMore(const QModelIndex &parent) const
    self._refuseOtherModelIndex(parent, 'canFetchMore')
    ritual = 'ritual_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex')
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload(QModelIndex)
  def flags(self, index: QModelIndex) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QAbstractItemModel::flags(const QModelIndex
    &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#flags

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::ItemFlags QAbstractItemModel::flags(const QModelIndex &index)
    #      const
    self._refuseOtherModelIndex(index, 'flags')
    ritual = 'ritual_ZNK18QAbstractItemModel5flagsERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel5flagsERK11QModelIndex'
    return Qt.ItemFlags(self.uglySide.call(ritual, self._valueOf(index)))

  @overload(QModelIndex)
  def buddy(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractItemModel::buddy(const QModelIndex
    &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#buddy

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
    self._refuseOtherModelIndex(index, 'buddy')
    ritual = 'ritual_ZNK18QAbstractItemModel5buddyERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel5buddyERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex, int, QVariant)
  @overload(QModelIndex, int, QVariant, int)
  @overload(QModelIndex, int, QVariant, int, Qt.MatchFlags)
  def match(
      self,
      start: QModelIndex,
      role: int,
      value: QVariant,
      hits: int = 1,
      flags: Qt.MatchFlags = (
          Qt.MatchFlags.MatchStartsWith | Qt.MatchFlags.MatchWrap),
  ) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList QAbstractItemModel::match(const QModelIndex
    &start, int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#match

    Parameters
    ----------

    start : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    hits : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    flags : Qt.MatchFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MatchFlags.MatchStartsWith | Qt.MatchFlags.MatchWrap.

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QModelIndexList QAbstractItemModel::match(const QModelIndex &start,
    #      int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    #      const
    self._refuseOtherModelIndex(start, 'match')
    ritual = (
        'ritual_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6'
        'QFlagsIN2Qt9MatchFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVar'
          'ianti6QFlagsIN2Qt9MatchFlagEE')
    address = self.uglySide.call(
        ritual,
        self._valueOf(start), role, self._valueOf(value), hits, flags.value,
    )
    from . import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  @overload(QModelIndex)
  def span(self, index: QModelIndex) -> QSize:
    """
    Calls Qt's 'QSize QAbstractItemModel::span(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#span

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QAbstractItemModel::span(const QModelIndex &index) const
    self._refuseOtherModelIndex(index, 'span')
    ritual = 'ritual_ZNK18QAbstractItemModel4spanERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel4spanERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QSize
    return QSize._cuteOwning(address)

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> QAbstractItemModel::roleNames()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QAbstractItemModel::roleNames() const
    ritual = 'ritual_ZNK18QAbstractItemModel9roleNamesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QAbstractItemModel9roleNamesEv'
    address = self.uglySide.call(ritual)
    from . import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @overload(QModelIndex)
  @overload(QModelIndex, CheckIndexOptions)
  def checkIndex(
      self,
      index: QModelIndex,
      options: CheckIndexOptions = CheckIndexOptions.NoOption,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::checkIndex(const QModelIndex &index,
    CheckIndexOptions options) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#checkIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    options : CheckIndexOptions
      Passed on as its number. May be left out, as in Qt: it is then
      CheckIndexOptions.NoOption.
    """
    #  bool QAbstractItemModel::checkIndex(const QModelIndex &index,
    #      CheckIndexOptions options) const
    return self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel10checkIndexERK11QModelIndex6QFlagsI'
        'NS_16CheckIndexOptionEE',
        self._valueOf(index), options.value,
    )

  @overload(int, int, int)
  def createIndex(self, row: int, column: int, id: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractItemModel::createIndex(int row, int
    column, quintptr id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#createIndex

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    id : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QAbstractItemModel::createIndex(int row, int column,
    #      quintptr id) const
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel11createIndexEiiy', row, column, id,
    )
    from . import QModelIndex
    IndexUgly.trust(address)
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  @overload(int, int, object)
  def createIndex(
      self,
      row: int,
      column: int,
      data: object = None,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractItemModel::createIndex(int row, int
    column, const void *data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#createIndex

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    data : object
      What the model keeps of the place, as the node of a tree: any object of
      a class of the program, a list, a dict or a set, which
      'internalPointer()' of the index gives back. Qt hands its address on
      and never reads there. The model keeps the object, as in C++; see
      'IndexObjects'. An int is an address, passed on as it is; bytes and the
      like stand for where they begin. May be left out, as in Qt: it is then
      None. Written by hand on 2026-12-22.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QAbstractItemModel::createIndex(int row, int column, const
    #      void *data) const
    if data is None or isinstance(data, int) or BytesLike.isBytes(data):
      held = self._memoryOf(data, None, False)[0]
    else:
      held = IndexObjects.note(self, data)
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel11createIndexEiiPKv',
        row, column, held,
    )
    from . import QModelIndex
    IndexUgly.trust(address)
    return QModelIndex._cuteOwning(address)

  def persistentIndexList(self) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList QAbstractItemModel::persistentIndexList()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#persistentIndexList

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QModelIndexList QAbstractItemModel::persistentIndexList() const
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel19persistentIndexListEv',
    )
    from . import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QModelIndex, QVariant)
  @overload(QModelIndex, QVariant, int)
  def setData(
      self,
      index: QModelIndex,
      value: QVariant,
      role: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::setData(const QModelIndex &index,
    const QVariant &value, int role)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#setData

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
    """
    #  bool QAbstractItemModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    self._refuseOtherModelIndex(index, 'setData')
    ritual = (
        'ritual_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVar'
          'ianti')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(value), role,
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
    Calls Qt's 'bool QAbstractItemModel::setHeaderData(int section,
    Qt::Orientation orientation, const QVariant &value, int role)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#setHeaderData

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
    #  bool QAbstractItemModel::setHeaderData(int section, Qt::Orientation
    #      orientation, const QVariant &value, int role)
    ritual = (
        'ritual_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK'
        '8QVarianti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11Orientat'
          'ionERK8QVarianti')
    return self.uglySide.call(
        ritual, section, orientation.value, self._valueOf(value), role,
    )

  @overload(QModelIndex, QMap[int, QVariant])
  def setItemData(
      self,
      index: QModelIndex,
      roles: QMap[int, QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::setItemData(const QModelIndex
    &index, const QMap<int, QVariant> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#setItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : QMap[int, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QAbstractItemModel::setItemData(const QModelIndex &index, const
    #      QMap<int, QVariant> &roles)
    self._refuseOtherModelIndex(index, 'setItemData')
    ritual = (
        'ritual_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapI'
        'i8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK'
          '4QMapIi8QVariantE')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(roles),
    )

  @overload(bool)
  def blockSignals(self, b: bool) -> bool:
    """
    Calls Qt's 'bool QObject::blockSignals(bool b)'. Written by hand on
    2026-12-23 (the ledger's P248): where rows went while nobody could hear
    of it, the views and proxies hear that the layout changed as the signals
    are open again; see '_rowsGo'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#blockSignals

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    was = QObject.blockSignals(self, b)
    if was and not b:
      self._rowsWent()
    return was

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
    Calls Qt's 'QAbstractItemModel::QAbstractItemModel(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#QAbstractItemModel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractItemModel::QAbstractItemModel(QObject *parent)
    self._noteCreation(QAbstractItemModel, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QAbstractItemModelC1EP7QObject',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _openChange(self, change: str, *places: Any) -> None:
    """
    Notes that a program begins a change of its model, as 'InsertRows', right
    before Qt does: Qt takes the last one noted as the change ends. Written
    by hand on 2026-12-22 (the ledger's P220).

    Raises
    ------

    OverflowError
      A number of the change does not fit an int of C++, so that Qt will not
      begin it.

    ValueError
      The numbers cannot be true; see '_checkPlaces'.
    """
    for number in places:
      if isinstance(number, int):
        self._checkWhole(
            ctypes.c_int, number, "'begin%s' was handed" % change, 'int')
    self._checkPlaces('begin%s' % change, *places)
    if self.__open_changes__ is None:
      self.__open_changes__ = []
    self.__open_changes__.append(change)

  def _checkPlaces(
      self,
      name: str,
      parent: Any,
      first: int,
      last: int,
      destination: Any = None,
      place: int = 0,
  ) -> None:
    """
    Looks whether the numbers a program tells of a change can be true, as
    'beginInsertRows' or the signal 'rowsInserted' takes them. Qt looks at
    none of them, and a QSortFilterProxyModel reads and writes its own tables
    by them. A change of nothing, 'from 4 to 3', is let through, and so is
    one past the end: programs tell of rows a moment late, or of one too
    many, and the proxies look at that themselves; see 'CuteFilterEar'. Only
    rows cannot go to a place that is not there. Written by hand on
    2026-12-23 (the ledger's P242).

    Parameters
    ----------

    name : str
      What was called or sent, as 'beginInsertRows'.

    parent : QModelIndex
      Above the rows or columns.

    first, last : int
      From where to where they stand.

    destination : Optional[QModelIndex]
      Above the place they are moved to.

    place : int
      Before which one they are moved.

    Raises
    ------

    ValueError
      The last one comes before the first, or there is no such place.
    """
    what = 'columns' if 'olumn' in name else 'rows'
    if first < 0 or last < first - 1 or place < 0:
      infoSpec = """'%s' of a '%s' was told of the %s from %d to %d%s: they
      are counted from 0 on, and the last one does not come before the
      first."""
      more = ', to go before %d' % place if destination is not None else ''
      info = infoSpec % (name, type(self).__name__, what, first, last, more)
      raise ValueError(' '.join(info.split()))
    if destination is None:
      return
    count = 'rowCount' if what == 'rows' else 'columnCount'
    for above, number in ((parent, first), (destination, place)):
      #  At the very front there is always a place.
      if not number:
        continue
      known = self._askVirtual(count, above)
      if number > known:
        infoSpec = """'%s' of a '%s' was told of %s from %d on, where '%s'
        says that there are %d."""
        info = infoSpec % (
            name, type(self).__name__, what, number, count, known)
        raise ValueError(' '.join(info.split()))

  def _rowsGo(self) -> None:
    """
    Says that Qt takes rows or columns out of this model now. While its
    signals are blocked no view and no proxy hears of it, and each goes on
    reading where the rows were: they are told first that the layout will
    change, and that it has as the signals are open again, by '_rowsWent',
    or as the program is back in its loop. See cute_quiet_rows.cpp. Written
    by hand on 2026-12-23 (the ledger's P248).
    """
    if QObject.signalsBlocked(self):
      ViewUgly.learnCounts()
      Rituals.callFrom(
          'QtCore', 'ritual_cute_rows_go', self.uglySide.getAddress())

  def _rowsWent(self) -> None:
    """
    Tells the views and proxies that the layout has changed, where rows went
    in silence and the signals are open now; see '_rowsGo'.
    """
    Rituals.callFrom(
        'QtCore', 'ritual_cute_rows_went', self.uglySide.getAddress())

  def _announce(self, name: str, *numbers: int) -> bool:
    """
    Says whether Qt is to be told first that a change is about to come, as a
    program sends the signal that it has come, 'rowsInserted' or
    'layoutChanged': what a view or a proxy keeps while the model changes it
    saves at the first of the two, and a QSortFilterProxyModel that heard
    the second alone left the selection of its view with addresses it had
    given back. Written by hand on 2026-12-23 (the ledger's P242).

    Parameters
    ----------

    name : str
      The signal the program sends: the first of such a pair is noted, until
      the second is sent.

    *numbers : int
      The numbers of the change.
    """
    sent = self.__sent_changes__
    if sent is None:
      sent = self.__sent_changes__ = []
    if 'AboutToBe' in name:
      sent.append((name.replace('AboutToBe', ''), numbers))
      #  Some programs send the first alone.
      del sent[:-20]
      return False
    if sent and sent[-1] == (name, numbers):
      sent.pop()
      return False
    #  Qt has sent the first one for a 'beginInsertRows'.
    begun = self.__open_changes__
    return not (begun and self.__begun_signals__[begun[-1]] == name)

  def _sendChange(self, name: str, *places: Any) -> None:
    """
    Sends a signal of a change for the program, as 'rowsInserted', and before
    it the one that says the change is about to come, where the program did
    not. Written by hand on 2026-12-23 (the ledger's P242).

    Raises
    ------

    ValueError
      The numbers cannot be true; see '_checkPlaces'.
    """
    self._checkPlaces(name, *places)
    numbers = (*(each for each in places if isinstance(each, int)),)
    if self._announce(name, *numbers):
      about = re.sub('(?=[A-Z])', 'AboutToBe', name, count=1)
      Signal.emitThroughMeta(self, about, *places)
    Signal.emitThroughMeta(self, name, *places)

  def _closeChange(self, change: str) -> None:
    """
    Looks whether the change that ends is the last one that began. Written
    by hand on 2026-12-22 (the ledger's P220).

    Raises
    ------

    RuntimeError
      None is open, or the last one that began is another.
    """
    changes = self.__open_changes__
    if changes and changes[-1] == change:
      changes.pop()
      return
    if changes:
      infoSpec = """'end%s' was called for a '%s' where 'begin%s' was called
      last: that one ends first."""
      info = infoSpec % (change, type(self).__name__, changes[-1])
    else:
      infoSpec = """'end%s' was called for a '%s' with no 'begin%s'
      before."""
      info = infoSpec % (change, type(self).__name__, change)
    raise RuntimeError(' '.join(info.split()))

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
  def clearItemData(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::clearItemData(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#clearItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
    self._refuseOtherModelIndex(index, 'clearItemData')
    ritual = 'ritual_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex')
    return self.uglySide.call(ritual, self._valueOf(index))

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
    Calls Qt's 'bool QAbstractItemModel::dropMimeData(const QMimeData *data,
    Qt::DropAction action, int row, int column, const QModelIndex &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#dropMimeData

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
    """
    #  bool QAbstractItemModel::dropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent)
    self._refuseOtherModelIndex(parent, 'dropMimeData')
    ritual = (
        'ritual_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10Drop'
        'ActionEiiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt'
          '10DropActionEiiRK11QModelIndex')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def insertRows(
      self,
      row: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::insertRows(int row, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#insertRows

    Parameters
    ----------

    row : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.

    Raises
    ------

    OverflowError
      There would be more cells than Qt counts in an int.

    MemoryError
      The system has no room for so many cells: C++ would end the program.
    """
    #  bool QAbstractItemModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    inside = () if parent is None else (parent,)
    self._cellsFor(self._askVirtual('rowCount', *inside), count,
                   self._askVirtual('columnCount', *inside), 8,
                   'QAbstractItemModel::insertRows')
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    self._refuseOtherModelIndex(parent, 'insertRows')
    ritual = 'ritual_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex')
    return self.uglySide.call(ritual, row, count, self._valueOf(parent))

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def insertColumns(
      self,
      column: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::insertColumns(int column, int count,
    const QModelIndex &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#insertColumns

    Parameters
    ----------

    column : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.

    Raises
    ------

    OverflowError
      There would be more cells than Qt counts in an int.

    MemoryError
      The system has no room for so many cells: C++ would end the program.
    """
    #  bool QAbstractItemModel::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    inside = () if parent is None else (parent,)
    self._cellsFor(self._askVirtual('columnCount', *inside), count,
                   self._askVirtual('rowCount', *inside), 8,
                   'QAbstractItemModel::insertColumns')
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    self._refuseOtherModelIndex(parent, 'insertColumns')
    ritual = 'ritual_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelInd'
          'ex')
    return self.uglySide.call(ritual, column, count, self._valueOf(parent))

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def removeRows(
      self,
      row: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::removeRows(int row, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#removeRows

    Parameters
    ----------

    row : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    inside = () if parent is None else (parent,)
    if not self._partThere(row, count, self._askVirtual('rowCount',
        *inside)):
      return False
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    self._refuseOtherModelIndex(parent, 'removeRows')
    ritual = 'ritual_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex')
    return self.uglySide.call(ritual, row, count, self._valueOf(parent))

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def removeColumns(
      self,
      column: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::removeColumns(int column, int count,
    const QModelIndex &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#removeColumns

    Parameters
    ----------

    column : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    inside = () if parent is None else (parent,)
    if not self._partThere(column, count, self._askVirtual('columnCount',
        *inside)):
      return False
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    self._refuseOtherModelIndex(parent, 'removeColumns')
    ritual = 'ritual_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelInd'
          'ex')
    return self.uglySide.call(ritual, column, count, self._valueOf(parent))

  @overload(QModelIndex, int, int, QModelIndex, int)
  def moveRows(
      self,
      sourceParent: QModelIndex,
      sourceRow: int,
      count: int,
      destinationParent: QModelIndex,
      destinationChild: int,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::moveRows(const QModelIndex
    &sourceParent, int sourceRow, int count, const QModelIndex
    &destinationParent, int destinationChild)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#moveRows

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceRow : int
      Passed on as it is.

    count : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationChild : int
      Passed on as it is.
    """
    #  bool QAbstractItemModel::moveRows(const QModelIndex &sourceParent, int
    #      sourceRow, int count, const QModelIndex &destinationParent, int
    #      destinationChild)
    if not self._partThere(
        sourceRow, count, self._askVirtual('rowCount', sourceParent)):
      return False
    if not 0 <= destinationChild <= self._askVirtual('rowCount',
        destinationParent):
      return False
    self._refuseOtherModelIndex(sourceParent, 'moveRows')
    self._refuseOtherModelIndex(destinationParent, 'moveRows')
    ritual = 'ritual_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i')
    return self.uglySide.call(
        ritual,
        self._valueOf(sourceParent), sourceRow, count,
        self._valueOf(destinationParent), destinationChild,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def moveColumns(
      self,
      sourceParent: QModelIndex,
      sourceColumn: int,
      count: int,
      destinationParent: QModelIndex,
      destinationChild: int,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::moveColumns(const QModelIndex
    &sourceParent, int sourceColumn, int count, const QModelIndex
    &destinationParent, int destinationChild)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#moveColumns

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceColumn : int
      Passed on as it is.

    count : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationChild : int
      Passed on as it is.
    """
    #  bool QAbstractItemModel::moveColumns(const QModelIndex &sourceParent,
    #      int sourceColumn, int count, const QModelIndex &destinationParent,
    #      int destinationChild)
    if not self._partThere(
        sourceColumn, count, self._askVirtual('columnCount', sourceParent)):
      return False
    if not 0 <= destinationChild <= self._askVirtual('columnCount',
        destinationParent):
      return False
    self._refuseOtherModelIndex(sourceParent, 'moveColumns')
    self._refuseOtherModelIndex(destinationParent, 'moveColumns')
    ritual = (
        'ritual_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexii'
          'S2_i')
    return self.uglySide.call(
        ritual,
        self._valueOf(sourceParent), sourceColumn, count,
        self._valueOf(destinationParent), destinationChild,
    )

  @overload(int)
  @overload(int, QModelIndex)
  def insertRow(
      self,
      row: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::insertRow(int row, const QModelIndex
    &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#insertRow

    Parameters
    ----------

    row : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::insertRow(int row, const QModelIndex &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN18QAbstractItemModel9insertRowEiRK11QModelIndex',
        row, self._valueOf(parent),
    )

  @overload(int)
  @overload(int, QModelIndex)
  def insertColumn(
      self,
      column: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::insertColumn(int column, const
    QModelIndex &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#insertColumn

    Parameters
    ----------

    column : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::insertColumn(int column, const QModelIndex
    #      &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN18QAbstractItemModel12insertColumnEiRK11QModelIndex',
        column, self._valueOf(parent),
    )

  @overload(int)
  @overload(int, QModelIndex)
  def removeRow(
      self,
      row: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::removeRow(int row, const QModelIndex
    &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#removeRow

    Parameters
    ----------

    row : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::removeRow(int row, const QModelIndex &parent)
    inside = () if parent is None else (parent,)
    if not self._partThere(row, 1, self._askVirtual('rowCount', *inside)):
      return False
    self._rowsGo()
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN18QAbstractItemModel9removeRowEiRK11QModelIndex',
        row, self._valueOf(parent),
    )

  @overload(int)
  @overload(int, QModelIndex)
  def removeColumn(
      self,
      column: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::removeColumn(int column, const
    QModelIndex &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#removeColumn

    Parameters
    ----------

    column : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QAbstractItemModel::removeColumn(int column, const QModelIndex
    #      &parent)
    inside = () if parent is None else (parent,)
    if not self._partThere(column, 1, self._askVirtual('columnCount',
        *inside)):
      return False
    self._rowsGo()
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN18QAbstractItemModel12removeColumnEiRK11QModelIndex',
        column, self._valueOf(parent),
    )

  @overload(QModelIndex, int, QModelIndex, int)
  def moveRow(
      self,
      sourceParent: QModelIndex,
      sourceRow: int,
      destinationParent: QModelIndex,
      destinationChild: int,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::moveRow(const QModelIndex
    &sourceParent, int sourceRow, const QModelIndex &destinationParent, int
    destinationChild)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#moveRow

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceRow : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationChild : int
      Passed on as it is.
    """
    #  bool QAbstractItemModel::moveRow(const QModelIndex &sourceParent, int
    #      sourceRow, const QModelIndex &destinationParent, int
    #      destinationChild)
    return self.uglySide.call(
        'ritual_ZN18QAbstractItemModel7moveRowERK11QModelIndexiS2_i',
        self._valueOf(sourceParent), sourceRow,
        self._valueOf(destinationParent), destinationChild,
    )

  @overload(QModelIndex, int, QModelIndex, int)
  def moveColumn(
      self,
      sourceParent: QModelIndex,
      sourceColumn: int,
      destinationParent: QModelIndex,
      destinationChild: int,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::moveColumn(const QModelIndex
    &sourceParent, int sourceColumn, const QModelIndex &destinationParent,
    int destinationChild)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#moveColumn

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceColumn : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationChild : int
      Passed on as it is.
    """
    #  bool QAbstractItemModel::moveColumn(const QModelIndex &sourceParent,
    #      int sourceColumn, const QModelIndex &destinationParent, int
    #      destinationChild)
    return self.uglySide.call(
        'ritual_ZN18QAbstractItemModel10moveColumnERK11QModelIndexiS2_i',
        self._valueOf(sourceParent), sourceColumn,
        self._valueOf(destinationParent), destinationChild,
    )

  @overload(QModelIndex)
  def fetchMore(self, parent: QModelIndex) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::fetchMore(const QModelIndex
    &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#fetchMore

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
    self._refuseOtherModelIndex(parent, 'fetchMore')
    ritual = 'ritual_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex'
    self.uglySide.call(ritual, self._valueOf(parent))

  @overload(int)
  @overload(int, Qt.SortOrder)
  def sort(
      self,
      column: int,
      order: Qt.SortOrder = Qt.SortOrder.AscendingOrder,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::sort(int column, Qt::SortOrder
    order)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#sort

    Parameters
    ----------

    column : int
      Passed on as it is.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.AscendingOrder.
    """
    #  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
    ritual = 'ritual_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE'
    self.uglySide.call(ritual, column, order.value)

  @overload(QModelIndex, QModelRoleDataSpan)
  def multiData(
      self,
      index: QModelIndex,
      roleDataSpan: QModelRoleDataSpan,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::multiData(const QModelIndex &index,
    QModelRoleDataSpan roleDataSpan) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#multiData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roleDataSpan : QModelRoleDataSpan
      Passed on as a value: Qt reads the C++ QModelRoleDataSpan, which stays
      Python's own.
    """
    #  void QAbstractItemModel::multiData(const QModelIndex &index,
    #      QModelRoleDataSpan roleDataSpan) const
    self._refuseOtherModelIndex(index, 'multiData')
    ritual = (
        'ritual_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRo'
        'leDataSpan')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QM'
          'odelRoleDataSpan')
    self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(roleDataSpan),
    )

  @overload(QModelIndex, QModelIndex)
  @overload(QModelIndex, QModelIndex, QList[int])
  def dataChanged(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
      roles: Optional[QList[int]] = None,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::dataChanged(const QModelIndex
    &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#dataChanged

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : Optional[QList[int]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[int]()' is then passed on.
    """
    #  void QAbstractItemModel::dataChanged(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight, const QList<int> &roles)
    if roles is None:
      roles = QList[int]()
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel11dataChangedERK11QModelIndexS2_RK5QL'
        'istIiE',
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  @overload(Qt.Orientation, int, int)
  def headerDataChanged(
      self,
      orientation: Qt.Orientation,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::headerDataChanged(Qt::Orientation
    orientation, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#headerDataChanged

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.

    Raises
    ------

    ValueError
      A number is below 0, or the last comes before the first: a
      QSortFilterProxyModel reads its own table by them. One past the end is
      taken as the last there is. By hand since 2026-12-23 (the ledger's
      P242).
    """
    #  void QAbstractItemModel::headerDataChanged(Qt::Orientation
    #      orientation, int first, int last)
    if first < 0 or last < first - 1:
      infoSpec = """'headerDataChanged' of a '%s' was told of %d to %d: they
      are counted from 0 on, and the last one does not come before the
      first."""
      info = infoSpec % (type(self).__name__, first, last)
      raise ValueError(' '.join(info.split()))
    #  Up to the last there is: many a program names one more.
    from . import QModelIndex
    last = min(last, self._askVirtual(
        'rowCount' if orientation is Qt.Orientation.Vertical
        else 'columnCount', QModelIndex()) - 1)
    if last < first:
      return
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel17headerDataChangedEN2Qt11Orientation'
        'Eii',
        orientation.value, first, last,
    )

  @overload()
  @overload(QList[QPersistentModelIndex])
  @overload(QList[QPersistentModelIndex], LayoutChangeHint)
  def layoutChanged(
      self,
      parents: Optional[QList[QPersistentModelIndex]] = None,
      hint: LayoutChangeHint = LayoutChangeHint.NoLayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::layoutChanged(const
    QList<QPersistentModelIndex> &parents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#layoutChanged

    A program that sends this one alone, as many do once their rows are
    others, has 'layoutAboutToBeChanged' sent first where a proxy hears it;
    see '_announce'. By hand since 2026-12-23 (the ledger's P242).

    Parameters
    ----------

    parents : Optional[QList[QPersistentModelIndex]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QPersistentModelIndex]()' is then passed on.

    hint : LayoutChangeHint
      Passed on as its number. May be left out, as in Qt: it is then
      LayoutChangeHint.NoLayoutChangeHint.
    """
    #  void QAbstractItemModel::layoutChanged(const
    #      QList<QPersistentModelIndex> &parents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    if parents is None:
      from . import QPersistentModelIndex
      parents = QList[QPersistentModelIndex]()
    given = self._valueOf(parents)
    if self._announce('layoutChanged') and self.uglySide.call(
        'ritual_cute_model_hears_model'):
      self.uglySide.call(
          'ritual_ZN18QAbstractItemModel22layoutAboutToBeChangedERK5QListI2'
          '1QPersistentModelIndexENS_16LayoutChangeHintE',
          given, hint.value,
      )
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel13layoutChangedERK5QListI21QPersisten'
        'tModelIndexENS_16LayoutChangeHintE',
        given, hint.value,
    )

  @overload()
  @overload(QList[QPersistentModelIndex])
  @overload(QList[QPersistentModelIndex], LayoutChangeHint)
  def layoutAboutToBeChanged(
      self,
      parents: Optional[QList[QPersistentModelIndex]] = None,
      hint: LayoutChangeHint = LayoutChangeHint.NoLayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::layoutAboutToBeChanged(const
    QList<QPersistentModelIndex> &parents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#layoutAboutToBeChanged

    Parameters
    ----------

    parents : Optional[QList[QPersistentModelIndex]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QPersistentModelIndex]()' is then passed on.

    hint : LayoutChangeHint
      Passed on as its number. May be left out, as in Qt: it is then
      LayoutChangeHint.NoLayoutChangeHint.
    """
    #  void QAbstractItemModel::layoutAboutToBeChanged(const
    #      QList<QPersistentModelIndex> &parents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    if parents is None:
      from . import QPersistentModelIndex
      parents = QList[QPersistentModelIndex]()
    given = self._valueOf(parents)
    self._announce('layoutAboutToBeChanged')
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel22layoutAboutToBeChangedERK5QListI21Q'
        'PersistentModelIndexENS_16LayoutChangeHintE',
        given, hint.value,
    )

  @overload(QModelIndex, int, int)
  def rowsAboutToBeInserted(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::rowsAboutToBeInserted(const QModelIndex
    &parent, int first, int last, QPrivateSignal)': the signal sent before
    new rows come in under 'parent', to stand from 'first' to 'last'. An
    eldritch signal: C++ lets the class alone emit it, so emitting it from
    Python goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A
    program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#rowsAboutToBeInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('rowsAboutToBeInserted', parent, first, last)

  @overload(QModelIndex, int, int)
  def rowsInserted(self, parent: QModelIndex, first: int, last: int) -> None:
    """
    Qt's 'void QAbstractItemModel::rowsInserted(const QModelIndex &parent,
    int first, int last, QPrivateSignal)': the signal sent as new rows have
    come in under 'parent', and stand from 'first' to 'last'. An eldritch
    signal: C++ lets the class alone emit it, so emitting it from Python goes
    through Qt's meta-object, see 'Signal.emitThroughMeta'. A program
    connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#rowsInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('rowsInserted', parent, first, last)

  @overload(QModelIndex, int, int)
  def rowsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::rowsAboutToBeRemoved(const QModelIndex
    &parent, int first, int last, QPrivateSignal)': the signal sent before
    the rows from 'first' to 'last' under 'parent' go; they are still there.
    An eldritch signal: C++ lets the class alone emit it, so emitting it from
    Python goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A
    program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#rowsAboutToBeRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('rowsAboutToBeRemoved', parent, first, last)

  @overload(QModelIndex, int, int)
  def rowsRemoved(self, parent: QModelIndex, first: int, last: int) -> None:
    """
    Qt's 'void QAbstractItemModel::rowsRemoved(const QModelIndex &parent, int
    first, int last, QPrivateSignal)': the signal sent as the rows that stood
    from 'first' to 'last' under 'parent' are gone. An eldritch signal: C++
    lets the class alone emit it, so emitting it from Python goes through
    Qt's meta-object, see 'Signal.emitThroughMeta'. A program connects to it
    as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#rowsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('rowsRemoved', parent, first, last)

  @overload(QModelIndex, int, int)
  def columnsAboutToBeInserted(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::columnsAboutToBeInserted(const QModelIndex
    &parent, int first, int last, QPrivateSignal)': the signal sent before
    new columns come in under 'parent', to stand from 'first' to 'last'. An
    eldritch signal: C++ lets the class alone emit it, so emitting it from
    Python goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A
    program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#columnsAboutToBeInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('columnsAboutToBeInserted', parent, first, last)

  @overload(QModelIndex, int, int)
  def columnsInserted(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::columnsInserted(const QModelIndex &parent,
    int first, int last, QPrivateSignal)': the signal sent as new columns
    have come in under 'parent', and stand from 'first' to 'last'. An
    eldritch signal: C++ lets the class alone emit it, so emitting it from
    Python goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A
    program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#columnsInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('columnsInserted', parent, first, last)

  @overload(QModelIndex, int, int)
  def columnsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::columnsAboutToBeRemoved(const QModelIndex
    &parent, int first, int last, QPrivateSignal)': the signal sent before
    the columns from 'first' to 'last' under 'parent' go; they are still
    there. An eldritch signal: C++ lets the class alone emit it, so emitting
    it from Python goes through Qt's meta-object, see
    'Signal.emitThroughMeta'. A program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#columnsAboutToBeRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('columnsAboutToBeRemoved', parent, first, last)

  @overload(QModelIndex, int, int)
  def columnsRemoved(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::columnsRemoved(const QModelIndex &parent,
    int first, int last, QPrivateSignal)': the signal sent as the columns
    that stood from 'first' to 'last' under 'parent' are gone. An eldritch
    signal: C++ lets the class alone emit it, so emitting it from Python goes
    through Qt's meta-object, see 'Signal.emitThroughMeta'. A program
    connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#columnsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    self._sendChange('columnsRemoved', parent, first, last)

  def modelAboutToBeReset(self) -> None:
    """
    Qt's 'void QAbstractItemModel::modelAboutToBeReset(QPrivateSignal)': the
    signal sent by 'beginResetModel', before all the model holds becomes
    something else. An eldritch signal: C++ lets the class alone emit it, so
    emitting it from Python goes through Qt's meta-object, see
    'Signal.emitThroughMeta'. A program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#modelAboutToBeReset
    """
    Signal.emitThroughMeta(self, 'modelAboutToBeReset')

  def modelReset(self) -> None:
    """
    Qt's 'void QAbstractItemModel::modelReset(QPrivateSignal)': the signal
    sent by 'endResetModel', as all the model holds has become something
    else. An eldritch signal: C++ lets the class alone emit it, so emitting
    it from Python goes through Qt's meta-object, see
    'Signal.emitThroughMeta'. A program connects to it as to any signal.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#modelReset
    """
    Signal.emitThroughMeta(self, 'modelReset')

  @overload(QModelIndex, int, int, QModelIndex, int)
  def rowsAboutToBeMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destinationParent: QModelIndex,
      destinationRow: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::rowsAboutToBeMoved(const QModelIndex
    &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    &destinationParent, int destinationRow, QPrivateSignal)': the signal sent
    before the rows from 'sourceStart' to 'sourceEnd' under 'sourceParent' go
    to stand before 'destinationRow' under 'destinationParent'. An eldritch
    signal: C++ lets the class alone emit it, so emitting it from Python goes
    through Qt's meta-object, see 'Signal.emitThroughMeta'. A program
    connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#rowsAboutToBeMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    destinationRow : int
      Passed on as it is.
    """
    self._sendChange(
        'rowsAboutToBeMoved', sourceParent, sourceStart, sourceEnd,
        destinationParent, destinationRow)

  @overload(QModelIndex, int, int, QModelIndex, int)
  def rowsMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destinationParent: QModelIndex,
      destinationRow: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::rowsMoved(const QModelIndex &sourceParent,
    int sourceStart, int sourceEnd, const QModelIndex &destinationParent, int
    destinationRow, QPrivateSignal)': the signal sent as the rows that stood
    from 'sourceStart' to 'sourceEnd' under 'sourceParent' have gone to
    'destinationRow' under 'destinationParent'. An eldritch signal: C++ lets
    the class alone emit it, so emitting it from Python goes through Qt's
    meta-object, see 'Signal.emitThroughMeta'. A program connects to it as to
    any signal.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#rowsMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    destinationRow : int
      Passed on as it is.
    """
    self._sendChange(
        'rowsMoved', sourceParent, sourceStart, sourceEnd,
        destinationParent, destinationRow)

  @overload(QModelIndex, int, int, QModelIndex, int)
  def columnsAboutToBeMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destinationParent: QModelIndex,
      destinationColumn: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::columnsAboutToBeMoved(const QModelIndex
    &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    &destinationParent, int destinationColumn, QPrivateSignal)': the signal
    sent before the columns from 'sourceStart' to 'sourceEnd' under
    'sourceParent' go to stand before 'destinationColumn' under
    'destinationParent'. An eldritch signal: C++ lets the class alone emit
    it, so emitting it from Python goes through Qt's meta-object, see
    'Signal.emitThroughMeta'. A program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#columnsAboutToBeMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    destinationColumn : int
      Passed on as it is.
    """
    self._sendChange(
        'columnsAboutToBeMoved', sourceParent, sourceStart, sourceEnd,
        destinationParent, destinationColumn)

  @overload(QModelIndex, int, int, QModelIndex, int)
  def columnsMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destinationParent: QModelIndex,
      destinationColumn: int,
  ) -> None:
    """
    Qt's 'void QAbstractItemModel::columnsMoved(const QModelIndex
    &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    &destinationParent, int destinationColumn, QPrivateSignal)': the signal
    sent as the columns that stood from 'sourceStart' to 'sourceEnd' under
    'sourceParent' have gone to 'destinationColumn' under
    'destinationParent'. An eldritch signal: C++ lets the class alone emit
    it, so emitting it from Python goes through Qt's meta-object, see
    'Signal.emitThroughMeta'. A program connects to it as to any signal.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#columnsMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt hands a copy on.

    destinationColumn : int
      Passed on as it is.
    """
    self._sendChange(
        'columnsMoved', sourceParent, sourceStart, sourceEnd,
        destinationParent, destinationColumn)

  def submit(self) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::submit()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#submit
    """
    #  bool QAbstractItemModel::submit()
    ritual = 'ritual_ZN18QAbstractItemModel6submitEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAbstractItemModel6submitEv'
    return self.uglySide.call(ritual)

  def revert(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::revert()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#revert
    """
    #  void QAbstractItemModel::revert()
    ritual = 'ritual_ZN18QAbstractItemModel6revertEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAbstractItemModel6revertEv'
    self.uglySide.call(ritual)

  def resetInternalData(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::resetInternalData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#resetInternalData
    """
    #  void QAbstractItemModel::resetInternalData()
    ritual = 'ritual_ZN18QAbstractItemModel17resetInternalDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAbstractItemModel17resetInternalDataEv'
    self.uglySide.call(ritual)

  @overload(QList[QModelIndex], QDataStream)
  def encodeData(
      self,
      indexes: QList[QModelIndex],
      stream: QDataStream,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::encodeData(const QModelIndexList
    &indexes, QDataStream &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#encodeData

    Parameters
    ----------

    indexes : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QAbstractItemModel::encodeData(const QModelIndexList &indexes,
    #      QDataStream &stream) const
    self.uglySide.call(
        'ritual_ZNK18QAbstractItemModel10encodeDataERK5QListI11QModelIndexE'
        'R11QDataStream',
        self._valueOf(indexes), self._addressOf(stream),
    )

  @overload(int, int, QModelIndex, QDataStream)
  def decodeData(
      self,
      row: int,
      column: int,
      parent: QModelIndex,
      stream: QDataStream,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::decodeData(int row, int column,
    const QModelIndex &parent, QDataStream &stream)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#decodeData

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QAbstractItemModel::decodeData(int row, int column, const
    #      QModelIndex &parent, QDataStream &stream)
    return self.uglySide.call(
        'ritual_ZN18QAbstractItemModel10decodeDataEiiRK11QModelIndexR11QDat'
        'aStream',
        row, column, self._valueOf(parent), self._addressOf(stream),
    )

  @overload(QModelIndex, int, int)
  def beginInsertRows(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::beginInsertRows(const QModelIndex
    &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#beginInsertRows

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
    #  void QAbstractItemModel::beginInsertRows(const QModelIndex &parent,
    #      int first, int last)
    parentAt = self._valueOf(parent)
    self._openChange('InsertRows', parent, first, last)
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel15beginInsertRowsERK11QModelIndexii',
        parentAt, first, last,
    )

  def endInsertRows(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::endInsertRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#endInsertRows

    Raises
    ------

    RuntimeError
      No 'beginInsertRows' came before: Qt takes the change from where it
      notes them, without a look.
    """
    #  void QAbstractItemModel::endInsertRows()
    self._closeChange('InsertRows')
    self.uglySide.call('ritual_ZN18QAbstractItemModel13endInsertRowsEv')

  @overload(QModelIndex, int, int)
  def beginRemoveRows(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::beginRemoveRows(const QModelIndex
    &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#beginRemoveRows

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
    #  void QAbstractItemModel::beginRemoveRows(const QModelIndex &parent,
    #      int first, int last)
    parentAt = self._valueOf(parent)
    self._openChange('RemoveRows', parent, first, last)
    self._rowsGo()
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel15beginRemoveRowsERK11QModelIndexii',
        parentAt, first, last,
    )

  def endRemoveRows(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::endRemoveRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#endRemoveRows

    Raises
    ------

    RuntimeError
      No 'beginRemoveRows' came before: Qt takes the change from where it
      notes them, without a look.
    """
    #  void QAbstractItemModel::endRemoveRows()
    self._closeChange('RemoveRows')
    self.uglySide.call('ritual_ZN18QAbstractItemModel13endRemoveRowsEv')

  @overload(QModelIndex, int, int, QModelIndex, int)
  def beginMoveRows(
      self,
      sourceParent: QModelIndex,
      sourceFirst: int,
      sourceLast: int,
      destinationParent: QModelIndex,
      destinationRow: int,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::beginMoveRows(const QModelIndex
    &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    &destinationParent, int destinationRow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#beginMoveRows

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceFirst : int
      Passed on as it is.

    sourceLast : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationRow : int
      Passed on as it is.
    """
    #  bool QAbstractItemModel::beginMoveRows(const QModelIndex
    #      &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    #      &destinationParent, int destinationRow)
    sourceParentAt = self._valueOf(sourceParent)
    destinationParentAt = self._valueOf(destinationParent)
    self._openChange(
        'MoveRows', sourceParent, sourceFirst, sourceLast,
        destinationParent, destinationRow)
    isOpen = True
    try:
      isOpen = self.uglySide.call(
          'ritual_ZN18QAbstractItemModel13beginMoveRowsERK11QModelIndexii'
          'S2_i',
          sourceParentAt, sourceFirst, sourceLast,
          destinationParentAt, destinationRow,
      )
    finally:
      if not isOpen:
        self.__open_changes__.pop()
    return isOpen

  def endMoveRows(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::endMoveRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#endMoveRows

    Raises
    ------

    RuntimeError
      No 'beginMoveRows' came before: Qt takes the change from where it
      notes them, without a look.
    """
    #  void QAbstractItemModel::endMoveRows()
    self._closeChange('MoveRows')
    self.uglySide.call('ritual_ZN18QAbstractItemModel11endMoveRowsEv')

  @overload(QModelIndex, int, int)
  def beginInsertColumns(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::beginInsertColumns(const QModelIndex
    &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#beginInsertColumns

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
    #  void QAbstractItemModel::beginInsertColumns(const QModelIndex &parent,
    #      int first, int last)
    parentAt = self._valueOf(parent)
    self._openChange('InsertColumns', parent, first, last)
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel18beginInsertColumnsERK11QModelIndexi'
        'i',
        parentAt, first, last,
    )

  def endInsertColumns(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::endInsertColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#endInsertColumns

    Raises
    ------

    RuntimeError
      No 'beginInsertColumns' came before: Qt takes the change from where it
      notes them, without a look.
    """
    #  void QAbstractItemModel::endInsertColumns()
    self._closeChange('InsertColumns')
    self.uglySide.call('ritual_ZN18QAbstractItemModel16endInsertColumnsEv')

  @overload(QModelIndex, int, int)
  def beginRemoveColumns(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::beginRemoveColumns(const QModelIndex
    &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#beginRemoveColumns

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
    #  void QAbstractItemModel::beginRemoveColumns(const QModelIndex &parent,
    #      int first, int last)
    parentAt = self._valueOf(parent)
    self._openChange('RemoveColumns', parent, first, last)
    self._rowsGo()
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel18beginRemoveColumnsERK11QModelIndexi'
        'i',
        parentAt, first, last,
    )

  def endRemoveColumns(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::endRemoveColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#endRemoveColumns

    Raises
    ------

    RuntimeError
      No 'beginRemoveColumns' came before: Qt takes the change from where it
      notes them, without a look.
    """
    #  void QAbstractItemModel::endRemoveColumns()
    self._closeChange('RemoveColumns')
    self.uglySide.call('ritual_ZN18QAbstractItemModel16endRemoveColumnsEv')

  @overload(QModelIndex, int, int, QModelIndex, int)
  def beginMoveColumns(
      self,
      sourceParent: QModelIndex,
      sourceFirst: int,
      sourceLast: int,
      destinationParent: QModelIndex,
      destinationColumn: int,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemModel::beginMoveColumns(const QModelIndex
    &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    &destinationParent, int destinationColumn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#beginMoveColumns

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceFirst : int
      Passed on as it is.

    sourceLast : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationColumn : int
      Passed on as it is.
    """
    #  bool QAbstractItemModel::beginMoveColumns(const QModelIndex
    #      &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    #      &destinationParent, int destinationColumn)
    sourceParentAt = self._valueOf(sourceParent)
    destinationParentAt = self._valueOf(destinationParent)
    self._openChange(
        'MoveColumns', sourceParent, sourceFirst, sourceLast,
        destinationParent, destinationColumn)
    isOpen = True
    try:
      isOpen = self.uglySide.call(
          'ritual_ZN18QAbstractItemModel16beginMoveColumnsERK11QModelIndexii'
          'S2_i',
          sourceParentAt, sourceFirst, sourceLast,
          destinationParentAt, destinationColumn,
      )
    finally:
      if not isOpen:
        self.__open_changes__.pop()
    return isOpen

  def endMoveColumns(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::endMoveColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#endMoveColumns

    Raises
    ------

    RuntimeError
      No 'beginMoveColumns' came before: Qt takes the change from where it
      notes them, without a look.
    """
    #  void QAbstractItemModel::endMoveColumns()
    self._closeChange('MoveColumns')
    self.uglySide.call('ritual_ZN18QAbstractItemModel14endMoveColumnsEv')

  def beginResetModel(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::beginResetModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#beginResetModel
    """
    #  void QAbstractItemModel::beginResetModel()
    self._rowsGo()
    self.uglySide.call('ritual_ZN18QAbstractItemModel15beginResetModelEv')

  def endResetModel(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::endResetModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#endResetModel
    """
    #  void QAbstractItemModel::endResetModel()
    self.uglySide.call('ritual_ZN18QAbstractItemModel13endResetModelEv')

  @overload(QModelIndex, QModelIndex)
  def changePersistentIndex(
      self,
      from_: QModelIndex,
      to: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::changePersistentIndex(const
    QModelIndex &from, const QModelIndex &to)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#changePersistentIndex

    Parameters
    ----------

    from_ : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    to : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QAbstractItemModel::changePersistentIndex(const QModelIndex
    #      &from, const QModelIndex &to)
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel21changePersistentIndexERK11QModelInd'
        'exS2_',
        self._valueOf(from_), self._valueOf(to),
    )

  @overload(QList[QModelIndex], QList[QModelIndex])
  def changePersistentIndexList(
      self,
      from_: QList[QModelIndex],
      to: QList[QModelIndex],
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModel::changePersistentIndexList(const
    QModelIndexList &from, const QModelIndexList &to)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodel.html#changePersistentIndexList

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

    Raises
    ------

    ValueError
      The two are not equally long: Qt reads as many of 'to' as there are in
      'from_'. By hand on 2026-12-24 (the ledger's P295).
    """
    if len(from_) != len(to):
      infoSpec = """'changePersistentIndexList' of a '%s' was given %d
      indexes and %d to take their places: each has one."""
      info = infoSpec % (type(self).__name__, len(from_), len(to))
      raise ValueError(' '.join(info.split()))
    #  void QAbstractItemModel::changePersistentIndexList(const
    #      QModelIndexList &from, const QModelIndexList &to)
    self.uglySide.call(
        'ritual_ZN18QAbstractItemModel25changePersistentIndexListERK5QListI'
        '11QModelIndexES4_',
        self._valueOf(from_), self._valueOf(to),
    )


#  Qt's 'QList<QAbstractItemModel *>': the list of QAbstractItemModel, which
#  'QList[QAbstractItemModel]' gives. It is made here, so that there is one
#  as soon as there can be a QAbstractItemModel.
QList.createSpecialization(
    QAbstractItemModel, 'address',
    make='ritual_list_make_QAbstractItemModel_ptr',
    add='ritual_list_add_QAbstractItemModel_ptr',
    size='ritual_list_size_QAbstractItemModel_ptr',
    at='ritual_list_at_QAbstractItemModel_ptr',
    drop='ritual_list_drop_QAbstractItemModel_ptr',
)
