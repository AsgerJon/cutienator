"""
AxisRenderCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/axisrendercache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means AxisRenderCache to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QObject, QStringList
from . import QAbstract3DAxis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import LabelItem, QValue3DAxisFormatter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QValue3DAxisFormatter = WAIT['QtDataVisualization:QValue3DAxisFormatter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AxisRenderCache(QObject):
  """
  The cute side of Qt's AxisRenderCache: a plain Python object standing in
  front of one C++ AxisRenderCache.

  It is built on the cute 'QObject', as Qt's AxisRenderCache is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's AxisRenderCache that has a ritual and that Python
  can call so far, 42 names in all: 'metaObject', 'setType', 'type', 'title',
  'labels', 'setMin', 'min', 'setMax', 'max', 'setSegmentCount',
  'segmentCount', 'setSubSegmentCount', 'subSegmentCount', 'setLabelFormat',
  'labelFormat', 'setReversed', 'reversed', 'setFormatter', 'formatter',
  'setCtrlFormatter', 'ctrlFormatter', 'titleItem', 'gridLinePosition',
  'gridLineCount', 'labelPosition', 'labelCount', 'updateAllPositions',
  'positionsDirty', 'markPositionsDirty', 'setTranslate', 'translate',
  'setScale', 'scale', 'positionAt', 'labelAutoRotation',
  'setLabelAutoRotation', 'isTitleVisible', 'setTitleVisible',
  'isTitleFixed', 'setTitleFixed', 'clearLabels', 'maxLabelWidth'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's AxisRenderCache that Python can
  read are attributes, 22 in all: 'm_type', 'm_title', 'm_labels', 'm_min',
  'm_max', 'm_segmentCount', 'm_subSegmentCount', 'm_labelFormat',
  'm_reversed', 'm_font', 'm_formatter', 'm_ctrlFormatter', 'm_drawer',
  'm_labelItems', 'm_adjustedGridLinePositions', 'm_adjustedLabelPositions',
  'm_positionsDirty', 'm_translate', 'm_scale', 'm_labelAutoRotation',
  'm_titleVisible', 'm_titleFixed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *AxisRenderCache::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int AxisRenderCache::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'AxisRenderCache::~AxisRenderCache()': the destructor: Python never
    removes a C++ AxisRenderCache.
  - Qt's 'QList<LabelItem *> &AxisRenderCache::labelItems()': gives
    'QList<LabelItem *>', which has no cute class yet.
  - Qt's 'writes the data member QPointer<QValue3DAxisFormatter>
    AxisRenderCache::m_ctrlFormatter': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  10 of the 56 functions Qt declares: 4 leans on 'Utils; 2 not a gap; 2
  forbidden; 2 leans on 'AxisRenderCache.

  What to expect
  --------------

  - The C++ AxisRenderCache is created at the first use, not by
    'AxisRenderCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ AxisRenderCache.
  - Qt tells when it has removed the C++ AxisRenderCache. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's AxisRenderCache that has no cute function yet,
    '__init__', 'labelItems', 'setDrawer', 'setLabels', 'setTitle',
    'updateTextures', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'AxisRenderCache'

  #  A C++ AxisRenderCache Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_AxisRenderCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AxisRenderCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_type = Field()
  m_title = Field()
  m_labels = Field()
  m_min = Field()
  m_max = Field()
  m_segmentCount = Field()
  m_subSegmentCount = Field()
  m_labelFormat = Field()
  m_reversed = Field()
  m_font = Field()
  m_formatter = Field()
  m_ctrlFormatter = Field()
  m_drawer = Field()
  m_labelItems = Field()
  m_adjustedGridLinePositions = Field()
  m_adjustedLabelPositions = Field()
  m_positionsDirty = Field()
  m_translate = Field()
  m_scale = Field()
  m_labelAutoRotation = Field()
  m_titleVisible = Field()
  m_titleFixed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> QAbstract3DAxis.AxisType:
    """
    Reads Qt's data member 'QAbstract3DAxis::AxisType
    AxisRenderCache::m_type'.
    """
    #  reads the data member QAbstract3DAxis::AxisType
    #      AxisRenderCache::m_type
    return QAbstract3DAxis.AxisType(self.uglySide.call(
        'ritual_get_15AxisRenderCache6m_type',
    ))

  @m_title.GET
  def _getM_title(self) -> str:
    """
    Reads Qt's data member 'QString AxisRenderCache::m_title'.
    """
    #  reads the data member QString AxisRenderCache::m_title
    return self.uglySide.call('ritual_get_15AxisRenderCache7m_title')

  @m_labels.GET
  def _getM_labels(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList AxisRenderCache::m_labels' in place:
    what it gives stands for the member itself, and a change made through it
    changes this AxisRenderCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList AxisRenderCache::m_labels
    address = self.uglySide.call('ritual_get_15AxisRenderCache8m_labels')
    return QStringList._cuteInside(address, self)

  @m_min.GET
  def _getM_min(self) -> float:
    """
    Reads Qt's data member 'float AxisRenderCache::m_min'.
    """
    #  reads the data member float AxisRenderCache::m_min
    return self.uglySide.call('ritual_get_15AxisRenderCache5m_min')

  @m_max.GET
  def _getM_max(self) -> float:
    """
    Reads Qt's data member 'float AxisRenderCache::m_max'.
    """
    #  reads the data member float AxisRenderCache::m_max
    return self.uglySide.call('ritual_get_15AxisRenderCache5m_max')

  @m_segmentCount.GET
  def _getM_segmentCount(self) -> int:
    """
    Reads Qt's data member 'int AxisRenderCache::m_segmentCount'.
    """
    #  reads the data member int AxisRenderCache::m_segmentCount
    return self.uglySide.call('ritual_get_15AxisRenderCache14m_segmentCount')

  @m_subSegmentCount.GET
  def _getM_subSegmentCount(self) -> int:
    """
    Reads Qt's data member 'int AxisRenderCache::m_subSegmentCount'.
    """
    #  reads the data member int AxisRenderCache::m_subSegmentCount
    return self.uglySide.call(
        'ritual_get_15AxisRenderCache17m_subSegmentCount',
    )

  @m_labelFormat.GET
  def _getM_labelFormat(self) -> str:
    """
    Reads Qt's data member 'QString AxisRenderCache::m_labelFormat'.
    """
    #  reads the data member QString AxisRenderCache::m_labelFormat
    return self.uglySide.call('ritual_get_15AxisRenderCache13m_labelFormat')

  @m_reversed.GET
  def _getM_reversed(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderCache::m_reversed'.
    """
    #  reads the data member bool AxisRenderCache::m_reversed
    return self.uglySide.call('ritual_get_15AxisRenderCache10m_reversed')

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont AxisRenderCache::m_font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this AxisRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QFont AxisRenderCache::m_font
    address = self.uglySide.call('ritual_get_15AxisRenderCache6m_font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_formatter.GET
  def _getM_formatter(self) -> Optional[QValue3DAxisFormatter]:
    """
    Reads Qt's data member 'QValue3DAxisFormatter *
    AxisRenderCache::m_formatter'.
    """
    #  reads the data member QValue3DAxisFormatter *
    #      AxisRenderCache::m_formatter
    address = self.uglySide.call('ritual_get_15AxisRenderCache11m_formatter')
    from . import QValue3DAxisFormatter
    return QValue3DAxisFormatter._cuteAt(address)

  @m_ctrlFormatter.GET
  def _getM_ctrlFormatter(self) -> Optional[QValue3DAxisFormatter]:
    """
    Reads Qt's data member 'QPointer<QValue3DAxisFormatter>
    AxisRenderCache::m_ctrlFormatter'.
    """
    #  reads the data member QPointer<QValue3DAxisFormatter>
    #      AxisRenderCache::m_ctrlFormatter
    address = self.uglySide.call(
        'ritual_get_15AxisRenderCache15m_ctrlFormatter',
    )
    from . import QValue3DAxisFormatter
    return QValue3DAxisFormatter._cuteAt(address)

  @m_drawer.GET
  def _getM_drawer(self) -> Optional[Drawer]:
    """
    Reads Qt's data member 'Drawer * AxisRenderCache::m_drawer'.
    """
    #  reads the data member Drawer * AxisRenderCache::m_drawer
    address = self.uglySide.call('ritual_get_15AxisRenderCache8m_drawer')
    from . import Drawer
    return Drawer._cuteAt(address)

  @m_labelItems.GET
  def _getM_labelItems(self) -> QList[LabelItem]:
    """
    Reads Qt's data member 'QList<LabelItem *> AxisRenderCache::m_labelItems'
    in place: what it gives stands for the member itself, and a change made
    through it changes this AxisRenderCache. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<LabelItem *> AxisRenderCache::m_labelItems
    address = self.uglySide.call(
        'ritual_get_15AxisRenderCache12m_labelItems',
    )
    from . import LabelItem
    return QList[LabelItem]._cuteInside(address, self)

  @m_adjustedGridLinePositions.GET
  def _getM_adjustedGridLinePositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    AxisRenderCache::m_adjustedGridLinePositions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    AxisRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QList<float>
    #      AxisRenderCache::m_adjustedGridLinePositions
    address = self.uglySide.call(
        'ritual_get_15AxisRenderCache27m_adjustedGridLinePositions',
    )
    return QList['float']._cuteInside(address, self)

  @m_adjustedLabelPositions.GET
  def _getM_adjustedLabelPositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    AxisRenderCache::m_adjustedLabelPositions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    AxisRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QList<float>
    #      AxisRenderCache::m_adjustedLabelPositions
    address = self.uglySide.call(
        'ritual_get_15AxisRenderCache24m_adjustedLabelPositions',
    )
    return QList['float']._cuteInside(address, self)

  @m_positionsDirty.GET
  def _getM_positionsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderCache::m_positionsDirty'.
    """
    #  reads the data member bool AxisRenderCache::m_positionsDirty
    return self.uglySide.call(
        'ritual_get_15AxisRenderCache16m_positionsDirty',
    )

  @m_translate.GET
  def _getM_translate(self) -> float:
    """
    Reads Qt's data member 'float AxisRenderCache::m_translate'.
    """
    #  reads the data member float AxisRenderCache::m_translate
    return self.uglySide.call('ritual_get_15AxisRenderCache11m_translate')

  @m_scale.GET
  def _getM_scale(self) -> float:
    """
    Reads Qt's data member 'float AxisRenderCache::m_scale'.
    """
    #  reads the data member float AxisRenderCache::m_scale
    return self.uglySide.call('ritual_get_15AxisRenderCache7m_scale')

  @m_labelAutoRotation.GET
  def _getM_labelAutoRotation(self) -> float:
    """
    Reads Qt's data member 'float AxisRenderCache::m_labelAutoRotation'.
    """
    #  reads the data member float AxisRenderCache::m_labelAutoRotation
    return self.uglySide.call(
        'ritual_get_15AxisRenderCache19m_labelAutoRotation',
    )

  @m_titleVisible.GET
  def _getM_titleVisible(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderCache::m_titleVisible'.
    """
    #  reads the data member bool AxisRenderCache::m_titleVisible
    return self.uglySide.call('ritual_get_15AxisRenderCache14m_titleVisible')

  @m_titleFixed.GET
  def _getM_titleFixed(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderCache::m_titleFixed'.
    """
    #  reads the data member bool AxisRenderCache::m_titleFixed
    return self.uglySide.call('ritual_get_15AxisRenderCache12m_titleFixed')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *AxisRenderCache::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *AxisRenderCache::metaObject() const
    address = self.uglySide.call('ritual_ZNK15AxisRenderCache10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def type(self) -> QAbstract3DAxis.AxisType:
    """
    Calls Qt's 'QAbstract3DAxis::AxisType AxisRenderCache::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#type

    Returns
    -------

    QAbstract3DAxis.AxisType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstract3DAxis.AxisType(number)' gives.
    """
    #  QAbstract3DAxis::AxisType AxisRenderCache::type() const
    return QAbstract3DAxis.AxisType(self.uglySide.call(
        'ritual_ZNK15AxisRenderCache4typeEv',
    ))

  def title(self) -> str:
    """
    Calls Qt's 'const QString &AxisRenderCache::title() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#title

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &AxisRenderCache::title() const
    return self.uglySide.call('ritual_ZNK15AxisRenderCache5titleEv')

  def labels(self) -> QStringList:
    """
    Calls Qt's 'const QStringList &AxisRenderCache::labels() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#labels

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList &AxisRenderCache::labels() const
    address = self.uglySide.call('ritual_ZNK15AxisRenderCache6labelsEv')
    return QStringList._cuteOwning(address)

  def min(self) -> float:
    """
    Calls Qt's 'float AxisRenderCache::min() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#min
    """
    #  float AxisRenderCache::min() const
    return self.uglySide.call('ritual_ZNK15AxisRenderCache3minEv')

  def max(self) -> float:
    """
    Calls Qt's 'float AxisRenderCache::max() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#max
    """
    #  float AxisRenderCache::max() const
    return self.uglySide.call('ritual_ZNK15AxisRenderCache3maxEv')

  def segmentCount(self) -> int:
    """
    Calls Qt's 'int AxisRenderCache::segmentCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#segmentCount
    """
    #  int AxisRenderCache::segmentCount() const
    return self.uglySide.call('ritual_ZNK15AxisRenderCache12segmentCountEv')

  def subSegmentCount(self) -> int:
    """
    Calls Qt's 'int AxisRenderCache::subSegmentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#subSegmentCount
    """
    #  int AxisRenderCache::subSegmentCount() const
    return self.uglySide.call(
        'ritual_ZNK15AxisRenderCache15subSegmentCountEv',
    )

  def labelFormat(self) -> str:
    """
    Calls Qt's 'const QString &AxisRenderCache::labelFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#labelFormat

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &AxisRenderCache::labelFormat() const
    return self.uglySide.call('ritual_ZNK15AxisRenderCache11labelFormatEv')

  def reversed(self) -> bool:
    """
    Calls Qt's 'bool AxisRenderCache::reversed() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#reversed
    """
    #  bool AxisRenderCache::reversed() const
    return self.uglySide.call('ritual_ZNK15AxisRenderCache8reversedEv')

  def formatter(self) -> Optional[QValue3DAxisFormatter]:
    """
    Calls Qt's 'QValue3DAxisFormatter *AxisRenderCache::formatter() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#formatter

    Returns
    -------

    Optional[QValue3DAxisFormatter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxisFormatter *AxisRenderCache::formatter() const
    address = self.uglySide.call('ritual_ZNK15AxisRenderCache9formatterEv')
    from . import QValue3DAxisFormatter
    return QValue3DAxisFormatter._cuteAt(address)

  def ctrlFormatter(self) -> Optional[QValue3DAxisFormatter]:
    """
    Calls Qt's 'QValue3DAxisFormatter *AxisRenderCache::ctrlFormatter()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#ctrlFormatter

    Returns
    -------

    Optional[QValue3DAxisFormatter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxisFormatter *AxisRenderCache::ctrlFormatter() const
    address = self.uglySide.call(
        'ritual_ZNK15AxisRenderCache13ctrlFormatterEv',
    )
    from . import QValue3DAxisFormatter
    return QValue3DAxisFormatter._cuteAt(address)

  def positionsDirty(self) -> bool:
    """
    Calls Qt's 'bool AxisRenderCache::positionsDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#positionsDirty
    """
    #  bool AxisRenderCache::positionsDirty() const
    return self.uglySide.call(
        'ritual_ZNK15AxisRenderCache14positionsDirtyEv',
    )

  def labelAutoRotation(self) -> float:
    """
    Calls Qt's 'float AxisRenderCache::labelAutoRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#labelAutoRotation
    """
    #  float AxisRenderCache::labelAutoRotation() const
    return self.uglySide.call(
        'ritual_ZNK15AxisRenderCache17labelAutoRotationEv',
    )

  def isTitleVisible(self) -> bool:
    """
    Calls Qt's 'bool AxisRenderCache::isTitleVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#isTitleVisible
    """
    #  bool AxisRenderCache::isTitleVisible() const
    return self.uglySide.call(
        'ritual_ZNK15AxisRenderCache14isTitleVisibleEv',
    )

  def isTitleFixed(self) -> bool:
    """
    Calls Qt's 'bool AxisRenderCache::isTitleFixed() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#isTitleFixed
    """
    #  bool AxisRenderCache::isTitleFixed() const
    return self.uglySide.call('ritual_ZNK15AxisRenderCache12isTitleFixedEv')

  @overload(QStringList)
  def maxLabelWidth(self, labels: QStringList) -> int:
    """
    Calls Qt's 'int AxisRenderCache::maxLabelWidth(const QStringList &labels)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#maxLabelWidth

    Parameters
    ----------

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  int AxisRenderCache::maxLabelWidth(const QStringList &labels) const
    return self.uglySide.call(
        'ritual_ZNK15AxisRenderCache13maxLabelWidthERK5QListI7QStringE',
        self._valueOf(labels),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: QAbstract3DAxis.AxisType) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis::AxisType
    AxisRenderCache::m_type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DAxis.AxisType):
      raise TypeException('m_type', value, QAbstract3DAxis.AxisType)
    #  writes the data member QAbstract3DAxis::AxisType
    #      AxisRenderCache::m_type
    self.uglySide.call('ritual_set_15AxisRenderCache6m_type', value.value)

  @m_title.SET
  def _setM_title(self, value: str) -> None:
    """
    Writes Qt's data member 'QString AxisRenderCache::m_title'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_title', value, str)
    #  writes the data member QString AxisRenderCache::m_title
    self.uglySide.call('ritual_set_15AxisRenderCache7m_title', value)

  @m_labels.SET
  def _setM_labels(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList AxisRenderCache::m_labels'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_labels', value, QStringList)
    #  writes the data member QStringList AxisRenderCache::m_labels
    self.uglySide.call(
        'ritual_set_15AxisRenderCache8m_labels', self._valueOf(value),
    )

  @m_min.SET
  def _setM_min(self, value: float) -> None:
    """
    Writes Qt's data member 'float AxisRenderCache::m_min'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_min', value, int, float)
    #  writes the data member float AxisRenderCache::m_min
    self.uglySide.call('ritual_set_15AxisRenderCache5m_min', value)

  @m_max.SET
  def _setM_max(self, value: float) -> None:
    """
    Writes Qt's data member 'float AxisRenderCache::m_max'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_max', value, int, float)
    #  writes the data member float AxisRenderCache::m_max
    self.uglySide.call('ritual_set_15AxisRenderCache5m_max', value)

  @m_segmentCount.SET
  def _setM_segmentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int AxisRenderCache::m_segmentCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_segmentCount', value, int)
    #  writes the data member int AxisRenderCache::m_segmentCount
    self.uglySide.call('ritual_set_15AxisRenderCache14m_segmentCount', value)

  @m_subSegmentCount.SET
  def _setM_subSegmentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int AxisRenderCache::m_subSegmentCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_subSegmentCount', value, int)
    #  writes the data member int AxisRenderCache::m_subSegmentCount
    self.uglySide.call(
        'ritual_set_15AxisRenderCache17m_subSegmentCount', value,
    )

  @m_labelFormat.SET
  def _setM_labelFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString AxisRenderCache::m_labelFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_labelFormat', value, str)
    #  writes the data member QString AxisRenderCache::m_labelFormat
    self.uglySide.call('ritual_set_15AxisRenderCache13m_labelFormat', value)

  @m_reversed.SET
  def _setM_reversed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AxisRenderCache::m_reversed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reversed', value, bool)
    #  writes the data member bool AxisRenderCache::m_reversed
    self.uglySide.call('ritual_set_15AxisRenderCache10m_reversed', value)

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont AxisRenderCache::m_font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont AxisRenderCache::m_font
    self.uglySide.call(
        'ritual_set_15AxisRenderCache6m_font', self._valueOf(value),
    )

  @m_formatter.SET
  def _setM_formatter(self, value: QValue3DAxisFormatter) -> None:
    """
    Writes Qt's data member 'QValue3DAxisFormatter *
    AxisRenderCache::m_formatter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QValue3DAxisFormatter
    if not isinstance(value, (QValue3DAxisFormatter, NoneType)):
      raise TypeException(
          'm_formatter', value, QValue3DAxisFormatter, NoneType)
    #  writes the data member QValue3DAxisFormatter *
    #      AxisRenderCache::m_formatter
    self.uglySide.call(
        'ritual_set_15AxisRenderCache11m_formatter', self._addressOf(value),
    )

  @m_drawer.SET
  def _setM_drawer(self, value: Drawer) -> None:
    """
    Writes Qt's data member 'Drawer * AxisRenderCache::m_drawer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Drawer
    if not isinstance(value, (Drawer, NoneType)):
      raise TypeException('m_drawer', value, Drawer, NoneType)
    #  writes the data member Drawer * AxisRenderCache::m_drawer
    self.uglySide.call(
        'ritual_set_15AxisRenderCache8m_drawer', self._addressOf(value),
    )

  @m_labelItems.SET
  def _setM_labelItems(self, value: QList[LabelItem]) -> None:
    """
    Writes Qt's data member 'QList<LabelItem *>
    AxisRenderCache::m_labelItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import LabelItem
    if isinstance(value, (list, tuple)):
      value = QList[LabelItem](value)
    if not isinstance(value, QList[LabelItem]):
      raise TypeException('m_labelItems', value, QList[LabelItem])
    #  writes the data member QList<LabelItem *>
    #      AxisRenderCache::m_labelItems
    self.uglySide.call(
        'ritual_set_15AxisRenderCache12m_labelItems', self._valueOf(value),
    )

  @m_adjustedGridLinePositions.SET
  def _setM_adjustedGridLinePositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    AxisRenderCache::m_adjustedGridLinePositions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException(
          'm_adjustedGridLinePositions', value, QList['float'])
    #  writes the data member QList<float>
    #      AxisRenderCache::m_adjustedGridLinePositions
    self.uglySide.call(
        'ritual_set_15AxisRenderCache27m_adjustedGridLinePositions',
        self._valueOf(value),
    )

  @m_adjustedLabelPositions.SET
  def _setM_adjustedLabelPositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    AxisRenderCache::m_adjustedLabelPositions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_adjustedLabelPositions', value, QList['float'])
    #  writes the data member QList<float>
    #      AxisRenderCache::m_adjustedLabelPositions
    self.uglySide.call(
        'ritual_set_15AxisRenderCache24m_adjustedLabelPositions',
        self._valueOf(value),
    )

  @m_positionsDirty.SET
  def _setM_positionsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AxisRenderCache::m_positionsDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_positionsDirty', value, bool)
    #  writes the data member bool AxisRenderCache::m_positionsDirty
    self.uglySide.call(
        'ritual_set_15AxisRenderCache16m_positionsDirty', value,
    )

  @m_translate.SET
  def _setM_translate(self, value: float) -> None:
    """
    Writes Qt's data member 'float AxisRenderCache::m_translate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_translate', value, int, float)
    #  writes the data member float AxisRenderCache::m_translate
    self.uglySide.call('ritual_set_15AxisRenderCache11m_translate', value)

  @m_scale.SET
  def _setM_scale(self, value: float) -> None:
    """
    Writes Qt's data member 'float AxisRenderCache::m_scale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scale', value, int, float)
    #  writes the data member float AxisRenderCache::m_scale
    self.uglySide.call('ritual_set_15AxisRenderCache7m_scale', value)

  @m_labelAutoRotation.SET
  def _setM_labelAutoRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float AxisRenderCache::m_labelAutoRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_labelAutoRotation', value, int, float)
    #  writes the data member float AxisRenderCache::m_labelAutoRotation
    self.uglySide.call(
        'ritual_set_15AxisRenderCache19m_labelAutoRotation', value,
    )

  @m_titleVisible.SET
  def _setM_titleVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AxisRenderCache::m_titleVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_titleVisible', value, bool)
    #  writes the data member bool AxisRenderCache::m_titleVisible
    self.uglySide.call('ritual_set_15AxisRenderCache14m_titleVisible', value)

  @m_titleFixed.SET
  def _setM_titleFixed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AxisRenderCache::m_titleFixed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_titleFixed', value, bool)
    #  writes the data member bool AxisRenderCache::m_titleFixed
    self.uglySide.call('ritual_set_15AxisRenderCache12m_titleFixed', value)

  @overload(QAbstract3DAxis.AxisType)
  def setType(self, type: QAbstract3DAxis.AxisType) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setType(QAbstract3DAxis::AxisType
    type)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setType

    Parameters
    ----------

    type : QAbstract3DAxis.AxisType
      Passed on as its number.
    """
    #  void AxisRenderCache::setType(QAbstract3DAxis::AxisType type)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache7setTypeEN15QAbstract3DAxis8AxisTypeE',
        type.value,
    )

  @overload(float)
  def setMin(self, min: float) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setMin(float min)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setMin

    Parameters
    ----------

    min : float
      Passed on as it is.
    """
    #  void AxisRenderCache::setMin(float min)
    self.uglySide.call('ritual_ZN15AxisRenderCache6setMinEf', min)

  @overload(float)
  def setMax(self, max: float) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setMax(float max)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setMax

    Parameters
    ----------

    max : float
      Passed on as it is.
    """
    #  void AxisRenderCache::setMax(float max)
    self.uglySide.call('ritual_ZN15AxisRenderCache6setMaxEf', max)

  @overload(int)
  def setSegmentCount(self, count: int) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setSegmentCount(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#setSegmentCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void AxisRenderCache::setSegmentCount(int count)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache15setSegmentCountEi', count,
    )

  @overload(int)
  def setSubSegmentCount(self, count: int) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setSubSegmentCount(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#setSubSegmentCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void AxisRenderCache::setSubSegmentCount(int count)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache18setSubSegmentCountEi', count,
    )

  @overload(str)
  def setLabelFormat(self, format: str) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setLabelFormat(const QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#setLabelFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void AxisRenderCache::setLabelFormat(const QString &format)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache14setLabelFormatERK7QString', format,
    )

  @overload(bool)
  def setReversed(self, enable: bool) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setReversed(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setReversed

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void AxisRenderCache::setReversed(bool enable)
    self.uglySide.call('ritual_ZN15AxisRenderCache11setReversedEb', enable)

  @overload(QValue3DAxisFormatter)
  @overload(NoneType)
  def setFormatter(self, formatter: Optional[QValue3DAxisFormatter]) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setFormatter(QValue3DAxisFormatter
    *formatter)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setFormatter

    Parameters
    ----------

    formatter : Optional[QValue3DAxisFormatter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AxisRenderCache::setFormatter(QValue3DAxisFormatter *formatter)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache12setFormatterEP21QValue3DAxisFormatter',
        self._addressOf(formatter),
    )

  @overload(QValue3DAxisFormatter)
  @overload(NoneType)
  def setCtrlFormatter(
      self,
      formatter: Optional[QValue3DAxisFormatter],
  ) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setCtrlFormatter(QValue3DAxisFormatter
    *formatter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#setCtrlFormatter

    Parameters
    ----------

    formatter : Optional[QValue3DAxisFormatter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AxisRenderCache::setCtrlFormatter(QValue3DAxisFormatter
    #      *formatter)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache16setCtrlFormatterEP21QValue3DAxisFormat'
        'ter',
        self._addressOf(formatter),
    )

  @overload(float)
  def setTranslate(self, translate: float) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setTranslate(float translate)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setTranslate

    Parameters
    ----------

    translate : float
      Passed on as it is.
    """
    #  void AxisRenderCache::setTranslate(float translate)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache12setTranslateEf', translate,
    )

  @overload(float)
  def setScale(self, scale: float) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setScale(float scale)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setScale

    Parameters
    ----------

    scale : float
      Passed on as it is.
    """
    #  void AxisRenderCache::setScale(float scale)
    self.uglySide.call('ritual_ZN15AxisRenderCache8setScaleEf', scale)

  @overload(float)
  def setLabelAutoRotation(self, angle: float) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setLabelAutoRotation(float angle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#setLabelAutoRotation

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void AxisRenderCache::setLabelAutoRotation(float angle)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache20setLabelAutoRotationEf', angle,
    )

  @overload(bool)
  def setTitleVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setTitleVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#setTitleVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void AxisRenderCache::setTitleVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN15AxisRenderCache15setTitleVisibleEb', visible,
    )

  @overload(bool)
  def setTitleFixed(self, fixed: bool) -> None:
    """
    Calls Qt's 'void AxisRenderCache::setTitleFixed(bool fixed)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#setTitleFixed

    Parameters
    ----------

    fixed : bool
      Passed on as it is.
    """
    #  void AxisRenderCache::setTitleFixed(bool fixed)
    self.uglySide.call('ritual_ZN15AxisRenderCache13setTitleFixedEb', fixed)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'AxisRenderCache::AxisRenderCache()': leans on
    'AxisRenderCache::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderCache.__init__' has no cute function yet. Qt's "
        "'AxisRenderCache::AxisRenderCache()': leans on "
        "'AxisRenderCache::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def titleItem(self) -> Optional[LabelItem]:
    """
    Calls Qt's 'LabelItem &AxisRenderCache::titleItem()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#titleItem

    Returns
    -------

    Optional[LabelItem]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  LabelItem &AxisRenderCache::titleItem()
    address = self.uglySide.call('ritual_ZN15AxisRenderCache9titleItemEv')
    from . import LabelItem
    return LabelItem._cuteAt(address)

  @overload(int)
  def gridLinePosition(self, index: int) -> float:
    """
    Calls Qt's 'float AxisRenderCache::gridLinePosition(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#gridLinePosition

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  float AxisRenderCache::gridLinePosition(int index)
    return self.uglySide.call(
        'ritual_ZN15AxisRenderCache16gridLinePositionEi', index,
    )

  def gridLineCount(self) -> int:
    """
    Calls Qt's 'int AxisRenderCache::gridLineCount()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#gridLineCount
    """
    #  int AxisRenderCache::gridLineCount()
    return self.uglySide.call('ritual_ZN15AxisRenderCache13gridLineCountEv')

  @overload(int)
  def labelPosition(self, index: int) -> float:
    """
    Calls Qt's 'float AxisRenderCache::labelPosition(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#labelPosition

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  float AxisRenderCache::labelPosition(int index)
    return self.uglySide.call(
        'ritual_ZN15AxisRenderCache13labelPositionEi', index,
    )

  def labelCount(self) -> int:
    """
    Calls Qt's 'int AxisRenderCache::labelCount()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#labelCount
    """
    #  int AxisRenderCache::labelCount()
    return self.uglySide.call('ritual_ZN15AxisRenderCache10labelCountEv')

  def updateAllPositions(self) -> None:
    """
    Calls Qt's 'void AxisRenderCache::updateAllPositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#updateAllPositions
    """
    #  void AxisRenderCache::updateAllPositions()
    self.uglySide.call('ritual_ZN15AxisRenderCache18updateAllPositionsEv')

  def markPositionsDirty(self) -> None:
    """
    Calls Qt's 'void AxisRenderCache::markPositionsDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrendercache.html#markPositionsDirty
    """
    #  void AxisRenderCache::markPositionsDirty()
    self.uglySide.call('ritual_ZN15AxisRenderCache18markPositionsDirtyEv')

  def translate(self) -> float:
    """
    Calls Qt's 'float AxisRenderCache::translate()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#translate
    """
    #  float AxisRenderCache::translate()
    return self.uglySide.call('ritual_ZN15AxisRenderCache9translateEv')

  def scale(self) -> float:
    """
    Calls Qt's 'float AxisRenderCache::scale()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#scale
    """
    #  float AxisRenderCache::scale()
    return self.uglySide.call('ritual_ZN15AxisRenderCache5scaleEv')

  @overload(float)
  def positionAt(self, value: float) -> float:
    """
    Calls Qt's 'float AxisRenderCache::positionAt(float value)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#positionAt

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  float AxisRenderCache::positionAt(float value)
    return self.uglySide.call(
        'ritual_ZN15AxisRenderCache10positionAtEf', value,
    )

  def clearLabels(self) -> None:
    """
    Calls Qt's 'void AxisRenderCache::clearLabels()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrendercache.html#clearLabels
    """
    #  void AxisRenderCache::clearLabels()
    self.uglySide.call('ritual_ZN15AxisRenderCache11clearLabelsEv')

  @staticmethod
  def labelItems(*__, **_) -> Never:
    """
    Qt's 'QList<LabelItem *> &AxisRenderCache::labelItems()': gives
    'QList<LabelItem *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'AxisRenderCache.labelItems' has no cute function yet. Qt's "
        "'QList<LabelItem *> &AxisRenderCache::labelItems()': gives "
        "'QList<LabelItem *>', which has no cute class yet.")

  @staticmethod
  def setDrawer(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderCache::setDrawer(Drawer *drawer)': leans on
    'Utils::printTextToImage(QFont const&, QString const&, QColor const&,
    QColor const&, bool, bool, int)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderCache.setDrawer' has no cute function yet. Qt's 'void "
        "AxisRenderCache::setDrawer(Drawer *drawer)': leans on "
        "'Utils::printTextToImage(QFont const&, QString const&, QColor "
        "const&, QColor const&, bool, bool, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderCache::setLabels(const QStringList &labels)': leans
    on 'Utils::printTextToImage(QFont const&, QString const&, QColor const&,
    QColor const&, bool, bool, int)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderCache.setLabels' has no cute function yet. Qt's 'void "
        "AxisRenderCache::setLabels(const QStringList &labels)': leans on "
        "'Utils::printTextToImage(QFont const&, QString const&, QColor "
        "const&, QColor const&, bool, bool, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setTitle(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderCache::setTitle(const QString &title)': leans on
    'Utils::printTextToImage(QFont const&, QString const&, QColor const&,
    QColor const&, bool, bool, int)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderCache.setTitle' has no cute function yet. Qt's 'void "
        "AxisRenderCache::setTitle(const QString &title)': leans on "
        "'Utils::printTextToImage(QFont const&, QString const&, QColor "
        "const&, QColor const&, bool, bool, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateTextures(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderCache::updateTextures()': leans on
    'Utils::printTextToImage(QFont const&, QString const&, QColor const&,
    QColor const&, bool, bool, int)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderCache.updateTextures' has no cute function yet. Qt's "
        "'void AxisRenderCache::updateTextures()': leans on "
        "'Utils::printTextToImage(QFont const&, QString const&, QColor "
        "const&, QColor const&, bool, bool, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
