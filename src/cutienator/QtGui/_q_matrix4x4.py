"""
QMatrix4x4 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qmatrix4x4.h, Qt 6.12.0. Changes made here are lost, save
#  'normalMatrix', 'toGenericMatrix', written by hand on 2026-12-07 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QDebug, QPoint, QPointF, QRect, QRectF
  from . import QQuaternion, QTransform, QVector3D, QVector4D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QQuaternion = WAIT['QQuaternion']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QTransform = WAIT['QTransform']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']


class QMatrix4x4(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMatrix4x4: a plain Python object standing in front
  of one C++ QMatrix4x4.

  C++ hands a QMatrix4x4 around as a copy, so every C++ QMatrix4x4 behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMatrix4x4 that has a ritual and that Python can
  call so far, 48 names in all: '__call__', 'column', 'setColumn', 'row',
  'setRow', 'isAffine', 'isIdentity', 'setToIdentity', 'fill', 'determinant',
  'inverted', 'transposed', '__iadd__', '__isub__', '__imul__',
  '__itruediv__', '__eq__', '__ne__', '__add__', '__sub__', '__mul__',
  '__rmul__', '__neg__', '__truediv__', 'scale', 'translate', 'rotate',
  'ortho', 'frustum', 'perspective', 'lookAt', 'viewport', 'flipCoordinates',
  'copyDataTo', 'toTransform', 'map', 'mapVector', 'mapRect', 'data',
  'constData', 'optimize', '__rlshift__', 'projectedRotate', 'flags',
  'orthonormalInverse', 'toGenericMatrix_impl', 'normalMatrix',
  'toGenericMatrix'. It can be made from Python, in 7 ways; see
  '__init__'. The data members of Qt's QMatrix4x4 that Python can read are
  attributes, 1 in all: 'flagBits'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant QMatrix4x4::operator QVariant() const': an operator Python
    has no name for.
  - Qt's 'QMatrix4x4::~QMatrix4x4()': the destructor: Python removes its C++
    QMatrix4x4 by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 86 functions Qt declares: 1 a template; 2 takes or gives a type
  that cannot be passed yet; 1 written with the class 'QVector3D', which
  declares it as well and stands first in it; 1 written with the class
  'QVector4D', which declares it as well and stands first in it. Qt's
  other template, 'toGenericMatrix', is written by hand on the rituals of
  its specializations, added by hand.

  What to expect
  --------------

  - The C++ QMatrix4x4 is created at the first use, not by 'QMatrix4x4(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMatrix4x4 back gives a copy the ritual made for
    Python, in a new cute QMatrix4x4.
  - Qt's function template 'toGenericMatrix<N, M>()' takes its two sizes
    as arguments, 'matrix.toGenericMatrix(3, 3)', and gives a QMatrix3x3;
    other sizes raise 'NotImplementedError', naming the class Qt would
    give, which has no cute class yet.
  """

  #  The enums Qt writes inside QMatrix4x4, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QMatrix4x4::Flag' of Qt, with the 7 names Qt gives in it.
    Qt names the type of its combinations 'QMatrix4x4::Flags'.
    """

    Identity = 0x0
    Translation = 0x1
    Scale = 0x2
    Rotation2D = 0x4
    Rotation = 0x8
    Perspective = 0x10
    General = 0x1f

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMatrix4x4'

  #  What C++ makes a QMatrix4x4 of, unasked, where a QMatrix4x4 is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QMatrix4x4 is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QTransform',)

  #  Qt's '~QMatrix4x4()'. Naming it makes this a value class: Python owns
  #  every C++ QMatrix4x4 behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QMatrix4x4D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMatrix4x4, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  flagBits = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flagBits.GET
  def _getFlagBits(self) -> Flags:
    """
    Reads Qt's data member 'QMatrix4x4::Flags QMatrix4x4::flagBits'.
    """
    #  reads the data member Flags QMatrix4x4::flagBits
    return QMatrix4x4.Flags(self.uglySide.call(
        'ritual_get_10QMatrix4x48flagBits',
    ))

  @overload(int)
  def column(self, index: int) -> QVector4D:
    """
    Calls Qt's 'QVector4D QMatrix4x4::column(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#column

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QMatrix4x4::column(int index) const
    address = self.uglySide.call('ritual_ZNK10QMatrix4x46columnEi', index)
    from . import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(int)
  def row(self, index: int) -> QVector4D:
    """
    Calls Qt's 'QVector4D QMatrix4x4::row(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#row

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QMatrix4x4::row(int index) const
    address = self.uglySide.call('ritual_ZNK10QMatrix4x43rowEi', index)
    from . import QVector4D
    return QVector4D._cuteOwning(address)

  def isAffine(self) -> bool:
    """
    Calls Qt's 'bool QMatrix4x4::isAffine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#isAffine
    """
    #  bool QMatrix4x4::isAffine() const
    return self.uglySide.call('ritual_ZNK10QMatrix4x48isAffineEv')

  def isIdentity(self) -> bool:
    """
    Calls Qt's 'bool QMatrix4x4::isIdentity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#isIdentity
    """
    #  bool QMatrix4x4::isIdentity() const
    return self.uglySide.call('ritual_ZNK10QMatrix4x410isIdentityEv')

  def determinant(self) -> float:
    """
    Calls Qt's 'double QMatrix4x4::determinant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#determinant
    """
    #  double QMatrix4x4::determinant() const
    return self.uglySide.call('ritual_ZNK10QMatrix4x411determinantEv')

  def inverted(self) -> Tuple[QMatrix4x4, bool]:
    """
    Calls Qt's 'QMatrix4x4 QMatrix4x4::inverted(bool *invertible) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#inverted

    Returns
    -------

    Tuple[QMatrix4x4, bool]
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
      Then what Qt left in 'invertible'.
    """
    #  QMatrix4x4 QMatrix4x4::inverted(bool *invertible) const
    invertible = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x48invertedEPb', ctypes.addressof(invertible),
    )
    given = QMatrix4x4._cuteOwning(address)
    return given, invertible.value

  def transposed(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QMatrix4x4::transposed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#transposed

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QMatrix4x4::transposed() const
    address = self.uglySide.call('ritual_ZNK10QMatrix4x410transposedEv')
    return QMatrix4x4._cuteOwning(address)

  @overload()
  def toTransform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QMatrix4x4::toTransform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#toTransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QMatrix4x4::toTransform() const
    address = self.uglySide.call('ritual_ZNK10QMatrix4x411toTransformEv')
    from . import QTransform
    return QTransform._cuteOwning(address)

  @overload(float)
  def toTransform(self, distanceToPlane: float) -> QTransform:
    """
    Calls Qt's 'QTransform QMatrix4x4::toTransform(float distanceToPlane)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#toTransform

    Parameters
    ----------

    distanceToPlane : float
      Passed on as it is.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QMatrix4x4::toTransform(float distanceToPlane) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x411toTransformEf', distanceToPlane,
    )
    from . import QTransform
    return QTransform._cuteOwning(address)

  @overload(QPoint)
  def map(self, point: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint QMatrix4x4::map(const QPoint &point) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#map

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QMatrix4x4::map(const QPoint &point) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x43mapERK6QPoint', self._valueOf(point),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QPointF)
  def map(self, point: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF QMatrix4x4::map(const QPointF &point) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#map

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QMatrix4x4::map(const QPointF &point) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x43mapERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QVector3D)
  def map(self, point: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QMatrix4x4::map(const QVector3D &point) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#map

    Parameters
    ----------

    point : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QMatrix4x4::map(const QVector3D &point) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x43mapERK9QVector3D', self._valueOf(point),
    )
    from . import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QVector4D)
  def map(self, point: QVector4D) -> QVector4D:
    """
    Calls Qt's 'QVector4D QMatrix4x4::map(const QVector4D &point) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#map

    Parameters
    ----------

    point : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QMatrix4x4::map(const QVector4D &point) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x43mapERK9QVector4D', self._valueOf(point),
    )
    from . import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(QVector3D)
  def mapVector(self, vector: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QMatrix4x4::mapVector(const QVector3D &vector)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#mapVector

    Parameters
    ----------

    vector : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QMatrix4x4::mapVector(const QVector3D &vector) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x49mapVectorERK9QVector3D',
        self._valueOf(vector),
    )
    from . import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QRect)
  def mapRect(self, rect: QRect) -> QRect:
    """
    Calls Qt's 'QRect QMatrix4x4::mapRect(const QRect &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#mapRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QMatrix4x4::mapRect(const QRect &rect) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x47mapRectERK5QRect', self._valueOf(rect),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRectF)
  def mapRect(self, rect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QMatrix4x4::mapRect(const QRectF &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#mapRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QMatrix4x4::mapRect(const QRectF &rect) const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x47mapRectERK6QRectF', self._valueOf(rect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'const float *QMatrix4x4::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const float *', as a number; None when Qt
      gave back no address.
    """
    #  const float *QMatrix4x4::data() const
    return self.uglySide.call('ritual_ZNK10QMatrix4x44dataEv')

  def constData(self) -> Optional[int]:
    """
    Calls Qt's 'const float *QMatrix4x4::constData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#constData

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const float *', as a number; None when Qt
      gave back no address.
    """
    #  const float *QMatrix4x4::constData() const
    return self.uglySide.call('ritual_ZNK10QMatrix4x49constDataEv')

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QMatrix4x4::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QMatrix4x4::flags() const
    return QMatrix4x4.Flags(self.uglySide.call(
        'ritual_ZNK10QMatrix4x45flagsEv',
    ))

  def orthonormalInverse(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QMatrix4x4::orthonormalInverse() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#orthonormalInverse

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QMatrix4x4::orthonormalInverse() const
    address = self.uglySide.call(
        'ritual_ZNK10QMatrix4x418orthonormalInverseEv',
    )
    return QMatrix4x4._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flagBits.SET
  def _setFlagBits(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QMatrix4x4::Flags QMatrix4x4::flagBits'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMatrix4x4.Flags):
      raise TypeException('flagBits', value, QMatrix4x4.Flags)
    #  writes the data member Flags QMatrix4x4::flagBits
    self.uglySide.call('ritual_set_10QMatrix4x48flagBits', value.value)

  @overload(int, QVector4D)
  def setColumn(self, index: int, value: QVector4D) -> None:
    """
    Calls Qt's 'void QMatrix4x4::setColumn(int index, const QVector4D
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#setColumn

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  void QMatrix4x4::setColumn(int index, const QVector4D &value)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x49setColumnEiRK9QVector4D',
        index, self._valueOf(value),
    )

  @overload(int, QVector4D)
  def setRow(self, index: int, value: QVector4D) -> None:
    """
    Calls Qt's 'void QMatrix4x4::setRow(int index, const QVector4D &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#setRow

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  void QMatrix4x4::setRow(int index, const QVector4D &value)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x46setRowEiRK9QVector4D',
        index, self._valueOf(value),
    )

  def setToIdentity(self) -> None:
    """
    Calls Qt's 'void QMatrix4x4::setToIdentity()'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#setToIdentity
    """
    #  void QMatrix4x4::setToIdentity()
    self.uglySide.call('ritual_ZN10QMatrix4x413setToIdentityEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMatrix4x4:
    """
    Gives a new QMatrix4x4 made by Qt's copy constructor: a C++ QMatrix4x4 of
    its own, which Python owns, holding what this one holds.
    """
    return QMatrix4x4(self)

  def __deepcopy__(self, memo: dict) -> QMatrix4x4:
    """As '__copy__': C++ copies a QMatrix4x4 whole."""
    return QMatrix4x4(self)

  @overload(int, int)
  def __call__(self, row: int, column: int) -> float:
    """
    Calls Qt's 'const float &QMatrix4x4::operator()(int row, int column)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator()

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.
    """
    #  const float &QMatrix4x4::operator()(int row, int column) const
    return self.uglySide.call('ritual_ZNK10QMatrix4x4clEii', row, column)

  @overload(THIS)
  def __iadd__(self, other: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 &QMatrix4x4::operator+=(const QMatrix4x4 &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator+=

    Parameters
    ----------

    other : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  QMatrix4x4 &QMatrix4x4::operator+=(const QMatrix4x4 &other)
    self.uglySide.call('ritual_ZN10QMatrix4x4pLERKS_', self._valueOf(other))
    return self

  @overload.fallback
  def __iadd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __isub__(self, other: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 &QMatrix4x4::operator-=(const QMatrix4x4 &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator-=

    Parameters
    ----------

    other : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  QMatrix4x4 &QMatrix4x4::operator-=(const QMatrix4x4 &other)
    self.uglySide.call('ritual_ZN10QMatrix4x4mIERKS_', self._valueOf(other))
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __imul__(self, other: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 &QMatrix4x4::operator*=(const QMatrix4x4 &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*=

    Parameters
    ----------

    other : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  QMatrix4x4 &QMatrix4x4::operator*=(const QMatrix4x4 &other)
    self.uglySide.call('ritual_ZN10QMatrix4x4mLERKS_', self._valueOf(other))
    return self

  @overload(float)
  def __imul__(self, factor: float) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 &QMatrix4x4::operator*=(float factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*=

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  QMatrix4x4 &QMatrix4x4::operator*=(float factor)
    self.uglySide.call('ritual_ZN10QMatrix4x4mLEf', factor)
    return self

  @overload.fallback
  def __imul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __itruediv__(self, divisor: float) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 &QMatrix4x4::operator/=(float divisor)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator/=

    Parameters
    ----------

    divisor : float
      Passed on as it is.
    """
    #  QMatrix4x4 &QMatrix4x4::operator/=(float divisor)
    self.uglySide.call('ritual_ZN10QMatrix4x4dVEf', divisor)
    return self

  @overload.fallback
  def __itruediv__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, other: QMatrix4x4) -> bool:
    """
    Calls Qt's 'bool QMatrix4x4::operator==(const QMatrix4x4 &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator==

    Parameters
    ----------

    other : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  bool QMatrix4x4::operator==(const QMatrix4x4 &other) const
    return self.uglySide.call(
        'ritual_ZNK10QMatrix4x4eqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QMatrix4x4) -> bool:
    """
    Calls Qt's 'bool QMatrix4x4::operator!=(const QMatrix4x4 &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator!=

    Parameters
    ----------

    other : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  bool QMatrix4x4::operator!=(const QMatrix4x4 &other) const
    return self.uglySide.call(
        'ritual_ZNK10QMatrix4x4neERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __add__(self, m2: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 operator+(const QMatrix4x4 &m1, const QMatrix4x4
    &m2)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator+

    Parameters
    ----------

    m2 : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 operator+(const QMatrix4x4 &m1, const QMatrix4x4 &m2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZplRK10QMatrix4x4S1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(m2),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __sub__(self, m2: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 operator-(const QMatrix4x4 &m1, const QMatrix4x4
    &m2)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator-

    Parameters
    ----------

    m2 : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 operator-(const QMatrix4x4 &m1, const QMatrix4x4 &m2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmiRK10QMatrix4x4S1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(m2),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __mul__(self, m2: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 operator*(const QMatrix4x4 &m1, const QMatrix4x4
    &m2)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    m2 : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 operator*(const QMatrix4x4 &m1, const QMatrix4x4 &m2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK10QMatrix4x4S1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(m2),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload(QVector3D)
  def __mul__(self, vector: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D operator*(const QMatrix4x4 &matrix, const QVector3D
    &vector)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    vector : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D operator*(const QMatrix4x4 &matrix, const QVector3D &vector)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK10QMatrix4x4RK9QVector3D',
        CuteMixin._valueOf(self), CuteMixin._valueOf(vector),
    )
    from . import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QVector4D)
  def __mul__(self, vector: QVector4D) -> QVector4D:
    """
    Calls Qt's 'QVector4D operator*(const QMatrix4x4 &matrix, const QVector4D
    &vector)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    vector : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D operator*(const QMatrix4x4 &matrix, const QVector4D &vector)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK10QMatrix4x4RK9QVector4D',
        CuteMixin._valueOf(self), CuteMixin._valueOf(vector),
    )
    from . import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(QPoint)
  def __mul__(self, point: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint operator*(const QMatrix4x4 &matrix, const QPoint
    &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint operator*(const QMatrix4x4 &matrix, const QPoint &point)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK10QMatrix4x4RK6QPoint',
        CuteMixin._valueOf(self), CuteMixin._valueOf(point),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QPointF)
  def __mul__(self, point: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF operator*(const QMatrix4x4 &matrix, const QPointF
    &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF operator*(const QMatrix4x4 &matrix, const QPointF &point)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK10QMatrix4x4RK7QPointF',
        CuteMixin._valueOf(self), CuteMixin._valueOf(point, 'QPointF'),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(float)
  def __mul__(self, factor: float) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 operator*(const QMatrix4x4 &matrix, float
    factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    factor : float
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 operator*(const QMatrix4x4 &matrix, float factor)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK10QMatrix4x4f',
        CuteMixin._valueOf(self), factor,
    )
    return QMatrix4x4._cuteOwning(address)

  @overload.fallback
  def __mul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QPoint)
  def __rmul__(self, point: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint operator*(const QPoint &point, const QMatrix4x4
    &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint operator*(const QPoint &point, const QMatrix4x4 &matrix)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK6QPointRK10QMatrix4x4',
        CuteMixin._valueOf(point), CuteMixin._valueOf(self),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QPointF)
  def __rmul__(self, point: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF operator*(const QPointF &point, const QMatrix4x4
    &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF operator*(const QPointF &point, const QMatrix4x4 &matrix)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK7QPointFRK10QMatrix4x4',
        CuteMixin._valueOf(point, 'QPointF'), CuteMixin._valueOf(self),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(float)
  def __rmul__(self, factor: float) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 operator*(float factor, const QMatrix4x4
    &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator*

    Parameters
    ----------

    factor : float
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 operator*(float factor, const QMatrix4x4 &matrix)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlfRK10QMatrix4x4',
        factor, CuteMixin._valueOf(self),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload.fallback
  def __rmul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __neg__(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 operator-(const QMatrix4x4 &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator-

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 operator-(const QMatrix4x4 &matrix)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZngRK10QMatrix4x4', CuteMixin._valueOf(self),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload(float)
  def __truediv__(self, divisor: float) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 operator/(const QMatrix4x4 &matrix, float
    divisor)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator/

    Parameters
    ----------

    divisor : float
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 operator/(const QMatrix4x4 &matrix, float divisor)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZdvRK10QMatrix4x4f',
        CuteMixin._valueOf(self), divisor,
    )
    return QMatrix4x4._cuteOwning(address)

  @overload.fallback
  def __truediv__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, dbg: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug dbg, const QMatrix4x4 &m)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#operator<<

    Parameters
    ----------

    dbg : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug dbg, const QMatrix4x4 &m)
    address = Rituals.callFrom(
        'QtGui', 'ritual_Zls6QDebugRK10QMatrix4x4',
        CuteMixin._valueOf(dbg), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMatrix4x4::QMatrix4x4()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#QMatrix4x4
    """
    #  QMatrix4x4::QMatrix4x4()
    self._noteCreation(QMatrix4x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMatrix4x4C1Ev',
    ))

  @overload(Qt.Initialization)
  def __init__(self, a0: Qt.Initialization) -> None:
    """
    Notes what was given, for Qt's 'QMatrix4x4::QMatrix4x4(Qt::Initialization
    a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#QMatrix4x4

    Parameters
    ----------

    a0 : Qt.Initialization
      Passed on as its number.
    """
    #  QMatrix4x4::QMatrix4x4(Qt::Initialization a0)
    self._noteCreation(QMatrix4x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMatrix4x4C1EN2Qt14InitializationE', a0.value,
    ))

  @overload(
      float, float, float, float, float, float, float, float, float, float,
      float, float, float, float, float, float,
  )
  def __init__(
      self,
      m11: float,
      m12: float,
      m13: float,
      m14: float,
      m21: float,
      m22: float,
      m23: float,
      m24: float,
      m31: float,
      m32: float,
      m33: float,
      m34: float,
      m41: float,
      m42: float,
      m43: float,
      m44: float,
  ) -> None:
    """
    Notes what was given, for Qt's 'QMatrix4x4::QMatrix4x4(float m11, float
    m12, float m13, float m14, float m21, float m22, float m23, float m24,
    float m31, float m32, float m33, float m34, float m41, float m42, float
    m43, float m44)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#QMatrix4x4

    Parameters
    ----------

    m11 : float
      Passed on as it is.

    m12 : float
      Passed on as it is.

    m13 : float
      Passed on as it is.

    m14 : float
      Passed on as it is.

    m21 : float
      Passed on as it is.

    m22 : float
      Passed on as it is.

    m23 : float
      Passed on as it is.

    m24 : float
      Passed on as it is.

    m31 : float
      Passed on as it is.

    m32 : float
      Passed on as it is.

    m33 : float
      Passed on as it is.

    m34 : float
      Passed on as it is.

    m41 : float
      Passed on as it is.

    m42 : float
      Passed on as it is.

    m43 : float
      Passed on as it is.

    m44 : float
      Passed on as it is.
    """
    #  QMatrix4x4::QMatrix4x4(float m11, float m12, float m13, float m14,
    #      float m21, float m22, float m23, float m24, float m31, float m32,
    #      float m33, float m34, float m41, float m42, float m43, float m44)
    self._noteCreation(QMatrix4x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMatrix4x4C1Effffffffffffffff',
        m11, m12, m13, m14, m21, m22, m23, m24, m31, m32, m33, m34, m41, m42,
        m43, m44,
    ))

  @overload(QTransform)
  def __init__(self, transform: QTransform) -> None:
    """
    Notes what was given, for Qt's 'QMatrix4x4::QMatrix4x4(const QTransform
    &transform)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#QMatrix4x4

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QMatrix4x4::QMatrix4x4(const QTransform &transform)
    self._noteCreation(QMatrix4x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMatrix4x4C1ERK10QTransform',
        self._valueOf(transform),
    ))

  @overload(THIS)
  def __init__(self, other: QMatrix4x4) -> None:
    """
    Notes what was given, for Qt's 'QMatrix4x4::QMatrix4x4(const QMatrix4x4
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#QMatrix4x4

    Parameters
    ----------

    other : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  QMatrix4x4::QMatrix4x4(const QMatrix4x4 &other)
    self._noteCreation(QMatrix4x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMatrix4x4C1ERKS_', self._valueOf(other),
    ))

  @overload(object)
  def __init__(self, values: object) -> None:
    """
    Notes what was given, for Qt's 'QMatrix4x4::QMatrix4x4(const float
    *values)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#QMatrix4x4

    Parameters
    ----------

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  QMatrix4x4::QMatrix4x4(const float *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self._noteCreation(QMatrix4x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMatrix4x4C1EPKf', values[0],
    ))

  @overload(object, int, int)
  def __init__(self, values: object, cols: int, rows: int) -> None:
    """
    Notes what was given, for Qt's 'QMatrix4x4::QMatrix4x4(const float
    *values, int cols, int rows)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#QMatrix4x4

    Parameters
    ----------

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    cols : int
      Passed on as it is.

    rows : int
      Passed on as it is.
    """
    #  QMatrix4x4::QMatrix4x4(const float *values, int cols, int rows)
    values = self._memoryOf(values, ctypes.c_float, False)
    self._noteCreation(QMatrix4x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMatrix4x4C1EPKfii', values[0], cols, rows,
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

  @overload(float)
  def fill(self, value: float) -> None:
    """
    Calls Qt's 'void QMatrix4x4::fill(float value)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#fill

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QMatrix4x4::fill(float value)
    self.uglySide.call('ritual_ZN10QMatrix4x44fillEf', value)

  @overload(QVector3D)
  def scale(self, vector: QVector3D) -> None:
    """
    Calls Qt's 'void QMatrix4x4::scale(const QVector3D &vector)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#scale

    Parameters
    ----------

    vector : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QMatrix4x4::scale(const QVector3D &vector)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x45scaleERK9QVector3D', self._valueOf(vector),
    )

  @overload(float, float)
  def scale(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QMatrix4x4::scale(float x, float y)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#scale

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QMatrix4x4::scale(float x, float y)
    self.uglySide.call('ritual_ZN10QMatrix4x45scaleEff', x, y)

  @overload(float, float, float)
  def scale(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QMatrix4x4::scale(float x, float y, float z)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#scale

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QMatrix4x4::scale(float x, float y, float z)
    self.uglySide.call('ritual_ZN10QMatrix4x45scaleEfff', x, y, z)

  @overload(float)
  def scale(self, factor: float) -> None:
    """
    Calls Qt's 'void QMatrix4x4::scale(float factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#scale

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  void QMatrix4x4::scale(float factor)
    self.uglySide.call('ritual_ZN10QMatrix4x45scaleEf', factor)

  @overload(QVector3D)
  def translate(self, vector: QVector3D) -> None:
    """
    Calls Qt's 'void QMatrix4x4::translate(const QVector3D &vector)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#translate

    Parameters
    ----------

    vector : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QMatrix4x4::translate(const QVector3D &vector)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x49translateERK9QVector3D',
        self._valueOf(vector),
    )

  @overload(float, float)
  def translate(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QMatrix4x4::translate(float x, float y)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#translate

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QMatrix4x4::translate(float x, float y)
    self.uglySide.call('ritual_ZN10QMatrix4x49translateEff', x, y)

  @overload(float, float, float)
  def translate(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QMatrix4x4::translate(float x, float y, float z)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#translate

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QMatrix4x4::translate(float x, float y, float z)
    self.uglySide.call('ritual_ZN10QMatrix4x49translateEfff', x, y, z)

  @overload(float, QVector3D)
  def rotate(self, angle: float, vector: QVector3D) -> None:
    """
    Calls Qt's 'void QMatrix4x4::rotate(float angle, const QVector3D
    &vector)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#rotate

    Parameters
    ----------

    angle : float
      Passed on as it is.

    vector : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QMatrix4x4::rotate(float angle, const QVector3D &vector)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x46rotateEfRK9QVector3D',
        angle, self._valueOf(vector),
    )

  @overload(float, float, float)
  @overload(float, float, float, float)
  def rotate(self, angle: float, x: float, y: float, z: float = 0.0) -> None:
    """
    Calls Qt's 'void QMatrix4x4::rotate(float angle, float x, float y, float
    z)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#rotate

    Parameters
    ----------

    angle : float
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  void QMatrix4x4::rotate(float angle, float x, float y, float z)
    self.uglySide.call('ritual_ZN10QMatrix4x46rotateEffff', angle, x, y, z)

  @overload(QQuaternion)
  def rotate(self, quaternion: QQuaternion) -> None:
    """
    Calls Qt's 'void QMatrix4x4::rotate(const QQuaternion &quaternion)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#rotate

    Parameters
    ----------

    quaternion : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void QMatrix4x4::rotate(const QQuaternion &quaternion)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x46rotateERK11QQuaternion',
        self._valueOf(quaternion),
    )

  @overload(QRect)
  def ortho(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QMatrix4x4::ortho(const QRect &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#ortho

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QMatrix4x4::ortho(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x45orthoERK5QRect', self._valueOf(rect),
    )

  @overload(QRectF)
  def ortho(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QMatrix4x4::ortho(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#ortho

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QMatrix4x4::ortho(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x45orthoERK6QRectF', self._valueOf(rect),
    )

  @overload(float, float, float, float, float, float)
  def ortho(
      self,
      left: float,
      right: float,
      bottom: float,
      top: float,
      nearPlane: float,
      farPlane: float,
  ) -> None:
    """
    Calls Qt's 'void QMatrix4x4::ortho(float left, float right, float bottom,
    float top, float nearPlane, float farPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#ortho

    Parameters
    ----------

    left : float
      Passed on as it is.

    right : float
      Passed on as it is.

    bottom : float
      Passed on as it is.

    top : float
      Passed on as it is.

    nearPlane : float
      Passed on as it is.

    farPlane : float
      Passed on as it is.
    """
    #  void QMatrix4x4::ortho(float left, float right, float bottom, float
    #      top, float nearPlane, float farPlane)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x45orthoEffffff',
        left, right, bottom, top, nearPlane, farPlane,
    )

  @overload(float, float, float, float, float, float)
  def frustum(
      self,
      left: float,
      right: float,
      bottom: float,
      top: float,
      nearPlane: float,
      farPlane: float,
  ) -> None:
    """
    Calls Qt's 'void QMatrix4x4::frustum(float left, float right, float
    bottom, float top, float nearPlane, float farPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#frustum

    Parameters
    ----------

    left : float
      Passed on as it is.

    right : float
      Passed on as it is.

    bottom : float
      Passed on as it is.

    top : float
      Passed on as it is.

    nearPlane : float
      Passed on as it is.

    farPlane : float
      Passed on as it is.
    """
    #  void QMatrix4x4::frustum(float left, float right, float bottom, float
    #      top, float nearPlane, float farPlane)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x47frustumEffffff',
        left, right, bottom, top, nearPlane, farPlane,
    )

  @overload(float, float, float, float)
  def perspective(
      self,
      verticalAngle: float,
      aspectRatio: float,
      nearPlane: float,
      farPlane: float,
  ) -> None:
    """
    Calls Qt's 'void QMatrix4x4::perspective(float verticalAngle, float
    aspectRatio, float nearPlane, float farPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#perspective

    Parameters
    ----------

    verticalAngle : float
      Passed on as it is.

    aspectRatio : float
      Passed on as it is.

    nearPlane : float
      Passed on as it is.

    farPlane : float
      Passed on as it is.
    """
    #  void QMatrix4x4::perspective(float verticalAngle, float aspectRatio,
    #      float nearPlane, float farPlane)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x411perspectiveEffff',
        verticalAngle, aspectRatio, nearPlane, farPlane,
    )

  @overload(QVector3D, QVector3D, QVector3D)
  def lookAt(self, eye: QVector3D, center: QVector3D, up: QVector3D) -> None:
    """
    Calls Qt's 'void QMatrix4x4::lookAt(const QVector3D &eye, const QVector3D
    &center, const QVector3D &up)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#lookAt

    Parameters
    ----------

    eye : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    center : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    up : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QMatrix4x4::lookAt(const QVector3D &eye, const QVector3D &center,
    #      const QVector3D &up)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x46lookAtERK9QVector3DS2_S2_',
        self._valueOf(eye), self._valueOf(center), self._valueOf(up),
    )

  @overload(QRectF)
  def viewport(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QMatrix4x4::viewport(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#viewport

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QMatrix4x4::viewport(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x48viewportERK6QRectF', self._valueOf(rect),
    )

  @overload(float, float, float, float)
  @overload(float, float, float, float, float)
  @overload(float, float, float, float, float, float)
  def viewport(
      self,
      left: float,
      bottom: float,
      width: float,
      height: float,
      nearPlane: float = 0.0,
      farPlane: float = 1.0,
  ) -> None:
    """
    Calls Qt's 'void QMatrix4x4::viewport(float left, float bottom, float
    width, float height, float nearPlane, float farPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#viewport

    Parameters
    ----------

    left : float
      Passed on as it is.

    bottom : float
      Passed on as it is.

    width : float
      Passed on as it is.

    height : float
      Passed on as it is.

    nearPlane : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    farPlane : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.
    """
    #  void QMatrix4x4::viewport(float left, float bottom, float width, float
    #      height, float nearPlane, float farPlane)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x48viewportEffffff',
        left, bottom, width, height, nearPlane, farPlane,
    )

  def flipCoordinates(self) -> None:
    """
    Calls Qt's 'void QMatrix4x4::flipCoordinates()'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#flipCoordinates
    """
    #  void QMatrix4x4::flipCoordinates()
    self.uglySide.call('ritual_ZN10QMatrix4x415flipCoordinatesEv')

  def copyDataTo(self) -> float:
    """
    Calls Qt's 'void QMatrix4x4::copyDataTo(float *values) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#copyDataTo

    Returns
    -------

    float
      What Qt left in 'values', in that order.
    """
    #  void QMatrix4x4::copyDataTo(float *values) const
    values = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK10QMatrix4x410copyDataToEPf', ctypes.addressof(values),
    )
    return values.value

  def optimize(self) -> None:
    """
    Calls Qt's 'void QMatrix4x4::optimize()'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#optimize
    """
    #  void QMatrix4x4::optimize()
    self.uglySide.call('ritual_ZN10QMatrix4x48optimizeEv')

  @overload(float, float, float, float, float)
  def projectedRotate(
      self,
      angle: float,
      x: float,
      y: float,
      z: float,
      distanceToPlane: float,
  ) -> None:
    """
    Calls Qt's 'void QMatrix4x4::projectedRotate(float angle, float x, float
    y, float z, float distanceToPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#projectedRotate

    Parameters
    ----------

    angle : float
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    distanceToPlane : float
      Passed on as it is.
    """
    #  void QMatrix4x4::projectedRotate(float angle, float x, float y, float
    #      z, float distanceToPlane)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x415projectedRotateEfffff',
        angle, x, y, z, distanceToPlane,
    )

  @overload(float, float, float, float)
  def projectedRotate(
      self,
      angle: float,
      x: float,
      y: float,
      z: float,
  ) -> None:
    """
    Calls Qt's 'void QMatrix4x4::projectedRotate(float angle, float x, float
    y, float z)'.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#projectedRotate

    Parameters
    ----------

    angle : float
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QMatrix4x4::projectedRotate(float angle, float x, float y, float
    #      z)
    self.uglySide.call(
        'ritual_ZN10QMatrix4x415projectedRotateEffff', angle, x, y, z,
    )

  @overload(int, int)
  def toGenericMatrix_impl(self, n: int, m: int) -> float:
    """
    Calls Qt's 'void QMatrix4x4::toGenericMatrix_impl(float *dst, int n, int
    m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmatrix4x4.html#toGenericMatrix_impl

    Parameters
    ----------

    n : int
      Passed on as it is.

    m : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'dst', in that order.
    """
    #  void QMatrix4x4::toGenericMatrix_impl(float *dst, int n, int m) const
    dst = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK10QMatrix4x420toGenericMatrix_implEPfii',
        ctypes.addressof(dst), n, m,
    )
    return dst.value

  def normalMatrix(self) -> QMatrix3x3:
    """
    Calls Qt's 'QMatrix3x3 QMatrix4x4::normalMatrix() const'. Written by
    hand on 2026-12-07: QMatrix3x3, Qt's name for QGenericMatrix<3, 3,
    float>, has a cute class written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#normalMatrix

    Returns
    -------

    QMatrix3x3
      A new cute QMatrix3x3 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix3x3 QMatrix4x4::normalMatrix() const
    address = self.uglySide.call('ritual_ZNK10QMatrix4x412normalMatrixEv')
    from . import QMatrix3x3
    return QMatrix3x3._cuteOwning(address)

  @overload(int, int)
  def toGenericMatrix(self, N: int, M: int) -> QMatrix3x3:
    """
    Calls Qt's function template 'template <int N, int M>
    QGenericMatrix<N, M, float> QMatrix4x4::toGenericMatrix() const', the
    sizes given as arguments: 'matrix.toGenericMatrix(3, 3)' calls
    'matrix.toGenericMatrix<3, 3>()'. Written by hand on 2026-12-07, on
    the ritual of that specialization added by hand on 2026-11-25.

    Qt's own words: https://doc.qt.io/qt-6/qmatrix4x4.html#toGenericMatrix

    Parameters
    ----------

    N : int
      The number of columns, Qt's template argument 'N'.

    M : int
      The number of rows, Qt's template argument 'M'.

    Returns
    -------

    QMatrix3x3
      For 3 and 3, a new cute QMatrix3x3 around the copy Qt gave back,
      the 3 by 3 matrix at the top left of this one. Python owns it.

    Raises
    ------

    TypeException
      A size is a bool, no whole number.

    TypeError
      A size is below 1: C++ makes no QGenericMatrix of it.

    NotImplementedError
      Any other sizes: what Qt gives for them, as QMatrix2x3, is a class
      with no cute class yet, named in the message.
    """
    #  template <int N, int M>
    #  QGenericMatrix<N, M, float> QMatrix4x4::toGenericMatrix() const
    for name, size in (('N', N), ('M', M)):
      if isinstance(size, bool):
        raise TypeException(name, size, int)
      if size < 1:
        infoSpec = """'QMatrix4x4.toGenericMatrix' takes the sizes of a
        QGenericMatrix<N, M, float>, each 1 or more; C++ makes no
        QGenericMatrix with %s = %d."""
        raise TypeError(' '.join((infoSpec % (name, size)).split()))
    if (N, M) == (3, 3):
      address = self.uglySide.call(
          'ritual_ZNK10QMatrix4x415toGenericMatrixILi3ELi3EEE14QGenericM'
          'atrixIXT_EXT0_EfEv',
      )
      from . import QMatrix3x3
      return QMatrix3x3._cuteOwning(address)
    missing = 'QGenericMatrix<%d, %d, float>' % (N, M)
    if 2 <= N <= 4 and 2 <= M <= 4 and (N, M) != (4, 4):
      missing = 'QMatrix%dx%d, Qt\'s name for %s' % (N, M, missing)
    infoSpec = """'QMatrix4x4.toGenericMatrix(%d, %d)' gives Qt's %s,
    which has no cute class yet; only 'toGenericMatrix(3, 3)', giving a
    QMatrix3x3, has one."""
    raise NotImplementedError(
        ' '.join((infoSpec % (N, M, missing)).split()))


#  Qt's 'QList<QMatrix4x4>': the list of QMatrix4x4, which
#  'QList[QMatrix4x4]' gives. It is made here, so that there is one as soon
#  as there can be a QMatrix4x4.
QList.createSpecialization(
    QMatrix4x4, 'value',
    make='ritual_list_make_QMatrix4x4',
    add='ritual_list_add_QMatrix4x4',
    size='ritual_list_size_QMatrix4x4',
    at='ritual_list_at_QMatrix4x4',
    drop='ritual_list_drop_QMatrix4x4',
)
