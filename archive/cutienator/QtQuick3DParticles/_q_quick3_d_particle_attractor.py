"""
QQuick3DParticleAttractor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticleattractor_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleAttractor to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick3D import QQuick3DNode
from . import QQuick3DParticleAffector

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QVector3D
  from . import QQuick3DParticleAbstractShape, QQuick3DParticleData
  from . import QQuick3DParticleDataCurrent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DParticleAbstractShape = WAIT['QQuick3DParticleAbstractShape']
  QQuick3DParticleData = WAIT['QQuick3DParticleData']
  QQuick3DParticleDataCurrent = WAIT['QQuick3DParticleDataCurrent']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleAttractor(QQuick3DParticleAffector):
  """
  The cute side of Qt's QQuick3DParticleAttractor: a plain Python object
  standing in front of one C++ QQuick3DParticleAttractor.

  It is built on the cute 'QQuick3DParticleAffector', as Qt's
  QQuick3DParticleAttractor is built on Qt's QQuick3DParticleAffector, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleAttractor that has a ritual and that
  Python can call so far, 26 names in all: 'metaObject', 'tr',
  'positionVariation', 'shape', 'duration', 'durationVariation', 'hideAtEnd',
  'useCachedPositions', 'positionsAmount', 'setPositionVariation',
  'setShape', 'setDuration', 'setDurationVariation', 'setHideAtEnd',
  'setUseCachedPositions', 'setPositionsAmount', 'positionVariationChanged',
  'shapeChanged', 'durationChanged', 'durationVariationChanged',
  'hideAtEndChanged', 'useCachedPositionsChanged', 'positionsAmountChanged',
  'prepareToAffect', 'affectParticle', 'updateShapePositions'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DParticleAttractor that Python can read are attributes, 11 in all:
  'm_shape', 'm_shapePositionList', 'm_centerPos', 'm_particleTransform',
  'm_shapeDirty', 'm_duration', 'm_durationVariation', 'm_positionVariation',
  'm_hideAtEnd', 'm_useCachedPositions', 'm_positionsAmount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleAttractor::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleAttractor::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 31 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleAttractor is created at the first use, not by
    'QQuick3DParticleAttractor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleAttractor.
  - Qt tells when it has removed the C++ QQuick3DParticleAttractor. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QQuick3DParticleAttractor::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleattractor.html#tr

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
    #  QString QQuick3DParticleAttractor::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN25QQuick3DParticleAttractor2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleAttractor'
  #  The signals Qt declares in QQuick3DParticleAttractor, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'positionVariationChanged', 'shapeChanged', 'durationChanged',
      'durationVariationChanged', 'hideAtEndChanged',
      'useCachedPositionsChanged', 'positionsAmountChanged',
  )

  #  What C++ makes a QQuick3DParticleAttractor of, unasked, where a
  #  QQuick3DParticleAttractor is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuick3DParticleAttractor is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuick3DNode',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleAttractor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_shape = Field()
  m_shapePositionList = Field()
  m_centerPos = Field()
  m_particleTransform = Field()
  m_shapeDirty = Field()
  m_duration = Field()
  m_durationVariation = Field()
  m_positionVariation = Field()
  m_hideAtEnd = Field()
  m_useCachedPositions = Field()
  m_positionsAmount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shape.GET
  def _getM_shape(self) -> Optional[QQuick3DParticleAbstractShape]:
    """
    Reads Qt's data member 'QQuick3DParticleAbstractShape *
    QQuick3DParticleAttractor::m_shape'.
    """
    #  reads the data member QQuick3DParticleAbstractShape *
    #      QQuick3DParticleAttractor::m_shape
    address = self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor7m_shape',
    )
    from . import QQuick3DParticleAbstractShape
    return QQuick3DParticleAbstractShape._cuteAt(address)

  @m_shapePositionList.GET
  def _getM_shapePositionList(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QList<QVector3D>
    QQuick3DParticleAttractor::m_shapePositionList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleAttractor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QVector3D>
    #      QQuick3DParticleAttractor::m_shapePositionList
    address = self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor19m_shapePositionList',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_centerPos.GET
  def _getM_centerPos(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleAttractor::m_centerPos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleAttractor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleAttractor::m_centerPos
    address = self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor11m_centerPos',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_particleTransform.GET
  def _getM_particleTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QQuick3DParticleAttractor::m_particleTransform' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleAttractor. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QQuick3DParticleAttractor::m_particleTransform
    address = self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor19m_particleTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_shapeDirty.GET
  def _getM_shapeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleAttractor::m_shapeDirty'.
    """
    #  reads the data member bool QQuick3DParticleAttractor::m_shapeDirty
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor12m_shapeDirty',
    )

  @m_duration.GET
  def _getM_duration(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleAttractor::m_duration'.
    """
    #  reads the data member int QQuick3DParticleAttractor::m_duration
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor10m_duration',
    )

  @m_durationVariation.GET
  def _getM_durationVariation(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleAttractor::m_durationVariation'.
    """
    #  reads the data member int
    #      QQuick3DParticleAttractor::m_durationVariation
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor19m_durationVariation',
    )

  @m_positionVariation.GET
  def _getM_positionVariation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleAttractor::m_positionVariation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleAttractor. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleAttractor::m_positionVariation
    address = self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor19m_positionVariation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_hideAtEnd.GET
  def _getM_hideAtEnd(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleAttractor::m_hideAtEnd'.
    """
    #  reads the data member bool QQuick3DParticleAttractor::m_hideAtEnd
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor11m_hideAtEnd',
    )

  @m_useCachedPositions.GET
  def _getM_useCachedPositions(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleAttractor::m_useCachedPositions'.
    """
    #  reads the data member bool
    #      QQuick3DParticleAttractor::m_useCachedPositions
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor20m_useCachedPositions',
    )

  @m_positionsAmount.GET
  def _getM_positionsAmount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleAttractor::m_positionsAmount'.
    """
    #  reads the data member int QQuick3DParticleAttractor::m_positionsAmount
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleAttractor17m_positionsAmount',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleAttractor::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleAttractor::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def positionVariation(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleAttractor::positionVariation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#positionVariation

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleAttractor::positionVariation() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor17positionVariationEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def shape(self) -> Optional[QQuick3DParticleAbstractShape]:
    """
    Calls Qt's 'QQuick3DParticleAbstractShape
    *QQuick3DParticleAttractor::shape() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#shape

    Returns
    -------

    Optional[QQuick3DParticleAbstractShape]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleAbstractShape *QQuick3DParticleAttractor::shape()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor5shapeEv',
    )
    from . import QQuick3DParticleAbstractShape
    return QQuick3DParticleAbstractShape._cuteAt(address)

  def duration(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleAttractor::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#duration
    """
    #  int QQuick3DParticleAttractor::duration() const
    return self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor8durationEv',
    )

  def durationVariation(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleAttractor::durationVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#durationVariation
    """
    #  int QQuick3DParticleAttractor::durationVariation() const
    return self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor17durationVariationEv',
    )

  def hideAtEnd(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleAttractor::hideAtEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#hideAtEnd
    """
    #  bool QQuick3DParticleAttractor::hideAtEnd() const
    return self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor9hideAtEndEv',
    )

  def useCachedPositions(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleAttractor::useCachedPositions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#useCachedPositions
    """
    #  bool QQuick3DParticleAttractor::useCachedPositions() const
    return self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor18useCachedPositionsEv',
    )

  def positionsAmount(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleAttractor::positionsAmount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#positionsAmount
    """
    #  int QQuick3DParticleAttractor::positionsAmount() const
    return self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleAttractor15positionsAmountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shape.SET
  def _setM_shape(self, value: QQuick3DParticleAbstractShape) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleAbstractShape *
    QQuick3DParticleAttractor::m_shape'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticleAbstractShape
    if not isinstance(value, (QQuick3DParticleAbstractShape, NoneType)):
      raise TypeException(
          'm_shape', value, QQuick3DParticleAbstractShape, NoneType)
    #  writes the data member QQuick3DParticleAbstractShape *
    #      QQuick3DParticleAttractor::m_shape
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor7m_shape',
        self._addressOf(value),
    )

  @m_shapePositionList.SET
  def _setM_shapePositionList(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QList<QVector3D>
    QQuick3DParticleAttractor::m_shapePositionList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_shapePositionList', value, QList[QVector3D])
    #  writes the data member QList<QVector3D>
    #      QQuick3DParticleAttractor::m_shapePositionList
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor19m_shapePositionList',
        self._valueOf(value),
    )

  @m_centerPos.SET
  def _setM_centerPos(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleAttractor::m_centerPos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_centerPos', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleAttractor::m_centerPos
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor11m_centerPos',
        self._valueOf(value),
    )

  @m_particleTransform.SET
  def _setM_particleTransform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QQuick3DParticleAttractor::m_particleTransform'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_particleTransform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QQuick3DParticleAttractor::m_particleTransform
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor19m_particleTransform',
        self._valueOf(value),
    )

  @m_shapeDirty.SET
  def _setM_shapeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleAttractor::m_shapeDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shapeDirty', value, bool)
    #  writes the data member bool QQuick3DParticleAttractor::m_shapeDirty
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor12m_shapeDirty', value,
    )

  @m_duration.SET
  def _setM_duration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleAttractor::m_duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_duration', value, int)
    #  writes the data member int QQuick3DParticleAttractor::m_duration
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor10m_duration', value,
    )

  @m_durationVariation.SET
  def _setM_durationVariation(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleAttractor::m_durationVariation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_durationVariation', value, int)
    #  writes the data member int
    #      QQuick3DParticleAttractor::m_durationVariation
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor19m_durationVariation', value,
    )

  @m_positionVariation.SET
  def _setM_positionVariation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleAttractor::m_positionVariation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_positionVariation', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleAttractor::m_positionVariation
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor19m_positionVariation',
        self._valueOf(value),
    )

  @m_hideAtEnd.SET
  def _setM_hideAtEnd(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleAttractor::m_hideAtEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hideAtEnd', value, bool)
    #  writes the data member bool QQuick3DParticleAttractor::m_hideAtEnd
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor11m_hideAtEnd', value,
    )

  @m_useCachedPositions.SET
  def _setM_useCachedPositions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleAttractor::m_useCachedPositions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useCachedPositions', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleAttractor::m_useCachedPositions
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor20m_useCachedPositions',
        value,
    )

  @m_positionsAmount.SET
  def _setM_positionsAmount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleAttractor::m_positionsAmount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_positionsAmount', value, int)
    #  writes the data member int
    #      QQuick3DParticleAttractor::m_positionsAmount
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleAttractor17m_positionsAmount', value,
    )

  @overload(QVector3D)
  def setPositionVariation(self, positionVariation: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::setPositionVariation(const
    QVector3D &positionVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html

    Parameters
    ----------

    positionVariation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleAttractor::setPositionVariation(const QVector3D
    #      &positionVariation)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor20setPositionVariationERK9QVec'
        'tor3D',
        self._valueOf(positionVariation),
    )

  @overload(QQuick3DParticleAbstractShape)
  @overload(NoneType)
  def setShape(self, shape: Optional[QQuick3DParticleAbstractShape]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleAttractor::setShape(QQuick3DParticleAbstractShape
    *shape)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#setShape

    Parameters
    ----------

    shape : Optional[QQuick3DParticleAbstractShape]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleAttractor::setShape(QQuick3DParticleAbstractShape
    #      *shape)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor8setShapeEP29QQuick3DParticleA'
        'bstractShape',
        self._addressOf(shape),
    )

  @overload(int)
  def setDuration(self, duration: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::setDuration(int duration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#setDuration

    Parameters
    ----------

    duration : int
      Passed on as it is.
    """
    #  void QQuick3DParticleAttractor::setDuration(int duration)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor11setDurationEi', duration,
    )

  @overload(int)
  def setDurationVariation(self, durationVariation: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::setDurationVariation(int
    durationVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html

    Parameters
    ----------

    durationVariation : int
      Passed on as it is.
    """
    #  void QQuick3DParticleAttractor::setDurationVariation(int
    #      durationVariation)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor20setDurationVariationEi',
        durationVariation,
    )

  @overload(bool)
  def setHideAtEnd(self, hideAtEnd: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::setHideAtEnd(bool
    hideAtEnd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#setHideAtEnd

    Parameters
    ----------

    hideAtEnd : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleAttractor::setHideAtEnd(bool hideAtEnd)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor12setHideAtEndEb', hideAtEnd,
    )

  @overload(bool)
  def setUseCachedPositions(self, useCachedPositions: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::setUseCachedPositions(bool
    useCachedPositions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html

    Parameters
    ----------

    useCachedPositions : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleAttractor::setUseCachedPositions(bool
    #      useCachedPositions)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor21setUseCachedPositionsEb',
        useCachedPositions,
    )

  @overload(int)
  def setPositionsAmount(self, positionsAmount: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::setPositionsAmount(int
    positionsAmount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#setPositionsAmount

    Parameters
    ----------

    positionsAmount : int
      Passed on as it is.
    """
    #  void QQuick3DParticleAttractor::setPositionsAmount(int
    #      positionsAmount)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor18setPositionsAmountEi',
        positionsAmount,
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
  @overload(QQuick3DNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleAttractor::QQuick3DParticleAttractor(QQuick3DNode
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleAttractor::QQuick3DParticleAttractor(QQuick3DNode
    #      *parent)
    self._noteCreation(QQuick3DParticleAttractor, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN25QQuick3DParticleAttractorC1EP12QQuick3DNode',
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

  def positionVariationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::positionVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html
    """
    #  void QQuick3DParticleAttractor::positionVariationChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor24positionVariationChangedEv',
    )

  def shapeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::shapeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#shapeChanged
    """
    #  void QQuick3DParticleAttractor::shapeChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor12shapeChangedEv',
    )

  def durationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::durationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#durationChanged
    """
    #  void QQuick3DParticleAttractor::durationChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor15durationChangedEv',
    )

  def durationVariationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::durationVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html
    """
    #  void QQuick3DParticleAttractor::durationVariationChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor24durationVariationChangedEv',
    )

  def hideAtEndChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::hideAtEndChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#hideAtEndChanged
    """
    #  void QQuick3DParticleAttractor::hideAtEndChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor16hideAtEndChangedEv',
    )

  def useCachedPositionsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::useCachedPositionsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html
    """
    #  void QQuick3DParticleAttractor::useCachedPositionsChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor25useCachedPositionsChangedEv',
    )

  def positionsAmountChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::positionsAmountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html
    """
    #  void QQuick3DParticleAttractor::positionsAmountChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor22positionsAmountChangedEv',
    )

  def prepareToAffect(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::prepareToAffect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#prepareToAffect
    """
    #  void QQuick3DParticleAttractor::prepareToAffect()
    ritual = 'ritual_ZN25QQuick3DParticleAttractor15prepareToAffectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QQuick3DParticleAttractor15prepareToAffectEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DParticleData, QQuick3DParticleDataCurrent, float)
  @overload(QQuick3DParticleData, NoneType, float)
  def affectParticle(
      self,
      sd: QQuick3DParticleData,
      d: Optional[QQuick3DParticleDataCurrent],
      time: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::affectParticle(const
    QQuick3DParticleData &sd, QQuick3DParticleDataCurrent *d, float time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html#affectParticle

    Parameters
    ----------

    sd : QQuick3DParticleData
      Passed on as a value: Qt reads the C++ QQuick3DParticleData, which
      stays Python's own.

    d : Optional[QQuick3DParticleDataCurrent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    time : float
      Passed on as it is.
    """
    #  void QQuick3DParticleAttractor::affectParticle(const
    #      QQuick3DParticleData &sd, QQuick3DParticleDataCurrent *d, float
    #      time)
    ritual = (
        'ritual_ZN25QQuick3DParticleAttractor14affectParticleERK20QQuick3DP'
        'articleDataP27QQuick3DParticleDataCurrentf')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuick3DParticleAttractor14affectParticleERK20QQu'
          'ick3DParticleDataP27QQuick3DParticleDataCurrentf')
    self.uglySide.call(ritual, self._valueOf(sd), self._addressOf(d), time)

  def updateShapePositions(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAttractor::updateShapePositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleattractor.html
    """
    #  void QQuick3DParticleAttractor::updateShapePositions()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleAttractor20updateShapePositionsEv',
    )
