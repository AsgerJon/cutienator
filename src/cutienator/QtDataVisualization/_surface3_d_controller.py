"""
Surface3DController binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/surface3dcontroller_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Surface3DController to be private: it declares the class in a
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

  from ..QtCore import QMetaObject, QPoint, QRect
  from . import Q3DScene, QAbstract3DSeries, QSurface3DSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']
  QAbstract3DSeries = WAIT['QtDataVisualization:QAbstract3DSeries']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSurface3DSeries = WAIT['QtDataVisualization:QSurface3DSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Surface3DController(Abstract3DController):
  """
  The cute side of Qt's Surface3DController: a plain Python object standing
  in front of one C++ Surface3DController.

  It is built on the cute 'Abstract3DController', as Qt's Surface3DController
  is built on Qt's Abstract3DController, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Surface3DController that has a ritual and that
  Python can call so far, 30 names in all: 'metaObject', 'tr',
  'initializeOpenGL', 'synchDataToRenderer', 'setSelectionMode',
  'setSelectedPoint', 'clearSelection', 'selectedSeries',
  'handleAxisAutoAdjustRangeChangedInOrientation',
  'handleAxisRangeChangedBySender', 'handleSeriesVisibilityChangedBySender',
  'handlePendingClick', 'adjustAxisRanges', 'invalidSelectionPosition',
  'isFlatShadingSupported', 'addSeries', 'removeSeries', 'surfaceSeriesList',
  'setFlipHorizontalGrid', 'flipHorizontalGrid', 'updateSurfaceTexture',
  'handleArrayReset', 'handleRowsAdded', 'handleRowsChanged',
  'handleRowsRemoved', 'handleRowsInserted', 'handleItemChanged',
  'handleFlatShadingSupportedChange', 'selectedSeriesChanged',
  'flipHorizontalGridChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Surface3DController that Python can
  read are attributes, 9 in all: 'm_changeTracker', 'm_renderer',
  'm_selectedPoint', 'm_selectedSeries', 'm_flatShadingSupported',
  'm_changedItems', 'm_changedRows', 'm_flipHorizontalGrid',
  'm_changedTextures'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Surface3DController::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Surface3DController::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Surface3DController::~Surface3DController()': the destructor:
    Python never removes a C++ Surface3DController.

  What has no ritual
  ------------------

  4 of the 38 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ Surface3DController is created at the first use, not by
    'Surface3DController(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Surface3DController.
  - Qt tells when it has removed the C++ Surface3DController. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside Surface3DController, each a class in here
  #  as in C++.

  class ChangeItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Surface3DController::ChangeItem: a plain Python
    object standing in front of one C++ Surface3DController::ChangeItem.

    C++ hands a Surface3DController::ChangeItem around as a copy, so every
    C++ Surface3DController::ChangeItem behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's Surface3DController::ChangeItem yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    Surface3DController::ChangeItem that Python can read are attributes, 2 in
    all: 'series', 'point'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Surface3DController::ChangeItem::~ChangeItem()': the destructor:
      Python removes its C++ Surface3DController::ChangeItem by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ Surface3DController::ChangeItem is created at the first use,
      not by 'Surface3DController::ChangeItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Surface3DController::ChangeItem back gives a copy
      the ritual made for Python, in a new cute
      Surface3DController::ChangeItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Surface3DController::ChangeItem'

    #  Qt's '~Surface3DController::ChangeItem()'. Naming it makes this a
    #  value class: Python owns every C++ Surface3DController::ChangeItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19Surface3DController10ChangeItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Surface3DController::ChangeItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    point = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QSurface3DSeries]:
      """
      Reads Qt's data member 'QSurface3DSeries *
      Surface3DController::ChangeItem::series'.
      """
      #  reads the data member QSurface3DSeries *
      #      Surface3DController::ChangeItem::series
      address = self.uglySide.call(
          'ritual_get_19Surface3DController10ChangeItem6series',
      )
      from . import QSurface3DSeries
      return QSurface3DSeries._cuteAt(address)

    @point.GET
    def _getPoint(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint Surface3DController::ChangeItem::point'
      in place: what it gives stands for the member itself, and a change made
      through it changes this Surface3DController::ChangeItem. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint Surface3DController::ChangeItem::point
      address = self.uglySide.call(
          'ritual_get_19Surface3DController10ChangeItem5point',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QSurface3DSeries) -> None:
      """
      Writes Qt's data member 'QSurface3DSeries *
      Surface3DController::ChangeItem::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSurface3DSeries
      if not isinstance(value, (QSurface3DSeries, NoneType)):
        raise TypeException('series', value, QSurface3DSeries, NoneType)
      #  writes the data member QSurface3DSeries *
      #      Surface3DController::ChangeItem::series
      self.uglySide.call(
          'ritual_set_19Surface3DController10ChangeItem6series',
          self._addressOf(value),
      )

    @point.SET
    def _setPoint(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      Surface3DController::ChangeItem::point'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('point', value, QPoint)
      #  writes the data member QPoint Surface3DController::ChangeItem::point
      self.uglySide.call(
          'ritual_set_19Surface3DController10ChangeItem5point',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeItem:
      """
      Gives a new Surface3DController::ChangeItem made by Qt's copy
      constructor: a C++ Surface3DController::ChangeItem of its own, which
      Python owns, holding what this one holds.
      """
      return Surface3DController.ChangeItem(self)

    def __deepcopy__(self, memo: dict) -> ChangeItem:
      """As '__copy__': C++ copies a Surface3DController::ChangeItem whole."""
      return Surface3DController.ChangeItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Surface3DController::ChangeItem::ChangeItem()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/surface3dcontroller-changeitem.html#ChangeItem
      """
      #  Surface3DController::ChangeItem::ChangeItem()
      self._noteCreation(
          Surface3DController.ChangeItem, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Surface3DController10ChangeItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Surface3DController.ChangeItem) -> None:
      """
      Notes what was given, for Qt's
      'Surface3DController::ChangeItem::ChangeItem(const
      Surface3DController::ChangeItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/surface3dcontroller-changeitem.html#ChangeItem

      Parameters
      ----------

      other : Surface3DController.ChangeItem
        Passed on as a value: Qt reads the C++
        Surface3DController::ChangeItem, which stays Python's own.
      """
      #  Surface3DController::ChangeItem::ChangeItem(const
      #      Surface3DController::ChangeItem &other)
      self._noteCreation(
          Surface3DController.ChangeItem, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Surface3DController10ChangeItemC1ERKS0_',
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

  #  Qt's 'QList<Surface3DController::ChangeItem>': the list of
  #  Surface3DController::ChangeItem, which 'QList[ChangeItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  Surface3DController::ChangeItem.
  QList.createSpecialization(
      ChangeItem, 'value',
      make='ritual_list_make_Surface3DController__ChangeItem',
      add='ritual_list_add_Surface3DController__ChangeItem',
      size='ritual_list_size_Surface3DController__ChangeItem',
      at='ritual_list_at_Surface3DController__ChangeItem',
      drop='ritual_list_drop_Surface3DController__ChangeItem',
  )

  class ChangeRow(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Surface3DController::ChangeRow: a plain Python
    object standing in front of one C++ Surface3DController::ChangeRow.

    C++ hands a Surface3DController::ChangeRow around as a copy, so every C++
    Surface3DController::ChangeRow behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's Surface3DController::ChangeRow yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    Surface3DController::ChangeRow that Python can read are attributes, 2 in
    all: 'series', 'row'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Surface3DController::ChangeRow::~ChangeRow()': the destructor:
      Python removes its C++ Surface3DController::ChangeRow by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Surface3DController::ChangeRow is created at the first use, not
      by 'Surface3DController::ChangeRow(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Surface3DController::ChangeRow back gives a copy
      the ritual made for Python, in a new cute
      Surface3DController::ChangeRow.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Surface3DController::ChangeRow'

    #  Qt's '~Surface3DController::ChangeRow()'. Naming it makes this a value
    #  class: Python owns every C++ Surface3DController::ChangeRow behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19Surface3DController9ChangeRowD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Surface3DController::ChangeRow, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    row = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QSurface3DSeries]:
      """
      Reads Qt's data member 'QSurface3DSeries *
      Surface3DController::ChangeRow::series'.
      """
      #  reads the data member QSurface3DSeries *
      #      Surface3DController::ChangeRow::series
      address = self.uglySide.call(
          'ritual_get_19Surface3DController9ChangeRow6series',
      )
      from . import QSurface3DSeries
      return QSurface3DSeries._cuteAt(address)

    @row.GET
    def _getRow(self) -> int:
      """
      Reads Qt's data member 'int Surface3DController::ChangeRow::row'.
      """
      #  reads the data member int Surface3DController::ChangeRow::row
      return self.uglySide.call(
          'ritual_get_19Surface3DController9ChangeRow3row',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QSurface3DSeries) -> None:
      """
      Writes Qt's data member 'QSurface3DSeries *
      Surface3DController::ChangeRow::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSurface3DSeries
      if not isinstance(value, (QSurface3DSeries, NoneType)):
        raise TypeException('series', value, QSurface3DSeries, NoneType)
      #  writes the data member QSurface3DSeries *
      #      Surface3DController::ChangeRow::series
      self.uglySide.call(
          'ritual_set_19Surface3DController9ChangeRow6series',
          self._addressOf(value),
      )

    @row.SET
    def _setRow(self, value: int) -> None:
      """
      Writes Qt's data member 'int Surface3DController::ChangeRow::row'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('row', value, int)
      #  writes the data member int Surface3DController::ChangeRow::row
      self.uglySide.call(
          'ritual_set_19Surface3DController9ChangeRow3row', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeRow:
      """
      Gives a new Surface3DController::ChangeRow made by Qt's copy
      constructor: a C++ Surface3DController::ChangeRow of its own, which
      Python owns, holding what this one holds.
      """
      return Surface3DController.ChangeRow(self)

    def __deepcopy__(self, memo: dict) -> ChangeRow:
      """As '__copy__': C++ copies a Surface3DController::ChangeRow whole."""
      return Surface3DController.ChangeRow(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Surface3DController::ChangeRow::ChangeRow()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/surface3dcontroller-changerow.html#ChangeRow
      """
      #  Surface3DController::ChangeRow::ChangeRow()
      self._noteCreation(
          Surface3DController.ChangeRow, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Surface3DController9ChangeRowC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Surface3DController.ChangeRow) -> None:
      """
      Notes what was given, for Qt's
      'Surface3DController::ChangeRow::ChangeRow(const
      Surface3DController::ChangeRow &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/surface3dcontroller-changerow.html#ChangeRow

      Parameters
      ----------

      other : Surface3DController.ChangeRow
        Passed on as a value: Qt reads the C++
        Surface3DController::ChangeRow, which stays Python's own.
      """
      #  Surface3DController::ChangeRow::ChangeRow(const
      #      Surface3DController::ChangeRow &other)
      self._noteCreation(
          Surface3DController.ChangeRow, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN19Surface3DController9ChangeRowC1ERKS0_',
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

  #  Qt's 'QList<Surface3DController::ChangeRow>': the list of
  #  Surface3DController::ChangeRow, which 'QList[ChangeRow]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  Surface3DController::ChangeRow.
  QList.createSpecialization(
      ChangeRow, 'value',
      make='ritual_list_make_Surface3DController__ChangeRow',
      add='ritual_list_add_Surface3DController__ChangeRow',
      size='ritual_list_size_Surface3DController__ChangeRow',
      at='ritual_list_at_Surface3DController__ChangeRow',
      drop='ritual_list_drop_Surface3DController__ChangeRow',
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
    Calls Qt's 'QString Surface3DController::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/surface3dcontroller.html#tr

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
    #  QString Surface3DController::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN19Surface3DController2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def invalidSelectionPosition() -> QPoint:
    """
    Calls Qt's 'QPoint Surface3DController::invalidSelectionPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#invalidSelectionPosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint Surface3DController::invalidSelectionPosition()
    address = Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN19Surface3DController24invalidSelectionPositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Surface3DController'
  #  The signals Qt declares in Surface3DController, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('selectedSeriesChanged', 'flipHorizontalGridChanged')

  #  A C++ Surface3DController Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Surface3DController'

  #  The functions Qt calls itself that Surface3DController is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'surfaceSeriesList': (
          ('_ZN19Surface3DController17surfaceSeriesListEv',
           ('address', 'list', 'QList|QtDataVisualization:QSurface3DSeries'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Surface3DController, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_changeTracker = Field()
  m_renderer = Field()
  m_selectedPoint = Field()
  m_selectedSeries = Field()
  m_flatShadingSupported = Field()
  m_changedItems = Field()
  m_changedRows = Field()
  m_flipHorizontalGrid = Field()
  m_changedTextures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Surface3DChangeBitField:
    """
    Reads Qt's data member 'Surface3DChangeBitField
    Surface3DController::m_changeTracker' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Surface3DController. It keeps this object alive while it is held.
    """
    #  reads the data member Surface3DChangeBitField
    #      Surface3DController::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_19Surface3DController15m_changeTracker',
    )
    from . import Surface3DChangeBitField
    return Surface3DChangeBitField._cuteInside(address, self)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Surface3DRenderer]:
    """
    Reads Qt's data member 'Surface3DRenderer *
    Surface3DController::m_renderer'.
    """
    #  reads the data member Surface3DRenderer *
    #      Surface3DController::m_renderer
    address = self.uglySide.call(
        'ritual_get_19Surface3DController10m_renderer',
    )
    from . import Surface3DRenderer
    return Surface3DRenderer._cuteAt(address)

  @m_selectedPoint.GET
  def _getM_selectedPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Surface3DController::m_selectedPoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Surface3DController. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint Surface3DController::m_selectedPoint
    address = self.uglySide.call(
        'ritual_get_19Surface3DController15m_selectedPoint',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_selectedSeries.GET
  def _getM_selectedSeries(self) -> Optional[QSurface3DSeries]:
    """
    Reads Qt's data member 'QSurface3DSeries *
    Surface3DController::m_selectedSeries'.
    """
    #  reads the data member QSurface3DSeries *
    #      Surface3DController::m_selectedSeries
    address = self.uglySide.call(
        'ritual_get_19Surface3DController16m_selectedSeries',
    )
    from . import QSurface3DSeries
    return QSurface3DSeries._cuteAt(address)

  @m_flatShadingSupported.GET
  def _getM_flatShadingSupported(self) -> bool:
    """
    Reads Qt's data member 'bool
    Surface3DController::m_flatShadingSupported'.
    """
    #  reads the data member bool Surface3DController::m_flatShadingSupported
    return self.uglySide.call(
        'ritual_get_19Surface3DController22m_flatShadingSupported',
    )

  @m_changedItems.GET
  def _getM_changedItems(self) -> QList[ChangeItem]:
    """
    Reads Qt's data member 'QList<Surface3DController::ChangeItem>
    Surface3DController::m_changedItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Surface3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeItem>
    #      Surface3DController::m_changedItems
    address = self.uglySide.call(
        'ritual_get_19Surface3DController14m_changedItems',
    )
    return QList[Surface3DController.ChangeItem]._cuteInside(address, self)

  @m_changedRows.GET
  def _getM_changedRows(self) -> QList[ChangeRow]:
    """
    Reads Qt's data member 'QList<Surface3DController::ChangeRow>
    Surface3DController::m_changedRows' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Surface3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeRow>
    #      Surface3DController::m_changedRows
    address = self.uglySide.call(
        'ritual_get_19Surface3DController13m_changedRows',
    )
    return QList[Surface3DController.ChangeRow]._cuteInside(address, self)

  @m_flipHorizontalGrid.GET
  def _getM_flipHorizontalGrid(self) -> bool:
    """
    Reads Qt's data member 'bool Surface3DController::m_flipHorizontalGrid'.
    """
    #  reads the data member bool Surface3DController::m_flipHorizontalGrid
    return self.uglySide.call(
        'ritual_get_19Surface3DController20m_flipHorizontalGrid',
    )

  @m_changedTextures.GET
  def _getM_changedTextures(self) -> QList[QSurface3DSeries]:
    """
    Reads Qt's data member 'QList<QSurface3DSeries *>
    Surface3DController::m_changedTextures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Surface3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSurface3DSeries *>
    #      Surface3DController::m_changedTextures
    address = self.uglySide.call(
        'ritual_get_19Surface3DController17m_changedTextures',
    )
    from . import QSurface3DSeries
    return QList[QSurface3DSeries]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Surface3DController::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Surface3DController::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19Surface3DController10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def selectedSeries(self) -> Optional[QSurface3DSeries]:
    """
    Calls Qt's 'QSurface3DSeries *Surface3DController::selectedSeries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#selectedSeries

    Returns
    -------

    Optional[QSurface3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurface3DSeries *Surface3DController::selectedSeries() const
    address = self.uglySide.call(
        'ritual_ZNK19Surface3DController14selectedSeriesEv',
    )
    from . import QSurface3DSeries
    return QSurface3DSeries._cuteAt(address)

  def flipHorizontalGrid(self) -> bool:
    """
    Calls Qt's 'bool Surface3DController::flipHorizontalGrid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#flipHorizontalGrid
    """
    #  bool Surface3DController::flipHorizontalGrid() const
    return self.uglySide.call(
        'ritual_ZNK19Surface3DController18flipHorizontalGridEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Surface3DChangeBitField) -> None:
    """
    Writes Qt's data member 'Surface3DChangeBitField
    Surface3DController::m_changeTracker'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import Surface3DChangeBitField
    if not isinstance(value, Surface3DChangeBitField):
      raise TypeException('m_changeTracker', value, Surface3DChangeBitField)
    #  writes the data member Surface3DChangeBitField
    #      Surface3DController::m_changeTracker
    self.uglySide.call(
        'ritual_set_19Surface3DController15m_changeTracker',
        self._valueOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(self, value: Surface3DRenderer) -> None:
    """
    Writes Qt's data member 'Surface3DRenderer *
    Surface3DController::m_renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Surface3DRenderer
    if not isinstance(value, (Surface3DRenderer, NoneType)):
      raise TypeException('m_renderer', value, Surface3DRenderer, NoneType)
    #  writes the data member Surface3DRenderer *
    #      Surface3DController::m_renderer
    self.uglySide.call(
        'ritual_set_19Surface3DController10m_renderer',
        self._addressOf(value),
    )

  @m_selectedPoint.SET
  def _setM_selectedPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint Surface3DController::m_selectedPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_selectedPoint', value, QPoint)
    #  writes the data member QPoint Surface3DController::m_selectedPoint
    self.uglySide.call(
        'ritual_set_19Surface3DController15m_selectedPoint',
        self._valueOf(value),
    )

  @m_selectedSeries.SET
  def _setM_selectedSeries(self, value: QSurface3DSeries) -> None:
    """
    Writes Qt's data member 'QSurface3DSeries *
    Surface3DController::m_selectedSeries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSurface3DSeries
    if not isinstance(value, (QSurface3DSeries, NoneType)):
      raise TypeException(
          'm_selectedSeries', value, QSurface3DSeries, NoneType)
    #  writes the data member QSurface3DSeries *
    #      Surface3DController::m_selectedSeries
    self.uglySide.call(
        'ritual_set_19Surface3DController16m_selectedSeries',
        self._addressOf(value),
    )

  @m_flatShadingSupported.SET
  def _setM_flatShadingSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Surface3DController::m_flatShadingSupported'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flatShadingSupported', value, bool)
    #  writes the data member bool
    #      Surface3DController::m_flatShadingSupported
    self.uglySide.call(
        'ritual_set_19Surface3DController22m_flatShadingSupported', value,
    )

  @m_changedItems.SET
  def _setM_changedItems(self, value: QList[ChangeItem]) -> None:
    """
    Writes Qt's data member 'QList<Surface3DController::ChangeItem>
    Surface3DController::m_changedItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Surface3DController.ChangeItem](value)
    if not isinstance(value, QList[Surface3DController.ChangeItem]):
      raise TypeException(
          'm_changedItems', value, QList[Surface3DController.ChangeItem])
    #  writes the data member QList<ChangeItem>
    #      Surface3DController::m_changedItems
    self.uglySide.call(
        'ritual_set_19Surface3DController14m_changedItems',
        self._valueOf(value),
    )

  @m_changedRows.SET
  def _setM_changedRows(self, value: QList[ChangeRow]) -> None:
    """
    Writes Qt's data member 'QList<Surface3DController::ChangeRow>
    Surface3DController::m_changedRows'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Surface3DController.ChangeRow](value)
    if not isinstance(value, QList[Surface3DController.ChangeRow]):
      raise TypeException(
          'm_changedRows', value, QList[Surface3DController.ChangeRow])
    #  writes the data member QList<ChangeRow>
    #      Surface3DController::m_changedRows
    self.uglySide.call(
        'ritual_set_19Surface3DController13m_changedRows',
        self._valueOf(value),
    )

  @m_flipHorizontalGrid.SET
  def _setM_flipHorizontalGrid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Surface3DController::m_flipHorizontalGrid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flipHorizontalGrid', value, bool)
    #  writes the data member bool Surface3DController::m_flipHorizontalGrid
    self.uglySide.call(
        'ritual_set_19Surface3DController20m_flipHorizontalGrid', value,
    )

  @m_changedTextures.SET
  def _setM_changedTextures(self, value: QList[QSurface3DSeries]) -> None:
    """
    Writes Qt's data member 'QList<QSurface3DSeries *>
    Surface3DController::m_changedTextures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSurface3DSeries
    if isinstance(value, (list, tuple)):
      value = QList[QSurface3DSeries](value)
    if not isinstance(value, QList[QSurface3DSeries]):
      raise TypeException(
          'm_changedTextures', value, QList[QSurface3DSeries])
    #  writes the data member QList<QSurface3DSeries *>
    #      Surface3DController::m_changedTextures
    self.uglySide.call(
        'ritual_set_19Surface3DController17m_changedTextures',
        self._valueOf(value),
    )

  @overload(QAbstract3DGraph.SelectionFlags)
  def setSelectionMode(self, mode: QAbstract3DGraph.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    Surface3DController::setSelectionMode(QAbstract3DGraph::SelectionFlags
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#setSelectionMode

    Parameters
    ----------

    mode : QAbstract3DGraph.SelectionFlags
      Passed on as its number.
    """
    #  void Surface3DController::setSelectionMode(QAbstract3DGraph::
    #      SelectionFlags mode)
    ritual = (
        'ritual_ZN19Surface3DController16setSelectionModeE6QFlagsIN16QAbstr'
        'act3DGraph13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Surface3DController16setSelectionModeE6QFlagsIN16'
          'QAbstract3DGraph13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(QPoint, QSurface3DSeries, bool)
  @overload(QPoint, NoneType, bool)
  def setSelectedPoint(
      self,
      position: QPoint,
      series: Optional[QSurface3DSeries],
      enterSlice: bool,
  ) -> None:
    """
    Calls Qt's 'void Surface3DController::setSelectedPoint(const QPoint
    &position, QSurface3DSeries *series, bool enterSlice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#setSelectedPoint

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    enterSlice : bool
      Passed on as it is.
    """
    #  void Surface3DController::setSelectedPoint(const QPoint &position,
    #      QSurface3DSeries *series, bool enterSlice)
    self.uglySide.call(
        'ritual_ZN19Surface3DController16setSelectedPointERK6QPointP16QSurf'
        'ace3DSeriesb',
        self._valueOf(position), self._addressOf(series), enterSlice,
    )

  @overload(bool)
  def setFlipHorizontalGrid(self, flip: bool) -> None:
    """
    Calls Qt's 'void Surface3DController::setFlipHorizontalGrid(bool flip)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#setFlipHorizontalGrid

    Parameters
    ----------

    flip : bool
      Passed on as it is.
    """
    #  void Surface3DController::setFlipHorizontalGrid(bool flip)
    self.uglySide.call(
        'ritual_ZN19Surface3DController21setFlipHorizontalGridEb', flip,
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
    'Surface3DController::Surface3DController(QRect rect, Q3DScene *scene)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#Surface3DController

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Surface3DController::Surface3DController(QRect rect, Q3DScene *scene)
    self._noteCreation(Surface3DController, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN19Surface3DControllerC1E5QRectP8Q3DScene',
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
    Calls Qt's 'void Surface3DController::initializeOpenGL()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#initializeOpenGL
    """
    #  void Surface3DController::initializeOpenGL()
    ritual = 'ritual_ZN19Surface3DController16initializeOpenGLEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Surface3DController16initializeOpenGLEv'
    self.uglySide.call(ritual)

  def synchDataToRenderer(self) -> None:
    """
    Calls Qt's 'void Surface3DController::synchDataToRenderer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#synchDataToRenderer
    """
    #  void Surface3DController::synchDataToRenderer()
    ritual = 'ritual_ZN19Surface3DController19synchDataToRendererEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Surface3DController19synchDataToRendererEv'
    self.uglySide.call(ritual)

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void Surface3DController::clearSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#clearSelection
    """
    #  void Surface3DController::clearSelection()
    ritual = 'ritual_ZN19Surface3DController14clearSelectionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Surface3DController14clearSelectionEv'
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def handleAxisAutoAdjustRangeChangedInOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      autoAdjust: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Surface3DController::handleAxisAutoAdjustRangeChangedInOrientation(
    QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    autoAdjust : bool
      Passed on as it is.
    """
    #  void Surface3DController::
    #      handleAxisAutoAdjustRangeChangedInOrientation(QAbstract3DAxis::
    #      AxisOrientation orientation, bool autoAdjust)
    ritual = (
        'ritual_ZN19Surface3DController45handleAxisAutoAdjustRangeChangedIn'
        'OrientationEN15QAbstract3DAxis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Surface3DController45handleAxisAutoAdjustRangeCha'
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
    Surface3DController::handleAxisRangeChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Surface3DController::handleAxisRangeChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN19Surface3DController30handleAxisRangeChangedBySenderEP7Q'
        'Object')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Surface3DController30handleAxisRangeChangedBySend'
          'erEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleSeriesVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Surface3DController::handleSeriesVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      Surface3DController::handleSeriesVisibilityChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN19Surface3DController37handleSeriesVisibilityChangedBySen'
        'derEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Surface3DController37handleSeriesVisibilityChange'
          'dBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  def handlePendingClick(self) -> None:
    """
    Calls Qt's 'void Surface3DController::handlePendingClick()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#handlePendingClick
    """
    #  void Surface3DController::handlePendingClick()
    ritual = 'ritual_ZN19Surface3DController18handlePendingClickEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Surface3DController18handlePendingClickEv'
    self.uglySide.call(ritual)

  def adjustAxisRanges(self) -> None:
    """
    Calls Qt's 'void Surface3DController::adjustAxisRanges()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#adjustAxisRanges
    """
    #  void Surface3DController::adjustAxisRanges()
    ritual = 'ritual_ZN19Surface3DController16adjustAxisRangesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Surface3DController16adjustAxisRangesEv'
    self.uglySide.call(ritual)

  def isFlatShadingSupported(self) -> bool:
    """
    Calls Qt's 'bool Surface3DController::isFlatShadingSupported()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#isFlatShadingSupported
    """
    #  bool Surface3DController::isFlatShadingSupported()
    return self.uglySide.call(
        'ritual_ZN19Surface3DController22isFlatShadingSupportedEv',
    )

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def addSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Surface3DController::addSeries(QAbstract3DSeries
    *series)'.

    Qt's own words: https://doc.qt.io/qt-6/surface3dcontroller.html#addSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Surface3DController::addSeries(QAbstract3DSeries *series)
    ritual = 'ritual_ZN19Surface3DController9addSeriesEP17QAbstract3DSeries'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Surface3DController9addSeriesEP17QAbstract3DSerie'
          's')
    self.uglySide.call(ritual, self._addressOf(series))

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def removeSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Surface3DController::removeSeries(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#removeSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Surface3DController::removeSeries(QAbstract3DSeries *series)
    ritual = (
        'ritual_ZN19Surface3DController12removeSeriesEP17QAbstract3DSeries')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19Surface3DController12removeSeriesEP17QAbstract3DS'
          'eries')
    self.uglySide.call(ritual, self._addressOf(series))

  def surfaceSeriesList(self) -> QList[QSurface3DSeries]:
    """
    Calls Qt's 'QList<QSurface3DSeries *>
    Surface3DController::surfaceSeriesList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#surfaceSeriesList

    Returns
    -------

    QList[QSurface3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSurface3DSeries *> Surface3DController::surfaceSeriesList()
    ritual = 'ritual_ZN19Surface3DController17surfaceSeriesListEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19Surface3DController17surfaceSeriesListEv'
    address = self.uglySide.call(ritual)
    from . import QSurface3DSeries
    return QList[QSurface3DSeries]._cuteOwning(address)

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def updateSurfaceTexture(self, series: Optional[QSurface3DSeries]) -> None:
    """
    Calls Qt's 'void
    Surface3DController::updateSurfaceTexture(QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#updateSurfaceTexture

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Surface3DController::updateSurfaceTexture(QSurface3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN19Surface3DController20updateSurfaceTextureEP16QSurface3D'
        'Series',
        self._addressOf(series),
    )

  def handleArrayReset(self) -> None:
    """
    Calls Qt's 'void Surface3DController::handleArrayReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#handleArrayReset
    """
    #  void Surface3DController::handleArrayReset()
    self.uglySide.call('ritual_ZN19Surface3DController16handleArrayResetEv')

  @overload(int, int)
  def handleRowsAdded(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Surface3DController::handleRowsAdded(int startIndex, int
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#handleRowsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Surface3DController::handleRowsAdded(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN19Surface3DController15handleRowsAddedEii',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Surface3DController::handleRowsChanged(int startIndex,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#handleRowsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Surface3DController::handleRowsChanged(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN19Surface3DController17handleRowsChangedEii',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Surface3DController::handleRowsRemoved(int startIndex,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#handleRowsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Surface3DController::handleRowsRemoved(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN19Surface3DController17handleRowsRemovedEii',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void Surface3DController::handleRowsInserted(int startIndex,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#handleRowsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void Surface3DController::handleRowsInserted(int startIndex, int
    #      count)
    self.uglySide.call(
        'ritual_ZN19Surface3DController18handleRowsInsertedEii',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemChanged(self, rowIndex: int, columnIndex: int) -> None:
    """
    Calls Qt's 'void Surface3DController::handleItemChanged(int rowIndex, int
    columnIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#handleItemChanged

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.
    """
    #  void Surface3DController::handleItemChanged(int rowIndex, int
    #      columnIndex)
    self.uglySide.call(
        'ritual_ZN19Surface3DController17handleItemChangedEii',
        rowIndex, columnIndex,
    )

  @overload(bool)
  def handleFlatShadingSupportedChange(self, supported: bool) -> None:
    """
    Calls Qt's 'void
    Surface3DController::handleFlatShadingSupportedChange(bool supported)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html

    Parameters
    ----------

    supported : bool
      Passed on as it is.
    """
    #  void Surface3DController::handleFlatShadingSupportedChange(bool
    #      supported)
    self.uglySide.call(
        'ritual_ZN19Surface3DController32handleFlatShadingSupportedChangeEb',
        supported,
    )

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def selectedSeriesChanged(
      self,
      series: Optional[QSurface3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    Surface3DController::selectedSeriesChanged(QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#selectedSeriesChanged

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Surface3DController::selectedSeriesChanged(QSurface3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN19Surface3DController21selectedSeriesChangedEP16QSurface3'
        'DSeries',
        self._addressOf(series),
    )

  @overload(bool)
  def flipHorizontalGridChanged(self, flip: bool) -> None:
    """
    Calls Qt's 'void Surface3DController::flipHorizontalGridChanged(bool
    flip)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dcontroller.html#flipHorizontalGridChanged

    Parameters
    ----------

    flip : bool
      Passed on as it is.
    """
    #  void Surface3DController::flipHorizontalGridChanged(bool flip)
    self.uglySide.call(
        'ritual_ZN19Surface3DController25flipHorizontalGridChangedEb', flip,
    )
