"""
BarSeriesRenderCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/barseriesrendercache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means BarSeriesRenderCache to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import SeriesRenderCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QBar3DSeries, TextureHelper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  TextureHelper = WAIT['TextureHelper']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BarSeriesRenderCache(SeriesRenderCache):
  """
  The cute side of Qt's BarSeriesRenderCache: a plain Python object standing
  in front of one C++ BarSeriesRenderCache.

  It is built on the cute 'SeriesRenderCache', as Qt's BarSeriesRenderCache
  is built on Qt's SeriesRenderCache, and has everything that class has.

  C++ hands a BarSeriesRenderCache around as a copy, so every C++
  BarSeriesRenderCache behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's BarSeriesRenderCache that has a ritual and that
  Python can call so far, 4 names in all: 'cleanup', 'series',
  'setVisualIndex', 'visualIndex'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's BarSeriesRenderCache that Python can read are attributes, 2 in all:
  'm_sliceArray', 'm_visualIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'BarSeriesRenderCache::~BarSeriesRenderCache()': the destructor:
    Python removes its C++ BarSeriesRenderCache by it, and has no other use
    for it.
  - Qt's 'BarRenderItemArray &BarSeriesRenderCache::renderArray()': gives
    'QList<QList<BarRenderItem>>', which has no cute class yet.
  - Qt's 'QList<BarRenderSliceItem> &BarSeriesRenderCache::sliceArray()':
    gives 'QList<BarRenderSliceItem>', which has no cute class yet.
  - Qt's 'reads the data member BarRenderItemArray
    BarSeriesRenderCache::m_renderArray': a list of a list of
    'BarRenderItem', whose class has no rituals of that list, so its cute
    class makes no kind of list of it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 leans on 'SeriesRenderCache.

  What to expect
  --------------

  - The C++ BarSeriesRenderCache is created at the first use, not by
    'BarSeriesRenderCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a BarSeriesRenderCache back gives a copy the ritual
    made for Python, in a new cute BarSeriesRenderCache.
  - Each name of Qt's BarSeriesRenderCache that has no cute function yet,
    '__init__', 'renderArray', 'sliceArray', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'BarSeriesRenderCache'

  #  A C++ BarSeriesRenderCache Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_BarSeriesRenderCache'

  #  Qt's '~BarSeriesRenderCache()'. Naming it makes this a value class:
  #  Python owns every C++ BarSeriesRenderCache behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20BarSeriesRenderCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BarSeriesRenderCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sliceArray = Field()
  m_visualIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sliceArray.GET
  def _getM_sliceArray(self) -> QList[BarRenderSliceItem]:
    """
    Reads Qt's data member 'QList<BarRenderSliceItem>
    BarSeriesRenderCache::m_sliceArray' in place: what it gives stands for
    the member itself, and a change made through it changes this
    BarSeriesRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QList<BarRenderSliceItem>
    #      BarSeriesRenderCache::m_sliceArray
    address = self.uglySide.call(
        'ritual_get_20BarSeriesRenderCache12m_sliceArray',
    )
    from . import BarRenderSliceItem
    return QList[BarRenderSliceItem]._cuteInside(address, self)

  @m_visualIndex.GET
  def _getM_visualIndex(self) -> int:
    """
    Reads Qt's data member 'int BarSeriesRenderCache::m_visualIndex'.
    """
    #  reads the data member int BarSeriesRenderCache::m_visualIndex
    return self.uglySide.call(
        'ritual_get_20BarSeriesRenderCache13m_visualIndex',
    )

  def series(self) -> Optional[QBar3DSeries]:
    """
    Calls Qt's 'QBar3DSeries *BarSeriesRenderCache::series() const'.

    Qt's own words: https://doc.qt.io/qt-6/barseriesrendercache.html#series

    Returns
    -------

    Optional[QBar3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBar3DSeries *BarSeriesRenderCache::series() const
    address = self.uglySide.call('ritual_ZNK20BarSeriesRenderCache6seriesEv')
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sliceArray.SET
  def _setM_sliceArray(self, value: QList[BarRenderSliceItem]) -> None:
    """
    Writes Qt's data member 'QList<BarRenderSliceItem>
    BarSeriesRenderCache::m_sliceArray'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import BarRenderSliceItem
    if isinstance(value, (list, tuple)):
      value = QList[BarRenderSliceItem](value)
    if not isinstance(value, QList[BarRenderSliceItem]):
      raise TypeException('m_sliceArray', value, QList[BarRenderSliceItem])
    #  writes the data member QList<BarRenderSliceItem>
    #      BarSeriesRenderCache::m_sliceArray
    self.uglySide.call(
        'ritual_set_20BarSeriesRenderCache12m_sliceArray',
        self._valueOf(value),
    )

  @m_visualIndex.SET
  def _setM_visualIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int BarSeriesRenderCache::m_visualIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_visualIndex', value, int)
    #  writes the data member int BarSeriesRenderCache::m_visualIndex
    self.uglySide.call(
        'ritual_set_20BarSeriesRenderCache13m_visualIndex', value,
    )

  @overload(int)
  def setVisualIndex(self, index: int) -> None:
    """
    Calls Qt's 'void BarSeriesRenderCache::setVisualIndex(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barseriesrendercache.html#setVisualIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void BarSeriesRenderCache::setVisualIndex(int index)
    self.uglySide.call(
        'ritual_ZN20BarSeriesRenderCache14setVisualIndexEi', index,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'BarSeriesRenderCache::BarSeriesRenderCache(QAbstract3DSeries
      *series, Abstract3DRenderer *renderer)': leans on
      'SeriesRenderCache::populate(bool)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'BarSeriesRenderCache::BarSeriesRenderCache(const
      BarSeriesRenderCache &other)': leans on
      'SeriesRenderCache::populate(bool)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'BarSeriesRenderCache.__init__' has no cute function yet. Qt's "
        "'BarSeriesRenderCache::BarSeriesRenderCache(QAbstract3DSeries "
        "*series, Abstract3DRenderer *renderer)': leans on "
        "'SeriesRenderCache::populate(bool)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'BarSeriesRenderCache::BarSeriesRenderCache(const "
        "BarSeriesRenderCache &other)': leans on "
        "'SeriesRenderCache::populate(bool)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(TextureHelper)
  @overload(NoneType)
  def cleanup(self, texHelper: Optional[TextureHelper]) -> None:
    """
    Calls Qt's 'void BarSeriesRenderCache::cleanup(TextureHelper
    *texHelper)'.

    Qt's own words: https://doc.qt.io/qt-6/barseriesrendercache.html#cleanup

    Parameters
    ----------

    texHelper : Optional[TextureHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BarSeriesRenderCache::cleanup(TextureHelper *texHelper)
    ritual = 'ritual_ZN20BarSeriesRenderCache7cleanupEP13TextureHelper'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20BarSeriesRenderCache7cleanupEP13TextureHelper'
    self.uglySide.call(ritual, self._addressOf(texHelper))

  def visualIndex(self) -> int:
    """
    Calls Qt's 'int BarSeriesRenderCache::visualIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/barseriesrendercache.html#visualIndex
    """
    #  int BarSeriesRenderCache::visualIndex()
    return self.uglySide.call(
        'ritual_ZN20BarSeriesRenderCache11visualIndexEv',
    )

  @staticmethod
  def renderArray(*__, **_) -> Never:
    """
    Qt's 'BarRenderItemArray &BarSeriesRenderCache::renderArray()': gives
    'QList<QList<BarRenderItem>>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'BarSeriesRenderCache.renderArray' has no cute function yet. Qt's "
        "'BarRenderItemArray &BarSeriesRenderCache::renderArray()': gives "
        "'QList<QList<BarRenderItem>>', which has no cute class yet.")

  @staticmethod
  def sliceArray(*__, **_) -> Never:
    """
    Qt's 'QList<BarRenderSliceItem> &BarSeriesRenderCache::sliceArray()':
    gives 'QList<BarRenderSliceItem>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'BarSeriesRenderCache.sliceArray' has no cute function yet. Qt's "
        "'QList<BarRenderSliceItem> &BarSeriesRenderCache::sliceArray()': "
        "gives 'QList<BarRenderSliceItem>', which has no cute class yet.")
