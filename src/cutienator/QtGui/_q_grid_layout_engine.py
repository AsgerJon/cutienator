"""
QGridLayoutEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGridLayoutEngine to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import LayoutSide, QLayoutPolicy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF, QSizeF
  from . import QAbstractLayoutStyleInfo, QGridLayoutBox, QGridLayoutItem
  from . import QGridLayoutRowData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractLayoutStyleInfo = WAIT['QAbstractLayoutStyleInfo']
  QGridLayoutBox = WAIT['QGridLayoutBox']
  QGridLayoutItem = WAIT['QGridLayoutItem']
  QGridLayoutRowData = WAIT['QGridLayoutRowData']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGridLayoutEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGridLayoutEngine: a plain Python object standing in
  front of one C++ QGridLayoutEngine.

  C++ hands a QGridLayoutEngine around as a copy, so every C++
  QGridLayoutEngine behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGridLayoutEngine that has a ritual and that Python
  can call so far, 49 names in all: 'rowCount', 'columnCount', 'itemCount',
  'itemAt', 'effectiveFirstRow', 'effectiveLastRow', 'setSpacing', 'spacing',
  'setRowSpacing', 'rowSpacing', 'setRowStretchFactor', 'rowStretchFactor',
  'setRowSizeHint', 'rowSizeHint', 'uniformCellWidths',
  'setUniformCellWidths', 'uniformCellHeights', 'setUniformCellHeights',
  'setRowAlignment', 'rowAlignment', 'effectiveAlignment', 'insertItem',
  'addItem', 'removeItem', 'deleteItems', 'insertRow', 'removeRows',
  'invalidate', 'setGeometries', 'cellRect', 'sizeHint',
  'ensureDynamicConstraint', 'hasDynamicConstraint', 'constraintOrientation',
  'controlTypes', 'transpose', 'setVisualDirection', 'visualDirection',
  'grossRoundUp', 'maybeExpandGrid', 'regenerateGrid',
  'internalGridRowCount', 'internalGridColumnCount', 'setItemAt',
  'insertOrRemoveRows', 'fillRowData', 'ensureEffectiveFirstAndLastRows',
  'ensureColumnAndRowData', 'ensureGeometries'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QGridLayoutEngine that
  Python can read are attributes, 16 in all: 'q_items', 'q_grid',
  'm_visualDirection', 'm_defaultAlignment', 'm_snapToPixelGrid',
  'm_uniformCellWidths', 'm_uniformCellHeights',
  'q_cachedConstraintOrientation', 'q_columnData', 'q_rowData',
  'q_cachedSize', 'q_xx', 'q_yy', 'q_widths', 'q_heights', 'q_descents'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGridLayoutEngine::~QGridLayoutEngine()': the destructor: Python
    removes its C++ QGridLayoutEngine by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 56 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QGridLayoutEngine is created at the first use, not by
    'QGridLayoutEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGridLayoutEngine back gives a copy the ritual made
    for Python, in a new cute QGridLayoutEngine.
  - Each name of Qt's QGridLayoutEngine that has no cute function yet,
    'dynamicallyConstrainedSizeHint', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def grossRoundUp(n: int) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::grossRoundUp(int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#grossRoundUp

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  int QGridLayoutEngine::grossRoundUp(int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN17QGridLayoutEngine12grossRoundUpEi', n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGridLayoutEngine'

  #  What C++ makes a QGridLayoutEngine of, unasked, where a
  #  QGridLayoutEngine is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QGridLayoutEngine is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt.AlignmentFlag',)

  #  Qt's '~QGridLayoutEngine()'. Naming it makes this a value class: Python
  #  owns every C++ QGridLayoutEngine behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QGridLayoutEngineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGridLayoutEngine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_items = Field()
  q_grid = Field()
  m_visualDirection = Field()
  m_defaultAlignment = Field()
  m_snapToPixelGrid = Field()
  m_uniformCellWidths = Field()
  m_uniformCellHeights = Field()
  q_cachedConstraintOrientation = Field()
  q_columnData = Field()
  q_rowData = Field()
  q_cachedSize = Field()
  q_xx = Field()
  q_yy = Field()
  q_widths = Field()
  q_heights = Field()
  q_descents = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_items.GET
  def _getQ_items(self) -> QList[QGridLayoutItem]:
    """
    Reads Qt's data member 'QList<QGridLayoutItem *>
    QGridLayoutEngine::q_items' in place: what it gives stands for the member
    itself, and a change made through it changes this QGridLayoutEngine. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QGridLayoutItem *>
    #      QGridLayoutEngine::q_items
    address = self.uglySide.call('ritual_get_17QGridLayoutEngine7q_items')
    from . import QGridLayoutItem
    return QList[QGridLayoutItem]._cuteInside(address, self)

  @q_grid.GET
  def _getQ_grid(self) -> QList[QGridLayoutItem]:
    """
    Reads Qt's data member 'QList<QGridLayoutItem *>
    QGridLayoutEngine::q_grid' in place: what it gives stands for the member
    itself, and a change made through it changes this QGridLayoutEngine. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QGridLayoutItem *>
    #      QGridLayoutEngine::q_grid
    address = self.uglySide.call('ritual_get_17QGridLayoutEngine6q_grid')
    from . import QGridLayoutItem
    return QList[QGridLayoutItem]._cuteInside(address, self)

  @m_visualDirection.GET
  def _getM_visualDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QGridLayoutEngine::m_visualDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QGridLayoutEngine::m_visualDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_17QGridLayoutEngine17m_visualDirection',
    ))

  @m_defaultAlignment.GET
  def _getM_defaultAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QGridLayoutEngine::m_defaultAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QGridLayoutEngine::m_defaultAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_17QGridLayoutEngine18m_defaultAlignment',
    ))

  @m_snapToPixelGrid.GET
  def _getM_snapToPixelGrid(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QGridLayoutEngine::m_snapToPixelGrid'.
    """
    #  reads the data member unsigned int
    #      QGridLayoutEngine::m_snapToPixelGrid
    return self.uglySide.call(
        'ritual_get_17QGridLayoutEngine17m_snapToPixelGrid',
    )

  @m_uniformCellWidths.GET
  def _getM_uniformCellWidths(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QGridLayoutEngine::m_uniformCellWidths'.
    """
    #  reads the data member unsigned int
    #      QGridLayoutEngine::m_uniformCellWidths
    return self.uglySide.call(
        'ritual_get_17QGridLayoutEngine19m_uniformCellWidths',
    )

  @m_uniformCellHeights.GET
  def _getM_uniformCellHeights(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QGridLayoutEngine::m_uniformCellHeights'.
    """
    #  reads the data member unsigned int
    #      QGridLayoutEngine::m_uniformCellHeights
    return self.uglySide.call(
        'ritual_get_17QGridLayoutEngine20m_uniformCellHeights',
    )

  @q_cachedConstraintOrientation.GET
  def _getQ_cachedConstraintOrientation(self) -> int:
    """
    Reads Qt's data member 'quint8
    QGridLayoutEngine::q_cachedConstraintOrientation'.
    """
    #  reads the data member quint8
    #      QGridLayoutEngine::q_cachedConstraintOrientation
    return self.uglySide.call(
        'ritual_get_17QGridLayoutEngine29q_cachedConstraintOrientation',
    )

  @q_columnData.GET
  def _getQ_columnData(self) -> QGridLayoutRowData:
    """
    Reads Qt's data member 'QGridLayoutRowData
    QGridLayoutEngine::q_columnData' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGridLayoutEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QGridLayoutRowData
    #      QGridLayoutEngine::q_columnData
    address = self.uglySide.call(
        'ritual_get_17QGridLayoutEngine12q_columnData',
    )
    from . import QGridLayoutRowData
    return QGridLayoutRowData._cuteInside(address, self)

  @q_rowData.GET
  def _getQ_rowData(self) -> QGridLayoutRowData:
    """
    Reads Qt's data member 'QGridLayoutRowData QGridLayoutEngine::q_rowData'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGridLayoutRowData QGridLayoutEngine::q_rowData
    address = self.uglySide.call('ritual_get_17QGridLayoutEngine9q_rowData')
    from . import QGridLayoutRowData
    return QGridLayoutRowData._cuteInside(address, self)

  @q_cachedSize.GET
  def _getQ_cachedSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QGridLayoutEngine::q_cachedSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGridLayoutEngine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QGridLayoutEngine::q_cachedSize
    address = self.uglySide.call(
        'ritual_get_17QGridLayoutEngine12q_cachedSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @q_xx.GET
  def _getQ_xx(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QGridLayoutEngine::q_xx' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGridLayoutEngine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<qreal> QGridLayoutEngine::q_xx
    address = self.uglySide.call('ritual_get_17QGridLayoutEngine4q_xx')
    return QList[float]._cuteInside(address, self)

  @q_yy.GET
  def _getQ_yy(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QGridLayoutEngine::q_yy' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGridLayoutEngine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<qreal> QGridLayoutEngine::q_yy
    address = self.uglySide.call('ritual_get_17QGridLayoutEngine4q_yy')
    return QList[float]._cuteInside(address, self)

  @q_widths.GET
  def _getQ_widths(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QGridLayoutEngine::q_widths' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QGridLayoutEngine::q_widths
    address = self.uglySide.call('ritual_get_17QGridLayoutEngine8q_widths')
    return QList[float]._cuteInside(address, self)

  @q_heights.GET
  def _getQ_heights(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QGridLayoutEngine::q_heights' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QGridLayoutEngine::q_heights
    address = self.uglySide.call('ritual_get_17QGridLayoutEngine9q_heights')
    return QList[float]._cuteInside(address, self)

  @q_descents.GET
  def _getQ_descents(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QGridLayoutEngine::q_descents' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QGridLayoutEngine::q_descents
    address = self.uglySide.call(
        'ritual_get_17QGridLayoutEngine10q_descents',
    )
    return QList[float]._cuteInside(address, self)

  @overload(Qt.Orientation)
  def rowCount(self, orientation: Qt.Orientation) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::rowCount(Qt::Orientation orientation)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#rowCount

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  int QGridLayoutEngine::rowCount(Qt::Orientation orientation) const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine8rowCountEN2Qt11OrientationE',
        orientation.value,
    )

  @overload()
  def rowCount(self) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::rowCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#rowCount
    """
    #  int QGridLayoutEngine::rowCount() const
    return self.uglySide.call('ritual_ZNK17QGridLayoutEngine8rowCountEv')

  @overload(Qt.Orientation)
  def columnCount(self, orientation: Qt.Orientation) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::columnCount(Qt::Orientation
    orientation) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#columnCount

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  int QGridLayoutEngine::columnCount(Qt::Orientation orientation) const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine11columnCountEN2Qt11OrientationE',
        orientation.value,
    )

  @overload()
  def columnCount(self) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::columnCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#columnCount
    """
    #  int QGridLayoutEngine::columnCount() const
    return self.uglySide.call('ritual_ZNK17QGridLayoutEngine11columnCountEv')

  def itemCount(self) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::itemCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#itemCount
    """
    #  int QGridLayoutEngine::itemCount() const
    return self.uglySide.call('ritual_ZNK17QGridLayoutEngine9itemCountEv')

  @overload(int)
  def itemAt(self, index: int) -> Optional[QGridLayoutItem]:
    """
    Calls Qt's 'QGridLayoutItem *QGridLayoutEngine::itemAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#itemAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QGridLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGridLayoutItem *QGridLayoutEngine::itemAt(int index) const
    address = self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine6itemAtEi', index,
    )
    from . import QGridLayoutItem
    return QGridLayoutItem._cuteAt(address)

  @overload(int, int)
  @overload(int, int, Qt.Orientation)
  def itemAt(
      self,
      row: int,
      column: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> Optional[QGridLayoutItem]:
    """
    Calls Qt's 'QGridLayoutItem *QGridLayoutEngine::itemAt(int row, int
    column, Qt::Orientation orientation) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#itemAt

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.

    Returns
    -------

    Optional[QGridLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGridLayoutItem *QGridLayoutEngine::itemAt(int row, int column,
    #      Qt::Orientation orientation) const
    address = self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine6itemAtEiiN2Qt11OrientationE',
        row, column, orientation.value,
    )
    from . import QGridLayoutItem
    return QGridLayoutItem._cuteAt(address)

  @overload()
  @overload(Qt.Orientation)
  def effectiveFirstRow(
      self,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::effectiveFirstRow(Qt::Orientation
    orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#effectiveFirstRow

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  int QGridLayoutEngine::effectiveFirstRow(Qt::Orientation orientation)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine17effectiveFirstRowEN2Qt11Orientation'
        'E',
        orientation.value,
    )

  @overload()
  @overload(Qt.Orientation)
  def effectiveLastRow(
      self,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::effectiveLastRow(Qt::Orientation
    orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#effectiveLastRow

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  int QGridLayoutEngine::effectiveLastRow(Qt::Orientation orientation)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine16effectiveLastRowEN2Qt11OrientationE',
        orientation.value,
    )

  @overload(Qt.Orientation, QAbstractLayoutStyleInfo)
  @overload(Qt.Orientation, NoneType)
  def spacing(
      self,
      orientation: Qt.Orientation,
      styleInfo: Optional[QAbstractLayoutStyleInfo],
  ) -> float:
    """
    Calls Qt's 'qreal QGridLayoutEngine::spacing(Qt::Orientation orientation,
    const QAbstractLayoutStyleInfo *styleInfo) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#spacing

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    styleInfo : Optional[QAbstractLayoutStyleInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qreal QGridLayoutEngine::spacing(Qt::Orientation orientation, const
    #      QAbstractLayoutStyleInfo *styleInfo) const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine7spacingEN2Qt11OrientationEPK24QAbstr'
        'actLayoutStyleInfo',
        orientation.value, self._addressOf(styleInfo),
    )

  @overload(int)
  @overload(int, Qt.Orientation)
  def rowSpacing(
      self,
      row: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> float:
    """
    Calls Qt's 'qreal QGridLayoutEngine::rowSpacing(int row, Qt::Orientation
    orientation) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#rowSpacing

    Parameters
    ----------

    row : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  qreal QGridLayoutEngine::rowSpacing(int row, Qt::Orientation
    #      orientation) const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine10rowSpacingEiN2Qt11OrientationE',
        row, orientation.value,
    )

  @overload(int)
  @overload(int, Qt.Orientation)
  def rowStretchFactor(
      self,
      row: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::rowStretchFactor(int row,
    Qt::Orientation orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#rowStretchFactor

    Parameters
    ----------

    row : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  int QGridLayoutEngine::rowStretchFactor(int row, Qt::Orientation
    #      orientation) const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine16rowStretchFactorEiN2Qt11Orientation'
        'E',
        row, orientation.value,
    )

  @overload(Qt.SizeHint, int)
  @overload(Qt.SizeHint, int, Qt.Orientation)
  def rowSizeHint(
      self,
      which: Qt.SizeHint,
      row: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> float:
    """
    Calls Qt's 'qreal QGridLayoutEngine::rowSizeHint(Qt::SizeHint which, int
    row, Qt::Orientation orientation) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#rowSizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    row : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  qreal QGridLayoutEngine::rowSizeHint(Qt::SizeHint which, int row,
    #      Qt::Orientation orientation) const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine11rowSizeHintEN2Qt8SizeHintEiNS0_11Or'
        'ientationE',
        which.value, row, orientation.value,
    )

  def uniformCellWidths(self) -> bool:
    """
    Calls Qt's 'bool QGridLayoutEngine::uniformCellWidths() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#uniformCellWidths
    """
    #  bool QGridLayoutEngine::uniformCellWidths() const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine17uniformCellWidthsEv',
    )

  def uniformCellHeights(self) -> bool:
    """
    Calls Qt's 'bool QGridLayoutEngine::uniformCellHeights() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#uniformCellHeights
    """
    #  bool QGridLayoutEngine::uniformCellHeights() const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine18uniformCellHeightsEv',
    )

  @overload(int, Qt.Orientation)
  def rowAlignment(
      self,
      row: int,
      orientation: Qt.Orientation,
  ) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QGridLayoutEngine::rowAlignment(int row,
    Qt::Orientation orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#rowAlignment

    Parameters
    ----------

    row : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QGridLayoutEngine::rowAlignment(int row, Qt::Orientation
    #      orientation) const
    return Qt.Alignment(self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine12rowAlignmentEiN2Qt11OrientationE',
        row, orientation.value,
    ))

  @overload(QGridLayoutItem)
  @overload(NoneType)
  def effectiveAlignment(
      self,
      layoutItem: Optional[QGridLayoutItem],
  ) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QGridLayoutEngine::effectiveAlignment(const
    QGridLayoutItem *layoutItem) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#effectiveAlignment

    Parameters
    ----------

    layoutItem : Optional[QGridLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QGridLayoutEngine::effectiveAlignment(const
    #      QGridLayoutItem *layoutItem) const
    return Qt.Alignment(self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine18effectiveAlignmentEPK15QGridLayoutI'
        'tem',
        self._addressOf(layoutItem),
    ))

  @overload(QRectF, int, int, int, int, QAbstractLayoutStyleInfo)
  @overload(QRectF, int, int, int, int, NoneType)
  def cellRect(
      self,
      contentsGeometry: QRectF,
      row: int,
      column: int,
      rowSpan: int,
      columnSpan: int,
      styleInfo: Optional[QAbstractLayoutStyleInfo],
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QGridLayoutEngine::cellRect(const QRectF
    &contentsGeometry, int row, int column, int rowSpan, int columnSpan,
    const QAbstractLayoutStyleInfo *styleInfo) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#cellRect

    Parameters
    ----------

    contentsGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    rowSpan : int
      Passed on as it is.

    columnSpan : int
      Passed on as it is.

    styleInfo : Optional[QAbstractLayoutStyleInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGridLayoutEngine::cellRect(const QRectF &contentsGeometry, int
    #      row, int column, int rowSpan, int columnSpan, const
    #      QAbstractLayoutStyleInfo *styleInfo) const
    address = self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine8cellRectERK6QRectFiiiiPK24QAbstractL'
        'ayoutStyleInfo',
        self._valueOf(contentsGeometry), row, column, rowSpan, columnSpan,
        self._addressOf(styleInfo),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(Qt.SizeHint, QSizeF, QAbstractLayoutStyleInfo)
  @overload(Qt.SizeHint, QSizeF, NoneType)
  def sizeHint(
      self,
      which: Qt.SizeHint,
      constraint: QSizeF,
      styleInfo: Optional[QAbstractLayoutStyleInfo],
  ) -> QSizeF:
    """
    Calls Qt's 'QSizeF QGridLayoutEngine::sizeHint(Qt::SizeHint which, const
    QSizeF &constraint, const QAbstractLayoutStyleInfo *styleInfo) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#sizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    constraint : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    styleInfo : Optional[QAbstractLayoutStyleInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QGridLayoutEngine::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint, const QAbstractLayoutStyleInfo *styleInfo) const
    address = self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine8sizeHintEN2Qt8SizeHintERK6QSizeFPK24'
        'QAbstractLayoutStyleInfo',
        which.value, self._valueOf(constraint), self._addressOf(styleInfo),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def ensureDynamicConstraint(self) -> bool:
    """
    Calls Qt's 'bool QGridLayoutEngine::ensureDynamicConstraint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#ensureDynamicConstraint
    """
    #  bool QGridLayoutEngine::ensureDynamicConstraint() const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine23ensureDynamicConstraintEv',
    )

  def hasDynamicConstraint(self) -> bool:
    """
    Calls Qt's 'bool QGridLayoutEngine::hasDynamicConstraint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#hasDynamicConstraint
    """
    #  bool QGridLayoutEngine::hasDynamicConstraint() const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine20hasDynamicConstraintEv',
    )

  def constraintOrientation(self) -> Qt.Orientation:
    """
    Calls Qt's 'Qt::Orientation QGridLayoutEngine::constraintOrientation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#constraintOrientation

    Returns
    -------

    Qt.Orientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.Orientation(number)'
      gives.
    """
    #  Qt::Orientation QGridLayoutEngine::constraintOrientation() const
    return Qt.Orientation(self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine21constraintOrientationEv',
    ))

  @overload(LayoutSide)
  def controlTypes(self, side: LayoutSide) -> QLayoutPolicy.ControlTypes:
    """
    Calls Qt's 'QLayoutPolicy::ControlTypes
    QGridLayoutEngine::controlTypes(LayoutSide side) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#controlTypes

    Parameters
    ----------

    side : LayoutSide
      Passed on as its number.

    Returns
    -------

    QLayoutPolicy.ControlTypes
      The value standing for the combination Qt gave back.
    """
    #  QLayoutPolicy::ControlTypes QGridLayoutEngine::controlTypes(LayoutSide
    #      side) const
    return QLayoutPolicy.ControlTypes(self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine12controlTypesE10LayoutSide',
        side.value,
    ))

  def visualDirection(self) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection QGridLayoutEngine::visualDirection()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#visualDirection

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection QGridLayoutEngine::visualDirection() const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine15visualDirectionEv',
    ))

  def internalGridRowCount(self) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::internalGridRowCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#internalGridRowCount
    """
    #  int QGridLayoutEngine::internalGridRowCount() const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine20internalGridRowCountEv',
    )

  def internalGridColumnCount(self) -> int:
    """
    Calls Qt's 'int QGridLayoutEngine::internalGridColumnCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#internalGridColumnCount
    """
    #  int QGridLayoutEngine::internalGridColumnCount() const
    return self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine23internalGridColumnCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_items.SET
  def _setQ_items(self, value: QList[QGridLayoutItem]) -> None:
    """
    Writes Qt's data member 'QList<QGridLayoutItem *>
    QGridLayoutEngine::q_items'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGridLayoutItem
    if isinstance(value, (list, tuple)):
      value = QList[QGridLayoutItem](value)
    if not isinstance(value, QList[QGridLayoutItem]):
      raise TypeException('q_items', value, QList[QGridLayoutItem])
    #  writes the data member QList<QGridLayoutItem *>
    #      QGridLayoutEngine::q_items
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine7q_items', self._valueOf(value),
    )

  @q_grid.SET
  def _setQ_grid(self, value: QList[QGridLayoutItem]) -> None:
    """
    Writes Qt's data member 'QList<QGridLayoutItem *>
    QGridLayoutEngine::q_grid'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QGridLayoutItem
    if isinstance(value, (list, tuple)):
      value = QList[QGridLayoutItem](value)
    if not isinstance(value, QList[QGridLayoutItem]):
      raise TypeException('q_grid', value, QList[QGridLayoutItem])
    #  writes the data member QList<QGridLayoutItem *>
    #      QGridLayoutEngine::q_grid
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine6q_grid', self._valueOf(value),
    )

  @m_visualDirection.SET
  def _setM_visualDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QGridLayoutEngine::m_visualDirection'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('m_visualDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QGridLayoutEngine::m_visualDirection
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine17m_visualDirection', value.value,
    )

  @m_defaultAlignment.SET
  def _setM_defaultAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QGridLayoutEngine::m_defaultAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('m_defaultAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QGridLayoutEngine::m_defaultAlignment
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine18m_defaultAlignment', value.value,
    )

  @m_snapToPixelGrid.SET
  def _setM_snapToPixelGrid(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QGridLayoutEngine::m_snapToPixelGrid'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_snapToPixelGrid', value, int)
    #  writes the data member unsigned int
    #      QGridLayoutEngine::m_snapToPixelGrid
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine17m_snapToPixelGrid', value,
    )

  @m_uniformCellWidths.SET
  def _setM_uniformCellWidths(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QGridLayoutEngine::m_uniformCellWidths'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uniformCellWidths', value, int)
    #  writes the data member unsigned int
    #      QGridLayoutEngine::m_uniformCellWidths
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine19m_uniformCellWidths', value,
    )

  @m_uniformCellHeights.SET
  def _setM_uniformCellHeights(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QGridLayoutEngine::m_uniformCellHeights'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uniformCellHeights', value, int)
    #  writes the data member unsigned int
    #      QGridLayoutEngine::m_uniformCellHeights
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine20m_uniformCellHeights', value,
    )

  @q_cachedConstraintOrientation.SET
  def _setQ_cachedConstraintOrientation(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QGridLayoutEngine::q_cachedConstraintOrientation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('q_cachedConstraintOrientation', value, int)
    #  writes the data member quint8
    #      QGridLayoutEngine::q_cachedConstraintOrientation
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine29q_cachedConstraintOrientation',
        value,
    )

  @q_columnData.SET
  def _setQ_columnData(self, value: QGridLayoutRowData) -> None:
    """
    Writes Qt's data member 'QGridLayoutRowData
    QGridLayoutEngine::q_columnData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGridLayoutRowData
    if not isinstance(value, QGridLayoutRowData):
      raise TypeException('q_columnData', value, QGridLayoutRowData)
    #  writes the data member QGridLayoutRowData
    #      QGridLayoutEngine::q_columnData
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine12q_columnData', self._valueOf(value),
    )

  @q_rowData.SET
  def _setQ_rowData(self, value: QGridLayoutRowData) -> None:
    """
    Writes Qt's data member 'QGridLayoutRowData
    QGridLayoutEngine::q_rowData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGridLayoutRowData
    if not isinstance(value, QGridLayoutRowData):
      raise TypeException('q_rowData', value, QGridLayoutRowData)
    #  writes the data member QGridLayoutRowData QGridLayoutEngine::q_rowData
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine9q_rowData', self._valueOf(value),
    )

  @q_cachedSize.SET
  def _setQ_cachedSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QGridLayoutEngine::q_cachedSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('q_cachedSize', value, QSizeF)
    #  writes the data member QSizeF QGridLayoutEngine::q_cachedSize
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine12q_cachedSize', self._valueOf(value),
    )

  @q_xx.SET
  def _setQ_xx(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QGridLayoutEngine::q_xx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('q_xx', value, QList[float])
    #  writes the data member QList<qreal> QGridLayoutEngine::q_xx
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine4q_xx', self._valueOf(value),
    )

  @q_yy.SET
  def _setQ_yy(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QGridLayoutEngine::q_yy'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('q_yy', value, QList[float])
    #  writes the data member QList<qreal> QGridLayoutEngine::q_yy
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine4q_yy', self._valueOf(value),
    )

  @q_widths.SET
  def _setQ_widths(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QGridLayoutEngine::q_widths'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('q_widths', value, QList[float])
    #  writes the data member QList<qreal> QGridLayoutEngine::q_widths
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine8q_widths', self._valueOf(value),
    )

  @q_heights.SET
  def _setQ_heights(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QGridLayoutEngine::q_heights'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('q_heights', value, QList[float])
    #  writes the data member QList<qreal> QGridLayoutEngine::q_heights
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine9q_heights', self._valueOf(value),
    )

  @q_descents.SET
  def _setQ_descents(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QGridLayoutEngine::q_descents'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('q_descents', value, QList[float])
    #  writes the data member QList<qreal> QGridLayoutEngine::q_descents
    self.uglySide.call(
        'ritual_set_17QGridLayoutEngine10q_descents', self._valueOf(value),
    )

  @overload(float, Qt.Orientations)
  def setSpacing(
      self,
      spacing: float,
      orientations: Qt.Orientations,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setSpacing(qreal spacing,
    Qt::Orientations orientations)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#setSpacing

    Parameters
    ----------

    spacing : float
      Passed on as it is.

    orientations : Qt.Orientations
      Passed on as its number.
    """
    #  void QGridLayoutEngine::setSpacing(qreal spacing, Qt::Orientations
    #      orientations)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine10setSpacingEd6QFlagsIN2Qt11Orientatio'
        'nEE',
        spacing, orientations.value,
    )

  @overload(int, float)
  @overload(int, float, Qt.Orientation)
  def setRowSpacing(
      self,
      row: int,
      spacing: float,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setRowSpacing(int row, qreal spacing,
    Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setRowSpacing

    Parameters
    ----------

    row : int
      Passed on as it is.

    spacing : float
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  void QGridLayoutEngine::setRowSpacing(int row, qreal spacing,
    #      Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine13setRowSpacingEidN2Qt11OrientationE',
        row, spacing, orientation.value,
    )

  @overload(int, int)
  @overload(int, int, Qt.Orientation)
  def setRowStretchFactor(
      self,
      row: int,
      stretch: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setRowStretchFactor(int row, int
    stretch, Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setRowStretchFactor

    Parameters
    ----------

    row : int
      Passed on as it is.

    stretch : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  void QGridLayoutEngine::setRowStretchFactor(int row, int stretch,
    #      Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine19setRowStretchFactorEiiN2Qt11Orientat'
        'ionE',
        row, stretch, orientation.value,
    )

  @overload(Qt.SizeHint, int, float)
  @overload(Qt.SizeHint, int, float, Qt.Orientation)
  def setRowSizeHint(
      self,
      which: Qt.SizeHint,
      row: int,
      size: float,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setRowSizeHint(Qt::SizeHint which,
    int row, qreal size, Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setRowSizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    row : int
      Passed on as it is.

    size : float
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  void QGridLayoutEngine::setRowSizeHint(Qt::SizeHint which, int row,
    #      qreal size, Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine14setRowSizeHintEN2Qt8SizeHintEidNS0_1'
        '1OrientationE',
        which.value, row, size, orientation.value,
    )

  @overload(bool)
  def setUniformCellWidths(self, uniformCellWidths: bool) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setUniformCellWidths(bool
    uniformCellWidths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setUniformCellWidths

    Parameters
    ----------

    uniformCellWidths : bool
      Passed on as it is.
    """
    #  void QGridLayoutEngine::setUniformCellWidths(bool uniformCellWidths)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine20setUniformCellWidthsEb',
        uniformCellWidths,
    )

  @overload(bool)
  def setUniformCellHeights(self, uniformCellHeights: bool) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setUniformCellHeights(bool
    uniformCellHeights)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setUniformCellHeights

    Parameters
    ----------

    uniformCellHeights : bool
      Passed on as it is.
    """
    #  void QGridLayoutEngine::setUniformCellHeights(bool uniformCellHeights)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine21setUniformCellHeightsEb',
        uniformCellHeights,
    )

  @overload(int, Qt.Alignment, Qt.Orientation)
  def setRowAlignment(
      self,
      row: int,
      alignment: Qt.Alignment,
      orientation: Qt.Orientation,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setRowAlignment(int row,
    Qt::Alignment alignment, Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setRowAlignment

    Parameters
    ----------

    row : int
      Passed on as it is.

    alignment : Qt.Alignment
      Passed on as its number.

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGridLayoutEngine::setRowAlignment(int row, Qt::Alignment
    #      alignment, Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine15setRowAlignmentEi6QFlagsIN2Qt13Align'
        'mentFlagEENS1_11OrientationE',
        row, alignment.value, orientation.value,
    )

  @overload(QRectF, QAbstractLayoutStyleInfo)
  @overload(QRectF, NoneType)
  def setGeometries(
      self,
      contentsGeometry: QRectF,
      styleInfo: Optional[QAbstractLayoutStyleInfo],
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setGeometries(const QRectF
    &contentsGeometry, const QAbstractLayoutStyleInfo *styleInfo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setGeometries

    Parameters
    ----------

    contentsGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    styleInfo : Optional[QAbstractLayoutStyleInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGridLayoutEngine::setGeometries(const QRectF &contentsGeometry,
    #      const QAbstractLayoutStyleInfo *styleInfo)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine13setGeometriesERK6QRectFPK24QAbstract'
        'LayoutStyleInfo',
        self._valueOf(contentsGeometry), self._addressOf(styleInfo),
    )

  @overload(Qt.LayoutDirection)
  def setVisualDirection(self, direction: Qt.LayoutDirection) -> None:
    """
    Calls Qt's 'void
    QGridLayoutEngine::setVisualDirection(Qt::LayoutDirection direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#setVisualDirection

    Parameters
    ----------

    direction : Qt.LayoutDirection
      Passed on as its number.
    """
    #  void QGridLayoutEngine::setVisualDirection(Qt::LayoutDirection
    #      direction)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine18setVisualDirectionEN2Qt15LayoutDirec'
        'tionE',
        direction.value,
    )

  @overload(int, int, QGridLayoutItem)
  @overload(int, int, NoneType)
  def setItemAt(
      self,
      row: int,
      column: int,
      item: Optional[QGridLayoutItem],
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::setItemAt(int row, int column,
    QGridLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#setItemAt

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    item : Optional[QGridLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGridLayoutEngine::setItemAt(int row, int column, QGridLayoutItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine9setItemAtEiiP15QGridLayoutItem',
        row, column, self._addressOf(item),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGridLayoutEngine:
    """
    Gives a new QGridLayoutEngine made by Qt's copy constructor: a C++
    QGridLayoutEngine of its own, which Python owns, holding what this one
    holds.
    """
    return QGridLayoutEngine(self)

  def __deepcopy__(self, memo: dict) -> QGridLayoutEngine:
    """As '__copy__': C++ copies a QGridLayoutEngine whole."""
    return QGridLayoutEngine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(Qt.Alignment)
  @overload(Qt.Alignment, bool)
  def __init__(
      self,
      defaultAlignment: Qt.Alignment = Qt.Alignment(),
      snapToPixelGrid: bool = False,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutEngine::QGridLayoutEngine(Qt::Alignment defaultAlignment,
    bool snapToPixelGrid)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#QGridLayoutEngine

    Parameters
    ----------

    defaultAlignment : Qt.Alignment
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Alignment().

    snapToPixelGrid : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QGridLayoutEngine::QGridLayoutEngine(Qt::Alignment defaultAlignment,
    #      bool snapToPixelGrid)
    self._noteCreation(QGridLayoutEngine, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN17QGridLayoutEngineC1E6QFlagsIN2Qt13AlignmentFlagEEb',
        defaultAlignment.value, snapToPixelGrid,
    ))

  @overload(THIS)
  def __init__(self, other: QGridLayoutEngine) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutEngine::QGridLayoutEngine(const QGridLayoutEngine &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#QGridLayoutEngine

    Parameters
    ----------

    other : QGridLayoutEngine
      Passed on as a value: Qt reads the C++ QGridLayoutEngine, which stays
      Python's own.
    """
    #  QGridLayoutEngine::QGridLayoutEngine(const QGridLayoutEngine &other)
    self._noteCreation(QGridLayoutEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QGridLayoutEngineC1ERKS_', self._valueOf(other),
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

  @overload(QGridLayoutItem, int)
  @overload(NoneType, int)
  def insertItem(self, item: Optional[QGridLayoutItem], index: int) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::insertItem(QGridLayoutItem *item, int
    index)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#insertItem

    Parameters
    ----------

    item : Optional[QGridLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  void QGridLayoutEngine::insertItem(QGridLayoutItem *item, int index)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine10insertItemEP15QGridLayoutItemi',
        self._addressOf(item), index,
    )

  @overload(QGridLayoutItem)
  @overload(NoneType)
  def addItem(self, item: Optional[QGridLayoutItem]) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::addItem(QGridLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#addItem

    Parameters
    ----------

    item : Optional[QGridLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGridLayoutEngine::addItem(QGridLayoutItem *item)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine7addItemEP15QGridLayoutItem',
        self._addressOf(item),
    )

  @overload(QGridLayoutItem)
  @overload(NoneType)
  def removeItem(self, item: Optional[QGridLayoutItem]) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::removeItem(QGridLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#removeItem

    Parameters
    ----------

    item : Optional[QGridLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGridLayoutEngine::removeItem(QGridLayoutItem *item)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine10removeItemEP15QGridLayoutItem',
        self._addressOf(item),
    )

  def deleteItems(self) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::deleteItems()'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#deleteItems
    """
    #  void QGridLayoutEngine::deleteItems()
    self.uglySide.call('ritual_ZN17QGridLayoutEngine11deleteItemsEv')

  @overload(int)
  @overload(int, Qt.Orientation)
  def insertRow(
      self,
      row: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::insertRow(int row, Qt::Orientation
    orientation)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#insertRow

    Parameters
    ----------

    row : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  void QGridLayoutEngine::insertRow(int row, Qt::Orientation
    #      orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine9insertRowEiN2Qt11OrientationE',
        row, orientation.value,
    )

  @overload(int, int, Qt.Orientation)
  def removeRows(
      self,
      row: int,
      count: int,
      orientation: Qt.Orientation,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::removeRows(int row, int count,
    Qt::Orientation orientation)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#removeRows

    Parameters
    ----------

    row : int
      Passed on as it is.

    count : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGridLayoutEngine::removeRows(int row, int count, Qt::Orientation
    #      orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine10removeRowsEiiN2Qt11OrientationE',
        row, count, orientation.value,
    )

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#invalidate
    """
    #  void QGridLayoutEngine::invalidate()
    self.uglySide.call('ritual_ZN17QGridLayoutEngine10invalidateEv')

  def transpose(self) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::transpose()'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#transpose
    """
    #  void QGridLayoutEngine::transpose()
    self.uglySide.call('ritual_ZN17QGridLayoutEngine9transposeEv')

  @overload(int, int)
  @overload(int, int, Qt.Orientation)
  def maybeExpandGrid(
      self,
      row: int,
      column: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::maybeExpandGrid(int row, int column,
    Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#maybeExpandGrid

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  void QGridLayoutEngine::maybeExpandGrid(int row, int column,
    #      Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine15maybeExpandGridEiiN2Qt11OrientationE',
        row, column, orientation.value,
    )

  def regenerateGrid(self) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::regenerateGrid()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#regenerateGrid
    """
    #  void QGridLayoutEngine::regenerateGrid()
    self.uglySide.call('ritual_ZN17QGridLayoutEngine14regenerateGridEv')

  @overload(int, int)
  @overload(int, int, Qt.Orientation)
  def insertOrRemoveRows(
      self,
      row: int,
      delta: int,
      orientation: Qt.Orientation = Qt.Orientation.Vertical,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::insertOrRemoveRows(int row, int
    delta, Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#insertOrRemoveRows

    Parameters
    ----------

    row : int
      Passed on as it is.

    delta : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientation.Vertical.
    """
    #  void QGridLayoutEngine::insertOrRemoveRows(int row, int delta,
    #      Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN17QGridLayoutEngine18insertOrRemoveRowsEiiN2Qt11Orientati'
        'onE',
        row, delta, orientation.value,
    )

  @overload(
      QGridLayoutRowData, object, object, Qt.Orientation,
      QAbstractLayoutStyleInfo,
  )
  @overload(QGridLayoutRowData, object, object, Qt.Orientation, NoneType)
  @overload(
      NoneType, object, object, Qt.Orientation, QAbstractLayoutStyleInfo,
  )
  @overload(NoneType, object, object, Qt.Orientation, NoneType)
  def fillRowData(
      self,
      rowData: Optional[QGridLayoutRowData],
      colPositions: object,
      colSizes: object,
      orientation: Qt.Orientation,
      styleInfo: Optional[QAbstractLayoutStyleInfo],
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::fillRowData(QGridLayoutRowData
    *rowData, const qreal *colPositions, const qreal *colSizes,
    Qt::Orientation orientation, const QAbstractLayoutStyleInfo *styleInfo)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutengine.html#fillRowData

    Parameters
    ----------

    rowData : Optional[QGridLayoutRowData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    colPositions : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    colSizes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    orientation : Qt.Orientation
      Passed on as its number.

    styleInfo : Optional[QAbstractLayoutStyleInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGridLayoutEngine::fillRowData(QGridLayoutRowData *rowData, const
    #      qreal *colPositions, const qreal *colSizes, Qt::Orientation
    #      orientation, const QAbstractLayoutStyleInfo *styleInfo) const
    colPositions = self._memoryOf(colPositions, ctypes.c_double, False)
    colSizes = self._memoryOf(colSizes, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine11fillRowDataEP18QGridLayoutRowDataPK'
        'dS3_N2Qt11OrientationEPK24QAbstractLayoutStyleInfo',
        self._addressOf(rowData), colPositions[0], colSizes[0],
        orientation.value, self._addressOf(styleInfo),
    )

  def ensureEffectiveFirstAndLastRows(self) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::ensureEffectiveFirstAndLastRows()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html
    """
    #  void QGridLayoutEngine::ensureEffectiveFirstAndLastRows() const
    self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine31ensureEffectiveFirstAndLastRowsEv',
    )

  @overload(
      QGridLayoutRowData, QGridLayoutBox, object, object, Qt.Orientation,
      QAbstractLayoutStyleInfo,
  )
  @overload(
      QGridLayoutRowData, QGridLayoutBox, object, object, Qt.Orientation,
      NoneType,
  )
  @overload(
      QGridLayoutRowData, NoneType, object, object, Qt.Orientation,
      QAbstractLayoutStyleInfo,
  )
  @overload(
      QGridLayoutRowData, NoneType, object, object, Qt.Orientation, NoneType,
  )
  @overload(
      NoneType, QGridLayoutBox, object, object, Qt.Orientation,
      QAbstractLayoutStyleInfo,
  )
  @overload(
      NoneType, QGridLayoutBox, object, object, Qt.Orientation, NoneType,
  )
  @overload(
      NoneType, NoneType, object, object, Qt.Orientation,
      QAbstractLayoutStyleInfo,
  )
  @overload(NoneType, NoneType, object, object, Qt.Orientation, NoneType)
  def ensureColumnAndRowData(
      self,
      rowData: Optional[QGridLayoutRowData],
      totalBox: Optional[QGridLayoutBox],
      colPositions: object,
      colSizes: object,
      orientation: Qt.Orientation,
      styleInfo: Optional[QAbstractLayoutStyleInfo],
  ) -> None:
    """
    Calls Qt's 'void
    QGridLayoutEngine::ensureColumnAndRowData(QGridLayoutRowData *rowData,
    QGridLayoutBox *totalBox, const qreal *colPositions, const qreal
    *colSizes, Qt::Orientation orientation, const QAbstractLayoutStyleInfo
    *styleInfo) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#ensureColumnAndRowData

    Parameters
    ----------

    rowData : Optional[QGridLayoutRowData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    totalBox : Optional[QGridLayoutBox]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    colPositions : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    colSizes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    orientation : Qt.Orientation
      Passed on as its number.

    styleInfo : Optional[QAbstractLayoutStyleInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGridLayoutEngine::ensureColumnAndRowData(QGridLayoutRowData
    #      *rowData, QGridLayoutBox *totalBox, const qreal *colPositions,
    #      const qreal *colSizes, Qt::Orientation orientation, const
    #      QAbstractLayoutStyleInfo *styleInfo) const
    colPositions = self._memoryOf(colPositions, ctypes.c_double, False)
    colSizes = self._memoryOf(colSizes, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine22ensureColumnAndRowDataEP18QGridLayo'
        'utRowDataP14QGridLayoutBoxPKdS5_N2Qt11OrientationEPK24QAbstractLay'
        'outStyleInfo',
        self._addressOf(rowData), self._addressOf(totalBox), colPositions[0],
        colSizes[0], orientation.value, self._addressOf(styleInfo),
    )

  @overload(QSizeF, QAbstractLayoutStyleInfo)
  @overload(QSizeF, NoneType)
  def ensureGeometries(
      self,
      size: QSizeF,
      styleInfo: Optional[QAbstractLayoutStyleInfo],
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutEngine::ensureGeometries(const QSizeF &size,
    const QAbstractLayoutStyleInfo *styleInfo) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutengine.html#ensureGeometries

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    styleInfo : Optional[QAbstractLayoutStyleInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGridLayoutEngine::ensureGeometries(const QSizeF &size, const
    #      QAbstractLayoutStyleInfo *styleInfo) const
    self.uglySide.call(
        'ritual_ZNK17QGridLayoutEngine16ensureGeometriesERK6QSizeFPK24QAbst'
        'ractLayoutStyleInfo',
        self._valueOf(size), self._addressOf(styleInfo),
    )

  @staticmethod
  def dynamicallyConstrainedSizeHint(*__, **_) -> Never:
    """
    Qt's 'QSizeF
    QGridLayoutEngine::dynamicallyConstrainedSizeHint(Qt::SizeHint which,
    const QSizeF &constraint) const': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QGridLayoutEngine.dynamicallyConstrainedSizeHint' has no cute "
        "function yet. Qt's 'QSizeF "
        "QGridLayoutEngine::dynamicallyConstrainedSizeHint(Qt::SizeHint "
        "which, const QSizeF &constraint) const': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")
