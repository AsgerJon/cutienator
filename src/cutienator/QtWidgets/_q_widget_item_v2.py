"""
QWidgetItemV2 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qlayoutitem.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QWidgetItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWidgetItemV2(QWidgetItem):
  """
  The cute side of Qt's QWidgetItemV2: a plain Python object standing in
  front of one C++ QWidgetItemV2.

  It is built on the cute 'QWidgetItem', as Qt's QWidgetItemV2 is built on
  Qt's QWidgetItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWidgetItemV2 that has a ritual and that Python can
  call so far, 7 names in all: 'sizeHint', 'minimumSize', 'maximumSize',
  'heightForWidth', 'useSizeCache', 'updateCacheIfNecessary',
  'invalidateSizeCache'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QWidgetItemV2 that Python can read are
  attributes, 6 in all: 'q_cachedMinimumSize', 'q_cachedSizeHint',
  'q_cachedMaximumSize', 'q_firstCachedHfw', 'q_hfwCacheSize', 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWidgetItemV2::~QWidgetItemV2()': the destructor: Python never
    removes a C++ QWidgetItemV2.
  - Qt's 'writes the data member void * QWidgetItemV2::d': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QWidgetItemV2 is created at the first use, not by
    'QWidgetItemV2(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWidgetItemV2.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetItemV2'

  #  A C++ QWidgetItemV2 Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWidgetItemV2'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetItemV2, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  q_cachedMinimumSize = Field()
  q_cachedSizeHint = Field()
  q_cachedMaximumSize = Field()
  q_firstCachedHfw = Field()
  q_hfwCacheSize = Field()
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_cachedMinimumSize.GET
  def _getQ_cachedMinimumSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWidgetItemV2::q_cachedMinimumSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetItemV2. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize QWidgetItemV2::q_cachedMinimumSize
    address = self._callAs(
        'QWidgetItemV2', 'ritual_get_13QWidgetItemV219q_cachedMinimumSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @q_cachedSizeHint.GET
  def _getQ_cachedSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWidgetItemV2::q_cachedSizeHint' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWidgetItemV2. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QWidgetItemV2::q_cachedSizeHint
    address = self._callAs(
        'QWidgetItemV2', 'ritual_get_13QWidgetItemV216q_cachedSizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @q_cachedMaximumSize.GET
  def _getQ_cachedMaximumSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWidgetItemV2::q_cachedMaximumSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetItemV2. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize QWidgetItemV2::q_cachedMaximumSize
    address = self._callAs(
        'QWidgetItemV2', 'ritual_get_13QWidgetItemV219q_cachedMaximumSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @q_firstCachedHfw.GET
  def _getQ_firstCachedHfw(self) -> int:
    """
    Reads Qt's data member 'short QWidgetItemV2::q_firstCachedHfw'.
    """
    #  reads the data member short QWidgetItemV2::q_firstCachedHfw
    return self._callAs(
        'QWidgetItemV2', 'ritual_get_13QWidgetItemV216q_firstCachedHfw',
    )

  @q_hfwCacheSize.GET
  def _getQ_hfwCacheSize(self) -> int:
    """
    Reads Qt's data member 'short QWidgetItemV2::q_hfwCacheSize'.
    """
    #  reads the data member short QWidgetItemV2::q_hfwCacheSize
    return self._callAs(
        'QWidgetItemV2', 'ritual_get_13QWidgetItemV214q_hfwCacheSize',
    )

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QWidgetItemV2::d'.
    """
    #  reads the data member void * QWidgetItemV2::d
    return self._callAs('QWidgetItemV2', 'ritual_get_13QWidgetItemV21d')

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QWidgetItemV2::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetitemv2.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWidgetItemV2::sizeHint() const
    ritual = 'ritual_ZNK13QWidgetItemV28sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QWidgetItemV28sizeHintEv'
    address = self._callAs('QWidgetItemV2', ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QWidgetItemV2::minimumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetitemv2.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWidgetItemV2::minimumSize() const
    ritual = 'ritual_ZNK13QWidgetItemV211minimumSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QWidgetItemV211minimumSizeEv'
    address = self._callAs('QWidgetItemV2', ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def maximumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QWidgetItemV2::maximumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetitemv2.html#maximumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWidgetItemV2::maximumSize() const
    ritual = 'ritual_ZNK13QWidgetItemV211maximumSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QWidgetItemV211maximumSizeEv'
    address = self._callAs('QWidgetItemV2', ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(int)
  def heightForWidth(self, width: int) -> int:
    """
    Calls Qt's 'int QWidgetItemV2::heightForWidth(int width) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetitemv2.html#heightForWidth

    Parameters
    ----------

    width : int
      Passed on as it is.
    """
    #  int QWidgetItemV2::heightForWidth(int width) const
    ritual = 'ritual_ZNK13QWidgetItemV214heightForWidthEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QWidgetItemV214heightForWidthEi'
    return self._callAs('QWidgetItemV2', ritual, width)

  def useSizeCache(self) -> bool:
    """
    Calls Qt's 'bool QWidgetItemV2::useSizeCache() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetitemv2.html#useSizeCache
    """
    #  bool QWidgetItemV2::useSizeCache() const
    return self._callAs(
        'QWidgetItemV2', 'ritual_ZNK13QWidgetItemV212useSizeCacheEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_cachedMinimumSize.SET
  def _setQ_cachedMinimumSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWidgetItemV2::q_cachedMinimumSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('q_cachedMinimumSize', value, QSize)
    #  writes the data member QSize QWidgetItemV2::q_cachedMinimumSize
    self._callAs(
        'QWidgetItemV2', 'ritual_set_13QWidgetItemV219q_cachedMinimumSize',
        self._valueOf(value),
    )

  @q_cachedSizeHint.SET
  def _setQ_cachedSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWidgetItemV2::q_cachedSizeHint'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('q_cachedSizeHint', value, QSize)
    #  writes the data member QSize QWidgetItemV2::q_cachedSizeHint
    self._callAs(
        'QWidgetItemV2', 'ritual_set_13QWidgetItemV216q_cachedSizeHint',
        self._valueOf(value),
    )

  @q_cachedMaximumSize.SET
  def _setQ_cachedMaximumSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWidgetItemV2::q_cachedMaximumSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('q_cachedMaximumSize', value, QSize)
    #  writes the data member QSize QWidgetItemV2::q_cachedMaximumSize
    self._callAs(
        'QWidgetItemV2', 'ritual_set_13QWidgetItemV219q_cachedMaximumSize',
        self._valueOf(value),
    )

  @q_firstCachedHfw.SET
  def _setQ_firstCachedHfw(self, value: int) -> None:
    """
    Writes Qt's data member 'short QWidgetItemV2::q_firstCachedHfw'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('q_firstCachedHfw', value, int)
    #  writes the data member short QWidgetItemV2::q_firstCachedHfw
    self._callAs(
        'QWidgetItemV2', 'ritual_set_13QWidgetItemV216q_firstCachedHfw',
        value,
    )

  @q_hfwCacheSize.SET
  def _setQ_hfwCacheSize(self, value: int) -> None:
    """
    Writes Qt's data member 'short QWidgetItemV2::q_hfwCacheSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('q_hfwCacheSize', value, int)
    #  writes the data member short QWidgetItemV2::q_hfwCacheSize
    self._callAs(
        'QWidgetItemV2', 'ritual_set_13QWidgetItemV214q_hfwCacheSize', value,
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

  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, widget: Optional[QWidget]) -> None:
    """
    Notes what was given, for Qt's 'QWidgetItemV2::QWidgetItemV2(QWidget
    *widget)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetitemv2.html#QWidgetItemV2

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWidgetItemV2::QWidgetItemV2(QWidget *widget)
    self._noteCreation(QWidgetItemV2, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QWidgetItemV2C1EP7QWidget',
        self._addressOf(widget),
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

  def updateCacheIfNecessary(self) -> None:
    """
    Calls Qt's 'void QWidgetItemV2::updateCacheIfNecessary() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetitemv2.html#updateCacheIfNecessary
    """
    #  void QWidgetItemV2::updateCacheIfNecessary() const
    self._callAs(
        'QWidgetItemV2',
        'ritual_ZNK13QWidgetItemV222updateCacheIfNecessaryEv',
    )

  def invalidateSizeCache(self) -> None:
    """
    Calls Qt's 'void QWidgetItemV2::invalidateSizeCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetitemv2.html#invalidateSizeCache
    """
    #  void QWidgetItemV2::invalidateSizeCache()
    self._callAs(
        'QWidgetItemV2', 'ritual_ZN13QWidgetItemV219invalidateSizeCacheEv',
    )
