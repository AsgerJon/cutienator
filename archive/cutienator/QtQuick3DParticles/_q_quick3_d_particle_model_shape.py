"""
QQuick3DParticleModelShape binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlemodelshape_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleModelShape to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuick3DParticleAbstractShape

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QVector3D
  from ..QtQml import QQmlComponent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlComponent = WAIT['QQmlComponent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleModelShape(QQuick3DParticleAbstractShape):
  """
  The cute side of Qt's QQuick3DParticleModelShape: a plain Python object
  standing in front of one C++ QQuick3DParticleModelShape.

  It is built on the cute 'QQuick3DParticleAbstractShape', as Qt's
  QQuick3DParticleModelShape is built on Qt's QQuick3DParticleAbstractShape,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleModelShape that has a ritual and
  that Python can call so far, 14 names in all: 'metaObject', 'tr', 'fill',
  'delegate', 'setFill', 'setDelegate', 'getPosition', 'getSurfaceNormal',
  'fillChanged', 'delegateChanged', 'randomPositionModel', 'createModel',
  'clearModelVertexPositions', 'calculateModelVertexPositions'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DParticleModelShape that Python can read are attributes, 9 in all:
  'm_delegate', 'm_model', 'm_vertexPositions', 'm_modelTriangleAreasSum',
  'm_modelTriangleAreas', 'm_modelTriangleCenter', 'm_cachedNormal',
  'm_cachedIndex', 'm_fill'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleModelShape::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleModelShape::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleModelShape::~QQuick3DParticleModelShape()': the
    destructor: Python never removes a C++ QQuick3DParticleModelShape.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleModelShape is created at the first use, not by
    'QQuick3DParticleModelShape(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleModelShape.
  - Qt tells when it has removed the C++ QQuick3DParticleModelShape. Every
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
    Calls Qt's 'QString QQuick3DParticleModelShape::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#tr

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
    #  QString QQuick3DParticleModelShape::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN26QQuick3DParticleModelShape2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleModelShape'
  #  The signals Qt declares in QQuick3DParticleModelShape, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('fillChanged', 'delegateChanged')

  #  What C++ makes a QQuick3DParticleModelShape of, unasked, where a
  #  QQuick3DParticleModelShape is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuick3DParticleModelShape is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuick3DParticleModelShape Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleModelShape'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleModelShape, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_delegate = Field()
  m_model = Field()
  m_vertexPositions = Field()
  m_modelTriangleAreasSum = Field()
  m_modelTriangleAreas = Field()
  m_modelTriangleCenter = Field()
  m_cachedNormal = Field()
  m_cachedIndex = Field()
  m_fill = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_delegate.GET
  def _getM_delegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuick3DParticleModelShape::m_delegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQuick3DParticleModelShape::m_delegate
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape10m_delegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_model.GET
  def _getM_model(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuick3DParticleModelShape::m_model'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuick3DParticleModelShape::m_model
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape7m_model',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_vertexPositions.GET
  def _getM_vertexPositions(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QVector<QVector3D>
    QQuick3DParticleModelShape::m_vertexPositions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleModelShape. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QVector3D>
    #      QQuick3DParticleModelShape::m_vertexPositions
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape17m_vertexPositions',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_modelTriangleAreasSum.GET
  def _getM_modelTriangleAreasSum(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleModelShape::m_modelTriangleAreasSum'.
    """
    #  reads the data member float
    #      QQuick3DParticleModelShape::m_modelTriangleAreasSum
    return self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape23m_modelTriangleAreasSum',
    )

  @m_modelTriangleAreas.GET
  def _getM_modelTriangleAreas(self) -> QList['float']:
    """
    Reads Qt's data member 'QVector<float>
    QQuick3DParticleModelShape::m_modelTriangleAreas' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleModelShape. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<float>
    #      QQuick3DParticleModelShape::m_modelTriangleAreas
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape20m_modelTriangleAreas',
    )
    return QList['float']._cuteInside(address, self)

  @m_modelTriangleCenter.GET
  def _getM_modelTriangleCenter(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleModelShape::m_modelTriangleCenter' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleModelShape. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleModelShape::m_modelTriangleCenter
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape21m_modelTriangleCenter',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_cachedNormal.GET
  def _getM_cachedNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleModelShape::m_cachedNormal' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleModelShape. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleModelShape::m_cachedNormal
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape14m_cachedNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_cachedIndex.GET
  def _getM_cachedIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleModelShape::m_cachedIndex'.
    """
    #  reads the data member int QQuick3DParticleModelShape::m_cachedIndex
    return self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape13m_cachedIndex',
    )

  @m_fill.GET
  def _getM_fill(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleModelShape::m_fill'.
    """
    #  reads the data member bool QQuick3DParticleModelShape::m_fill
    return self.uglySide.call(
        'ritual_get_26QQuick3DParticleModelShape6m_fill',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleModelShape::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleModelShape::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleModelShape10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def fill(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleModelShape::fill() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#fill
    """
    #  bool QQuick3DParticleModelShape::fill() const
    return self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleModelShape4fillEv',
    )

  def delegate(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQuick3DParticleModelShape::delegate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#delegate

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQuick3DParticleModelShape::delegate() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleModelShape8delegateEv',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_delegate.SET
  def _setM_delegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuick3DParticleModelShape::m_delegate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('m_delegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuick3DParticleModelShape::m_delegate
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape10m_delegate',
        self._addressOf(value),
    )

  @m_model.SET
  def _setM_model(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuick3DParticleModelShape::m_model'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException('m_model', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuick3DParticleModelShape::m_model
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape7m_model',
        self._addressOf(value),
    )

  @m_vertexPositions.SET
  def _setM_vertexPositions(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QVector<QVector3D>
    QQuick3DParticleModelShape::m_vertexPositions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_vertexPositions', value, QList[QVector3D])
    #  writes the data member QVector<QVector3D>
    #      QQuick3DParticleModelShape::m_vertexPositions
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape17m_vertexPositions',
        self._valueOf(value),
    )

  @m_modelTriangleAreasSum.SET
  def _setM_modelTriangleAreasSum(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleModelShape::m_modelTriangleAreasSum'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_modelTriangleAreasSum', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleModelShape::m_modelTriangleAreasSum
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape23m_modelTriangleAreasSum',
        value,
    )

  @m_modelTriangleAreas.SET
  def _setM_modelTriangleAreas(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QVector<float>
    QQuick3DParticleModelShape::m_modelTriangleAreas'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_modelTriangleAreas', value, QList['float'])
    #  writes the data member QVector<float>
    #      QQuick3DParticleModelShape::m_modelTriangleAreas
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape20m_modelTriangleAreas',
        self._valueOf(value),
    )

  @m_modelTriangleCenter.SET
  def _setM_modelTriangleCenter(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleModelShape::m_modelTriangleCenter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_modelTriangleCenter', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleModelShape::m_modelTriangleCenter
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape21m_modelTriangleCenter',
        self._valueOf(value),
    )

  @m_cachedNormal.SET
  def _setM_cachedNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleModelShape::m_cachedNormal'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_cachedNormal', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleModelShape::m_cachedNormal
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape14m_cachedNormal',
        self._valueOf(value),
    )

  @m_cachedIndex.SET
  def _setM_cachedIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleModelShape::m_cachedIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cachedIndex', value, int)
    #  writes the data member int QQuick3DParticleModelShape::m_cachedIndex
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape13m_cachedIndex', value,
    )

  @m_fill.SET
  def _setM_fill(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleModelShape::m_fill'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fill', value, bool)
    #  writes the data member bool QQuick3DParticleModelShape::m_fill
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleModelShape6m_fill', value,
    )

  @overload(bool)
  def setFill(self, fill: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelShape::setFill(bool fill)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#setFill

    Parameters
    ----------

    fill : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleModelShape::setFill(bool fill)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape7setFillEb', fill,
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def setDelegate(self, delegate: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelShape::setDelegate(QQmlComponent
    *delegate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#setDelegate

    Parameters
    ----------

    delegate : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleModelShape::setDelegate(QQmlComponent *delegate)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape11setDelegateEP13QQmlComponen'
        't',
        self._addressOf(delegate),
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
    'QQuick3DParticleModelShape::QQuick3DParticleModelShape(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleModelShape::QQuick3DParticleModelShape(QObject
    #      *parent)
    self._noteCreation(QQuick3DParticleModelShape, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN26QQuick3DParticleModelShapeC1EP7QObject',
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

  @overload(int)
  def getPosition(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleModelShape::getPosition(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#getPosition

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleModelShape::getPosition(int particleIndex)
    ritual = 'ritual_ZN26QQuick3DParticleModelShape11getPositionEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuick3DParticleModelShape11getPositionEi'
    address = self.uglySide.call(ritual, particleIndex)
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(int)
  def getSurfaceNormal(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleModelShape::getSurfaceNormal(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#getSurfaceNormal

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleModelShape::getSurfaceNormal(int
    #      particleIndex)
    ritual = 'ritual_ZN26QQuick3DParticleModelShape16getSurfaceNormalEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuick3DParticleModelShape16getSurfaceNormalEi')
    address = self.uglySide.call(ritual, particleIndex)
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def fillChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelShape::fillChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#fillChanged
    """
    #  void QQuick3DParticleModelShape::fillChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape11fillChangedEv',
    )

  def delegateChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelShape::delegateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#delegateChanged
    """
    #  void QQuick3DParticleModelShape::delegateChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape15delegateChangedEv',
    )

  @overload(int)
  def randomPositionModel(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleModelShape::randomPositionModel(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleModelShape::randomPositionModel(int
    #      particleIndex)
    address = self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape19randomPositionModelEi',
        particleIndex,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def createModel(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelShape::createModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html#createModel
    """
    #  void QQuick3DParticleModelShape::createModel()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape11createModelEv',
    )

  def clearModelVertexPositions(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelShape::clearModelVertexPositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html
    """
    #  void QQuick3DParticleModelShape::clearModelVertexPositions()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape25clearModelVertexPositionsEv',
    )

  def calculateModelVertexPositions(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelShape::calculateModelVertexPositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelshape.html
    """
    #  void QQuick3DParticleModelShape::calculateModelVertexPositions()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleModelShape29calculateModelVertexPositio'
        'nsEv',
    )
