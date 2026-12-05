"""
QQuick3DParticleSpriteSequence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlespritesequence_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleSpriteSequence to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleSpriteSequence(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuick3DParticleSpriteSequence: a plain Python object
  standing in front of one C++ QQuick3DParticleSpriteSequence.

  It is built on the cute 'QObject', as Qt's QQuick3DParticleSpriteSequence
  is built on Qt's QObject, and has everything that class has. It is built on
  the cute 'QQmlParserStatus' as well, as Qt's QQuick3DParticleSpriteSequence
  is built on Qt's QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleSpriteSequence that has a ritual and
  that Python can call so far, 27 names in all: 'metaObject', 'tr',
  'frameCount', 'frameIndex', 'interpolate', 'duration', 'durationVariation',
  'randomStart', 'animationDirection', 'setFrameCount', 'setFrameIndex',
  'setInterpolate', 'setDuration', 'setDurationVariation', 'setRandomStart',
  'setAnimationDirection', 'frameCountChanged', 'frameIndexChanged',
  'interpolateChanged', 'durationChanged', 'durationVariationChanged',
  'randomStartChanged', 'animationDirectionChanged', 'componentComplete',
  'classBegin', 'markNodesDirty', 'firstFrame'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  QQuick3DParticleSpriteSequence that Python can read are attributes, 8 in
  all: 'm_parentParticle', 'm_frameCount', 'm_frameIndex', 'm_interpolate',
  'm_duration', 'm_durationVariation', 'm_randomStart',
  'm_animationDirection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleSpriteSequence::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleSpriteSequence::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleSpriteSequence::~QQuick3DParticleSpriteSequence()':
    the destructor: Python never removes a C++
    QQuick3DParticleSpriteSequence.

  What has no ritual
  ------------------

  2 of the 33 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleSpriteSequence is created at the first use, not
    by 'QQuick3DParticleSpriteSequence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleSpriteSequence.
  - Qt tells when it has removed the C++ QQuick3DParticleSpriteSequence.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DParticleSpriteSequence, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class AnimationDirection(CuteNum):
    """
    The enum 'QQuick3DParticleSpriteSequence::AnimationDirection' of Qt, with
    the 5 names Qt gives in it.
    """

    Normal = Kee[int](0)
    Reverse = Kee[int](1)
    Alternate = Kee[int](2)
    AlternateReverse = Kee[int](3)
    SingleFrame = Kee[int](4)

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
    Calls Qt's 'QString QQuick3DParticleSpriteSequence::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#tr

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
    #  QString QQuick3DParticleSpriteSequence::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleSpriteSequence2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleSpriteSequence'
  #  The signals Qt declares in QQuick3DParticleSpriteSequence, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'frameCountChanged', 'frameIndexChanged', 'interpolateChanged',
      'durationChanged', 'durationVariationChanged', 'randomStartChanged',
      'animationDirectionChanged',
  )

  #  Qt's QQuick3DParticleSpriteSequence is built on more than one class. The
  #  part of a C++ QQuick3DParticleSpriteSequence that belongs to a class
  #  after the first begins somewhere inside the object, and the ritual named
  #  for that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus':
          'ritual_cast_QQuick3DParticleSpriteSequence_QQmlParserStatus',
  }

  #  What C++ makes a QQuick3DParticleSpriteSequence of, unasked, where a
  #  QQuick3DParticleSpriteSequence is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuick3DParticleSpriteSequence is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuick3DParticleSpriteSequence Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleSpriteSequence'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleSpriteSequence, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_parentParticle = Field()
  m_frameCount = Field()
  m_frameIndex = Field()
  m_interpolate = Field()
  m_duration = Field()
  m_durationVariation = Field()
  m_randomStart = Field()
  m_animationDirection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parentParticle.GET
  def _getM_parentParticle(self) -> Optional[QQuick3DParticleSpriteParticle]:
    """
    Reads Qt's data member 'QQuick3DParticleSpriteParticle *
    QQuick3DParticleSpriteSequence::m_parentParticle'.
    """
    #  reads the data member QQuick3DParticleSpriteParticle *
    #      QQuick3DParticleSpriteSequence::m_parentParticle
    address = self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteSequence16m_parentParticle',
    )
    from . import QQuick3DParticleSpriteParticle
    return QQuick3DParticleSpriteParticle._cuteAt(address)

  @m_frameCount.GET
  def _getM_frameCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleSpriteSequence::m_frameCount'.
    """
    #  reads the data member int QQuick3DParticleSpriteSequence::m_frameCount
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteSequence12m_frameCount',
    )

  @m_frameIndex.GET
  def _getM_frameIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleSpriteSequence::m_frameIndex'.
    """
    #  reads the data member int QQuick3DParticleSpriteSequence::m_frameIndex
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteSequence12m_frameIndex',
    )

  @m_interpolate.GET
  def _getM_interpolate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleSpriteSequence::m_interpolate'.
    """
    #  reads the data member bool
    #      QQuick3DParticleSpriteSequence::m_interpolate
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteSequence13m_interpolate',
    )

  @m_duration.GET
  def _getM_duration(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSpriteSequence::m_duration'.
    """
    #  reads the data member int QQuick3DParticleSpriteSequence::m_duration
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteSequence10m_duration',
    )

  @m_durationVariation.GET
  def _getM_durationVariation(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleSpriteSequence::m_durationVariation'.
    """
    #  reads the data member int
    #      QQuick3DParticleSpriteSequence::m_durationVariation
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteSequence19m_durationVariation',
    )

  @m_randomStart.GET
  def _getM_randomStart(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleSpriteSequence::m_randomStart'.
    """
    #  reads the data member bool
    #      QQuick3DParticleSpriteSequence::m_randomStart
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteSequence13m_randomStart',
    )

  @m_animationDirection.GET
  def _getM_animationDirection(self) -> AnimationDirection:
    """
    Reads Qt's data member
    'QQuick3DParticleSpriteSequence::AnimationDirection
    QQuick3DParticleSpriteSequence::m_animationDirection'.
    """
    #  reads the data member AnimationDirection
    #      QQuick3DParticleSpriteSequence::m_animationDirection
    return QQuick3DParticleSpriteSequence.AnimationDirection(
        self.uglySide.call(
            'ritual_get_30QQuick3DParticleSpriteSequence20m_animationDirect'
            'ion',
        ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuick3DParticleSpriteSequence::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleSpriteSequence::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteSequence10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def frameCount(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSpriteSequence::frameCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#frameCount
    """
    #  int QQuick3DParticleSpriteSequence::frameCount() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteSequence10frameCountEv',
    )

  def frameIndex(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSpriteSequence::frameIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#frameIndex
    """
    #  int QQuick3DParticleSpriteSequence::frameIndex() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteSequence10frameIndexEv',
    )

  def interpolate(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSpriteSequence::interpolate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#interpolate
    """
    #  bool QQuick3DParticleSpriteSequence::interpolate() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteSequence11interpolateEv',
    )

  def duration(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSpriteSequence::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#duration
    """
    #  int QQuick3DParticleSpriteSequence::duration() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteSequence8durationEv',
    )

  def durationVariation(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSpriteSequence::durationVariation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  int QQuick3DParticleSpriteSequence::durationVariation() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteSequence17durationVariationEv',
    )

  def randomStart(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSpriteSequence::randomStart() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#randomStart
    """
    #  bool QQuick3DParticleSpriteSequence::randomStart() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteSequence11randomStartEv',
    )

  def animationDirection(self) -> AnimationDirection:
    """
    Calls Qt's 'AnimationDirection
    QQuick3DParticleSpriteSequence::animationDirection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html

    Returns
    -------

    AnimationDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AnimationDirection(number)' gives.
    """
    #  AnimationDirection
    #      QQuick3DParticleSpriteSequence::animationDirection() const
    return QQuick3DParticleSpriteSequence.AnimationDirection(
        self.uglySide.call(
            'ritual_ZNK30QQuick3DParticleSpriteSequence18animationDirection'
            'Ev',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parentParticle.SET
  def _setM_parentParticle(
      self,
      value: QQuick3DParticleSpriteParticle,
  ) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSpriteParticle *
    QQuick3DParticleSpriteSequence::m_parentParticle'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticleSpriteParticle
    if not isinstance(value, (QQuick3DParticleSpriteParticle, NoneType)):
      raise TypeException(
          'm_parentParticle', value, QQuick3DParticleSpriteParticle, NoneType)
    #  writes the data member QQuick3DParticleSpriteParticle *
    #      QQuick3DParticleSpriteSequence::m_parentParticle
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence16m_parentParticle',
        self._addressOf(value),
    )

  @m_frameCount.SET
  def _setM_frameCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleSpriteSequence::m_frameCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_frameCount', value, int)
    #  writes the data member int
    #      QQuick3DParticleSpriteSequence::m_frameCount
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence12m_frameCount', value,
    )

  @m_frameIndex.SET
  def _setM_frameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleSpriteSequence::m_frameIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_frameIndex', value, int)
    #  writes the data member int
    #      QQuick3DParticleSpriteSequence::m_frameIndex
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence12m_frameIndex', value,
    )

  @m_interpolate.SET
  def _setM_interpolate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleSpriteSequence::m_interpolate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_interpolate', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleSpriteSequence::m_interpolate
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence13m_interpolate', value,
    )

  @m_duration.SET
  def _setM_duration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSpriteSequence::m_duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_duration', value, int)
    #  writes the data member int QQuick3DParticleSpriteSequence::m_duration
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence10m_duration', value,
    )

  @m_durationVariation.SET
  def _setM_durationVariation(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleSpriteSequence::m_durationVariation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_durationVariation', value, int)
    #  writes the data member int
    #      QQuick3DParticleSpriteSequence::m_durationVariation
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence19m_durationVariation',
        value,
    )

  @m_randomStart.SET
  def _setM_randomStart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleSpriteSequence::m_randomStart'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_randomStart', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleSpriteSequence::m_randomStart
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence13m_randomStart', value,
    )

  @m_animationDirection.SET
  def _setM_animationDirection(self, value: AnimationDirection) -> None:
    """
    Writes Qt's data member
    'QQuick3DParticleSpriteSequence::AnimationDirection
    QQuick3DParticleSpriteSequence::m_animationDirection'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleSpriteSequence.AnimationDirection):
      raise TypeException(
          'm_animationDirection', value, QQuick3DParticleSpriteSequence.AnimationDirection)
    #  writes the data member AnimationDirection
    #      QQuick3DParticleSpriteSequence::m_animationDirection
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteSequence20m_animationDirection',
        value.value,
    )

  @overload(int)
  def setFrameCount(self, frameCount: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::setFrameCount(int
    frameCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#setFrameCount

    Parameters
    ----------

    frameCount : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteSequence::setFrameCount(int frameCount)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence13setFrameCountEi',
        frameCount,
    )

  @overload(int)
  def setFrameIndex(self, frameIndex: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::setFrameIndex(int
    frameIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#setFrameIndex

    Parameters
    ----------

    frameIndex : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteSequence::setFrameIndex(int frameIndex)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence13setFrameIndexEi',
        frameIndex,
    )

  @overload(bool)
  def setInterpolate(self, interpolate: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::setInterpolate(bool
    interpolate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#setInterpolate

    Parameters
    ----------

    interpolate : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteSequence::setInterpolate(bool interpolate)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence14setInterpolateEb',
        interpolate,
    )

  @overload(int)
  def setDuration(self, duration: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::setDuration(int
    duration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#setDuration

    Parameters
    ----------

    duration : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteSequence::setDuration(int duration)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence11setDurationEi', duration,
    )

  @overload(int)
  def setDurationVariation(self, durationVariation: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::setDurationVariation(int
    durationVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html

    Parameters
    ----------

    durationVariation : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteSequence::setDurationVariation(int
    #      durationVariation)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence20setDurationVariationEi',
        durationVariation,
    )

  @overload(bool)
  def setRandomStart(self, randomStart: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::setRandomStart(bool
    randomStart)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#setRandomStart

    Parameters
    ----------

    randomStart : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteSequence::setRandomStart(bool randomStart)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence14setRandomStartEb',
        randomStart,
    )

  @overload(AnimationDirection)
  def setAnimationDirection(
      self,
      animationDirection: AnimationDirection,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::setAnimationDirection(
    QQuick3DParticleSpriteSequence::AnimationDirection animationDirection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html

    Parameters
    ----------

    animationDirection : AnimationDirection
      Passed on as its number.
    """
    #  void QQuick3DParticleSpriteSequence::setAnimationDirection(
    #      QQuick3DParticleSpriteSequence::AnimationDirection
    #      animationDirection)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence21setAnimationDirectionEN'
        'S_18AnimationDirectionE',
        animationDirection.value,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleSpriteSequence::QQuick3DParticleSpriteSequence(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleSpriteSequence::QQuick3DParticleSpriteSequence(QObject
    #      *parent)
    self._noteCreation(
        QQuick3DParticleSpriteSequence, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN30QQuick3DParticleSpriteSequenceC1EP7QObject',
            self._addressOf(parent, 'QObject'),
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

  def frameCountChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::frameCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::frameCountChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence17frameCountChangedEv',
    )

  def frameIndexChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::frameIndexChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::frameIndexChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence17frameIndexChangedEv',
    )

  def interpolateChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::interpolateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::interpolateChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence18interpolateChangedEv',
    )

  def durationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::durationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::durationChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence15durationChangedEv',
    )

  def durationVariationChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteSequence::durationVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::durationVariationChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence24durationVariationChange'
        'dEv',
    )

  def randomStartChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::randomStartChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::randomStartChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence18randomStartChangedEv',
    )

  def animationDirectionChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteSequence::animationDirectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::animationDirectionChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence25animationDirectionChang'
        'edEv',
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html
    """
    #  void QQuick3DParticleSpriteSequence::componentComplete()
    ritual = 'ritual_ZN30QQuick3DParticleSpriteSequence17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteSequence17componentComplete'
          'Ev')
    self.uglySide.call(ritual)

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#classBegin
    """
    #  void QQuick3DParticleSpriteSequence::classBegin()
    ritual = 'ritual_ZN30QQuick3DParticleSpriteSequence10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QQuick3DParticleSpriteSequence10classBeginEv'
    self.uglySide.call(ritual)

  def markNodesDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteSequence::markNodesDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#markNodesDirty
    """
    #  void QQuick3DParticleSpriteSequence::markNodesDirty()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence14markNodesDirtyEv',
    )

  @overload(int, bool)
  def firstFrame(self, index: int, singleFrame: bool) -> float:
    """
    Calls Qt's 'float QQuick3DParticleSpriteSequence::firstFrame(int index,
    bool singleFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespritesequence.html#firstFrame

    Parameters
    ----------

    index : int
      Passed on as it is.

    singleFrame : bool
      Passed on as it is.
    """
    #  float QQuick3DParticleSpriteSequence::firstFrame(int index, bool
    #      singleFrame)
    return self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteSequence10firstFrameEib',
        index, singleFrame,
    )
