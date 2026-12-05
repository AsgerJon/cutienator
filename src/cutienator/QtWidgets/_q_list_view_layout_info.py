"""
QListViewLayoutInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QListViewLayoutInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QListView


class QListViewLayoutInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QListViewLayoutInfo: a plain Python object standing
  in front of one C++ QListViewLayoutInfo.

  C++ hands a QListViewLayoutInfo around as a copy, so every C++
  QListViewLayoutInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QListViewLayoutInfo yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QListViewLayoutInfo that
  Python can read are attributes, 8 in all: 'bounds', 'grid', 'spacing',
  'first', 'last', 'wrap', 'flow', 'max'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QListViewLayoutInfo::~QListViewLayoutInfo()': the destructor:
    Python removes its C++ QListViewLayoutInfo by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QListViewLayoutInfo is created at the first use, not by
    'QListViewLayoutInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QListViewLayoutInfo back gives a copy the ritual made
    for Python, in a new cute QListViewLayoutInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QListViewLayoutInfo'

  #  Qt's '~QListViewLayoutInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QListViewLayoutInfo behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QListViewLayoutInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QListViewLayoutInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  bounds = Field()
  grid = Field()
  spacing = Field()
  first = Field()
  last = Field()
  wrap = Field()
  flow = Field()
  max = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bounds.GET
  def _getBounds(self) -> QRect:
    """
    Reads Qt's data member 'QRect QListViewLayoutInfo::bounds' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QListViewLayoutInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QListViewLayoutInfo::bounds
    address = self.uglySide.call('ritual_get_19QListViewLayoutInfo6bounds')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @grid.GET
  def _getGrid(self) -> QSize:
    """
    Reads Qt's data member 'QSize QListViewLayoutInfo::grid' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QListViewLayoutInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QListViewLayoutInfo::grid
    address = self.uglySide.call('ritual_get_19QListViewLayoutInfo4grid')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @spacing.GET
  def _getSpacing(self) -> int:
    """
    Reads Qt's data member 'int QListViewLayoutInfo::spacing'.
    """
    #  reads the data member int QListViewLayoutInfo::spacing
    return self.uglySide.call('ritual_get_19QListViewLayoutInfo7spacing')

  @first.GET
  def _getFirst(self) -> int:
    """
    Reads Qt's data member 'int QListViewLayoutInfo::first'.
    """
    #  reads the data member int QListViewLayoutInfo::first
    return self.uglySide.call('ritual_get_19QListViewLayoutInfo5first')

  @last.GET
  def _getLast(self) -> int:
    """
    Reads Qt's data member 'int QListViewLayoutInfo::last'.
    """
    #  reads the data member int QListViewLayoutInfo::last
    return self.uglySide.call('ritual_get_19QListViewLayoutInfo4last')

  @wrap.GET
  def _getWrap(self) -> bool:
    """
    Reads Qt's data member 'bool QListViewLayoutInfo::wrap'.
    """
    #  reads the data member bool QListViewLayoutInfo::wrap
    return self.uglySide.call('ritual_get_19QListViewLayoutInfo4wrap')

  @flow.GET
  def _getFlow(self) -> QListView.Flow:
    """
    Reads Qt's data member 'QListView::Flow QListViewLayoutInfo::flow'.
    """
    #  reads the data member QListView::Flow QListViewLayoutInfo::flow
    return QListView.Flow(self.uglySide.call(
        'ritual_get_19QListViewLayoutInfo4flow',
    ))

  @max.GET
  def _getMax(self) -> int:
    """
    Reads Qt's data member 'int QListViewLayoutInfo::max'.
    """
    #  reads the data member int QListViewLayoutInfo::max
    return self.uglySide.call('ritual_get_19QListViewLayoutInfo3max')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bounds.SET
  def _setBounds(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QListViewLayoutInfo::bounds'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('bounds', value, QRect)
    #  writes the data member QRect QListViewLayoutInfo::bounds
    self.uglySide.call(
        'ritual_set_19QListViewLayoutInfo6bounds', self._valueOf(value),
    )

  @grid.SET
  def _setGrid(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QListViewLayoutInfo::grid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('grid', value, QSize)
    #  writes the data member QSize QListViewLayoutInfo::grid
    self.uglySide.call(
        'ritual_set_19QListViewLayoutInfo4grid', self._valueOf(value),
    )

  @spacing.SET
  def _setSpacing(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewLayoutInfo::spacing'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('spacing', value, int)
    #  writes the data member int QListViewLayoutInfo::spacing
    self.uglySide.call('ritual_set_19QListViewLayoutInfo7spacing', value)

  @first.SET
  def _setFirst(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewLayoutInfo::first'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('first', value, int)
    #  writes the data member int QListViewLayoutInfo::first
    self.uglySide.call('ritual_set_19QListViewLayoutInfo5first', value)

  @last.SET
  def _setLast(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewLayoutInfo::last'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('last', value, int)
    #  writes the data member int QListViewLayoutInfo::last
    self.uglySide.call('ritual_set_19QListViewLayoutInfo4last', value)

  @wrap.SET
  def _setWrap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QListViewLayoutInfo::wrap'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wrap', value, bool)
    #  writes the data member bool QListViewLayoutInfo::wrap
    self.uglySide.call('ritual_set_19QListViewLayoutInfo4wrap', value)

  @flow.SET
  def _setFlow(self, value: QListView.Flow) -> None:
    """
    Writes Qt's data member 'QListView::Flow QListViewLayoutInfo::flow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QListView.Flow):
      raise TypeException('flow', value, QListView.Flow)
    #  writes the data member QListView::Flow QListViewLayoutInfo::flow
    self.uglySide.call('ritual_set_19QListViewLayoutInfo4flow', value.value)

  @max.SET
  def _setMax(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewLayoutInfo::max'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('max', value, int)
    #  writes the data member int QListViewLayoutInfo::max
    self.uglySide.call('ritual_set_19QListViewLayoutInfo3max', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QListViewLayoutInfo:
    """
    Gives a new QListViewLayoutInfo made by Qt's copy constructor: a C++
    QListViewLayoutInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QListViewLayoutInfo(self)

  def __deepcopy__(self, memo: dict) -> QListViewLayoutInfo:
    """As '__copy__': C++ copies a QListViewLayoutInfo whole."""
    return QListViewLayoutInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QListViewLayoutInfo::QListViewLayoutInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewlayoutinfo.html#QListViewLayoutInfo
    """
    #  QListViewLayoutInfo::QListViewLayoutInfo()
    self._noteCreation(QListViewLayoutInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QListViewLayoutInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QListViewLayoutInfo) -> None:
    """
    Notes what was given, for Qt's
    'QListViewLayoutInfo::QListViewLayoutInfo(const QListViewLayoutInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewlayoutinfo.html#QListViewLayoutInfo

    Parameters
    ----------

    other : QListViewLayoutInfo
      Passed on as a value: Qt reads the C++ QListViewLayoutInfo, which stays
      Python's own.
    """
    #  QListViewLayoutInfo::QListViewLayoutInfo(const QListViewLayoutInfo
    #      &other)
    self._noteCreation(QListViewLayoutInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QListViewLayoutInfoC1ERKS_',
        self._valueOf(other),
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
