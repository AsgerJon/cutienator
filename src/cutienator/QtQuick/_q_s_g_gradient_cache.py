"""
QSGGradientCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsggradientcache_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGGradientCache to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QGradient

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhi
  from . import QSGGradientCacheKey, QSGPlainTexture, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']
  QSGGradientCacheKey = WAIT['QSGGradientCacheKey']
  QSGPlainTexture = WAIT['QSGPlainTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGGradientCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGGradientCache: a plain Python object standing in
  front of one C++ QSGGradientCache.

  What exists
  -----------

  Every function of Qt's QSGGradientCache that has a ritual and that Python
  can call so far, 3 names in all: 'cacheForRhi', 'get', 'setTextureData'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSGGradientCache that Python can read are attributes, 2 in all:
  'm_textures', 'm_freeIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGGradientCache::~QSGGradientCache()': the destructor: Python
    never removes a C++ QSGGradientCache.

  What to expect
  --------------

  - The C++ QSGGradientCache is created at the first use, not by
    'QSGGradientCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGGradientCache.
  """

  #  The classes Qt writes inside QSGGradientCache, each a class in here as
  #  in C++.

  class GradientDesc(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGradientCache::GradientDesc: a plain Python
    object standing in front of one C++ QSGGradientCache::GradientDesc.

    C++ hands a QSGGradientCache::GradientDesc around as a copy, so every C++
    QSGGradientCache::GradientDesc behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSGGradientCache::GradientDesc that has a ritual
    and that Python can call so far, 1 name in all: 'compare'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGGradientCache::GradientDesc that Python can read are attributes, 5 in
    all: 'spread', 'a', 'b', 'v0', 'v1'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGradientCache::GradientDesc::~GradientDesc()': the destructor:
      Python removes its C++ QSGGradientCache::GradientDesc by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGGradientCache::GradientDesc is created at the first use, not
      by 'QSGGradientCache::GradientDesc(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGradientCache::GradientDesc back gives a copy
      the ritual made for Python, in a new cute
      QSGGradientCache::GradientDesc.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGradientCache::GradientDesc'

    #  Qt's '~QSGGradientCache::GradientDesc()'. Naming it makes this a value
    #  class: Python owns every C++ QSGGradientCache::GradientDesc behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSGGradientCache12GradientDescD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGGradientCache::GradientDesc, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    spread = Field()
    a = Field()
    b = Field()
    v0 = Field()
    v1 = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @spread.GET
    def _getSpread(self) -> QGradient.Spread:
      """
      Reads Qt's data member 'QGradient::Spread
      QSGGradientCache::GradientDesc::spread'.
      """
      #  reads the data member QGradient::Spread
      #      QSGGradientCache::GradientDesc::spread
      return QGradient.Spread(self.uglySide.call(
          'ritual_get_16QSGGradientCache12GradientDesc6spread',
      ))

    @a.GET
    def _getA(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QSGGradientCache::GradientDesc::a' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSGGradientCache::GradientDesc. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QSGGradientCache::GradientDesc::a
      address = self.uglySide.call(
          'ritual_get_16QSGGradientCache12GradientDesc1a',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @b.GET
    def _getB(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QSGGradientCache::GradientDesc::b' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSGGradientCache::GradientDesc. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QSGGradientCache::GradientDesc::b
      address = self.uglySide.call(
          'ritual_get_16QSGGradientCache12GradientDesc1b',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @v0.GET
    def _getV0(self) -> float:
      """
      Reads Qt's data member 'qreal QSGGradientCache::GradientDesc::v0'.
      """
      #  reads the data member qreal QSGGradientCache::GradientDesc::v0
      return self.uglySide.call(
          'ritual_get_16QSGGradientCache12GradientDesc2v0',
      )

    @v1.GET
    def _getV1(self) -> float:
      """
      Reads Qt's data member 'qreal QSGGradientCache::GradientDesc::v1'.
      """
      #  reads the data member qreal QSGGradientCache::GradientDesc::v1
      return self.uglySide.call(
          'ritual_get_16QSGGradientCache12GradientDesc2v1',
      )

    @overload(THIS)
    def compare(self, other: QSGGradientCache.GradientDesc) -> int:
      """
      Calls Qt's 'int QSGGradientCache::GradientDesc::compare(const
      GradientDesc &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggradientcache-gradientdesc.html#compare

      Parameters
      ----------

      other : QSGGradientCache.GradientDesc
        Passed on as a value: Qt reads the C++
        QSGGradientCache::GradientDesc, which stays Python's own.
      """
      #  int QSGGradientCache::GradientDesc::compare(const GradientDesc
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK16QSGGradientCache12GradientDesc7compareERKS0_',
          self._valueOf(other),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @spread.SET
    def _setSpread(self, value: QGradient.Spread) -> None:
      """
      Writes Qt's data member 'QGradient::Spread
      QSGGradientCache::GradientDesc::spread'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QGradient.Spread):
        raise TypeException('spread', value, QGradient.Spread)
      #  writes the data member QGradient::Spread
      #      QSGGradientCache::GradientDesc::spread
      self.uglySide.call(
          'ritual_set_16QSGGradientCache12GradientDesc6spread', value.value,
      )

    @a.SET
    def _setA(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF QSGGradientCache::GradientDesc::a'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('a', value, QPointF)
      #  writes the data member QPointF QSGGradientCache::GradientDesc::a
      self.uglySide.call(
          'ritual_set_16QSGGradientCache12GradientDesc1a',
          self._valueOf(value, 'QPointF'),
      )

    @b.SET
    def _setB(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF QSGGradientCache::GradientDesc::b'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('b', value, QPointF)
      #  writes the data member QPointF QSGGradientCache::GradientDesc::b
      self.uglySide.call(
          'ritual_set_16QSGGradientCache12GradientDesc1b',
          self._valueOf(value, 'QPointF'),
      )

    @v0.SET
    def _setV0(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QSGGradientCache::GradientDesc::v0'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('v0', value, int, float)
      #  writes the data member qreal QSGGradientCache::GradientDesc::v0
      self.uglySide.call(
          'ritual_set_16QSGGradientCache12GradientDesc2v0', value,
      )

    @v1.SET
    def _setV1(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QSGGradientCache::GradientDesc::v1'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('v1', value, int, float)
      #  writes the data member qreal QSGGradientCache::GradientDesc::v1
      self.uglySide.call(
          'ritual_set_16QSGGradientCache12GradientDesc2v1', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GradientDesc:
      """
      Gives a new QSGGradientCache::GradientDesc made by Qt's copy
      constructor: a C++ QSGGradientCache::GradientDesc of its own, which
      Python owns, holding what this one holds.
      """
      return QSGGradientCache.GradientDesc(self)

    def __deepcopy__(self, memo: dict) -> GradientDesc:
      """As '__copy__': C++ copies a QSGGradientCache::GradientDesc whole."""
      return QSGGradientCache.GradientDesc(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGGradientCache::GradientDesc::GradientDesc()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggradientcache-gradientdesc.html#GradientDesc
      """
      #  QSGGradientCache::GradientDesc::GradientDesc()
      self._noteCreation(
          QSGGradientCache.GradientDesc, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN16QSGGradientCache12GradientDescC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGGradientCache.GradientDesc) -> None:
      """
      Notes what was given, for Qt's
      'QSGGradientCache::GradientDesc::GradientDesc(const
      QSGGradientCache::GradientDesc &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggradientcache-gradientdesc.html#GradientDesc

      Parameters
      ----------

      other : QSGGradientCache.GradientDesc
        Passed on as a value: Qt reads the C++
        QSGGradientCache::GradientDesc, which stays Python's own.
      """
      #  QSGGradientCache::GradientDesc::GradientDesc(const
      #      QSGGradientCache::GradientDesc &other)
      self._noteCreation(
          QSGGradientCache.GradientDesc, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN16QSGGradientCache12GradientDescC1ERKS0_',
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

  class IndexHolder(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGradientCache::IndexHolder: a plain Python
    object standing in front of one C++ QSGGradientCache::IndexHolder.

    C++ hands a QSGGradientCache::IndexHolder around as a copy, so every C++
    QSGGradientCache::IndexHolder behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGGradientCache::IndexHolder yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGGradientCache::IndexHolder that Python can read are attributes, 1 in
    all: 'idx'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGradientCache::IndexHolder::~IndexHolder()': the destructor:
      Python removes its C++ QSGGradientCache::IndexHolder by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGGradientCache::IndexHolder is created at the first use, not
      by 'QSGGradientCache::IndexHolder(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGradientCache::IndexHolder back gives a copy the
      ritual made for Python, in a new cute QSGGradientCache::IndexHolder.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGradientCache::IndexHolder'

    #  Qt's '~QSGGradientCache::IndexHolder()'. Naming it makes this a value
    #  class: Python owns every C++ QSGGradientCache::IndexHolder behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSGGradientCache11IndexHolderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGGradientCache::IndexHolder, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    idx = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @idx.GET
    def _getIdx(self) -> int:
      """
      Reads Qt's data member 'qsizetype QSGGradientCache::IndexHolder::idx'.
      """
      #  reads the data member qsizetype QSGGradientCache::IndexHolder::idx
      return self.uglySide.call(
          'ritual_get_16QSGGradientCache11IndexHolder3idx',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @idx.SET
    def _setIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype QSGGradientCache::IndexHolder::idx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('idx', value, int)
      #  writes the data member qsizetype QSGGradientCache::IndexHolder::idx
      self.uglySide.call(
          'ritual_set_16QSGGradientCache11IndexHolder3idx', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> IndexHolder:
      """
      Gives a new QSGGradientCache::IndexHolder made by Qt's copy
      constructor: a C++ QSGGradientCache::IndexHolder of its own, which
      Python owns, holding what this one holds.
      """
      return QSGGradientCache.IndexHolder(self)

    def __deepcopy__(self, memo: dict) -> IndexHolder:
      """As '__copy__': C++ copies a QSGGradientCache::IndexHolder whole."""
      return QSGGradientCache.IndexHolder(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGGradientCache::IndexHolder::IndexHolder()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggradientcache-indexholder.html#IndexHolder
      """
      #  QSGGradientCache::IndexHolder::IndexHolder()
      self._noteCreation(
          QSGGradientCache.IndexHolder, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN16QSGGradientCache11IndexHolderC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGGradientCache.IndexHolder) -> None:
      """
      Notes what was given, for Qt's
      'QSGGradientCache::IndexHolder::IndexHolder(const
      QSGGradientCache::IndexHolder &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggradientcache-indexholder.html#IndexHolder

      Parameters
      ----------

      other : QSGGradientCache.IndexHolder
        Passed on as a value: Qt reads the C++ QSGGradientCache::IndexHolder,
        which stays Python's own.
      """
      #  QSGGradientCache::IndexHolder::IndexHolder(const
      #      QSGGradientCache::IndexHolder &other)
      self._noteCreation(
          QSGGradientCache.IndexHolder, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN16QSGGradientCache11IndexHolderC1ERKS0_',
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

  @staticmethod
  @overload(QRhi)
  @overload(NoneType)
  def cacheForRhi(rhi: Optional[QRhi]) -> Optional[QSGGradientCache]:
    """
    Calls Qt's 'QSGGradientCache *QSGGradientCache::cacheForRhi(QRhi *rhi)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggradientcache.html#cacheForRhi

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGGradientCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGGradientCache *QSGGradientCache::cacheForRhi(QRhi *rhi)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGGradientCache11cacheForRhiEP4QRhi',
        CuteMixin._addressOf(rhi),
    )
    return QSGGradientCache._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGGradientCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGGradientCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_textures = Field()
  m_freeIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textures.GET
  def _getM_textures(self) -> QList[QSGPlainTexture]:
    """
    Reads Qt's data member 'QList<QSGPlainTexture *>
    QSGGradientCache::m_textures' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGGradientCache. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSGPlainTexture *>
    #      QSGGradientCache::m_textures
    address = self.uglySide.call('ritual_get_16QSGGradientCache10m_textures')
    from . import QSGPlainTexture
    return QList[QSGPlainTexture]._cuteInside(address, self)

  @m_freeIndex.GET
  def _getM_freeIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype QSGGradientCache::m_freeIndex'.
    """
    #  reads the data member qsizetype QSGGradientCache::m_freeIndex
    return self.uglySide.call('ritual_get_16QSGGradientCache11m_freeIndex')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textures.SET
  def _setM_textures(self, value: QList[QSGPlainTexture]) -> None:
    """
    Writes Qt's data member 'QList<QSGPlainTexture *>
    QSGGradientCache::m_textures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGPlainTexture
    if isinstance(value, (list, tuple)):
      value = QList[QSGPlainTexture](value)
    if not isinstance(value, QList[QSGPlainTexture]):
      raise TypeException('m_textures', value, QList[QSGPlainTexture])
    #  writes the data member QList<QSGPlainTexture *>
    #      QSGGradientCache::m_textures
    self.uglySide.call(
        'ritual_set_16QSGGradientCache10m_textures', self._valueOf(value),
    )

  @m_freeIndex.SET
  def _setM_freeIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QSGGradientCache::m_freeIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_freeIndex', value, int)
    #  writes the data member qsizetype QSGGradientCache::m_freeIndex
    self.uglySide.call('ritual_set_16QSGGradientCache11m_freeIndex', value)

  @overload(QSGPlainTexture, QSGGradientCacheKey)
  @overload(NoneType, QSGGradientCacheKey)
  def setTextureData(
      self,
      tx: Optional[QSGPlainTexture],
      grad: QSGGradientCacheKey,
  ) -> None:
    """
    Calls Qt's 'void QSGGradientCache::setTextureData(QSGPlainTexture *tx,
    const QSGGradientCacheKey &grad)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggradientcache.html#setTextureData

    Parameters
    ----------

    tx : Optional[QSGPlainTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    grad : QSGGradientCacheKey
      Passed on as a value: Qt reads the C++ QSGGradientCacheKey, which stays
      Python's own.
    """
    #  void QSGGradientCache::setTextureData(QSGPlainTexture *tx, const
    #      QSGGradientCacheKey &grad)
    self.uglySide.call(
        'ritual_ZN16QSGGradientCache14setTextureDataEP15QSGPlainTextureRK19'
        'QSGGradientCacheKey',
        self._addressOf(tx), self._valueOf(grad),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGGradientCache::QSGGradientCache()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggradientcache.html#QSGGradientCache
    """
    #  QSGGradientCache::QSGGradientCache()
    self._noteCreation(QSGGradientCache, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGGradientCacheC1Ev',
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

  @overload(QSGGradientCacheKey)
  def get(self, grad: QSGGradientCacheKey) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGGradientCache::get(const QSGGradientCacheKey
    &grad)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggradientcache.html#get

    Parameters
    ----------

    grad : QSGGradientCacheKey
      Passed on as a value: Qt reads the C++ QSGGradientCacheKey, which stays
      Python's own.

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGGradientCache::get(const QSGGradientCacheKey &grad)
    address = self.uglySide.call(
        'ritual_ZN16QSGGradientCache3getERK19QSGGradientCacheKey',
        self._valueOf(grad),
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)
