"""
ScatterObjectBufferHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/scatterobjectbufferhelper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ScatterObjectBufferHelper to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import AbstractObjectHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtGui import QVector2D, QVector3D
  from . import ScatterSeriesRenderCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector2D = WAIT['QVector2D']
  QVector3D = WAIT['QVector3D']
  ScatterSeriesRenderCache = WAIT['ScatterSeriesRenderCache']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScatterObjectBufferHelper(AbstractObjectHelper):
  """
  The cute side of Qt's ScatterObjectBufferHelper: a plain Python object
  standing in front of one C++ ScatterObjectBufferHelper.

  It is built on the cute 'AbstractObjectHelper', as Qt's
  ScatterObjectBufferHelper is built on Qt's AbstractObjectHelper, and has
  everything that class has.

  C++ hands a ScatterObjectBufferHelper around as a copy, so every C++
  ScatterObjectBufferHelper behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ScatterObjectBufferHelper that has a ritual and that
  Python can call so far, 4 names in all: 'updateUVs', 'setScaleY',
  'createRangeGradientUVs', 'createObjectGradientUVs'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  ScatterObjectBufferHelper that Python can read are attributes, 1 in all:
  'm_scaleY'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ScatterObjectBufferHelper::~ScatterObjectBufferHelper()': the
    destructor: Python removes its C++ ScatterObjectBufferHelper by it, and
    has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 leans on 'ScatterObjectBufferHelper.

  What to expect
  --------------

  - The C++ ScatterObjectBufferHelper is created at the first use, not by
    'ScatterObjectBufferHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ScatterObjectBufferHelper back gives a copy the
    ritual made for Python, in a new cute ScatterObjectBufferHelper.
  - Each name of Qt's ScatterObjectBufferHelper that has no cute function
    yet, 'fullLoad', 'update', holds a function that raises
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
  __qt_class__ = 'ScatterObjectBufferHelper'

  #  A C++ ScatterObjectBufferHelper Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ScatterObjectBufferHelper'

  #  Qt's '~ScatterObjectBufferHelper()'. Naming it makes this a value class:
  #  Python owns every C++ ScatterObjectBufferHelper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25ScatterObjectBufferHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScatterObjectBufferHelper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_scaleY = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scaleY.GET
  def _getM_scaleY(self) -> float:
    """
    Reads Qt's data member 'float ScatterObjectBufferHelper::m_scaleY'.
    """
    #  reads the data member float ScatterObjectBufferHelper::m_scaleY
    return self.uglySide.call(
        'ritual_get_25ScatterObjectBufferHelper8m_scaleY',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scaleY.SET
  def _setM_scaleY(self, value: float) -> None:
    """
    Writes Qt's data member 'float ScatterObjectBufferHelper::m_scaleY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleY', value, int, float)
    #  writes the data member float ScatterObjectBufferHelper::m_scaleY
    self.uglySide.call(
        'ritual_set_25ScatterObjectBufferHelper8m_scaleY', value,
    )

  @overload(float)
  def setScaleY(self, scale: float) -> None:
    """
    Calls Qt's 'void ScatterObjectBufferHelper::setScaleY(float scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterobjectbufferhelper.html#setScaleY

    Parameters
    ----------

    scale : float
      Passed on as it is.
    """
    #  void ScatterObjectBufferHelper::setScaleY(float scale)
    self.uglySide.call(
        'ritual_ZN25ScatterObjectBufferHelper9setScaleYEf', scale,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScatterObjectBufferHelper:
    """
    Gives a new ScatterObjectBufferHelper made by Qt's copy constructor: a
    C++ ScatterObjectBufferHelper of its own, which Python owns, holding what
    this one holds.
    """
    return ScatterObjectBufferHelper(self)

  def __deepcopy__(self, memo: dict) -> ScatterObjectBufferHelper:
    """As '__copy__': C++ copies a ScatterObjectBufferHelper whole."""
    return ScatterObjectBufferHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ScatterObjectBufferHelper::ScatterObjectBufferHelper()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterobjectbufferhelper.html
    """
    #  ScatterObjectBufferHelper::ScatterObjectBufferHelper()
    self._noteCreation(ScatterObjectBufferHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN25ScatterObjectBufferHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ScatterObjectBufferHelper) -> None:
    """
    Notes what was given, for Qt's
    'ScatterObjectBufferHelper::ScatterObjectBufferHelper(const
    ScatterObjectBufferHelper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterobjectbufferhelper.html

    Parameters
    ----------

    other : ScatterObjectBufferHelper
      Passed on as a value: Qt reads the C++ ScatterObjectBufferHelper, which
      stays Python's own.
    """
    #  ScatterObjectBufferHelper::ScatterObjectBufferHelper(const
    #      ScatterObjectBufferHelper &other)
    self._noteCreation(ScatterObjectBufferHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN25ScatterObjectBufferHelperC1ERKS_',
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

  @overload(ScatterSeriesRenderCache)
  @overload(NoneType)
  def updateUVs(self, cache: Optional[ScatterSeriesRenderCache]) -> None:
    """
    Calls Qt's 'void
    ScatterObjectBufferHelper::updateUVs(ScatterSeriesRenderCache *cache)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterobjectbufferhelper.html#updateUVs

    Parameters
    ----------

    cache : Optional[ScatterSeriesRenderCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ScatterObjectBufferHelper::updateUVs(ScatterSeriesRenderCache
    #      *cache)
    self.uglySide.call(
        'ritual_ZN25ScatterObjectBufferHelper9updateUVsEP24ScatterSeriesRen'
        'derCache',
        self._addressOf(cache),
    )

  @overload(ScatterSeriesRenderCache, QList[QVector2D])
  @overload(NoneType, QList[QVector2D])
  def createRangeGradientUVs(
      self,
      cache: Optional[ScatterSeriesRenderCache],
      buffered_uvs: QList[QVector2D],
  ) -> Tuple[int, QList[QVector2D]]:
    """
    Calls Qt's 'uint ScatterObjectBufferHelper::createRangeGradientUVs(
    ScatterSeriesRenderCache *cache, QList<QVector2D> &buffered_uvs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterobjectbufferhelper.html

    Parameters
    ----------

    cache : Optional[ScatterSeriesRenderCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    buffered_uvs : QList[QVector2D]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    Tuple[int, QList[QVector2D]]
      What Qt gave back. Then what Qt left in 'buffered_uvs'.
    """
    #  uint ScatterObjectBufferHelper::createRangeGradientUVs(
    #      ScatterSeriesRenderCache *cache, QList<QVector2D> &buffered_uvs)
    given = self.uglySide.call(
        'ritual_ZN25ScatterObjectBufferHelper22createRangeGradientUVsEP24Sc'
        'atterSeriesRenderCacheR5QListI9QVector2DE',
        self._addressOf(cache), self._valueOf(buffered_uvs),
    )
    return given, buffered_uvs

  @overload(ScatterSeriesRenderCache, QList[QVector2D], QList[QVector3D])
  @overload(NoneType, QList[QVector2D], QList[QVector3D])
  def createObjectGradientUVs(
      self,
      cache: Optional[ScatterSeriesRenderCache],
      buffered_uvs: QList[QVector2D],
      indexed_vertices: QList[QVector3D],
  ) -> Tuple[int, QList[QVector2D]]:
    """
    Calls Qt's 'uint ScatterObjectBufferHelper::createObjectGradientUVs(
    ScatterSeriesRenderCache *cache, QList<QVector2D> &buffered_uvs, const
    QList<QVector3D> &indexed_vertices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterobjectbufferhelper.html

    Parameters
    ----------

    cache : Optional[ScatterSeriesRenderCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    buffered_uvs : QList[QVector2D]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    indexed_vertices : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Tuple[int, QList[QVector2D]]
      What Qt gave back. Then what Qt left in 'buffered_uvs'.
    """
    #  uint ScatterObjectBufferHelper::createObjectGradientUVs(
    #      ScatterSeriesRenderCache *cache, QList<QVector2D> &buffered_uvs,
    #      const QList<QVector3D> &indexed_vertices)
    given = self.uglySide.call(
        'ritual_ZN25ScatterObjectBufferHelper23createObjectGradientUVsEP24S'
        'catterSeriesRenderCacheR5QListI9QVector2DERKS2_I9QVector3DE',
        self._addressOf(cache), self._valueOf(buffered_uvs),
        self._valueOf(indexed_vertices),
    )
    return given, buffered_uvs

  @staticmethod
  def fullLoad(*__, **_) -> Never:
    """
    Qt's 'void ScatterObjectBufferHelper::fullLoad(ScatterSeriesRenderCache
    *cache, qreal dotScale)': leans on
    'ScatterObjectBufferHelper::itemScaler', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ScatterObjectBufferHelper.fullLoad' has no cute function yet. "
        "Qt's 'void "
        "ScatterObjectBufferHelper::fullLoad(ScatterSeriesRenderCache "
        "*cache, qreal dotScale)': leans on "
        "'ScatterObjectBufferHelper::itemScaler', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def update(*__, **_) -> Never:
    """
    Qt's 'void ScatterObjectBufferHelper::update(ScatterSeriesRenderCache
    *cache, qreal dotScale)': leans on
    'ScatterObjectBufferHelper::itemScaler', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ScatterObjectBufferHelper.update' has no cute function yet. Qt's "
        "'void ScatterObjectBufferHelper::update(ScatterSeriesRenderCache "
        "*cache, qreal dotScale)': leans on "
        "'ScatterObjectBufferHelper::itemScaler', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
