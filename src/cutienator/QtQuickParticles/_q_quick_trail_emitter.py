"""
QQuickTrailEmitter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquicktrailemitter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickTrailEmitter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QQuickItem
from . import QQuickParticleEmitter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuickParticleExtruder, QQuickV4ParticleData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickParticleExtruder = WAIT['QQuickParticleExtruder']
  QQuickV4ParticleData = WAIT['QQuickV4ParticleData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTrailEmitter(QQuickParticleEmitter):
  """
  The cute side of Qt's QQuickTrailEmitter: a plain Python object standing in
  front of one C++ QQuickTrailEmitter.

  It is built on the cute 'QQuickParticleEmitter', as Qt's QQuickTrailEmitter
  is built on Qt's QQuickParticleEmitter, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTrailEmitter that has a ritual and that Python
  can call so far, 22 names in all: 'metaObject', 'tr', 'emitWindow',
  'reset', 'particlesPerParticlePerSecond', 'emitterXVariation',
  'emitterYVariation', 'follow', 'emissonShape', 'emitFollowParticles',
  'particlesPerParticlePerSecondChanged', 'emitterXVariationChanged',
  'emitterYVariationChanged', 'followChanged', 'emissionShapeChanged',
  'setParticlesPerParticlePerSecond', 'setEmitterXVariation',
  'setEmitterYVariation', 'setFollow', 'setEmissionShape',
  'recalcParticlesPerSecond', 'isEmitFollowConnected'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickTrailEmitter that Python can read are attributes, 9 in all:
  'm_lastEmission', 'm_particlesPerParticlePerSecond', 'm_lastTimeStamp',
  'm_emitterXVariation', 'm_emitterYVariation', 'm_follow', 'm_followCount',
  'm_emissionExtruder', 'm_defaultEmissionExtruder'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTrailEmitter::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickTrailEmitter::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickTrailEmitter is created at the first use, not by
    'QQuickTrailEmitter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTrailEmitter.
  - Qt tells when it has removed the C++ QQuickTrailEmitter. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickTrailEmitter, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class EmitSize(CuteNum):
    """
    The enum 'QQuickTrailEmitter::EmitSize' of Qt, with the 1 names Qt gives
    in it.
    """

    ParticleSize = Kee[int](-2)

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
    Calls Qt's 'QString QQuickTrailEmitter::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktrailemitter.html#tr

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
    #  QString QQuickTrailEmitter::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN18QQuickTrailEmitter2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTrailEmitter'
  #  The signals Qt declares in QQuickTrailEmitter, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'emitFollowParticles', 'particlesPerParticlePerSecondChanged',
      'emitterXVariationChanged', 'emitterYVariationChanged',
      'followChanged', 'emissionShapeChanged',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTrailEmitter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_lastEmission = Field()
  m_particlesPerParticlePerSecond = Field()
  m_lastTimeStamp = Field()
  m_emitterXVariation = Field()
  m_emitterYVariation = Field()
  m_follow = Field()
  m_followCount = Field()
  m_emissionExtruder = Field()
  m_defaultEmissionExtruder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lastEmission.GET
  def _getM_lastEmission(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QQuickTrailEmitter::m_lastEmission'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTrailEmitter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QQuickTrailEmitter::m_lastEmission
    address = self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter14m_lastEmission',
    )
    return QList[float]._cuteInside(address, self)

  @m_particlesPerParticlePerSecond.GET
  def _getM_particlesPerParticlePerSecond(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickTrailEmitter::m_particlesPerParticlePerSecond'.
    """
    #  reads the data member int
    #      QQuickTrailEmitter::m_particlesPerParticlePerSecond
    return self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter31m_particlesPerParticlePerSecond',
    )

  @m_lastTimeStamp.GET
  def _getM_lastTimeStamp(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTrailEmitter::m_lastTimeStamp'.
    """
    #  reads the data member qreal QQuickTrailEmitter::m_lastTimeStamp
    return self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter15m_lastTimeStamp',
    )

  @m_emitterXVariation.GET
  def _getM_emitterXVariation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTrailEmitter::m_emitterXVariation'.
    """
    #  reads the data member qreal QQuickTrailEmitter::m_emitterXVariation
    return self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter19m_emitterXVariation',
    )

  @m_emitterYVariation.GET
  def _getM_emitterYVariation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTrailEmitter::m_emitterYVariation'.
    """
    #  reads the data member qreal QQuickTrailEmitter::m_emitterYVariation
    return self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter19m_emitterYVariation',
    )

  @m_follow.GET
  def _getM_follow(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTrailEmitter::m_follow'.
    """
    #  reads the data member QString QQuickTrailEmitter::m_follow
    return self.uglySide.call('ritual_get_18QQuickTrailEmitter8m_follow')

  @m_followCount.GET
  def _getM_followCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickTrailEmitter::m_followCount'.
    """
    #  reads the data member int QQuickTrailEmitter::m_followCount
    return self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter13m_followCount',
    )

  @m_emissionExtruder.GET
  def _getM_emissionExtruder(self) -> Optional[QQuickParticleExtruder]:
    """
    Reads Qt's data member 'QQuickParticleExtruder *
    QQuickTrailEmitter::m_emissionExtruder'.
    """
    #  reads the data member QQuickParticleExtruder *
    #      QQuickTrailEmitter::m_emissionExtruder
    address = self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter18m_emissionExtruder',
    )
    from . import QQuickParticleExtruder
    return QQuickParticleExtruder._cuteAt(address)

  @m_defaultEmissionExtruder.GET
  def _getM_defaultEmissionExtruder(
      self,
  ) -> Optional[QQuickParticleExtruder]:
    """
    Reads Qt's data member 'QQuickParticleExtruder *
    QQuickTrailEmitter::m_defaultEmissionExtruder'.
    """
    #  reads the data member QQuickParticleExtruder *
    #      QQuickTrailEmitter::m_defaultEmissionExtruder
    address = self.uglySide.call(
        'ritual_get_18QQuickTrailEmitter25m_defaultEmissionExtruder',
    )
    from . import QQuickParticleExtruder
    return QQuickParticleExtruder._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickTrailEmitter::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktrailemitter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTrailEmitter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickTrailEmitter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def particlesPerParticlePerSecond(self) -> int:
    """
    Calls Qt's 'int QQuickTrailEmitter::particlesPerParticlePerSecond()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html
    """
    #  int QQuickTrailEmitter::particlesPerParticlePerSecond() const
    return self.uglySide.call(
        'ritual_ZNK18QQuickTrailEmitter29particlesPerParticlePerSecondEv',
    )

  def emitterXVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickTrailEmitter::emitterXVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#emitterXVariation
    """
    #  qreal QQuickTrailEmitter::emitterXVariation() const
    return self.uglySide.call(
        'ritual_ZNK18QQuickTrailEmitter17emitterXVariationEv',
    )

  def emitterYVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickTrailEmitter::emitterYVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#emitterYVariation
    """
    #  qreal QQuickTrailEmitter::emitterYVariation() const
    return self.uglySide.call(
        'ritual_ZNK18QQuickTrailEmitter17emitterYVariationEv',
    )

  def follow(self) -> str:
    """
    Calls Qt's 'QString QQuickTrailEmitter::follow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktrailemitter.html#follow

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTrailEmitter::follow() const
    return self.uglySide.call('ritual_ZNK18QQuickTrailEmitter6followEv')

  def emissonShape(self) -> Optional[QQuickParticleExtruder]:
    """
    Calls Qt's 'QQuickParticleExtruder *QQuickTrailEmitter::emissonShape()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#emissonShape

    Returns
    -------

    Optional[QQuickParticleExtruder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParticleExtruder *QQuickTrailEmitter::emissonShape() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickTrailEmitter12emissonShapeEv',
    )
    from . import QQuickParticleExtruder
    return QQuickParticleExtruder._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lastEmission.SET
  def _setM_lastEmission(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    QQuickTrailEmitter::m_lastEmission'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_lastEmission', value, QList[float])
    #  writes the data member QList<qreal> QQuickTrailEmitter::m_lastEmission
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter14m_lastEmission',
        self._valueOf(value),
    )

  @m_particlesPerParticlePerSecond.SET
  def _setM_particlesPerParticlePerSecond(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickTrailEmitter::m_particlesPerParticlePerSecond'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_particlesPerParticlePerSecond', value, int)
    #  writes the data member int
    #      QQuickTrailEmitter::m_particlesPerParticlePerSecond
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter31m_particlesPerParticlePerSecond',
        value,
    )

  @m_lastTimeStamp.SET
  def _setM_lastTimeStamp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTrailEmitter::m_lastTimeStamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lastTimeStamp', value, int, float)
    #  writes the data member qreal QQuickTrailEmitter::m_lastTimeStamp
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter15m_lastTimeStamp', value,
    )

  @m_emitterXVariation.SET
  def _setM_emitterXVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTrailEmitter::m_emitterXVariation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_emitterXVariation', value, int, float)
    #  writes the data member qreal QQuickTrailEmitter::m_emitterXVariation
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter19m_emitterXVariation', value,
    )

  @m_emitterYVariation.SET
  def _setM_emitterYVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTrailEmitter::m_emitterYVariation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_emitterYVariation', value, int, float)
    #  writes the data member qreal QQuickTrailEmitter::m_emitterYVariation
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter19m_emitterYVariation', value,
    )

  @m_follow.SET
  def _setM_follow(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTrailEmitter::m_follow'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_follow', value, str)
    #  writes the data member QString QQuickTrailEmitter::m_follow
    self.uglySide.call('ritual_set_18QQuickTrailEmitter8m_follow', value)

  @m_followCount.SET
  def _setM_followCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTrailEmitter::m_followCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_followCount', value, int)
    #  writes the data member int QQuickTrailEmitter::m_followCount
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter13m_followCount', value,
    )

  @m_emissionExtruder.SET
  def _setM_emissionExtruder(self, value: QQuickParticleExtruder) -> None:
    """
    Writes Qt's data member 'QQuickParticleExtruder *
    QQuickTrailEmitter::m_emissionExtruder'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickParticleExtruder
    if not isinstance(value, (QQuickParticleExtruder, NoneType)):
      raise TypeException(
          'm_emissionExtruder', value, QQuickParticleExtruder, NoneType)
    #  writes the data member QQuickParticleExtruder *
    #      QQuickTrailEmitter::m_emissionExtruder
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter18m_emissionExtruder',
        self._addressOf(value),
    )

  @m_defaultEmissionExtruder.SET
  def _setM_defaultEmissionExtruder(
      self,
      value: QQuickParticleExtruder,
  ) -> None:
    """
    Writes Qt's data member 'QQuickParticleExtruder *
    QQuickTrailEmitter::m_defaultEmissionExtruder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickParticleExtruder
    if not isinstance(value, (QQuickParticleExtruder, NoneType)):
      raise TypeException(
          'm_defaultEmissionExtruder', value, QQuickParticleExtruder, NoneType)
    #  writes the data member QQuickParticleExtruder *
    #      QQuickTrailEmitter::m_defaultEmissionExtruder
    self.uglySide.call(
        'ritual_set_18QQuickTrailEmitter25m_defaultEmissionExtruder',
        self._addressOf(value),
    )

  @overload(int)
  def setParticlesPerParticlePerSecond(self, arg: int) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::setParticlesPerParticlePerSecond(int
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickTrailEmitter::setParticlesPerParticlePerSecond(int arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter32setParticlesPerParticlePerSecondEi',
        arg,
    )

  @overload(float)
  def setEmitterXVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::setEmitterXVariation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#setEmitterXVariation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickTrailEmitter::setEmitterXVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter20setEmitterXVariationEd', arg,
    )

  @overload(float)
  def setEmitterYVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::setEmitterYVariation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#setEmitterYVariation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickTrailEmitter::setEmitterYVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter20setEmitterYVariationEd', arg,
    )

  @overload(str)
  def setFollow(self, arg: str) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::setFollow(const QString &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktrailemitter.html#setFollow

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTrailEmitter::setFollow(const QString &arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter9setFollowERK7QString', arg,
    )

  @overload(QQuickParticleExtruder)
  @overload(NoneType)
  def setEmissionShape(self, arg: Optional[QQuickParticleExtruder]) -> None:
    """
    Calls Qt's 'void
    QQuickTrailEmitter::setEmissionShape(QQuickParticleExtruder *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#setEmissionShape

    Parameters
    ----------

    arg : Optional[QQuickParticleExtruder]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTrailEmitter::setEmissionShape(QQuickParticleExtruder *arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter16setEmissionShapeEP22QQuickParticleE'
        'xtruder',
        self._addressOf(arg),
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTrailEmitter::QQuickTrailEmitter(QQuickItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#QQuickTrailEmitter

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickTrailEmitter::QQuickTrailEmitter(QQuickItem *parent)
    self._noteCreation(QQuickTrailEmitter, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN18QQuickTrailEmitterC1EP10QQuickItem',
        self._addressOf(parent),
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

  @overload(int)
  def emitWindow(self, timeStamp: int) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::emitWindow(int timeStamp)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktrailemitter.html#emitWindow

    Parameters
    ----------

    timeStamp : int
      Passed on as it is.
    """
    #  void QQuickTrailEmitter::emitWindow(int timeStamp)
    ritual = 'ritual_ZN18QQuickTrailEmitter10emitWindowEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickTrailEmitter10emitWindowEi'
    self.uglySide.call(ritual, timeStamp)

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktrailemitter.html#reset
    """
    #  void QQuickTrailEmitter::reset()
    ritual = 'ritual_ZN18QQuickTrailEmitter5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickTrailEmitter5resetEv'
    self.uglySide.call(ritual)

  @overload(QList[QQuickV4ParticleData], QQuickV4ParticleData)
  def emitFollowParticles(
      self,
      particles: QList[QQuickV4ParticleData],
      followed: QQuickV4ParticleData,
  ) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::emitFollowParticles(const
    QList<QQuickV4ParticleData> &particles, const QQuickV4ParticleData
    &followed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#emitFollowParticles

    Parameters
    ----------

    particles : QList[QQuickV4ParticleData]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    followed : QQuickV4ParticleData
      Passed on as a value: Qt reads the C++ QQuickV4ParticleData, which
      stays Python's own.
    """
    #  void QQuickTrailEmitter::emitFollowParticles(const
    #      QList<QQuickV4ParticleData> &particles, const QQuickV4ParticleData
    #      &followed)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter19emitFollowParticlesERK5QListI20QQui'
        'ckV4ParticleDataERKS1_',
        self._valueOf(particles), self._valueOf(followed),
    )

  @overload(int)
  def particlesPerParticlePerSecondChanged(self, arg: int) -> None:
    """
    Calls Qt's 'void
    QQuickTrailEmitter::particlesPerParticlePerSecondChanged(int arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickTrailEmitter::particlesPerParticlePerSecondChanged(int arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter36particlesPerParticlePerSecondChange'
        'dEi',
        arg,
    )

  @overload(float)
  def emitterXVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::emitterXVariationChanged(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#emitterXVariationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickTrailEmitter::emitterXVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter24emitterXVariationChangedEd', arg,
    )

  @overload(float)
  def emitterYVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::emitterYVariationChanged(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#emitterYVariationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickTrailEmitter::emitterYVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter24emitterYVariationChangedEd', arg,
    )

  @overload(str)
  def followChanged(self, arg: str) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::followChanged(const QString &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#followChanged

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTrailEmitter::followChanged(const QString &arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter13followChangedERK7QString', arg,
    )

  @overload(QQuickParticleExtruder)
  @overload(NoneType)
  def emissionShapeChanged(
      self,
      arg: Optional[QQuickParticleExtruder],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickTrailEmitter::emissionShapeChanged(QQuickParticleExtruder *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#emissionShapeChanged

    Parameters
    ----------

    arg : Optional[QQuickParticleExtruder]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTrailEmitter::emissionShapeChanged(QQuickParticleExtruder
    #      *arg)
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter20emissionShapeChangedEP22QQuickParti'
        'cleExtruder',
        self._addressOf(arg),
    )

  def recalcParticlesPerSecond(self) -> None:
    """
    Calls Qt's 'void QQuickTrailEmitter::recalcParticlesPerSecond()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#recalcParticlesPerSecond
    """
    #  void QQuickTrailEmitter::recalcParticlesPerSecond()
    self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter24recalcParticlesPerSecondEv',
    )

  def isEmitFollowConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickTrailEmitter::isEmitFollowConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktrailemitter.html#isEmitFollowConnected
    """
    #  bool QQuickTrailEmitter::isEmitFollowConnected()
    return self.uglySide.call(
        'ritual_ZN18QQuickTrailEmitter21isEmitFollowConnectedEv',
    )
