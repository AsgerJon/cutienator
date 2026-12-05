"""
ScatterPointBufferHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/scatterpointbufferhelper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ScatterPointBufferHelper to be private: it declares the class in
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
  from typing import Never, Optional

  from ..QtGui import QVector2D
  from . import ScatterSeriesRenderCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector2D = WAIT['QVector2D']
  ScatterSeriesRenderCache = WAIT['ScatterSeriesRenderCache']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScatterPointBufferHelper(AbstractObjectHelper):
  """
  The cute side of Qt's ScatterPointBufferHelper: a plain Python object
  standing in front of one C++ ScatterPointBufferHelper.

  It is built on the cute 'AbstractObjectHelper', as Qt's
  ScatterPointBufferHelper is built on Qt's AbstractObjectHelper, and has
  everything that class has.

  C++ hands a ScatterPointBufferHelper around as a copy, so every C++
  ScatterPointBufferHelper behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ScatterPointBufferHelper that has a ritual and that
  Python can call so far, 5 names in all: 'pointBuf', 'popPoint',
  'setScaleY', 'updateUVs', 'createRangeGradientUVs'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  ScatterPointBufferHelper that Python can read are attributes, 4 in all:
  'm_pointbuffer', 'm_bufferedPoints', 'm_oldRemoveIndex', 'm_scaleY'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ScatterPointBufferHelper::~ScatterPointBufferHelper()': the
    destructor: Python removes its C++ ScatterPointBufferHelper by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 11 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ ScatterPointBufferHelper is created at the first use, not by
    'ScatterPointBufferHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ScatterPointBufferHelper back gives a copy the ritual
    made for Python, in a new cute ScatterPointBufferHelper.
  - Each name of Qt's ScatterPointBufferHelper that has no cute function yet,
    'load', 'pushPoint', 'update', holds a function that raises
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
  __qt_class__ = 'ScatterPointBufferHelper'

  #  A C++ ScatterPointBufferHelper Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ScatterPointBufferHelper'

  #  Qt's '~ScatterPointBufferHelper()'. Naming it makes this a value class:
  #  Python owns every C++ ScatterPointBufferHelper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24ScatterPointBufferHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScatterPointBufferHelper, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pointbuffer = Field()
  m_bufferedPoints = Field()
  m_oldRemoveIndex = Field()
  m_scaleY = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pointbuffer.GET
  def _getM_pointbuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint ScatterPointBufferHelper::m_pointbuffer'.
    """
    #  reads the data member GLuint ScatterPointBufferHelper::m_pointbuffer
    return self.uglySide.call(
        'ritual_get_24ScatterPointBufferHelper13m_pointbuffer',
    )

  @m_bufferedPoints.GET
  def _getM_bufferedPoints(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QList<QVector3D>
    ScatterPointBufferHelper::m_bufferedPoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    ScatterPointBufferHelper. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QVector3D>
    #      ScatterPointBufferHelper::m_bufferedPoints
    address = self.uglySide.call(
        'ritual_get_24ScatterPointBufferHelper16m_bufferedPoints',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_oldRemoveIndex.GET
  def _getM_oldRemoveIndex(self) -> int:
    """
    Reads Qt's data member 'int ScatterPointBufferHelper::m_oldRemoveIndex'.
    """
    #  reads the data member int ScatterPointBufferHelper::m_oldRemoveIndex
    return self.uglySide.call(
        'ritual_get_24ScatterPointBufferHelper16m_oldRemoveIndex',
    )

  @m_scaleY.GET
  def _getM_scaleY(self) -> float:
    """
    Reads Qt's data member 'float ScatterPointBufferHelper::m_scaleY'.
    """
    #  reads the data member float ScatterPointBufferHelper::m_scaleY
    return self.uglySide.call(
        'ritual_get_24ScatterPointBufferHelper8m_scaleY',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pointbuffer.SET
  def _setM_pointbuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint ScatterPointBufferHelper::m_pointbuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pointbuffer', value, int)
    #  writes the data member GLuint ScatterPointBufferHelper::m_pointbuffer
    self.uglySide.call(
        'ritual_set_24ScatterPointBufferHelper13m_pointbuffer', value,
    )

  @m_bufferedPoints.SET
  def _setM_bufferedPoints(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QList<QVector3D>
    ScatterPointBufferHelper::m_bufferedPoints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_bufferedPoints', value, QList[QVector3D])
    #  writes the data member QList<QVector3D>
    #      ScatterPointBufferHelper::m_bufferedPoints
    self.uglySide.call(
        'ritual_set_24ScatterPointBufferHelper16m_bufferedPoints',
        self._valueOf(value),
    )

  @m_oldRemoveIndex.SET
  def _setM_oldRemoveIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int ScatterPointBufferHelper::m_oldRemoveIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_oldRemoveIndex', value, int)
    #  writes the data member int ScatterPointBufferHelper::m_oldRemoveIndex
    self.uglySide.call(
        'ritual_set_24ScatterPointBufferHelper16m_oldRemoveIndex', value,
    )

  @m_scaleY.SET
  def _setM_scaleY(self, value: float) -> None:
    """
    Writes Qt's data member 'float ScatterPointBufferHelper::m_scaleY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleY', value, int, float)
    #  writes the data member float ScatterPointBufferHelper::m_scaleY
    self.uglySide.call(
        'ritual_set_24ScatterPointBufferHelper8m_scaleY', value,
    )

  @overload(float)
  def setScaleY(self, scale: float) -> None:
    """
    Calls Qt's 'void ScatterPointBufferHelper::setScaleY(float scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterpointbufferhelper.html#setScaleY

    Parameters
    ----------

    scale : float
      Passed on as it is.
    """
    #  void ScatterPointBufferHelper::setScaleY(float scale)
    self.uglySide.call(
        'ritual_ZN24ScatterPointBufferHelper9setScaleYEf', scale,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScatterPointBufferHelper:
    """
    Gives a new ScatterPointBufferHelper made by Qt's copy constructor: a C++
    ScatterPointBufferHelper of its own, which Python owns, holding what this
    one holds.
    """
    return ScatterPointBufferHelper(self)

  def __deepcopy__(self, memo: dict) -> ScatterPointBufferHelper:
    """As '__copy__': C++ copies a ScatterPointBufferHelper whole."""
    return ScatterPointBufferHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ScatterPointBufferHelper::ScatterPointBufferHelper()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterpointbufferhelper.html
    """
    #  ScatterPointBufferHelper::ScatterPointBufferHelper()
    self._noteCreation(ScatterPointBufferHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN24ScatterPointBufferHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ScatterPointBufferHelper) -> None:
    """
    Notes what was given, for Qt's
    'ScatterPointBufferHelper::ScatterPointBufferHelper(const
    ScatterPointBufferHelper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterpointbufferhelper.html

    Parameters
    ----------

    other : ScatterPointBufferHelper
      Passed on as a value: Qt reads the C++ ScatterPointBufferHelper, which
      stays Python's own.
    """
    #  ScatterPointBufferHelper::ScatterPointBufferHelper(const
    #      ScatterPointBufferHelper &other)
    self._noteCreation(ScatterPointBufferHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN24ScatterPointBufferHelperC1ERKS_',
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

  def pointBuf(self) -> int:
    """
    Calls Qt's 'GLuint ScatterPointBufferHelper::pointBuf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterpointbufferhelper.html#pointBuf
    """
    #  GLuint ScatterPointBufferHelper::pointBuf()
    return self.uglySide.call(
        'ritual_ZN24ScatterPointBufferHelper8pointBufEv',
    )

  def popPoint(self) -> None:
    """
    Calls Qt's 'void ScatterPointBufferHelper::popPoint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterpointbufferhelper.html#popPoint
    """
    #  void ScatterPointBufferHelper::popPoint()
    self.uglySide.call('ritual_ZN24ScatterPointBufferHelper8popPointEv')

  @overload(ScatterSeriesRenderCache)
  @overload(NoneType)
  def updateUVs(self, cache: Optional[ScatterSeriesRenderCache]) -> None:
    """
    Calls Qt's 'void
    ScatterPointBufferHelper::updateUVs(ScatterSeriesRenderCache *cache)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterpointbufferhelper.html#updateUVs

    Parameters
    ----------

    cache : Optional[ScatterSeriesRenderCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ScatterPointBufferHelper::updateUVs(ScatterSeriesRenderCache
    #      *cache)
    self.uglySide.call(
        'ritual_ZN24ScatterPointBufferHelper9updateUVsEP24ScatterSeriesRend'
        'erCache',
        self._addressOf(cache),
    )

  @overload(ScatterSeriesRenderCache, QList[QVector2D])
  @overload(NoneType, QList[QVector2D])
  def createRangeGradientUVs(
      self,
      cache: Optional[ScatterSeriesRenderCache],
      buffered_uvs: QList[QVector2D],
  ) -> QList[QVector2D]:
    """
    Calls Qt's 'void
    ScatterPointBufferHelper::createRangeGradientUVs(ScatterSeriesRenderCache
    *cache, QList<QVector2D> &buffered_uvs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterpointbufferhelper.html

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

    QList[QVector2D]
      What Qt left in 'buffered_uvs', in that order.
    """
    #  void ScatterPointBufferHelper::createRangeGradientUVs(
    #      ScatterSeriesRenderCache *cache, QList<QVector2D> &buffered_uvs)
    self.uglySide.call(
        'ritual_ZN24ScatterPointBufferHelper22createRangeGradientUVsEP24Sca'
        'tterSeriesRenderCacheR5QListI9QVector2DE',
        self._addressOf(cache), self._valueOf(buffered_uvs),
    )
    return buffered_uvs

  @staticmethod
  def load(*__, **_) -> Never:
    """
    Qt's 'void ScatterPointBufferHelper::load(ScatterSeriesRenderCache
    *cache)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'hiddenPos'.
    """
    raise NotImplementedError(
        "'ScatterPointBufferHelper.load' has no cute function yet. Qt's "
        "'void ScatterPointBufferHelper::load(ScatterSeriesRenderCache "
        "*cache)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'hiddenPos'.")

  @staticmethod
  def pushPoint(*__, **_) -> Never:
    """
    Qt's 'void ScatterPointBufferHelper::pushPoint(uint pointIndex)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'hiddenPos'.
    """
    raise NotImplementedError(
        "'ScatterPointBufferHelper.pushPoint' has no cute function yet. "
        "Qt's 'void ScatterPointBufferHelper::pushPoint(uint pointIndex)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'hiddenPos'.")

  @staticmethod
  def update(*__, **_) -> Never:
    """
    Qt's 'void ScatterPointBufferHelper::update(ScatterSeriesRenderCache
    *cache)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'hiddenPos'.
    """
    raise NotImplementedError(
        "'ScatterPointBufferHelper.update' has no cute function yet. Qt's "
        "'void ScatterPointBufferHelper::update(ScatterSeriesRenderCache "
        "*cache)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'hiddenPos'.")
