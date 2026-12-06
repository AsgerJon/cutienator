"""
QQmlTreeModelToTableModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmltreemodeltotablemodel_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlTreeModelToTableModel to be private: it declares the class in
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
from ..QtCore import Qt, QAbstractItemModel, QHash, QList, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QItemSelection, QMetaObject, QModelIndex
  from ..QtCore import QPersistentModelIndex, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QPersistentModelIndex = WAIT['QPersistentModelIndex']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTreeModelToTableModel(QAbstractItemModel):
  """
  The cute side of Qt's QQmlTreeModelToTableModel: a plain Python object
  standing in front of one C++ QQmlTreeModelToTableModel.

  It is built on the cute 'QAbstractItemModel', as Qt's
  QQmlTreeModelToTableModel is built on Qt's QAbstractItemModel, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlTreeModelToTableModel that has a ritual and that
  Python can call so far, 64 names in all: 'metaObject', 'tr', 'model',
  'rootIndex', 'setRootIndex', 'resetRootIndex', 'index', 'parent',
  'rowCount', 'columnCount', 'roleNames', 'data', 'setData', 'headerData',
  'flags', 'clearModelData', 'isVisible', 'childrenVisible', 'mapToModel',
  'mapFromModel', 'selectionForRowRange', 'showModelTopLevelItems',
  'showModelChildItems', 'itemIndex', 'expandPendingRows', 'lastChildIndex',
  'removeVisibleRows', 'dump', 'testConsistency', 'modelChanged',
  'rootIndexChanged', 'expanded', 'collapsed', 'expand', 'collapse',
  'setModel', 'isExpanded', 'hasChildren', 'hasSiblings', 'depthAtRow',
  'expandRow', 'expandRecursively', 'collapseRow', 'collapseRecursively',
  'modelHasBeenDestroyed', 'modelHasBeenReset', 'modelDataChanged',
  'modelLayoutAboutToBeChanged', 'modelLayoutChanged',
  'modelRowsAboutToBeInserted', 'modelRowsAboutToBeMoved',
  'modelRowsAboutToBeRemoved', 'modelRowsInserted', 'modelRowsMoved',
  'modelRowsRemoved', 'modelColumnsAboutToBeInserted',
  'modelColumnsAboutToBeRemoved', 'modelColumnsInserted',
  'modelColumnsRemoved', 'enableSignalAggregation',
  'disableSignalAggregation', 'isAggregatingSignals', 'emitQueuedSignals',
  'connectToModel'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQmlTreeModelToTableModel that Python can read are
  attributes, 10 in all: 'm_model', 'm_rootIndex', 'm_items',
  'm_expandedItems', 'm_itemsToExpand', 'm_lastItemIndex',
  'm_visibleRowsMoved', 'm_modelLayoutChanged', 'm_signalAggregatorStack',
  'm_queuedDataChanged'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlTreeModelToTableModel::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQmlTreeModelToTableModel::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQmlTreeModelToTableModel::queueDataChanged(int top, int
    bottom, std::initializer_list<int> roles)': takes a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QAbstractItemModel>
    QQmlTreeModelToTableModel::m_model': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 72 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQmlTreeModelToTableModel is created at the first use, not by
    'QQmlTreeModelToTableModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlTreeModelToTableModel.
  - Qt tells when it has removed the C++ QQmlTreeModelToTableModel. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlTreeModelToTableModel that has no cute function
    yet, 'queueDataChanged', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQmlTreeModelToTableModel, each a class in
  #  here as in C++.

  class DataChangedParams(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTreeModelToTableModel::DataChangedParams: a
    plain Python object standing in front of one C++
    QQmlTreeModelToTableModel::DataChangedParams.

    C++ hands a QQmlTreeModelToTableModel::DataChangedParams around as a
    copy, so every C++ QQmlTreeModelToTableModel::DataChangedParams behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlTreeModelToTableModel::DataChangedParams yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQmlTreeModelToTableModel::DataChangedParams that Python can read
    are attributes, 2 in all: 'top', 'bottom'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlTreeModelToTableModel::DataChangedParams::~DataChangedParams()':
      the destructor: Python removes its C++
      QQmlTreeModelToTableModel::DataChangedParams by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQmlTreeModelToTableModel::DataChangedParams is created at the
      first use, not by 'QQmlTreeModelToTableModel::DataChangedParams(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTreeModelToTableModel::DataChangedParams back
      gives a copy the ritual made for Python, in a new cute
      QQmlTreeModelToTableModel::DataChangedParams.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTreeModelToTableModel::DataChangedParams'

    #  Qt's '~QQmlTreeModelToTableModel::DataChangedParams()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQmlTreeModelToTableModel::DataChangedParams behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QQmlTreeModelToTableModel17DataChangedParamsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTreeModelToTableModel::DataChangedParams,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    top = Field()
    bottom = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @top.GET
    def _getTop(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTreeModelToTableModel::DataChangedParams::top'.
      """
      #  reads the data member int
      #      QQmlTreeModelToTableModel::DataChangedParams::top
      return self.uglySide.call(
          'ritual_get_25QQmlTreeModelToTableModel17DataChangedParams3top',
      )

    @bottom.GET
    def _getBottom(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTreeModelToTableModel::DataChangedParams::bottom'.
      """
      #  reads the data member int
      #      QQmlTreeModelToTableModel::DataChangedParams::bottom
      return self.uglySide.call(
          'ritual_get_25QQmlTreeModelToTableModel17DataChangedParams6bottom',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @top.SET
    def _setTop(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTreeModelToTableModel::DataChangedParams::top'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('top', value, int)
      #  writes the data member int
      #      QQmlTreeModelToTableModel::DataChangedParams::top
      self.uglySide.call(
          'ritual_set_25QQmlTreeModelToTableModel17DataChangedParams3top',
          value,
      )

    @bottom.SET
    def _setBottom(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTreeModelToTableModel::DataChangedParams::bottom'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bottom', value, int)
      #  writes the data member int
      #      QQmlTreeModelToTableModel::DataChangedParams::bottom
      self.uglySide.call(
          'ritual_set_25QQmlTreeModelToTableModel17DataChangedParams6bottom',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DataChangedParams:
      """
      Gives a new QQmlTreeModelToTableModel::DataChangedParams made by Qt's
      copy constructor: a C++ QQmlTreeModelToTableModel::DataChangedParams of
      its own, which Python owns, holding what this one holds.
      """
      return QQmlTreeModelToTableModel.DataChangedParams(self)

    def __deepcopy__(self, memo: dict) -> DataChangedParams:
      """As '__copy__': C++ copies a QQmlTreeModelToTableModel::DataChangedParams whole."""
      return QQmlTreeModelToTableModel.DataChangedParams(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTreeModelToTableModel::DataChangedParams::DataChangedParams()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltreemodeltotablemodel-datachangedparams.html
      """
      #  QQmlTreeModelToTableModel::DataChangedParams::DataChangedParams()
      self._noteCreation(
          QQmlTreeModelToTableModel.DataChangedParams,
          lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlTreeModelToTableModel17DataChangedParamsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlTreeModelToTableModel.DataChangedParams,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTreeModelToTableModel::DataChangedParams::DataChangedParams(const
      QQmlTreeModelToTableModel::DataChangedParams &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltreemodeltotablemodel-datachangedparams.html

      Parameters
      ----------

      other : QQmlTreeModelToTableModel.DataChangedParams
        Passed on as a value: Qt reads the C++
        QQmlTreeModelToTableModel::DataChangedParams, which stays Python's
        own.
      """
      #  QQmlTreeModelToTableModel::DataChangedParams::DataChangedParams(
      #      const QQmlTreeModelToTableModel::DataChangedParams &other)
      self._noteCreation(
          QQmlTreeModelToTableModel.DataChangedParams,
          lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlTreeModelToTableModel17DataChangedParamsC1ERK'
              'S0_',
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

  #  Qt's 'QList<QQmlTreeModelToTableModel::DataChangedParams>': the list of
  #  QQmlTreeModelToTableModel::DataChangedParams, which
  #  'QList[DataChangedParams]' gives. It is made here, so that there is one
  #  as soon as there can be a QQmlTreeModelToTableModel::DataChangedParams.
  QList.createSpecialization(
      DataChangedParams, 'value',
      make='ritual_list_make_QQmlTreeModelToTableModel__DataChangedParams',
      add='ritual_list_add_QQmlTreeModelToTableModel__DataChangedParams',
      size='ritual_list_size_QQmlTreeModelToTableModel__DataChangedParams',
      at='ritual_list_at_QQmlTreeModelToTableModel__DataChangedParams',
      drop='ritual_list_drop_QQmlTreeModelToTableModel__DataChangedParams',
  )

  class SignalFreezer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTreeModelToTableModel::SignalFreezer: a plain
    Python object standing in front of one C++
    QQmlTreeModelToTableModel::SignalFreezer.

    C++ hands a QQmlTreeModelToTableModel::SignalFreezer around as a copy, so
    every C++ QQmlTreeModelToTableModel::SignalFreezer behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlTreeModelToTableModel::SignalFreezer yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTreeModelToTableModel::SignalFreezer that Python can read are
    attributes, 1 in all: 'm_parent'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTreeModelToTableModel::SignalFreezer::~SignalFreezer()': the
      destructor: Python removes its C++
      QQmlTreeModelToTableModel::SignalFreezer by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlTreeModelToTableModel::SignalFreezer is created at the
      first use, not by 'QQmlTreeModelToTableModel::SignalFreezer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTreeModelToTableModel::SignalFreezer back gives
      a copy the ritual made for Python, in a new cute
      QQmlTreeModelToTableModel::SignalFreezer.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlTreeModelToTableModel = WAIT['QQmlTreeModelToTableModel']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTreeModelToTableModel::SignalFreezer'

    #  What C++ makes a QQmlTreeModelToTableModel::SignalFreezer of, unasked,
    #  where a QQmlTreeModelToTableModel::SignalFreezer is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QQmlTreeModelToTableModel::SignalFreezer is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QQmlTreeModelToTableModel',)

    #  Qt's '~QQmlTreeModelToTableModel::SignalFreezer()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlTreeModelToTableModel::SignalFreezer behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QQmlTreeModelToTableModel13SignalFreezerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTreeModelToTableModel::SignalFreezer,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    m_parent = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_parent.GET
    def _getM_parent(self) -> Optional[QQmlTreeModelToTableModel]:
      """
      Reads Qt's data member 'QQmlTreeModelToTableModel *
      QQmlTreeModelToTableModel::SignalFreezer::m_parent'.
      """
      #  reads the data member QQmlTreeModelToTableModel *
      #      QQmlTreeModelToTableModel::SignalFreezer::m_parent
      address = self.uglySide.call(
          'ritual_get_25QQmlTreeModelToTableModel13SignalFreezer8m_parent',
      )
      return QQmlTreeModelToTableModel._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_parent.SET
    def _setM_parent(self, value: QQmlTreeModelToTableModel) -> None:
      """
      Writes Qt's data member 'QQmlTreeModelToTableModel *
      QQmlTreeModelToTableModel::SignalFreezer::m_parent'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlTreeModelToTableModel, NoneType)):
        raise TypeException(
            'm_parent', value, QQmlTreeModelToTableModel, NoneType)
      #  writes the data member QQmlTreeModelToTableModel *
      #      QQmlTreeModelToTableModel::SignalFreezer::m_parent
      self.uglySide.call(
          'ritual_set_25QQmlTreeModelToTableModel13SignalFreezer8m_parent',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SignalFreezer:
      """
      Gives a new QQmlTreeModelToTableModel::SignalFreezer made by Qt's copy
      constructor: a C++ QQmlTreeModelToTableModel::SignalFreezer of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlTreeModelToTableModel.SignalFreezer(self)

    def __deepcopy__(self, memo: dict) -> SignalFreezer:
      """As '__copy__': C++ copies a QQmlTreeModelToTableModel::SignalFreezer whole."""
      return QQmlTreeModelToTableModel.SignalFreezer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQmlTreeModelToTableModel)
    @overload(NoneType)
    def __init__(self, parent: Optional[QQmlTreeModelToTableModel]) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTreeModelToTableModel::SignalFreezer::SignalFreezer(
      QQmlTreeModelToTableModel *parent)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltreemodeltotablemodel-signalfreezer.html

      Parameters
      ----------

      parent : Optional[QQmlTreeModelToTableModel]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQmlTreeModelToTableModel::SignalFreezer::SignalFreezer(
      #      QQmlTreeModelToTableModel *parent)
      self._noteCreation(
          QQmlTreeModelToTableModel.SignalFreezer, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlTreeModelToTableModel13SignalFreezerC1EPS_',
              self._addressOf(parent),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlTreeModelToTableModel.SignalFreezer,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTreeModelToTableModel::SignalFreezer::SignalFreezer(const
      QQmlTreeModelToTableModel::SignalFreezer &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltreemodeltotablemodel-signalfreezer.html

      Parameters
      ----------

      other : QQmlTreeModelToTableModel.SignalFreezer
        Passed on as a value: Qt reads the C++
        QQmlTreeModelToTableModel::SignalFreezer, which stays Python's own.
      """
      #  QQmlTreeModelToTableModel::SignalFreezer::SignalFreezer(const
      #      QQmlTreeModelToTableModel::SignalFreezer &other)
      self._noteCreation(
          QQmlTreeModelToTableModel.SignalFreezer, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlTreeModelToTableModel13SignalFreezerC1ERKS0_',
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

  class TreeItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTreeModelToTableModel::TreeItem: a plain Python
    object standing in front of one C++ QQmlTreeModelToTableModel::TreeItem.

    C++ hands a QQmlTreeModelToTableModel::TreeItem around as a copy, so
    every C++ QQmlTreeModelToTableModel::TreeItem behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlTreeModelToTableModel::TreeItem that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTreeModelToTableModel::TreeItem that Python can read are attributes,
    3 in all: 'index', 'depth', 'expanded'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTreeModelToTableModel::TreeItem::~TreeItem()': the
      destructor: Python removes its C++ QQmlTreeModelToTableModel::TreeItem
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlTreeModelToTableModel::TreeItem is created at the first
      use, not by 'QQmlTreeModelToTableModel::TreeItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTreeModelToTableModel::TreeItem back gives a
      copy the ritual made for Python, in a new cute
      QQmlTreeModelToTableModel::TreeItem.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QModelIndex = WAIT['QModelIndex']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTreeModelToTableModel::TreeItem'

    #  Qt's '~QQmlTreeModelToTableModel::TreeItem()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlTreeModelToTableModel::TreeItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN25QQmlTreeModelToTableModel8TreeItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTreeModelToTableModel::TreeItem, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    index = Field()
    depth = Field()
    expanded = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.GET
    def _getIndex(self) -> QPersistentModelIndex:
      """
      Reads Qt's data member 'QPersistentModelIndex
      QQmlTreeModelToTableModel::TreeItem::index' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlTreeModelToTableModel::TreeItem. It keeps this object alive while
      it is held.
      """
      #  reads the data member QPersistentModelIndex
      #      QQmlTreeModelToTableModel::TreeItem::index
      address = self.uglySide.call(
          'ritual_get_25QQmlTreeModelToTableModel8TreeItem5index',
      )
      from ..QtCore import QPersistentModelIndex
      return QPersistentModelIndex._cuteInside(address, self)

    @depth.GET
    def _getDepth(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTreeModelToTableModel::TreeItem::depth'.
      """
      #  reads the data member int QQmlTreeModelToTableModel::TreeItem::depth
      return self.uglySide.call(
          'ritual_get_25QQmlTreeModelToTableModel8TreeItem5depth',
      )

    @expanded.GET
    def _getExpanded(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTreeModelToTableModel::TreeItem::expanded'.
      """
      #  reads the data member bool
      #      QQmlTreeModelToTableModel::TreeItem::expanded
      return self.uglySide.call(
          'ritual_get_25QQmlTreeModelToTableModel8TreeItem8expanded',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.SET
    def _setIndex(self, value: QPersistentModelIndex) -> None:
      """
      Writes Qt's data member 'QPersistentModelIndex
      QQmlTreeModelToTableModel::TreeItem::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPersistentModelIndex
      if not isinstance(value, QPersistentModelIndex):
        raise TypeException('index', value, QPersistentModelIndex)
      #  writes the data member QPersistentModelIndex
      #      QQmlTreeModelToTableModel::TreeItem::index
      self.uglySide.call(
          'ritual_set_25QQmlTreeModelToTableModel8TreeItem5index',
          self._valueOf(value),
      )

    @depth.SET
    def _setDepth(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTreeModelToTableModel::TreeItem::depth'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('depth', value, int)
      #  writes the data member int
      #      QQmlTreeModelToTableModel::TreeItem::depth
      self.uglySide.call(
          'ritual_set_25QQmlTreeModelToTableModel8TreeItem5depth', value,
      )

    @expanded.SET
    def _setExpanded(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTreeModelToTableModel::TreeItem::expanded'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('expanded', value, bool)
      #  writes the data member bool
      #      QQmlTreeModelToTableModel::TreeItem::expanded
      self.uglySide.call(
          'ritual_set_25QQmlTreeModelToTableModel8TreeItem8expanded', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TreeItem:
      """
      Gives a new QQmlTreeModelToTableModel::TreeItem made by Qt's copy
      constructor: a C++ QQmlTreeModelToTableModel::TreeItem of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlTreeModelToTableModel.TreeItem(self)

    def __deepcopy__(self, memo: dict) -> TreeItem:
      """As '__copy__': C++ copies a QQmlTreeModelToTableModel::TreeItem whole."""
      return QQmlTreeModelToTableModel.TreeItem(self)

    @overload(THIS)
    def __eq__(self, other: QQmlTreeModelToTableModel.TreeItem) -> bool:
      """
      Calls Qt's 'bool QQmlTreeModelToTableModel::TreeItem::operator==(const
      TreeItem &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltreemodeltotablemodel-treeitem.html

      Parameters
      ----------

      other : QQmlTreeModelToTableModel.TreeItem
        Passed on as a value: Qt reads the C++
        QQmlTreeModelToTableModel::TreeItem, which stays Python's own.
      """
      #  bool QQmlTreeModelToTableModel::TreeItem::operator==(const TreeItem
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK25QQmlTreeModelToTableModel8TreeItemeqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QModelIndex)
    @overload(QModelIndex, int)
    @overload(QModelIndex, int, int)
    def __init__(
        self,
        idx: Optional[QModelIndex] = None,
        d: int = 0,
        e: int = 0,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTreeModelToTableModel::TreeItem::TreeItem(const QModelIndex &idx,
      int d, int e)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltreemodeltotablemodel-treeitem.html#TreeItem

      Parameters
      ----------

      idx : Optional[QModelIndex]
        Passed on as a value: Qt reads the C++ QModelIndex, which stays
        Python's own. May be left out, as in Qt: a new 'QModelIndex()' is
        then passed on.

      d : int
        Passed on as it is. May be left out, as in Qt: it is then 0.

      e : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  QQmlTreeModelToTableModel::TreeItem::TreeItem(const QModelIndex
      #      &idx, int d, int e)
      if idx is None:
        from ..QtCore import QModelIndex
        idx = QModelIndex()
      self._noteCreation(
          QQmlTreeModelToTableModel.TreeItem, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlTreeModelToTableModel8TreeItemC1ERK11QModelIn'
              'dexii',
              self._valueOf(idx), d, e,
          ))

    @overload(THIS)
    def __init__(self, other: QQmlTreeModelToTableModel.TreeItem) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTreeModelToTableModel::TreeItem::TreeItem(const
      QQmlTreeModelToTableModel::TreeItem &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltreemodeltotablemodel-treeitem.html#TreeItem

      Parameters
      ----------

      other : QQmlTreeModelToTableModel.TreeItem
        Passed on as a value: Qt reads the C++
        QQmlTreeModelToTableModel::TreeItem, which stays Python's own.
      """
      #  QQmlTreeModelToTableModel::TreeItem::TreeItem(const
      #      QQmlTreeModelToTableModel::TreeItem &other)
      self._noteCreation(
          QQmlTreeModelToTableModel.TreeItem, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlTreeModelToTableModel8TreeItemC1ERKS0_',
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

  #  Qt's 'QList<QQmlTreeModelToTableModel::TreeItem>': the list of
  #  QQmlTreeModelToTableModel::TreeItem, which 'QList[TreeItem]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QQmlTreeModelToTableModel::TreeItem.
  QList.createSpecialization(
      TreeItem, 'value',
      make='ritual_list_make_QQmlTreeModelToTableModel__TreeItem',
      add='ritual_list_add_QQmlTreeModelToTableModel__TreeItem',
      size='ritual_list_size_QQmlTreeModelToTableModel__TreeItem',
      at='ritual_list_at_QQmlTreeModelToTableModel__TreeItem',
      drop='ritual_list_drop_QQmlTreeModelToTableModel__TreeItem',
  )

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
    Calls Qt's 'QString QQmlTreeModelToTableModel::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#tr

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
    #  QString QQmlTreeModelToTableModel::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN25QQmlTreeModelToTableModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTreeModelToTableModel'
  #  The signals Qt declares in QQmlTreeModelToTableModel, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'modelChanged', 'rootIndexChanged', 'expanded', 'collapsed',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTreeModelToTableModel, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_model = Field()
  m_rootIndex = Field()
  m_items = Field()
  m_expandedItems = Field()
  m_itemsToExpand = Field()
  m_lastItemIndex = Field()
  m_visibleRowsMoved = Field()
  m_modelLayoutChanged = Field()
  m_signalAggregatorStack = Field()
  m_queuedDataChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_model.GET
  def _getM_model(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QPointer<QAbstractItemModel>
    QQmlTreeModelToTableModel::m_model'.
    """
    #  reads the data member QPointer<QAbstractItemModel>
    #      QQmlTreeModelToTableModel::m_model
    address = self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel7m_model',
    )
    return QAbstractItemModel._cuteAt(address)

  @m_rootIndex.GET
  def _getM_rootIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QQmlTreeModelToTableModel::m_rootIndex' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlTreeModelToTableModel. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QQmlTreeModelToTableModel::m_rootIndex
    address = self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel11m_rootIndex',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @m_items.GET
  def _getM_items(self) -> QList[TreeItem]:
    """
    Reads Qt's data member 'QList<QQmlTreeModelToTableModel::TreeItem>
    QQmlTreeModelToTableModel::m_items' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlTreeModelToTableModel. It keeps this object alive while it is held.
    """
    #  reads the data member QList<TreeItem>
    #      QQmlTreeModelToTableModel::m_items
    address = self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel7m_items',
    )
    return QList[QQmlTreeModelToTableModel.TreeItem]._cuteInside(address, self)

  @m_expandedItems.GET
  def _getM_expandedItems(self) -> QSet[QPersistentModelIndex]:
    """
    Reads Qt's data member 'QSet<QPersistentModelIndex>
    QQmlTreeModelToTableModel::m_expandedItems' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlTreeModelToTableModel. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QPersistentModelIndex>
    #      QQmlTreeModelToTableModel::m_expandedItems
    address = self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel15m_expandedItems',
    )
    from ..QtCore import QPersistentModelIndex
    return QSet[QPersistentModelIndex]._cuteInside(address, self)

  @m_itemsToExpand.GET
  def _getM_itemsToExpand(self) -> QList[TreeItem]:
    """
    Reads Qt's data member 'QList<QQmlTreeModelToTableModel::TreeItem>
    QQmlTreeModelToTableModel::m_itemsToExpand' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlTreeModelToTableModel. It keeps this object alive while it is held.
    """
    #  reads the data member QList<TreeItem>
    #      QQmlTreeModelToTableModel::m_itemsToExpand
    address = self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel15m_itemsToExpand',
    )
    return QList[QQmlTreeModelToTableModel.TreeItem]._cuteInside(address, self)

  @m_lastItemIndex.GET
  def _getM_lastItemIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlTreeModelToTableModel::m_lastItemIndex'.
    """
    #  reads the data member int QQmlTreeModelToTableModel::m_lastItemIndex
    return self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel15m_lastItemIndex',
    )

  @m_visibleRowsMoved.GET
  def _getM_visibleRowsMoved(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlTreeModelToTableModel::m_visibleRowsMoved'.
    """
    #  reads the data member bool
    #      QQmlTreeModelToTableModel::m_visibleRowsMoved
    return self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel18m_visibleRowsMoved',
    )

  @m_modelLayoutChanged.GET
  def _getM_modelLayoutChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlTreeModelToTableModel::m_modelLayoutChanged'.
    """
    #  reads the data member bool
    #      QQmlTreeModelToTableModel::m_modelLayoutChanged
    return self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel20m_modelLayoutChanged',
    )

  @m_signalAggregatorStack.GET
  def _getM_signalAggregatorStack(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlTreeModelToTableModel::m_signalAggregatorStack'.
    """
    #  reads the data member int
    #      QQmlTreeModelToTableModel::m_signalAggregatorStack
    return self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel23m_signalAggregatorStack',
    )

  @m_queuedDataChanged.GET
  def _getM_queuedDataChanged(self) -> QList[DataChangedParams]:
    """
    Reads Qt's data member
    'QList<QQmlTreeModelToTableModel::DataChangedParams>
    QQmlTreeModelToTableModel::m_queuedDataChanged' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlTreeModelToTableModel. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DataChangedParams>
    #      QQmlTreeModelToTableModel::m_queuedDataChanged
    address = self.uglySide.call(
        'ritual_get_25QQmlTreeModelToTableModel19m_queuedDataChanged',
    )
    return QList[QQmlTreeModelToTableModel.DataChangedParams]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlTreeModelToTableModel::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlTreeModelToTableModel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def model(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'QAbstractItemModel *QQmlTreeModelToTableModel::model()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#model

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemModel *QQmlTreeModelToTableModel::model() const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel5modelEv',
    )
    return QAbstractItemModel._cuteAt(address)

  def rootIndex(self) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QQmlTreeModelToTableModel::rootIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#rootIndex

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QQmlTreeModelToTableModel::rootIndex() const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel9rootIndexEv',
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def index(
      self,
      row: int,
      column: int,
      parent: Optional[QModelIndex] = None,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QQmlTreeModelToTableModel::index(int row, int
    column, const QModelIndex &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#index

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
    """
    #  QModelIndex QQmlTreeModelToTableModel::index(int row, int column,
    #      const QModelIndex &parent) const
    if parent is None:
      from ..QtCore import QModelIndex
      parent = QModelIndex()
    ritual = 'ritual_ZNK25QQmlTreeModelToTableModel5indexEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QQmlTreeModelToTableModel5indexEiiRK11QModelInde'
          'x')
    address = self.uglySide.call(ritual, row, column, self._valueOf(parent))
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def parent(self, child: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QQmlTreeModelToTableModel::parent(const
    QModelIndex &child) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#parent

    Parameters
    ----------

    child : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QQmlTreeModelToTableModel::parent(const QModelIndex
    #      &child) const
    ritual = 'ritual_ZNK25QQmlTreeModelToTableModel6parentERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QQmlTreeModelToTableModel6parentERK11QModelIndex')
    address = self.uglySide.call(ritual, self._valueOf(child))
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload()
  @overload(QModelIndex)
  def rowCount(self, parent: Optional[QModelIndex] = None) -> int:
    """
    Calls Qt's 'int QQmlTreeModelToTableModel::rowCount(const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#rowCount

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  int QQmlTreeModelToTableModel::rowCount(const QModelIndex &parent)
    #      const
    if parent is None:
      from ..QtCore import QModelIndex
      parent = QModelIndex()
    ritual = 'ritual_ZNK25QQmlTreeModelToTableModel8rowCountERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QQmlTreeModelToTableModel8rowCountERK11QModelInd'
          'ex')
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload()
  @overload(QModelIndex)
  def columnCount(self, parent: Optional[QModelIndex] = None) -> int:
    """
    Calls Qt's 'int QQmlTreeModelToTableModel::columnCount(const QModelIndex
    &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#columnCount

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  int QQmlTreeModelToTableModel::columnCount(const QModelIndex &parent)
    #      const
    if parent is None:
      from ..QtCore import QModelIndex
      parent = QModelIndex()
    ritual = (
        'ritual_ZNK25QQmlTreeModelToTableModel11columnCountERK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QQmlTreeModelToTableModel11columnCountERK11QMode'
          'lIndex')
    return self.uglySide.call(ritual, self._valueOf(parent))

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> QQmlTreeModelToTableModel::roleNames()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QQmlTreeModelToTableModel::roleNames() const
    ritual = 'ritual_ZNK25QQmlTreeModelToTableModel9roleNamesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QQmlTreeModelToTableModel9roleNamesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @overload(QModelIndex, int)
  def data(self, index: QModelIndex, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlTreeModelToTableModel::data(const QModelIndex
    &a0, int role) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#data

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
    #  QVariant QQmlTreeModelToTableModel::data(const QModelIndex &a0, int
    #      role) const
    ritual = 'ritual_ZNK25QQmlTreeModelToTableModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QQmlTreeModelToTableModel4dataERK11QModelIndexi')
    address = self.uglySide.call(ritual, self._valueOf(index), role)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int, Qt.Orientation, int)
  def headerData(
      self,
      section: int,
      orientation: Qt.Orientation,
      role: int,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlTreeModelToTableModel::headerData(int section,
    Qt::Orientation orientation, int role) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#headerData

    Parameters
    ----------

    section : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    role : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlTreeModelToTableModel::headerData(int section,
    #      Qt::Orientation orientation, int role) const
    ritual = (
        'ritual_ZNK25QQmlTreeModelToTableModel10headerDataEiN2Qt11Orientati'
        'onEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QQmlTreeModelToTableModel10headerDataEiN2Qt11Ori'
          'entationEi')
    address = self.uglySide.call(ritual, section, orientation.value, role)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  def flags(self, index: QModelIndex) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QQmlTreeModelToTableModel::flags(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#flags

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
    #  Qt::ItemFlags QQmlTreeModelToTableModel::flags(const QModelIndex
    #      &index) const
    ritual = 'ritual_ZNK25QQmlTreeModelToTableModel5flagsERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QQmlTreeModelToTableModel5flagsERK11QModelIndex')
    return Qt.ItemFlags(self.uglySide.call(ritual, self._valueOf(index)))

  @overload(QModelIndex)
  def mapToModel(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QQmlTreeModelToTableModel::mapToModel(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#mapToModel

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
    #  QModelIndex QQmlTreeModelToTableModel::mapToModel(const QModelIndex
    #      &index) const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel10mapToModelERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int)
  def mapToModel(self, row: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QQmlTreeModelToTableModel::mapToModel(int row)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#mapToModel

    Parameters
    ----------

    row : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QQmlTreeModelToTableModel::mapToModel(int row) const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel10mapToModelEi', row,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def mapFromModel(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QQmlTreeModelToTableModel::mapFromModel(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#mapFromModel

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
    #  QModelIndex QQmlTreeModelToTableModel::mapFromModel(const QModelIndex
    #      &index) const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel12mapFromModelERK11QModelInde'
        'x',
        self._valueOf(index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex, QModelIndex)
  def selectionForRowRange(
      self,
      fromIndex: QModelIndex,
      toIndex: QModelIndex,
  ) -> QItemSelection:
    """
    Calls Qt's 'QItemSelection
    QQmlTreeModelToTableModel::selectionForRowRange(const QModelIndex
    &fromIndex, const QModelIndex &toIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    fromIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    toIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QItemSelection
      A new cute QItemSelection around the copy Qt gave back. Python owns it.
    """
    #  QItemSelection QQmlTreeModelToTableModel::selectionForRowRange(const
    #      QModelIndex &fromIndex, const QModelIndex &toIndex) const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel20selectionForRowRangeERK11QM'
        'odelIndexS2_',
        self._valueOf(fromIndex), self._valueOf(toIndex),
    )
    from ..QtCore import QItemSelection
    return QItemSelection._cuteOwning(address)

  @overload(QModelIndex)
  def itemIndex(self, index: QModelIndex) -> int:
    """
    Calls Qt's 'int QQmlTreeModelToTableModel::itemIndex(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#itemIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QQmlTreeModelToTableModel::itemIndex(const QModelIndex &index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel9itemIndexERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def lastChildIndex(self, index: QModelIndex) -> int:
    """
    Calls Qt's 'int QQmlTreeModelToTableModel::lastChildIndex(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#lastChildIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QQmlTreeModelToTableModel::lastChildIndex(const QModelIndex
    #      &index) const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel14lastChildIndexERK11QModelIn'
        'dex',
        self._valueOf(index),
    )

  @overload()
  @overload(bool)
  def testConsistency(self, dumpOnFail: bool = False) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::testConsistency(bool
    dumpOnFail) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#testConsistency

    Parameters
    ----------

    dumpOnFail : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQmlTreeModelToTableModel::testConsistency(bool dumpOnFail) const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel15testConsistencyEb',
        dumpOnFail,
    )

  @overload(QModelIndex)
  def isExpanded(self, a0: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::isExpanded(const QModelIndex
    &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#isExpanded

    Parameters
    ----------

    a0 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QQmlTreeModelToTableModel::isExpanded(const QModelIndex &a0)
    #      const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel10isExpandedERK11QModelIndex',
        self._valueOf(a0),
    )

  @overload(int)
  def isExpanded(self, row: int) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::isExpanded(int row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#isExpanded

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QQmlTreeModelToTableModel::isExpanded(int row) const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel10isExpandedEi', row,
    )

  @overload(int)
  def hasChildren(self, row: int) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::hasChildren(int row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#hasChildren

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QQmlTreeModelToTableModel::hasChildren(int row) const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel11hasChildrenEi', row,
    )

  @overload(int)
  def hasSiblings(self, row: int) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::hasSiblings(int row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#hasSiblings

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QQmlTreeModelToTableModel::hasSiblings(int row) const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel11hasSiblingsEi', row,
    )

  @overload(int)
  def depthAtRow(self, row: int) -> int:
    """
    Calls Qt's 'int QQmlTreeModelToTableModel::depthAtRow(int row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#depthAtRow

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  int QQmlTreeModelToTableModel::depthAtRow(int row) const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel10depthAtRowEi', row,
    )

  def isAggregatingSignals(self) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::isAggregatingSignals()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html
    """
    #  bool QQmlTreeModelToTableModel::isAggregatingSignals() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlTreeModelToTableModel20isAggregatingSignalsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootIndex.SET
  def _setM_rootIndex(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QQmlTreeModelToTableModel::m_rootIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('m_rootIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QQmlTreeModelToTableModel::m_rootIndex
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel11m_rootIndex',
        self._valueOf(value),
    )

  @m_items.SET
  def _setM_items(self, value: QList[TreeItem]) -> None:
    """
    Writes Qt's data member 'QList<QQmlTreeModelToTableModel::TreeItem>
    QQmlTreeModelToTableModel::m_items'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlTreeModelToTableModel.TreeItem](value)
    if not isinstance(value, QList[QQmlTreeModelToTableModel.TreeItem]):
      raise TypeException(
          'm_items', value, QList[QQmlTreeModelToTableModel.TreeItem])
    #  writes the data member QList<TreeItem>
    #      QQmlTreeModelToTableModel::m_items
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel7m_items',
        self._valueOf(value),
    )

  @m_expandedItems.SET
  def _setM_expandedItems(self, value: QSet[QPersistentModelIndex]) -> None:
    """
    Writes Qt's data member 'QSet<QPersistentModelIndex>
    QQmlTreeModelToTableModel::m_expandedItems'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if isinstance(value, (list, tuple)):
      value = QSet[QPersistentModelIndex](value)
    if not isinstance(value, QSet[QPersistentModelIndex]):
      raise TypeException(
          'm_expandedItems', value, QSet[QPersistentModelIndex])
    #  writes the data member QSet<QPersistentModelIndex>
    #      QQmlTreeModelToTableModel::m_expandedItems
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel15m_expandedItems',
        self._valueOf(value),
    )

  @m_itemsToExpand.SET
  def _setM_itemsToExpand(self, value: QList[TreeItem]) -> None:
    """
    Writes Qt's data member 'QList<QQmlTreeModelToTableModel::TreeItem>
    QQmlTreeModelToTableModel::m_itemsToExpand'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlTreeModelToTableModel.TreeItem](value)
    if not isinstance(value, QList[QQmlTreeModelToTableModel.TreeItem]):
      raise TypeException(
          'm_itemsToExpand', value, QList[QQmlTreeModelToTableModel.TreeItem])
    #  writes the data member QList<TreeItem>
    #      QQmlTreeModelToTableModel::m_itemsToExpand
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel15m_itemsToExpand',
        self._valueOf(value),
    )

  @m_lastItemIndex.SET
  def _setM_lastItemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlTreeModelToTableModel::m_lastItemIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastItemIndex', value, int)
    #  writes the data member int QQmlTreeModelToTableModel::m_lastItemIndex
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel15m_lastItemIndex', value,
    )

  @m_visibleRowsMoved.SET
  def _setM_visibleRowsMoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlTreeModelToTableModel::m_visibleRowsMoved'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visibleRowsMoved', value, bool)
    #  writes the data member bool
    #      QQmlTreeModelToTableModel::m_visibleRowsMoved
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel18m_visibleRowsMoved', value,
    )

  @m_modelLayoutChanged.SET
  def _setM_modelLayoutChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlTreeModelToTableModel::m_modelLayoutChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_modelLayoutChanged', value, bool)
    #  writes the data member bool
    #      QQmlTreeModelToTableModel::m_modelLayoutChanged
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel20m_modelLayoutChanged',
        value,
    )

  @m_signalAggregatorStack.SET
  def _setM_signalAggregatorStack(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlTreeModelToTableModel::m_signalAggregatorStack'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_signalAggregatorStack', value, int)
    #  writes the data member int
    #      QQmlTreeModelToTableModel::m_signalAggregatorStack
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel23m_signalAggregatorStack',
        value,
    )

  @m_queuedDataChanged.SET
  def _setM_queuedDataChanged(self, value: QList[DataChangedParams]) -> None:
    """
    Writes Qt's data member
    'QList<QQmlTreeModelToTableModel::DataChangedParams>
    QQmlTreeModelToTableModel::m_queuedDataChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlTreeModelToTableModel.DataChangedParams](value)
    if not isinstance(value, QList[QQmlTreeModelToTableModel.DataChangedParams]):
      raise TypeException(
          'm_queuedDataChanged', value, QList[QQmlTreeModelToTableModel.DataChangedParams])
    #  writes the data member QList<DataChangedParams>
    #      QQmlTreeModelToTableModel::m_queuedDataChanged
    self.uglySide.call(
        'ritual_set_25QQmlTreeModelToTableModel19m_queuedDataChanged',
        self._valueOf(value),
    )

  @overload(QModelIndex)
  def setRootIndex(self, idx: QModelIndex) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::setRootIndex(const
    QModelIndex &idx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#setRootIndex

    Parameters
    ----------

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QQmlTreeModelToTableModel::setRootIndex(const QModelIndex &idx)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel12setRootIndexERK11QModelIndex',
        self._valueOf(idx),
    )

  @overload(QModelIndex, QVariant, int)
  def setData(self, index: QModelIndex, value: QVariant, role: int) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::setData(const QModelIndex
    &index, const QVariant &value, int role)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#setData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is.
    """
    #  bool QQmlTreeModelToTableModel::setData(const QModelIndex &index,
    #      const QVariant &value, int role)
    ritual = (
        'ritual_ZN25QQmlTreeModelToTableModel7setDataERK11QModelIndexRK8QVa'
        'rianti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQmlTreeModelToTableModel7setDataERK11QModelIndex'
          'RK8QVarianti')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(value), role,
    )

  @overload(QAbstractItemModel)
  @overload(NoneType)
  def setModel(self, model: Optional[QAbstractItemModel]) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::setModel(QAbstractItemModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#setModel

    Parameters
    ----------

    model : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTreeModelToTableModel::setModel(QAbstractItemModel *model)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel8setModelEP18QAbstractItemMode'
        'l',
        self._addressOf(model),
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
    'QQmlTreeModelToTableModel::QQmlTreeModelToTableModel(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlTreeModelToTableModel::QQmlTreeModelToTableModel(QObject *parent)
    self._noteCreation(QQmlTreeModelToTableModel, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN25QQmlTreeModelToTableModelC1EP7QObject',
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

  def resetRootIndex(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::resetRootIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#resetRootIndex
    """
    #  void QQmlTreeModelToTableModel::resetRootIndex()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel14resetRootIndexEv',
    )

  def clearModelData(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::clearModelData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#clearModelData
    """
    #  void QQmlTreeModelToTableModel::clearModelData()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel14clearModelDataEv',
    )

  @overload(QModelIndex)
  def isVisible(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::isVisible(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#isVisible

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QQmlTreeModelToTableModel::isVisible(const QModelIndex &index)
    return self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel9isVisibleERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def childrenVisible(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QQmlTreeModelToTableModel::childrenVisible(const
    QModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#childrenVisible

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QQmlTreeModelToTableModel::childrenVisible(const QModelIndex
    #      &index)
    return self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel15childrenVisibleERK11QModelIn'
        'dex',
        self._valueOf(index),
    )

  @overload()
  @overload(bool)
  def showModelTopLevelItems(self, doInsertRows: bool = True) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::showModelTopLevelItems(bool
    doInsertRows)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    doInsertRows : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlTreeModelToTableModel::showModelTopLevelItems(bool
    #      doInsertRows)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel22showModelTopLevelItemsEb',
        doInsertRows,
    )

  @overload(TreeItem, int, int)
  @overload(TreeItem, int, int, bool)
  @overload(TreeItem, int, int, bool, bool)
  def showModelChildItems(
      self,
      parent: TreeItem,
      start: int,
      end: int,
      doInsertRows: bool = True,
      doExpandPendingRows: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::showModelChildItems(const
    TreeItem &parent, int start, int end, bool doInsertRows, bool
    doExpandPendingRows)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#showModelChildItems

    Parameters
    ----------

    parent : TreeItem
      Passed on as a value: Qt reads the C++
      QQmlTreeModelToTableModel::TreeItem, which stays Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    doInsertRows : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    doExpandPendingRows : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlTreeModelToTableModel::showModelChildItems(const TreeItem
    #      &parent, int start, int end, bool doInsertRows, bool
    #      doExpandPendingRows)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel19showModelChildItemsERKNS_8Tr'
        'eeItemEiibb',
        self._valueOf(parent), start, end, doInsertRows, doExpandPendingRows,
    )

  @overload()
  @overload(bool)
  def expandPendingRows(self, doInsertRows: bool = True) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::expandPendingRows(bool
    doInsertRows)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#expandPendingRows

    Parameters
    ----------

    doInsertRows : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlTreeModelToTableModel::expandPendingRows(bool doInsertRows)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel17expandPendingRowsEb',
        doInsertRows,
    )

  @overload(int, int)
  @overload(int, int, bool)
  def removeVisibleRows(
      self,
      startIndex: int,
      endIndex: int,
      doRemoveRows: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::removeVisibleRows(int
    startIndex, int endIndex, bool doRemoveRows)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#removeVisibleRows

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    endIndex : int
      Passed on as it is.

    doRemoveRows : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlTreeModelToTableModel::removeVisibleRows(int startIndex, int
    #      endIndex, bool doRemoveRows)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel17removeVisibleRowsEiib',
        startIndex, endIndex, doRemoveRows,
    )

  def dump(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::dump() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#dump
    """
    #  void QQmlTreeModelToTableModel::dump() const
    self.uglySide.call('ritual_ZNK25QQmlTreeModelToTableModel4dumpEv')

  @overload(QAbstractItemModel)
  @overload(NoneType)
  def modelChanged(self, model: Optional[QAbstractItemModel]) -> None:
    """
    Calls Qt's 'void
    QQmlTreeModelToTableModel::modelChanged(QAbstractItemModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelChanged

    Parameters
    ----------

    model : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTreeModelToTableModel::modelChanged(QAbstractItemModel
    #      *model)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel12modelChangedEP18QAbstractIte'
        'mModel',
        self._addressOf(model),
    )

  def rootIndexChanged(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::rootIndexChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#rootIndexChanged
    """
    #  void QQmlTreeModelToTableModel::rootIndexChanged()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel16rootIndexChangedEv',
    )

  @overload(QModelIndex)
  def expanded(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::expanded(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#expanded

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QQmlTreeModelToTableModel::expanded(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel8expandedERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def collapsed(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::collapsed(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#collapsed

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QQmlTreeModelToTableModel::collapsed(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel9collapsedERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def expand(self, idx: QModelIndex) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::expand(const QModelIndex
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#expand

    Parameters
    ----------

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QQmlTreeModelToTableModel::expand(const QModelIndex &a0)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel6expandERK11QModelIndex',
        self._valueOf(idx),
    )

  @overload(QModelIndex)
  def collapse(self, idx: QModelIndex) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::collapse(const QModelIndex
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#collapse

    Parameters
    ----------

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QQmlTreeModelToTableModel::collapse(const QModelIndex &a0)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel8collapseERK11QModelIndex',
        self._valueOf(idx),
    )

  @overload(int)
  def expandRow(self, n: int) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::expandRow(int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#expandRow

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::expandRow(int n)
    self.uglySide.call('ritual_ZN25QQmlTreeModelToTableModel9expandRowEi', n)

  @overload(int, int)
  def expandRecursively(self, row: int, depth: int) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::expandRecursively(int row,
    int depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#expandRecursively

    Parameters
    ----------

    row : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::expandRecursively(int row, int depth)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel17expandRecursivelyEii',
        row, depth,
    )

  @overload(int)
  def collapseRow(self, n: int) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::collapseRow(int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#collapseRow

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::collapseRow(int n)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel11collapseRowEi', n,
    )

  @overload(int)
  def collapseRecursively(self, row: int) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::collapseRecursively(int
    row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#collapseRecursively

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::collapseRecursively(int row)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel19collapseRecursivelyEi', row,
    )

  def modelHasBeenDestroyed(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelHasBeenDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html
    """
    #  void QQmlTreeModelToTableModel::modelHasBeenDestroyed()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel21modelHasBeenDestroyedEv',
    )

  def modelHasBeenReset(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelHasBeenReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelHasBeenReset
    """
    #  void QQmlTreeModelToTableModel::modelHasBeenReset()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel17modelHasBeenResetEv',
    )

  @overload(QModelIndex, QModelIndex, QList[int])
  def modelDataChanged(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
      roles: QList[int],
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelDataChanged(const
    QModelIndex &topLeft, const QModelIndex &bottomRight, const QList<int>
    &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelDataChanged

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlTreeModelToTableModel::modelDataChanged(const QModelIndex
    #      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel16modelDataChangedERK11QModelI'
        'ndexS2_RK5QListIiE',
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  @overload(
      QList[QPersistentModelIndex], QAbstractItemModel.LayoutChangeHint,
  )
  def modelLayoutAboutToBeChanged(
      self,
      parents: QList[QPersistentModelIndex],
      hint: QAbstractItemModel.LayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTreeModelToTableModel::modelLayoutAboutToBeChanged(const
    QList<QPersistentModelIndex> &parents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    parents : QList[QPersistentModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number.
    """
    #  void QQmlTreeModelToTableModel::modelLayoutAboutToBeChanged(const
    #      QList<QPersistentModelIndex> &parents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel27modelLayoutAboutToBeChangedE'
        'RK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChan'
        'geHintE',
        self._valueOf(parents), hint.value,
    )

  @overload(
      QList[QPersistentModelIndex], QAbstractItemModel.LayoutChangeHint,
  )
  def modelLayoutChanged(
      self,
      parents: QList[QPersistentModelIndex],
      hint: QAbstractItemModel.LayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelLayoutChanged(const
    QList<QPersistentModelIndex> &parents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelLayoutChanged

    Parameters
    ----------

    parents : QList[QPersistentModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number.
    """
    #  void QQmlTreeModelToTableModel::modelLayoutChanged(const
    #      QList<QPersistentModelIndex> &parents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel18modelLayoutChangedERK5QListI'
        '21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE',
        self._valueOf(parents), hint.value,
    )

  @overload(QModelIndex, int, int)
  def modelRowsAboutToBeInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTreeModelToTableModel::modelRowsAboutToBeInserted(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelRowsAboutToBeInserted(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel26modelRowsAboutToBeInsertedER'
        'K11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def modelRowsAboutToBeMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destinationParent: QModelIndex,
      destinationRow: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelRowsAboutToBeMoved(const
    QModelIndex &sourceParent, int sourceStart, int sourceEnd, const
    QModelIndex &destinationParent, int destinationRow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationRow : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelRowsAboutToBeMoved(const
    #      QModelIndex &sourceParent, int sourceStart, int sourceEnd, const
    #      QModelIndex &destinationParent, int destinationRow)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel23modelRowsAboutToBeMovedERK11'
        'QModelIndexiiS2_i',
        self._valueOf(sourceParent), sourceStart, sourceEnd,
        self._valueOf(destinationParent), destinationRow,
    )

  @overload(QModelIndex, int, int)
  def modelRowsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTreeModelToTableModel::modelRowsAboutToBeRemoved(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelRowsAboutToBeRemoved(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel25modelRowsAboutToBeRemovedERK'
        '11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelRowsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelRowsInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelRowsInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelRowsInserted(const QModelIndex
    #      &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel17modelRowsInsertedERK11QModel'
        'Indexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def modelRowsMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destinationParent: QModelIndex,
      destinationRow: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelRowsMoved(const
    QModelIndex &sourceParent, int sourceStart, int sourceEnd, const
    QModelIndex &destinationParent, int destinationRow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelRowsMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationRow : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelRowsMoved(const QModelIndex
    #      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    #      &destinationParent, int destinationRow)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel14modelRowsMovedERK11QModelInd'
        'exiiS2_i',
        self._valueOf(sourceParent), sourceStart, sourceEnd,
        self._valueOf(destinationParent), destinationRow,
    )

  @overload(QModelIndex, int, int)
  def modelRowsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelRowsRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelRowsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelRowsRemoved(const QModelIndex
    #      &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel16modelRowsRemovedERK11QModelI'
        'ndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelColumnsAboutToBeInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTreeModelToTableModel::modelColumnsAboutToBeInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelColumnsAboutToBeInserted(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel29modelColumnsAboutToBeInserte'
        'dERK11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelColumnsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTreeModelToTableModel::modelColumnsAboutToBeRemoved(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelColumnsAboutToBeRemoved(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel28modelColumnsAboutToBeRemoved'
        'ERK11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelColumnsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelColumnsInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelColumnsInserted(const QModelIndex
    #      &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel20modelColumnsInsertedERK11QMo'
        'delIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelColumnsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::modelColumnsRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#modelColumnsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QQmlTreeModelToTableModel::modelColumnsRemoved(const QModelIndex
    #      &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel19modelColumnsRemovedERK11QMod'
        'elIndexii',
        self._valueOf(parent), start, end,
    )

  def enableSignalAggregation(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::enableSignalAggregation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html
    """
    #  void QQmlTreeModelToTableModel::enableSignalAggregation()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel23enableSignalAggregationEv',
    )

  def disableSignalAggregation(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::disableSignalAggregation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html
    """
    #  void QQmlTreeModelToTableModel::disableSignalAggregation()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel24disableSignalAggregationEv',
    )

  def emitQueuedSignals(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::emitQueuedSignals()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#emitQueuedSignals
    """
    #  void QQmlTreeModelToTableModel::emitQueuedSignals()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel17emitQueuedSignalsEv',
    )

  def connectToModel(self) -> None:
    """
    Calls Qt's 'void QQmlTreeModelToTableModel::connectToModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltreemodeltotablemodel.html#connectToModel
    """
    #  void QQmlTreeModelToTableModel::connectToModel()
    self.uglySide.call(
        'ritual_ZN25QQmlTreeModelToTableModel14connectToModelEv',
    )

  @staticmethod
  def queueDataChanged(*__, **_) -> Never:
    """
    Qt's 'void QQmlTreeModelToTableModel::queueDataChanged(int top, int
    bottom, std::initializer_list<int> roles)': takes a type Python has no
    way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlTreeModelToTableModel.queueDataChanged' has no cute function "
        "yet. Qt's 'void QQmlTreeModelToTableModel::queueDataChanged(int "
        "top, int bottom, std::initializer_list<int> roles)': takes a type "
        "Python has no way to hand over yet.")
