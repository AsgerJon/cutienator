"""
Scatter3DController binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/scatter3dcontroller_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Scatter3DController to be private: it declares the class in a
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
from ..QtCore import QList, QObject
from . import Abstract3DController, QAbstract3DAxis, QAbstract3DGraph

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRect
  from . import Q3DScene, QAbstract3DSeries, QScatter3DSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']
  QAbstract3DSeries = WAIT['QtDataVisualization:QAbstract3DSeries']
  QRect = WAIT['QRect']
  QScatter3DSeries = WAIT['QtDataVisualization:QScatter3DSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scatter3DController(Abstract3DController):
  """
  The cute side of Qt's Scatter3DController: a plain Python object standing
  in front of one C++ Scatter3DController.

  It is built on the cute 'Abstract3DController', as Qt's Scatter3DController
  is built on Qt's Abstract3DController, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Scatter3DController that has a ritual and that
  Python can call so far, 23 names in all: 'metaObject', 'tr',
  'initializeOpenGL', 'setSelectionMode', 'selectedSeries',
  'setSelectedItem', 'invalidSelectionIndex', 'clearSelection',
  'synchDataToRenderer', 'addSeries', 'removeSeries', 'scatterSeriesList',
  'handleAxisAutoAdjustRangeChangedInOrientation',
  'handleAxisRangeChangedBySender', 'handlePendingClick', 'adjustAxisRanges',
  'handleArrayReset', 'handleItemsAdded', 'handleItemsChanged',
  'handleItemsRemoved', 'handleItemsInserted', 'selectedSeriesChanged',
  'startRecordingRemovesAndInserts'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's Scatter3DController that Python
  can read are attributes, 7 in all: 'm_changeTracker', 'm_changedItems',
  'm_renderer', 'm_selectedItem', 'm_selectedItemSeries',
  'm_insertRemoveRecords', 'm_recordInsertsAndRemoves'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Scatter3DController::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Scatter3DController::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Scatter3DController::~Scatter3DController()': the destructor:
    Python never removes a C++ Scatter3DController.

  What has no ritual
  ------------------

  4 of the 31 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ Scatter3DController is created at the first use, not by
    'Scatter3DController(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Scatter3DController.
  - Qt tells when it has removed the C++ Scatter3DController. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside Scatter3DController, each a class in here
  #  as in C++.

  class ChangeItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Scatter3DController::ChangeItem: a plain Python
    object standing in front of one C++ Scatter3DController::ChangeItem.

    C++ hands a Scatter3DController::ChangeItem around as a copy, so every
    C++ Scatter3DController::ChangeItem behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's Scatter3DController::ChangeItem yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    Scatter3DController::ChangeItem that Python can read are attributes, 2 in
    all: 'series', 'index'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Scatter3DController::ChangeItem::~ChangeItem()': the destructor:
      Python removes its C++ Scatter3DController::ChangeItem by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ Scatter3DController::ChangeItem is created at the first use,
      not by 'Scatter3DController::ChangeItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Scatter3DController::ChangeItem back gives a copy
      the ritual made for Python, in a new cute
      Scatter3DController::ChangeItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Scatter3DController::ChangeItem'

    #  Qt's '~Scatter3DController::ChangeItem()'. Naming it makes this a
    #  value class: Python owns every C++ Scatter3DController::ChangeItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19Scatter3DController10ChangeItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Scatter3DController::ChangeItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QScatter3DSeries]:
      """
      Reads Qt's data member 'QScatter3DSeries *
      Scatter3DController::ChangeItem::series'.
      """
      #  reads the data member QScatter3DSeries *
      #      Scatter3DController::ChangeItem::series
      address = self.uglySide.call(
          'ritual_get_19Scatter3DController10ChangeItem6series',
      )
      from . import QScatter3DSeries
      return QScatter3DSeries._cuteAt(address)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int Scatter3DController::ChangeItem::index'.
      """
      #  reads the data member int Scatter3DController::ChangeItem::index
      return self.uglySide.call(
          'ritual_get_19Scatter3DController10ChangeItem5index',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QScatter3DSeries) -> None:
      """
      Writes Qt's data member 'QScatter3DSeries *
      Scatter3DController::ChangeItem::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QScatter3DSeries
      if not isinstance(value, (QScatter3DSeries, NoneType)):
        raise TypeException('series', value, QScatter3DSeries, NoneType)
      #  writes the data member QScatter3DSeries *
      #      Scatter3DController::ChangeItem::series
      self.uglySide.call(
          'ritual_set_19Scatter3DController10ChangeItem6series',
          self._addressOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int Scatter3DController::ChangeItem::index'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int Scatter3DController::ChangeItem::index
      self.uglySide.call(
          'ritual_set_19Scatter3DController10ChangeItem5index', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeItem:
      """
      Gives a new Scatter3DController::ChangeItem made by Qt's copy
      constructor: a C++ Scatter3DController::ChangeItem of its own, which
      Python owns, holding what this one holds.
      """
      return Scatter3DController.ChangeItem(self)

    def __deepcopy__(self, memo: dict) -> ChangeItem:
      """As '__copy__': C++ copies a Scatter3DController::ChangeItem whole."""
      return Scatter3DController.ChangeItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Scatter3DController::ChangeItem::ChangeItem()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/scatter3dcontroller-changeitem.html#ChangeItem
      """
      #  Scatter3DController::ChangeItem::ChangeItem()
      self._noteCreation(
          Scatter3DController.ChangeItem, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Scatter3DController10ChangeItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Scatter3DController.ChangeItem) -> None:
      """
      Notes what was given, for Qt's
      'Scatter3DController::ChangeItem::ChangeItem(const
      Scatter3DController::ChangeItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/scatter3dcontroller-changeitem.html#ChangeItem

      Parameters
      ----------

      other : Scatter3DController.ChangeItem
        Passed on as a value: Qt reads the C++
        Scatter3DController::ChangeItem, which stays Python's own.
      """
      #  Scatter3DController::ChangeItem::ChangeItem(const
      #      Scatter3DController::ChangeItem &other)
      self._noteCreation(
          Scatter3DController.ChangeItem, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Scatter3DController10ChangeItemC1ERKS0_',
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

  #  Qt's 'QList<Scatter3DController::ChangeItem>': the list of
  #  Scatter3DController::ChangeItem, which 'QList[ChangeItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  Scatter3DController::ChangeItem.
  QList.createSpecialization(
      ChangeItem, 'value',
      make='ritual_list_make_Scatter3DController__ChangeItem',
      add='ritual_list_add_Scatter3DController__ChangeItem',
      size='ritual_list_size_Scatter3DController__ChangeItem',
      at='ritual_list_at_Scatter3DController__ChangeItem',
      drop='ritual_list_drop_Scatter3DController__ChangeItem',
  )

  class InsertRemoveRecord(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Scatter3DController::InsertRemoveRecord: a plain
    Python object standing in front of one C++
    Scatter3DController::InsertRemoveRecord.

    C++ hands a Scatter3DController::InsertRemoveRecord around as a copy, so
    every C++ Scatter3DController::InsertRemoveRecord behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's Scatter3DController::InsertRemoveRecord yet. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    Scatter3DController::InsertRemoveRecord that Python can read are
    attributes, 4 in all: 'm_isInsert', 'm_startIndex', 'm_count',
    'm_series'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Scatter3DController::InsertRemoveRecord::~InsertRemoveRecord()':
      the destructor: Python removes its C++
      Scatter3DController::InsertRemoveRecord by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ Scatter3DController::InsertRemoveRecord is created at the first
      use, not by 'Scatter3DController::InsertRemoveRecord(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Scatter3DController::InsertRemoveRecord back gives
      a copy the ritual made for Python, in a new cute
      Scatter3DController::InsertRemoveRecord.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QAbstract3DSeries = WAIT['QtDataVisualization:QAbstract3DSeries']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Scatter3DController::InsertRemoveRecord'

    #  Qt's '~Scatter3DController::InsertRemoveRecord()'. Naming it makes
    #  this a value class: Python owns every C++
    #  Scatter3DController::InsertRemoveRecord behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19Scatter3DController18InsertRemoveRecordD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Scatter3DController::InsertRemoveRecord, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    m_isInsert = Field()
    m_startIndex = Field()
    m_count = Field()
    m_series = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_isInsert.GET
    def _getM_isInsert(self) -> bool:
      """
      Reads Qt's data member 'bool
      Scatter3DController::InsertRemoveRecord::m_isInsert'.
      """
      #  reads the data member bool
      #      Scatter3DController::InsertRemoveRecord::m_isInsert
      return self.uglySide.call(
          'ritual_get_19Scatter3DController18InsertRemoveRecord10m_isInsert',
      )

    @m_startIndex.GET
    def _getM_startIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Scatter3DController::InsertRemoveRecord::m_startIndex'.
      """
      #  reads the data member int
      #      Scatter3DController::InsertRemoveRecord::m_startIndex
      return self.uglySide.call(
          'ritual_get_19Scatter3DController18InsertRemoveRecord12m_startInd'
          'ex',
      )

    @m_count.GET
    def _getM_count(self) -> int:
      """
      Reads Qt's data member 'int
      Scatter3DController::InsertRemoveRecord::m_count'.
      """
      #  reads the data member int
      #      Scatter3DController::InsertRemoveRecord::m_count
      return self.uglySide.call(
          'ritual_get_19Scatter3DController18InsertRemoveRecord7m_count',
      )

    @m_series.GET
    def _getM_series(self) -> Optional[QAbstract3DSeries]:
      """
      Reads Qt's data member 'QAbstract3DSeries *
      Scatter3DController::InsertRemoveRecord::m_series'.
      """
      #  reads the data member QAbstract3DSeries *
      #      Scatter3DController::InsertRemoveRecord::m_series
      address = self.uglySide.call(
          'ritual_get_19Scatter3DController18InsertRemoveRecord8m_series',
      )
      from . import QAbstract3DSeries
      return QAbstract3DSeries._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_isInsert.SET
    def _setM_isInsert(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Scatter3DController::InsertRemoveRecord::m_isInsert'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_isInsert', value, bool)
      #  writes the data member bool
      #      Scatter3DController::InsertRemoveRecord::m_isInsert
      self.uglySide.call(
          'ritual_set_19Scatter3DController18InsertRemoveRecord10m_isInsert',
          value,
      )

    @m_startIndex.SET
    def _setM_startIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Scatter3DController::InsertRemoveRecord::m_startIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_startIndex', value, int)
      #  writes the data member int
      #      Scatter3DController::InsertRemoveRecord::m_startIndex
      self.uglySide.call(
          'ritual_set_19Scatter3DController18InsertRemoveRecord12m_startInd'
          'ex',
          value,
      )

    @m_count.SET
    def _setM_count(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Scatter3DController::InsertRemoveRecord::m_count'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_count', value, int)
      #  writes the data member int
      #      Scatter3DController::InsertRemoveRecord::m_count
      self.uglySide.call(
          'ritual_set_19Scatter3DController18InsertRemoveRecord7m_count',
          value,
      )

    @m_series.SET
    def _setM_series(self, value: QAbstract3DSeries) -> None:
      """
      Writes Qt's data member 'QAbstract3DSeries *
      Scatter3DController::InsertRemoveRecord::m_series'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QAbstract3DSeries
      if not isinstance(value, (QAbstract3DSeries, NoneType)):
        raise TypeException('m_series', value, QAbstract3DSeries, NoneType)
      #  writes the data member QAbstract3DSeries *
      #      Scatter3DController::InsertRemoveRecord::m_series
      self.uglySide.call(
          'ritual_set_19Scatter3DController18InsertRemoveRecord8m_series',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InsertRemoveRecord:
      """
      Gives a new Scatter3DController::InsertRemoveRecord made by Qt's copy
      constructor: a C++ Scatter3DController::InsertRemoveRecord of its own,
      which Python owns, holding what this one holds.
      """
      return Scatter3DController.InsertRemoveRecord(self)

    def __deepcopy__(self, memo: dict) -> InsertRemoveRecord:
      """As '__copy__': C++ copies a Scatter3DController::InsertRemoveRecord whole."""
      return Scatter3DController.InsertRemoveRecord(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Scatter3DController::InsertRemoveRecord::InsertRemoveRecord()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/scatter3dcontroller-insertremoverecord.html
      """
      #  Scatter3DController::InsertRemoveRecord::InsertRemoveRecord()
      self._noteCreation(
          Scatter3DController.InsertRemoveRecord, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Scatter3DController18InsertRemoveRecordC1Ev',
          ))

    @overload(bool, int, int, QAbstract3DSeries)
    @overload(bool, int, int, NoneType)
    def __init__(
        self,
        isInsert: bool,
        startIndex: int,
        count: int,
        series: Optional[QAbstract3DSeries],
    ) -> None:
      """
      Notes what was given, for Qt's
      'Scatter3DController::InsertRemoveRecord::InsertRemoveRecord(bool
      isInsert, int startIndex, int count, QAbstract3DSeries *series)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/scatter3dcontroller-insertremoverecord.html

      Parameters
      ----------

      isInsert : bool
        Passed on as it is.

      startIndex : int
        Passed on as it is.

      count : int
        Passed on as it is.

      series : Optional[QAbstract3DSeries]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  Scatter3DController::InsertRemoveRecord::InsertRemoveRecord(bool
      #      isInsert, int startIndex, int count, QAbstract3DSeries *series)
      self._noteCreation(
          Scatter3DController.InsertRemoveRecord, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Scatter3DController18InsertRemoveRecordC1EbiiP17Q'
              'Abstract3DSeries',
              isInsert, startIndex, count, self._addressOf(series),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: Scatter3DController.InsertRemoveRecord,
    ) -> None:
      """
      Notes what was given, for Qt's
      'Scatter3DController::InsertRemoveRecord::InsertRemoveRecord(const
      Scatter3DController::InsertRemoveRecord &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/scatter3dcontroller-insertremoverecord.html

      Parameters
      ----------

      other : Scatter3DController.InsertRemoveRecord
        Passed on as a value: Qt reads the C++
        Scatter3DController::InsertRemoveRecord, which stays Python's own.
      """
      #  Scatter3DController::InsertRemoveRecord::InsertRemoveRecord(const
      #      Scatter3DController::InsertRemoveRecord &other)
      self._noteCreation(
          Scatter3DController.InsertRemoveRecord, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Scatter3DController18InsertRemoveRecordC1ERKS0_',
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

  #  Qt's 'QList<Scatter3DController::InsertRemoveRecord>': the list of
  #  Scatter3DController::InsertRemoveRecord, which
  #  'QList[InsertRemoveRecord]' gives. It is made here, so that there is one
  #  as soon as there can be a Scatter3DController::InsertRemoveRecord.
  QList.createSpecialization(
      InsertRemoveRecord, 'value',
      make='ritual_list_make_Scatter3DController__InsertRemoveRecord',
      add='ritual_list_add_Scatter3DController__InsertRemoveRecord',
      size='ritual_list_size_Scatter3DController__InsertRemoveRecord',
      at='ritual_list_at_Scatter3DController__InsertRemoveRecord',
      drop='ritual_list_drop_Scatter3DController__InsertRemoveRecord',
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
    Calls Qt's 'QString Scatter3DController::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3dcontroller.html#tr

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
    #  QString Scatter3DController::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN19Scatter3DController2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def invalidSelectionIndex() -> int:
    """
    Calls Qt's 'int Scatter3DController::invalidSelectionIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#invalidSelectionIndex
    """
    #  int Scatter3DController::invalidSelectionIndex()
    return Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN19Scatter3DController21invalidSelectionIndexEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Scatter3DController'
  #  The signals Qt declares in Scatter3DController, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('selectedSeriesChanged',)

  #  A C++ Scatter3DController Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Scatter3DController'

  #  The functions Qt calls itself that Scatter3DController is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'scatterSeriesList': (
          ('_ZN19Scatter3DController17scatterSeriesListEv',
           ('address', 'list', 'QList|QtDataVisualization:QScatter3DSeries'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Scatter3DController, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_changeTracker = Field()
  m_changedItems = Field()
  m_renderer = Field()
  m_selectedItem = Field()
  m_selectedItemSeries = Field()
  m_insertRemoveRecords = Field()
  m_recordInsertsAndRemoves = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Scatter3DChangeBitField:
    """
    Reads Qt's data member 'Scatter3DChangeBitField
    Scatter3DController::m_changeTracker' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Scatter3DController. It keeps this object alive while it is held.
    """
    #  reads the data member Scatter3DChangeBitField
    #      Scatter3DController::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_19Scatter3DController15m_changeTracker',
    )
    from . import Scatter3DChangeBitField
    return Scatter3DChangeBitField._cuteInside(address, self)

  @m_changedItems.GET
  def _getM_changedItems(self) -> QList[ChangeItem]:
    """
    Reads Qt's data member 'QList<Scatter3DController::ChangeItem>
    Scatter3DController::m_changedItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Scatter3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeItem>
    #      Scatter3DController::m_changedItems
    address = self.uglySide.call(
        'ritual_get_19Scatter3DController14m_changedItems',
    )
    return QList[Scatter3DController.ChangeItem]._cuteInside(address, self)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Scatter3DRenderer]:
    """
    Reads Qt's data member 'Scatter3DRenderer *
    Scatter3DController::m_renderer'.
    """
    #  reads the data member Scatter3DRenderer *
    #      Scatter3DController::m_renderer
    address = self.uglySide.call(
        'ritual_get_19Scatter3DController10m_renderer',
    )
    from . import Scatter3DRenderer
    return Scatter3DRenderer._cuteAt(address)

  @m_selectedItem.GET
  def _getM_selectedItem(self) -> int:
    """
    Reads Qt's data member 'int Scatter3DController::m_selectedItem'.
    """
    #  reads the data member int Scatter3DController::m_selectedItem
    return self.uglySide.call(
        'ritual_get_19Scatter3DController14m_selectedItem',
    )

  @m_selectedItemSeries.GET
  def _getM_selectedItemSeries(self) -> Optional[QScatter3DSeries]:
    """
    Reads Qt's data member 'QScatter3DSeries *
    Scatter3DController::m_selectedItemSeries'.
    """
    #  reads the data member QScatter3DSeries *
    #      Scatter3DController::m_selectedItemSeries
    address = self.uglySide.call(
        'ritual_get_19Scatter3DController20m_selectedItemSeries',
    )
    from . import QScatter3DSeries
    return QScatter3DSeries._cuteAt(address)

  @m_insertRemoveRecords.GET
  def _getM_insertRemoveRecords(self) -> QList[InsertRemoveRecord]:
    """
    Reads Qt's data member 'QList<Scatter3DController::InsertRemoveRecord>
    Scatter3DController::m_insertRemoveRecords' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Scatter3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<InsertRemoveRecord>
    #      Scatter3DController::m_insertRemoveRecords
    address = self.uglySide.call(
        'ritual_get_19Scatter3DController21m_insertRemoveRecords',
    )
    return QList[Scatter3DController.InsertRemoveRecord]._cuteInside(address, self)

  @m_recordInsertsAndRemoves.GET
  def _getM_recordInsertsAndRemoves(self) -> bool:
    """
    Reads Qt's data member 'bool
    Scatter3DController::m_recordInsertsAndRemoves'.
    """
    #  reads the data member bool
    #      Scatter3DController::m_recordInsertsAndRemoves
    return self.uglySide.call(
        'ritual_get_19Scatter3DController25m_recordInsertsAndRemoves',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Scatter3DController::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Scatter3DController::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19Scatter3DController10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def selectedSeries(self) -> Optional[QScatter3DSeries]:
    """
    Calls Qt's 'QScatter3DSeries *Scatter3DController::selectedSeries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#selectedSeries

    Returns
    -------

    Optional[QScatter3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScatter3DSeries *Scatter3DController::selectedSeries() const
    address = self.uglySide.call(
        'ritual_ZNK19Scatter3DController14selectedSeriesEv',
    )
    from . import QScatter3DSeries
    return QScatter3DSeries._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Scatter3DChangeBitField) -> None:
    """
    Writes Qt's data member 'Scatter3DChangeBitField
    Scatter3DController::m_changeTracker'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import Scatter3DChangeBitField
    if not isinstance(value, Scatter3DChangeBitField):
      raise TypeException('m_changeTracker', value, Scatter3DChangeBitField)
    #  writes the data member Scatter3DChangeBitField
    #      Scatter3DController::m_changeTracker
    self.uglySide.call(
        'ritual_set_19Scatter3DController15m_changeTracker',
        self._valueOf(value),
    )

  @m_changedItems.SET
  def _setM_changedItems(self, value: QList[ChangeItem]) -> None:
    """
    Writes Qt's data member 'QList<Scatter3DController::ChangeItem>
    Scatter3DController::m_changedItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Scatter3DController.ChangeItem](value)
    if not isinstance(value, QList[Scatter3DController.ChangeItem]):
      raise TypeException(
          'm_changedItems', value, QList[Scatter3DController.ChangeItem])
    #  writes the data member QList<ChangeItem>
    #      Scatter3DController::m_changedItems
    self.uglySide.call(
        'ritual_set_19Scatter3DController14m_changedItems',
        self._valueOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(self, value: Scatter3DRenderer) -> None:
    """
    Writes Qt's data member 'Scatter3DRenderer *
    Scatter3DController::m_renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Scatter3DRenderer
    if not isinstance(value, (Scatter3DRenderer, NoneType)):
      raise TypeException('m_renderer', value, Scatter3DRenderer, NoneType)
    #  writes the data member Scatter3DRenderer *
    #      Scatter3DController::m_renderer
    self.uglySide.call(
        'ritual_set_19Scatter3DController10m_renderer',
        self._addressOf(value),
    )

  @m_selectedItem.SET
  def _setM_selectedItem(self, value: int) -> None:
    """
    Writes Qt's data member 'int Scatter3DController::m_selectedItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedItem', value, int)
    #  writes the data member int Scatter3DController::m_selectedItem
    self.uglySide.call(
        'ritual_set_19Scatter3DController14m_selectedItem', value,
    )

  @m_selectedItemSeries.SET
  def _setM_selectedItemSeries(self, value: QScatter3DSeries) -> None:
    """
    Writes Qt's data member 'QScatter3DSeries *
    Scatter3DController::m_selectedItemSeries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QScatter3DSeries
    if not isinstance(value, (QScatter3DSeries, NoneType)):
      raise TypeException(
          'm_selectedItemSeries', value, QScatter3DSeries, NoneType)
    #  writes the data member QScatter3DSeries *
    #      Scatter3DController::m_selectedItemSeries
    self.uglySide.call(
        'ritual_set_19Scatter3DController20m_selectedItemSeries',
        self._addressOf(value),
    )

  @m_insertRemoveRecords.SET
  def _setM_insertRemoveRecords(
      self,
      value: QList[InsertRemoveRecord],
  ) -> None:
    """
    Writes Qt's data member 'QList<Scatter3DController::InsertRemoveRecord>
    Scatter3DController::m_insertRemoveRecords'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Scatter3DController.InsertRemoveRecord](value)
    if not isinstance(value, QList[Scatter3DController.InsertRemoveRecord]):
      raise TypeException(
          'm_insertRemoveRecords', value, QList[Scatter3DController.InsertRemoveRecord])
    #  writes the data member QList<InsertRemoveRecord>
    #      Scatter3DController::m_insertRemoveRecords
    self.uglySide.call(
        'ritual_set_19Scatter3DController21m_insertRemoveRecords',
        self._valueOf(value),
    )

  @m_recordInsertsAndRemoves.SET
  def _setM_recordInsertsAndRemoves(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Scatter3DController::m_recordInsertsAndRemoves'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recordInsertsAndRemoves', value, bool)
    #  writes the data member bool
    #      Scatter3DController::m_recordInsertsAndRemoves
    self.uglySide.call(
        'ritual_set_19Scatter3DController25m_recordInsertsAndRemoves', value,
    )

  @overload(QAbstract3DGraph.SelectionFlags)
  def setSelectionMode(self, mode: QAbstract3DGraph.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    Scatter3DController::setSelectionMode(QAbstract3DGraph::SelectionFlags
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#setSelectionMode

    Parameters
    ----------

    mode : QAbstract3DGraph.SelectionFlags
      Passed on as its number.
    """
    #  void Scatter3DController::setSelectionMode(QAbstract3DGraph::
    #      SelectionFlags mode)
    ritual = (
        'ritual_ZN19Scatter3DController16setSelectionModeE6QFlagsIN16QAbstr'
        'act3DGraph13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Scatter3DController16setSelectionModeE6QFlagsIN16'
          'QAbstract3DGraph13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(int, QScatter3DSeries)
  @overload(int, NoneType)
  def setSelectedItem(
      self,
      index: int,
      series: Optional[QScatter3DSeries],
  ) -> None:
    """
    Calls Qt's 'void Scatter3DController::setSelectedItem(int index,
    QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#setSelectedItem

    Parameters
    ----------

    index : int
      Passed on as it is.

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scatter3DController::setSelectedItem(int index, QScatter3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN19Scatter3DController15setSelectedItemEiP16QScatter3DSeri'
        'es',
        index, self._addressOf(series),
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

  @overload(QRect)
  @overload(QRect, Q3DScene)
  @overload(QRect, NoneType)
  def __init__(self, rect: QRect, scene: Optional[Q3DScene] = None) -> None:
    """
    Notes what was given, for Qt's
    'Scatter3DController::Scatter3DController(QRect rect, Q3DScene *scene)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#Scatter3DController

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Scatter3DController::Scatter3DController(QRect rect, Q3DScene *scene)
    self._noteCreation(Scatter3DController, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN19Scatter3DControllerC1E5QRectP8Q3DScene',
        self._valueOf(rect), self._addressOf(scene),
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

  def initializeOpenGL(self) -> None:
    """
    Calls Qt's 'void Scatter3DController::initializeOpenGL()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#initializeOpenGL
    """
    #  void Scatter3DController::initializeOpenGL()
    ritual = 'ritual_ZN19Scatter3DController16initializeOpenGLEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Scatter3DController16initializeOpenGLEv'
    self.uglySide.call(ritual)

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void Scatter3DController::clearSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#clearSelection
    """
    #  void Scatter3DController::clearSelection()
    ritual = 'ritual_ZN19Scatter3DController14clearSelectionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Scatter3DController14clearSelectionEv'
    self.uglySide.call(ritual)

  def synchDataToRenderer(self) -> None:
    """
    Calls Qt's 'void Scatter3DController::synchDataToRenderer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#synchDataToRenderer
    """
    #  void Scatter3DController::synchDataToRenderer()
    ritual = 'ritual_ZN19Scatter3DController19synchDataToRendererEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Scatter3DController19synchDataToRendererEv'
    self.uglySide.call(ritual)

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def addSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Scatter3DController::addSeries(QAbstract3DSeries
    *series)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3dcontroller.html#addSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scatter3DController::addSeries(QAbstract3DSeries *series)
    ritual = 'ritual_ZN19Scatter3DController9addSeriesEP17QAbstract3DSeries'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Scatter3DController9addSeriesEP17QAbstract3DSerie'
          's')
    self.uglySide.call(ritual, self._addressOf(series))

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def removeSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Scatter3DController::removeSeries(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#removeSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scatter3DController::removeSeries(QAbstract3DSeries *series)
    ritual = (
        'ritual_ZN19Scatter3DController12removeSeriesEP17QAbstract3DSeries')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Scatter3DController12removeSeriesEP17QAbstract3DS'
          'eries')
    self.uglySide.call(ritual, self._addressOf(series))

  def scatterSeriesList(self) -> QList[QScatter3DSeries]:
    """
    Calls Qt's 'QList<QScatter3DSeries *>
    Scatter3DController::scatterSeriesList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#scatterSeriesList

    Returns
    -------

    QList[QScatter3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScatter3DSeries *> Scatter3DController::scatterSeriesList()
    ritual = 'ritual_ZN19Scatter3DController17scatterSeriesListEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Scatter3DController17scatterSeriesListEv'
    address = self.uglySide.call(ritual)
    from . import QScatter3DSeries
    return QList[QScatter3DSeries]._cuteOwning(address)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def handleAxisAutoAdjustRangeChangedInOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      autoAdjust: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Scatter3DController::handleAxisAutoAdjustRangeChangedInOrientation(
    QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    autoAdjust : bool
      Passed on as it is.
    """
    #  void Scatter3DController::
    #      handleAxisAutoAdjustRangeChangedInOrientation(QAbstract3DAxis::
    #      AxisOrientation orientation, bool autoAdjust)
    ritual = (
        'ritual_ZN19Scatter3DController45handleAxisAutoAdjustRangeChangedIn'
        'OrientationEN15QAbstract3DAxis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Scatter3DController45handleAxisAutoAdjustRangeCha'
          'ngedInOrientationEN15QAbstract3DAxis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, autoAdjust)

  @overload(QObject)
  @overload(NoneType)
  def handleAxisRangeChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Scatter3DController::handleAxisRangeChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scatter3DController::handleAxisRangeChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN19Scatter3DController30handleAxisRangeChangedBySenderEP7Q'
        'Object')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Scatter3DController30handleAxisRangeChangedBySend'
          'erEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  def handlePendingClick(self) -> None:
    """
    Calls Qt's 'void Scatter3DController::handlePendingClick()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#handlePendingClick
    """
    #  void Scatter3DController::handlePendingClick()
    ritual = 'ritual_ZN19Scatter3DController18handlePendingClickEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Scatter3DController18handlePendingClickEv'
    self.uglySide.call(ritual)

  def adjustAxisRanges(self) -> None:
    """
    Calls Qt's 'void Scatter3DController::adjustAxisRanges()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#adjustAxisRanges
    """
    #  void Scatter3DController::adjustAxisRanges()
    ritual = 'ritual_ZN19Scatter3DController16adjustAxisRangesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Scatter3DController16adjustAxisRangesEv'
    self.uglySide.call(ritual)

  def handleArrayReset(self) -> None:
    """
    Calls Qt's 'void Scatter3DController::handleArrayReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#handleArrayReset
    """
    #  void Scatter3DController::handleArrayReset()
    self.uglySide.call('ritual_ZN19Scatter3DController16handleArrayResetEv')

  @overload(int, int)
  def handleItemsAdded(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Scatter3DController::handleItemsAdded(int startIndex,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#handleItemsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Scatter3DController::handleItemsAdded(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN19Scatter3DController16handleItemsAddedEii',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Scatter3DController::handleItemsChanged(int startIndex,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#handleItemsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Scatter3DController::handleItemsChanged(int startIndex, int
    #      count)
    self.uglySide.call(
        'ritual_ZN19Scatter3DController18handleItemsChangedEii',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Scatter3DController::handleItemsRemoved(int startIndex,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#handleItemsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Scatter3DController::handleItemsRemoved(int startIndex, int
    #      count)
    self.uglySide.call(
        'ritual_ZN19Scatter3DController18handleItemsRemovedEii',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Scatter3DController::handleItemsInserted(int startIndex,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#handleItemsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Scatter3DController::handleItemsInserted(int startIndex, int
    #      count)
    self.uglySide.call(
        'ritual_ZN19Scatter3DController19handleItemsInsertedEii',
        startIndex, count,
    )

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def selectedSeriesChanged(
      self,
      series: Optional[QScatter3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    Scatter3DController::selectedSeriesChanged(QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html#selectedSeriesChanged

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scatter3DController::selectedSeriesChanged(QScatter3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN19Scatter3DController21selectedSeriesChangedEP16QScatter3'
        'DSeries',
        self._addressOf(series),
    )

  def startRecordingRemovesAndInserts(self) -> None:
    """
    Calls Qt's 'void Scatter3DController::startRecordingRemovesAndInserts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dcontroller.html
    """
    #  void Scatter3DController::startRecordingRemovesAndInserts()
    ritual = (
        'ritual_ZN19Scatter3DController31startRecordingRemovesAndInsertsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Scatter3DController31startRecordingRemovesAndInse'
          'rtsEv')
    self.uglySide.call(ritual)
