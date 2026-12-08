"""
QOpenGL2GradientCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglgradientcache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGL2GradientCache to be private: it declares the class in a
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
from ..QtGui import QGradient, QOpenGLSharedResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QOpenGLContext, QRgba64
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QRgba64 = WAIT['QRgba64']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGL2GradientCache(QOpenGLSharedResource):
  """
  The cute side of Qt's QOpenGL2GradientCache: a plain Python object standing
  in front of one C++ QOpenGL2GradientCache.

  It is built on the cute 'QOpenGLSharedResource', as Qt's
  QOpenGL2GradientCache is built on Qt's QOpenGLSharedResource, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGL2GradientCache that has a ritual and that
  Python can call so far, 8 names in all: 'getBuffer', 'paletteSize',
  'invalidateResource', 'freeResource', 'maxCacheSize',
  'generateGradientColorTable', 'addCacheElement', 'cleanCache'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGL2GradientCache::~QOpenGL2GradientCache()': the destructor:
    Python never removes a C++ QOpenGL2GradientCache.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QOpenGL2GradientCache is created at the first use, not by
    'QOpenGL2GradientCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGL2GradientCache.
  - Each name of Qt's QOpenGL2GradientCache that has no cute function yet,
    'cacheForContext', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGL2GradientCache, each a class in here
  #  as in C++.

  class CacheInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGL2GradientCache::CacheInfo: a plain Python
    object standing in front of one C++ QOpenGL2GradientCache::CacheInfo.

    C++ hands a QOpenGL2GradientCache::CacheInfo around as a copy, so every
    C++ QOpenGL2GradientCache::CacheInfo behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QOpenGL2GradientCache::CacheInfo yet. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QOpenGL2GradientCache::CacheInfo that Python can read are attributes, 3
    in all: 'texId', 'opacity', 'interpolationMode'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGL2GradientCache::CacheInfo::CacheInfo(QGradientStops s,
      qreal op, QGradient::InterpolationMode mode)': takes a type Python has
      no way to hand over yet.
    - Qt's 'QOpenGL2GradientCache::CacheInfo::~CacheInfo()': the destructor:
      Python removes its C++ QOpenGL2GradientCache::CacheInfo by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QOpenGL2GradientCache::CacheInfo is created at the first use,
      not by 'QOpenGL2GradientCache::CacheInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGL2GradientCache::CacheInfo back gives a copy
      the ritual made for Python, in a new cute
      QOpenGL2GradientCache::CacheInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGL2GradientCache::CacheInfo'

    #  Qt's '~QOpenGL2GradientCache::CacheInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QOpenGL2GradientCache::CacheInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QOpenGL2GradientCache9CacheInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGL2GradientCache::CacheInfo, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    texId = Field()
    opacity = Field()
    interpolationMode = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texId.GET
    def _getTexId(self) -> int:
      """
      Reads Qt's data member 'GLuint
      QOpenGL2GradientCache::CacheInfo::texId'.
      """
      #  reads the data member GLuint QOpenGL2GradientCache::CacheInfo::texId
      return self.uglySide.call(
          'ritual_get_21QOpenGL2GradientCache9CacheInfo5texId',
      )

    @opacity.GET
    def _getOpacity(self) -> float:
      """
      Reads Qt's data member 'qreal
      QOpenGL2GradientCache::CacheInfo::opacity'.
      """
      #  reads the data member qreal
      #      QOpenGL2GradientCache::CacheInfo::opacity
      return self.uglySide.call(
          'ritual_get_21QOpenGL2GradientCache9CacheInfo7opacity',
      )

    @interpolationMode.GET
    def _getInterpolationMode(self) -> QGradient.InterpolationMode:
      """
      Reads Qt's data member 'QGradient::InterpolationMode
      QOpenGL2GradientCache::CacheInfo::interpolationMode'.
      """
      #  reads the data member QGradient::InterpolationMode
      #      QOpenGL2GradientCache::CacheInfo::interpolationMode
      return QGradient.InterpolationMode(self.uglySide.call(
          'ritual_get_21QOpenGL2GradientCache9CacheInfo17interpolationMode',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texId.SET
    def _setTexId(self, value: int) -> None:
      """
      Writes Qt's data member 'GLuint
      QOpenGL2GradientCache::CacheInfo::texId'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('texId', value, int)
      #  writes the data member GLuint
      #      QOpenGL2GradientCache::CacheInfo::texId
      self.uglySide.call(
          'ritual_set_21QOpenGL2GradientCache9CacheInfo5texId', value,
      )

    @opacity.SET
    def _setOpacity(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QOpenGL2GradientCache::CacheInfo::opacity'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('opacity', value, int, float)
      #  writes the data member qreal
      #      QOpenGL2GradientCache::CacheInfo::opacity
      self.uglySide.call(
          'ritual_set_21QOpenGL2GradientCache9CacheInfo7opacity', value,
      )

    @interpolationMode.SET
    def _setInterpolationMode(
        self,
        value: QGradient.InterpolationMode,
    ) -> None:
      """
      Writes Qt's data member 'QGradient::InterpolationMode
      QOpenGL2GradientCache::CacheInfo::interpolationMode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QGradient.InterpolationMode):
        raise TypeException(
            'interpolationMode', value, QGradient.InterpolationMode)
      #  writes the data member QGradient::InterpolationMode
      #      QOpenGL2GradientCache::CacheInfo::interpolationMode
      self.uglySide.call(
          'ritual_set_21QOpenGL2GradientCache9CacheInfo17interpolationMode',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CacheInfo:
      """
      Gives a new QOpenGL2GradientCache::CacheInfo made by Qt's copy
      constructor: a C++ QOpenGL2GradientCache::CacheInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGL2GradientCache.CacheInfo(self)

    def __deepcopy__(self, memo: dict) -> CacheInfo:
      """As '__copy__': C++ copies a QOpenGL2GradientCache::CacheInfo whole."""
      return QOpenGL2GradientCache.CacheInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QOpenGL2GradientCache.CacheInfo) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGL2GradientCache::CacheInfo::CacheInfo(const
      QOpenGL2GradientCache::CacheInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopengl2gradientcache-cacheinfo.html#CacheInfo

      Parameters
      ----------

      other : QOpenGL2GradientCache.CacheInfo
        Passed on as a value: Qt reads the C++
        QOpenGL2GradientCache::CacheInfo, which stays Python's own.
      """
      #  QOpenGL2GradientCache::CacheInfo::CacheInfo(const
      #      QOpenGL2GradientCache::CacheInfo &other)
      self._noteCreation(
          QOpenGL2GradientCache.CacheInfo, lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN21QOpenGL2GradientCache9CacheInfoC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGL2GradientCache'

  #  What C++ makes a QOpenGL2GradientCache of, unasked, where a
  #  QOpenGL2GradientCache is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QOpenGL2GradientCache is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QOpenGLContext',)

  #  A C++ QOpenGL2GradientCache Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGL2GradientCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def paletteSize(self) -> int:
    """
    Calls Qt's 'int QOpenGL2GradientCache::paletteSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#paletteSize
    """
    #  int QOpenGL2GradientCache::paletteSize() const
    return self.uglySide.call(
        'ritual_ZNK21QOpenGL2GradientCache11paletteSizeEv',
    )

  def maxCacheSize(self) -> int:
    """
    Calls Qt's 'int QOpenGL2GradientCache::maxCacheSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#maxCacheSize
    """
    #  int QOpenGL2GradientCache::maxCacheSize() const
    return self.uglySide.call(
        'ritual_ZNK21QOpenGL2GradientCache12maxCacheSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGL2GradientCache::QOpenGL2GradientCache(QOpenGLContext *a0)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#QOpenGL2GradientCache

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGL2GradientCache::QOpenGL2GradientCache(QOpenGLContext *a0)
    self._noteCreation(QOpenGL2GradientCache, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN21QOpenGL2GradientCacheC1EP14QOpenGLContext',
        self._addressOf(ctx),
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

  @overload(QGradient, float)
  def getBuffer(self, gradient: QGradient, opacity: float) -> int:
    """
    Calls Qt's 'GLuint QOpenGL2GradientCache::getBuffer(const QGradient
    &gradient, qreal opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#getBuffer

    Parameters
    ----------

    gradient : QGradient
      Passed on as a value: Qt reads the C++ QGradient, which stays Python's
      own.

    opacity : float
      Passed on as it is.
    """
    #  GLuint QOpenGL2GradientCache::getBuffer(const QGradient &gradient,
    #      qreal opacity)
    return self.uglySide.call(
        'ritual_ZN21QOpenGL2GradientCache9getBufferERK9QGradientd',
        self._valueOf(gradient), opacity,
    )

  def invalidateResource(self) -> None:
    """
    Calls Qt's 'void QOpenGL2GradientCache::invalidateResource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#invalidateResource
    """
    #  void QOpenGL2GradientCache::invalidateResource()
    ritual = 'ritual_ZN21QOpenGL2GradientCache18invalidateResourceEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2GradientCache18invalidateResourceEv'
    self.uglySide.call(ritual)

  @overload(QOpenGLContext)
  @overload(NoneType)
  def freeResource(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void QOpenGL2GradientCache::freeResource(QOpenGLContext
    *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#freeResource

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGL2GradientCache::freeResource(QOpenGLContext *ctx)
    ritual = (
        'ritual_ZN21QOpenGL2GradientCache12freeResourceEP14QOpenGLContext')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2GradientCache12freeResourceEP14QOpenGLCon'
          'text')
    self.uglySide.call(ritual, self._addressOf(ctx))

  @overload(QGradient, QRgba64, int, float)
  @overload(QGradient, NoneType, int, float)
  def generateGradientColorTable(
      self,
      gradient: QGradient,
      colorTable: Optional[QRgba64],
      size: int,
      opacity: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGL2GradientCache::generateGradientColorTable(const
    QGradient &gradient, QRgba64 *colorTable, int size, qreal opacity)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html

    Parameters
    ----------

    gradient : QGradient
      Passed on as a value: Qt reads the C++ QGradient, which stays Python's
      own.

    colorTable : Optional[QRgba64]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      Passed on as it is.

    opacity : float
      Passed on as it is.
    """
    #  void QOpenGL2GradientCache::generateGradientColorTable(const QGradient
    #      &gradient, QRgba64 *colorTable, int size, qreal opacity) const
    self.uglySide.call(
        'ritual_ZNK21QOpenGL2GradientCache26generateGradientColorTableERK9Q'
        'GradientP7QRgba64id',
        self._valueOf(gradient), self._addressOf(colorTable), size, opacity,
    )

  @overload(QGradient, int, float)
  def generateGradientColorTable(
      self,
      gradient: QGradient,
      size: int,
      opacity: float,
  ) -> int:
    """
    Calls Qt's 'void QOpenGL2GradientCache::generateGradientColorTable(const
    QGradient &gradient, uint *colorTable, int size, qreal opacity) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html

    Parameters
    ----------

    gradient : QGradient
      Passed on as a value: Qt reads the C++ QGradient, which stays Python's
      own.

    size : int
      Passed on as it is.

    opacity : float
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'colorTable', in that order.
    """
    #  void QOpenGL2GradientCache::generateGradientColorTable(const QGradient
    #      &gradient, uint *colorTable, int size, qreal opacity) const
    colorTable = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZNK21QOpenGL2GradientCache26generateGradientColorTableERK9Q'
        'GradientPjid',
        self._valueOf(gradient), ctypes.addressof(colorTable), size, opacity,
    )
    return colorTable.value

  @overload(int, QGradient, float)
  def addCacheElement(
      self,
      hash_val: int,
      gradient: QGradient,
      opacity: float,
  ) -> int:
    """
    Calls Qt's 'GLuint QOpenGL2GradientCache::addCacheElement(quint64
    hash_val, const QGradient &gradient, qreal opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#addCacheElement

    Parameters
    ----------

    hash_val : int
      Passed on as it is.

    gradient : QGradient
      Passed on as a value: Qt reads the C++ QGradient, which stays Python's
      own.

    opacity : float
      Passed on as it is.
    """
    #  GLuint QOpenGL2GradientCache::addCacheElement(quint64 hash_val, const
    #      QGradient &gradient, qreal opacity)
    return self.uglySide.call(
        'ritual_ZN21QOpenGL2GradientCache15addCacheElementEyRK9QGradientd',
        hash_val, self._valueOf(gradient), opacity,
    )

  def cleanCache(self) -> None:
    """
    Calls Qt's 'void QOpenGL2GradientCache::cleanCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2gradientcache.html#cleanCache
    """
    #  void QOpenGL2GradientCache::cleanCache()
    self.uglySide.call('ritual_ZN21QOpenGL2GradientCache10cleanCacheEv')

  @staticmethod
  def cacheForContext(*__, **_) -> Never:
    """
    Qt's 'QOpenGL2GradientCache
    *QOpenGL2GradientCache::cacheForContext(QOpenGLContext *context)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'qt_gradient_caches'.
    """
    raise NotImplementedError(
        "'QOpenGL2GradientCache.cacheForContext' has no cute function yet. "
        "Qt's 'QOpenGL2GradientCache "
        "*QOpenGL2GradientCache::cacheForContext(QOpenGLContext *context)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'qt_gradient_caches'.")
