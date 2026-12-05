"""
QTransform binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtransform.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QLine, QLineF, QPoint, QPointF, QRect, QRectF
  from . import QPainterPath, QPolygon, QPolygonF, QRegion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLine = WAIT['QLine']
  QLineF = WAIT['QLineF']
  QPainterPath = WAIT['QPainterPath']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QPolygon = WAIT['QPolygon']
  QPolygonF = WAIT['QPolygonF']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']


class QTransform(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTransform: a plain Python object standing in front
  of one C++ QTransform.

  C++ hands a QTransform around as a copy, so every C++ QTransform behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTransform that has a ritual and that Python can
  call so far, 47 names in all: 'isAffine', 'isIdentity', 'isInvertible',
  'isScaling', 'isRotating', 'isTranslating', 'type', 'determinant', 'm11',
  'm12', 'm13', 'm21', 'm22', 'm23', 'm31', 'm32', 'm33', 'dx', 'dy',
  'setMatrix', 'inverted', 'adjoint', 'transposed', 'translate', 'scale',
  'shear', 'rotate', 'rotateRadians', 'squareToQuad', 'quadToSquare',
  'quadToQuad', '__eq__', '__ne__', '__imul__', '__mul__', 'reset', 'map',
  'mapToPolygon', 'mapRect', '__itruediv__', '__iadd__', '__isub__',
  'fromTranslate', 'fromScale', 'asAffineMatrix', 'inline_type', 'do_map'. It
  can be made from Python, in 5 ways; see '__init__'. The data members of
  Qt's QTransform that Python can read are attributes, 2 in all: 'm_type',
  'm_dirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTransform &QTransform::operator=(QTransform &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QTransform &QTransform::operator=(const QTransform &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTransform::QTransform(QTransform &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant QTransform::operator QVariant() const': an operator Python
    has no name for.
  - Qt's 'QDataStream &operator>>(QDataStream &s, Affine &m)': an operator
    between other classes, written inside this one.
  - Qt's 'QDataStream &operator<<(QDataStream &s, const Affine &m)': an
    operator between other classes, written inside this one.
  - Qt's 'QTransform::~QTransform()': the destructor: Python removes its C++
    QTransform by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTransform is created at the first use, not by 'QTransform(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTransform back gives a copy the ritual made for
    Python, in a new cute QTransform.
  """

  #  The enums Qt writes inside QTransform, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class TransformationType(CuteNum):
    """
    The enum 'QTransform::TransformationType' of Qt, with the 6 names Qt
    gives in it.
    """

    TxNone = Kee[int](0)
    TxTranslate = Kee[int](1)
    TxScale = Kee[int](2)
    TxRotate = Kee[int](4)
    TxShear = Kee[int](8)
    TxProject = Kee[int](16)

  #  The classes Qt writes inside QTransform, each a class in here as in C++.

  class Affine(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTransform::Affine: a plain Python object standing
    in front of one C++ QTransform::Affine.

    C++ hands a QTransform::Affine around as a copy, so every C++
    QTransform::Affine behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QTransform::Affine yet. It can be made from Python,
    in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTransform::Affine::~Affine()': the destructor: Python removes
      its C++ QTransform::Affine by it, and has no other use for it.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QTransform::Affine is created at the first use, not by
      'QTransform::Affine(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTransform::Affine back gives a copy the ritual
      made for Python, in a new cute QTransform::Affine.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTransform::Affine'

    #  Qt's '~QTransform::Affine()'. Naming it makes this a value class:
    #  Python owns every C++ QTransform::Affine behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QTransform6AffineD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Affine:
      """
      Gives a new QTransform::Affine made by Qt's copy constructor: a C++
      QTransform::Affine of its own, which Python owns, holding what this one
      holds.
      """
      return QTransform.Affine(self)

    def __deepcopy__(self, memo: dict) -> Affine:
      """As '__copy__': C++ copies a QTransform::Affine whole."""
      return QTransform.Affine(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QTransform.Affine) -> None:
      """
      Notes what was given, for Qt's 'QTransform::Affine::Affine(const
      QTransform::Affine &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtransform-affine.html#Affine

      Parameters
      ----------

      other : QTransform.Affine
        Passed on as a value: Qt reads the C++ QTransform::Affine, which
        stays Python's own.
      """
      #  QTransform::Affine::Affine(const QTransform::Affine &other)
      self._noteCreation(QTransform.Affine, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QTransform6AffineC1ERKS0_',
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
  @overload(QPolygonF, THIS)
  def squareToQuad(square: QPolygonF, result: QTransform) -> bool:
    """
    Calls Qt's 'bool QTransform::squareToQuad(const QPolygonF &square,
    QTransform &result)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#squareToQuad

    Parameters
    ----------

    square : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.

    result : QTransform
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QTransform::squareToQuad(const QPolygonF &square, QTransform
    #      &result)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransform12squareToQuadERK9QPolygonFRS_',
        CuteMixin._valueOf(square), CuteMixin._addressOf(result),
    )

  @staticmethod
  @overload(QPolygonF, THIS)
  def quadToSquare(quad: QPolygonF, result: QTransform) -> bool:
    """
    Calls Qt's 'bool QTransform::quadToSquare(const QPolygonF &quad,
    QTransform &result)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#quadToSquare

    Parameters
    ----------

    quad : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.

    result : QTransform
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QTransform::quadToSquare(const QPolygonF &quad, QTransform
    #      &result)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransform12quadToSquareERK9QPolygonFRS_',
        CuteMixin._valueOf(quad), CuteMixin._addressOf(result),
    )

  @staticmethod
  @overload(QPolygonF, QPolygonF, THIS)
  def quadToQuad(one: QPolygonF, two: QPolygonF, result: QTransform) -> bool:
    """
    Calls Qt's 'bool QTransform::quadToQuad(const QPolygonF &one, const
    QPolygonF &two, QTransform &result)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#quadToQuad

    Parameters
    ----------

    one : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.

    two : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.

    result : QTransform
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QTransform::quadToQuad(const QPolygonF &one, const QPolygonF
    #      &two, QTransform &result)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransform10quadToQuadERK9QPolygonFS2_RS_',
        CuteMixin._valueOf(one), CuteMixin._valueOf(two),
        CuteMixin._addressOf(result),
    )

  @staticmethod
  @overload(float, float)
  def fromTranslate(dx: float, dy: float) -> QTransform:
    """
    Calls Qt's 'QTransform QTransform::fromTranslate(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#fromTranslate

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QTransform::fromTranslate(qreal dx, qreal dy)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransform13fromTranslateEdd', dx, dy,
    )
    return QTransform._cuteOwning(address)

  @staticmethod
  @overload(float, float)
  def fromScale(dx: float, dy: float) -> QTransform:
    """
    Calls Qt's 'QTransform QTransform::fromScale(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#fromScale

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QTransform::fromScale(qreal dx, qreal dy)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransform9fromScaleEdd', dx, dy,
    )
    return QTransform._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTransform'

  #  Qt's '~QTransform()'. Naming it makes this a value class: Python owns
  #  every C++ QTransform behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QTransformD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTransform, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_type = Field()
  m_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> int:
    """
    Reads Qt's data member 'uint QTransform::m_type'.
    """
    #  reads the data member uint QTransform::m_type
    return self.uglySide.call('ritual_get_10QTransform6m_type')

  @m_dirty.GET
  def _getM_dirty(self) -> int:
    """
    Reads Qt's data member 'uint QTransform::m_dirty'.
    """
    #  reads the data member uint QTransform::m_dirty
    return self.uglySide.call('ritual_get_10QTransform7m_dirty')

  def isAffine(self) -> bool:
    """
    Calls Qt's 'bool QTransform::isAffine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#isAffine
    """
    #  bool QTransform::isAffine() const
    return self.uglySide.call('ritual_ZNK10QTransform8isAffineEv')

  def isIdentity(self) -> bool:
    """
    Calls Qt's 'bool QTransform::isIdentity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#isIdentity
    """
    #  bool QTransform::isIdentity() const
    return self.uglySide.call('ritual_ZNK10QTransform10isIdentityEv')

  def isInvertible(self) -> bool:
    """
    Calls Qt's 'bool QTransform::isInvertible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#isInvertible
    """
    #  bool QTransform::isInvertible() const
    return self.uglySide.call('ritual_ZNK10QTransform12isInvertibleEv')

  def isScaling(self) -> bool:
    """
    Calls Qt's 'bool QTransform::isScaling() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#isScaling
    """
    #  bool QTransform::isScaling() const
    return self.uglySide.call('ritual_ZNK10QTransform9isScalingEv')

  def isRotating(self) -> bool:
    """
    Calls Qt's 'bool QTransform::isRotating() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#isRotating
    """
    #  bool QTransform::isRotating() const
    return self.uglySide.call('ritual_ZNK10QTransform10isRotatingEv')

  def isTranslating(self) -> bool:
    """
    Calls Qt's 'bool QTransform::isTranslating() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#isTranslating
    """
    #  bool QTransform::isTranslating() const
    return self.uglySide.call('ritual_ZNK10QTransform13isTranslatingEv')

  def type(self) -> TransformationType:
    """
    Calls Qt's 'TransformationType QTransform::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#type

    Returns
    -------

    TransformationType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'TransformationType(number)' gives.
    """
    #  TransformationType QTransform::type() const
    return QTransform.TransformationType(self.uglySide.call(
        'ritual_ZNK10QTransform4typeEv',
    ))

  def determinant(self) -> float:
    """
    Calls Qt's 'qreal QTransform::determinant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#determinant
    """
    #  qreal QTransform::determinant() const
    return self.uglySide.call('ritual_ZNK10QTransform11determinantEv')

  def m11(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m11() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m11
    """
    #  qreal QTransform::m11() const
    return self.uglySide.call('ritual_ZNK10QTransform3m11Ev')

  def m12(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m12() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m12
    """
    #  qreal QTransform::m12() const
    return self.uglySide.call('ritual_ZNK10QTransform3m12Ev')

  def m13(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m13() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m13
    """
    #  qreal QTransform::m13() const
    return self.uglySide.call('ritual_ZNK10QTransform3m13Ev')

  def m21(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m21() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m21
    """
    #  qreal QTransform::m21() const
    return self.uglySide.call('ritual_ZNK10QTransform3m21Ev')

  def m22(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m22() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m22
    """
    #  qreal QTransform::m22() const
    return self.uglySide.call('ritual_ZNK10QTransform3m22Ev')

  def m23(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m23() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m23
    """
    #  qreal QTransform::m23() const
    return self.uglySide.call('ritual_ZNK10QTransform3m23Ev')

  def m31(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m31() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m31
    """
    #  qreal QTransform::m31() const
    return self.uglySide.call('ritual_ZNK10QTransform3m31Ev')

  def m32(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m32() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m32
    """
    #  qreal QTransform::m32() const
    return self.uglySide.call('ritual_ZNK10QTransform3m32Ev')

  def m33(self) -> float:
    """
    Calls Qt's 'qreal QTransform::m33() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#m33
    """
    #  qreal QTransform::m33() const
    return self.uglySide.call('ritual_ZNK10QTransform3m33Ev')

  def dx(self) -> float:
    """
    Calls Qt's 'qreal QTransform::dx() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#dx
    """
    #  qreal QTransform::dx() const
    return self.uglySide.call('ritual_ZNK10QTransform2dxEv')

  def dy(self) -> float:
    """
    Calls Qt's 'qreal QTransform::dy() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#dy
    """
    #  qreal QTransform::dy() const
    return self.uglySide.call('ritual_ZNK10QTransform2dyEv')

  def inverted(self) -> Tuple[QTransform, bool]:
    """
    Calls Qt's 'QTransform QTransform::inverted(bool *invertible) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#inverted

    Returns
    -------

    Tuple[QTransform, bool]
      A new cute QTransform around the copy Qt gave back. Python owns it.
      Then what Qt left in 'invertible'.
    """
    #  QTransform QTransform::inverted(bool *invertible) const
    invertible = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK10QTransform8invertedEPb', ctypes.addressof(invertible),
    )
    given = QTransform._cuteOwning(address)
    return given, invertible.value

  def adjoint(self) -> QTransform:
    """
    Calls Qt's 'QTransform QTransform::adjoint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#adjoint

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QTransform::adjoint() const
    address = self.uglySide.call('ritual_ZNK10QTransform7adjointEv')
    return QTransform._cuteOwning(address)

  def transposed(self) -> QTransform:
    """
    Calls Qt's 'QTransform QTransform::transposed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#transposed

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QTransform::transposed() const
    address = self.uglySide.call('ritual_ZNK10QTransform10transposedEv')
    return QTransform._cuteOwning(address)

  @overload(QPoint)
  def map(self, p: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint QTransform::map(const QPoint &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QTransform::map(const QPoint &p) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK6QPoint', self._valueOf(p),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QPointF)
  def map(self, p: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF QTransform::map(const QPointF &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QTransform::map(const QPointF &p) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK7QPointF', self._valueOf(p, 'QPointF'),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QLine)
  def map(self, l: QLine) -> QLine:
    """
    Calls Qt's 'QLine QTransform::map(const QLine &l) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    l : QLine
      Passed on as a value: Qt reads the C++ QLine, which stays Python's own.

    Returns
    -------

    QLine
      A new cute QLine around the copy Qt gave back. Python owns it.
    """
    #  QLine QTransform::map(const QLine &l) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK5QLine', self._valueOf(l),
    )
    from ..QtCore import QLine
    return QLine._cuteOwning(address)

  @overload(QLineF)
  def map(self, l: QLineF) -> QLineF:
    """
    Calls Qt's 'QLineF QTransform::map(const QLineF &l) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    l : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.

    Returns
    -------

    QLineF
      A new cute QLineF around the copy Qt gave back. Python owns it.
    """
    #  QLineF QTransform::map(const QLineF &l) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK6QLineF', self._valueOf(l),
    )
    from ..QtCore import QLineF
    return QLineF._cuteOwning(address)

  @overload(QPolygonF)
  def map(self, a: QPolygonF) -> QPolygonF:
    """
    Calls Qt's 'QPolygonF QTransform::map(const QPolygonF &a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    a : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.

    Returns
    -------

    QPolygonF
      A new cute QPolygonF around the copy Qt gave back. Python owns it.
    """
    #  QPolygonF QTransform::map(const QPolygonF &a) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK9QPolygonF', self._valueOf(a),
    )
    from . import QPolygonF
    return QPolygonF._cuteOwning(address)

  @overload(QPolygon)
  def map(self, a: QPolygon) -> QPolygon:
    """
    Calls Qt's 'QPolygon QTransform::map(const QPolygon &a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    a : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.

    Returns
    -------

    QPolygon
      A new cute QPolygon around the copy Qt gave back. Python owns it.
    """
    #  QPolygon QTransform::map(const QPolygon &a) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK8QPolygon', self._valueOf(a),
    )
    from . import QPolygon
    return QPolygon._cuteOwning(address)

  @overload(QRegion)
  def map(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QTransform::map(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QTransform::map(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK7QRegion', self._valueOf(r),
    )
    from . import QRegion
    return QRegion._cuteOwning(address)

  @overload(QPainterPath)
  def map(self, p: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QTransform::map(const QPainterPath &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    p : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QTransform::map(const QPainterPath &p) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform3mapERK12QPainterPath', self._valueOf(p),
    )
    from . import QPainterPath
    return QPainterPath._cuteOwning(address)

  @overload(int, int)
  def map(self, x: int, y: int) -> Tuple[int, int]:
    """
    Calls Qt's 'void QTransform::map(int x, int y, int *tx, int *ty) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'tx' and 'ty', in that order.
    """
    #  void QTransform::map(int x, int y, int *tx, int *ty) const
    tx = ctypes.c_int()
    ty = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK10QTransform3mapEiiPiS0_',
        x, y, ctypes.addressof(tx), ctypes.addressof(ty),
    )
    return tx.value, ty.value

  @overload(float, float)
  def map(self, x: float, y: float) -> Tuple[float, float]:
    """
    Calls Qt's 'void QTransform::map(qreal x, qreal y, qreal *tx, qreal *ty)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#map

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'tx' and 'ty', in that order.
    """
    #  void QTransform::map(qreal x, qreal y, qreal *tx, qreal *ty) const
    tx = ctypes.c_double()
    ty = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZNK10QTransform3mapEddPdS0_',
        x, y, ctypes.addressof(tx), ctypes.addressof(ty),
    )
    return tx.value, ty.value

  @overload(QRect)
  def mapToPolygon(self, r: QRect) -> QPolygon:
    """
    Calls Qt's 'QPolygon QTransform::mapToPolygon(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#mapToPolygon

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QPolygon
      A new cute QPolygon around the copy Qt gave back. Python owns it.
    """
    #  QPolygon QTransform::mapToPolygon(const QRect &r) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform12mapToPolygonERK5QRect', self._valueOf(r),
    )
    from . import QPolygon
    return QPolygon._cuteOwning(address)

  @overload(QRect)
  def mapRect(self, rect: QRect) -> QRect:
    """
    Calls Qt's 'QRect QTransform::mapRect(const QRect &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#mapRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QTransform::mapRect(const QRect &a0) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform7mapRectERK5QRect', self._valueOf(rect),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRectF)
  def mapRect(self, rect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QTransform::mapRect(const QRectF &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#mapRect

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
    #  QRectF QTransform::mapRect(const QRectF &a0) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransform7mapRectERK6QRectF', self._valueOf(rect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def inline_type(self) -> TransformationType:
    """
    Calls Qt's 'TransformationType QTransform::inline_type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#inline_type

    Returns
    -------

    TransformationType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'TransformationType(number)' gives.
    """
    #  TransformationType QTransform::inline_type() const
    return QTransform.TransformationType(self.uglySide.call(
        'ritual_ZNK10QTransform11inline_typeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTransform::m_type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_type', value, int)
    #  writes the data member uint QTransform::m_type
    self.uglySide.call('ritual_set_10QTransform6m_type', value)

  @m_dirty.SET
  def _setM_dirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTransform::m_dirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirty', value, int)
    #  writes the data member uint QTransform::m_dirty
    self.uglySide.call('ritual_set_10QTransform7m_dirty', value)

  @overload(float, float, float, float, float, float, float, float, float)
  def setMatrix(
      self,
      m11: float,
      m12: float,
      m13: float,
      m21: float,
      m22: float,
      m23: float,
      m31: float,
      m32: float,
      m33: float,
  ) -> None:
    """
    Calls Qt's 'void QTransform::setMatrix(qreal m11, qreal m12, qreal m13,
    qreal m21, qreal m22, qreal m23, qreal m31, qreal m32, qreal m33)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#setMatrix

    Parameters
    ----------

    m11 : float
      Passed on as it is.

    m12 : float
      Passed on as it is.

    m13 : float
      Passed on as it is.

    m21 : float
      Passed on as it is.

    m22 : float
      Passed on as it is.

    m23 : float
      Passed on as it is.

    m31 : float
      Passed on as it is.

    m32 : float
      Passed on as it is.

    m33 : float
      Passed on as it is.
    """
    #  void QTransform::setMatrix(qreal m11, qreal m12, qreal m13, qreal m21,
    #      qreal m22, qreal m23, qreal m31, qreal m32, qreal m33)
    self.uglySide.call(
        'ritual_ZN10QTransform9setMatrixEddddddddd',
        m11, m12, m13, m21, m22, m23, m31, m32, m33,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTransform:
    """
    Gives a new QTransform made by Qt's copy constructor: a C++ QTransform of
    its own, which Python owns, holding what this one holds.
    """
    return QTransform(self)

  def __deepcopy__(self, memo: dict) -> QTransform:
    """As '__copy__': C++ copies a QTransform whole."""
    return QTransform(self)

  @overload(THIS)
  def __eq__(self, o: QTransform) -> bool:
    """
    Calls Qt's 'bool QTransform::operator==(const QTransform &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator==

    Parameters
    ----------

    o : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  bool QTransform::operator==(const QTransform &a0) const
    return self.uglySide.call(
        'ritual_ZNK10QTransformeqERKS_', self._valueOf(o),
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
  def __ne__(self, o: QTransform) -> bool:
    """
    Calls Qt's 'bool QTransform::operator!=(const QTransform &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator!=

    Parameters
    ----------

    o : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  bool QTransform::operator!=(const QTransform &a0) const
    return self.uglySide.call(
        'ritual_ZNK10QTransformneERKS_', self._valueOf(o),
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
  def __imul__(self, o: QTransform) -> QTransform:
    """
    Calls Qt's 'QTransform &QTransform::operator*=(const QTransform &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator*=

    Parameters
    ----------

    o : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QTransform &QTransform::operator*=(const QTransform &a0)
    self.uglySide.call('ritual_ZN10QTransformmLERKS_', self._valueOf(o))
    return self

  @overload(float)
  def __imul__(self, div: float) -> QTransform:
    """
    Calls Qt's 'QTransform &QTransform::operator*=(qreal div)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator*=

    Parameters
    ----------

    div : float
      Passed on as it is.
    """
    #  QTransform &QTransform::operator*=(qreal div)
    self.uglySide.call('ritual_ZN10QTransformmLEd', div)
    return self

  @overload.fallback
  def __imul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __mul__(self, o: QTransform) -> QTransform:
    """
    Calls Qt's 'QTransform QTransform::operator*(const QTransform &o) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator*

    Parameters
    ----------

    o : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QTransform::operator*(const QTransform &o) const
    address = self.uglySide.call(
        'ritual_ZNK10QTransformmlERKS_', self._valueOf(o),
    )
    return QTransform._cuteOwning(address)

  @overload.fallback
  def __mul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __itruediv__(self, div: float) -> QTransform:
    """
    Calls Qt's 'QTransform &QTransform::operator/=(qreal div)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator/=

    Parameters
    ----------

    div : float
      Passed on as it is.
    """
    #  QTransform &QTransform::operator/=(qreal div)
    self.uglySide.call('ritual_ZN10QTransformdVEd', div)
    return self

  @overload.fallback
  def __itruediv__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __iadd__(self, div: float) -> QTransform:
    """
    Calls Qt's 'QTransform &QTransform::operator+=(qreal div)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator+=

    Parameters
    ----------

    div : float
      Passed on as it is.
    """
    #  QTransform &QTransform::operator+=(qreal div)
    self.uglySide.call('ritual_ZN10QTransformpLEd', div)
    return self

  @overload.fallback
  def __iadd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __isub__(self, div: float) -> QTransform:
    """
    Calls Qt's 'QTransform &QTransform::operator-=(qreal div)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#operator-=

    Parameters
    ----------

    div : float
      Passed on as it is.
    """
    #  QTransform &QTransform::operator-=(qreal div)
    self.uglySide.call('ritual_ZN10QTransformmIEd', div)
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.Initialization)
  def __init__(self, a0: Qt.Initialization) -> None:
    """
    Notes what was given, for Qt's 'QTransform::QTransform(Qt::Initialization
    a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#QTransform

    Parameters
    ----------

    a0 : Qt.Initialization
      Passed on as its number.
    """
    #  QTransform::QTransform(Qt::Initialization a0)
    self._noteCreation(QTransform, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransformC1EN2Qt14InitializationE', a0.value,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTransform::QTransform()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#QTransform
    """
    #  QTransform::QTransform()
    self._noteCreation(QTransform, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransformC1Ev',
    ))

  @overload(float, float, float, float, float, float, float, float, float)
  def __init__(
      self,
      h11: float,
      h12: float,
      h13: float,
      h21: float,
      h22: float,
      h23: float,
      h31: float,
      h32: float,
      h33: float,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTransform::QTransform(qreal h11, qreal
    h12, qreal h13, qreal h21, qreal h22, qreal h23, qreal h31, qreal h32,
    qreal h33)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#QTransform

    Parameters
    ----------

    h11 : float
      Passed on as it is.

    h12 : float
      Passed on as it is.

    h13 : float
      Passed on as it is.

    h21 : float
      Passed on as it is.

    h22 : float
      Passed on as it is.

    h23 : float
      Passed on as it is.

    h31 : float
      Passed on as it is.

    h32 : float
      Passed on as it is.

    h33 : float
      Passed on as it is.
    """
    #  QTransform::QTransform(qreal h11, qreal h12, qreal h13, qreal h21,
    #      qreal h22, qreal h23, qreal h31, qreal h32, qreal h33)
    self._noteCreation(QTransform, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransformC1Eddddddddd',
        h11, h12, h13, h21, h22, h23, h31, h32, h33,
    ))

  @overload(float, float, float, float, float, float)
  def __init__(
      self,
      h11: float,
      h12: float,
      h21: float,
      h22: float,
      dx: float,
      dy: float,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTransform::QTransform(qreal h11, qreal
    h12, qreal h21, qreal h22, qreal dx, qreal dy)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#QTransform

    Parameters
    ----------

    h11 : float
      Passed on as it is.

    h12 : float
      Passed on as it is.

    h21 : float
      Passed on as it is.

    h22 : float
      Passed on as it is.

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.
    """
    #  QTransform::QTransform(qreal h11, qreal h12, qreal h21, qreal h22,
    #      qreal dx, qreal dy)
    self._noteCreation(QTransform, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransformC1Edddddd',
        h11, h12, h21, h22, dx, dy,
    ))

  @overload(THIS)
  def __init__(self, other: QTransform) -> None:
    """
    Notes what was given, for Qt's 'QTransform::QTransform(const QTransform
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#QTransform

    Parameters
    ----------

    other : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QTransform::QTransform(const QTransform &other)
    self._noteCreation(QTransform, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTransformC1ERKS_', self._valueOf(other),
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

  @overload(float, float)
  def translate(self, dx: float, dy: float) -> Optional[QTransform]:
    """
    Calls Qt's 'QTransform &QTransform::translate(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#translate

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.

    Returns
    -------

    Optional[QTransform]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTransform &QTransform::translate(qreal dx, qreal dy)
    address = self.uglySide.call(
        'ritual_ZN10QTransform9translateEdd', dx, dy,
    )
    return QTransform._cuteAt(address)

  @overload(float, float)
  def scale(self, sx: float, sy: float) -> Optional[QTransform]:
    """
    Calls Qt's 'QTransform &QTransform::scale(qreal sx, qreal sy)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#scale

    Parameters
    ----------

    sx : float
      Passed on as it is.

    sy : float
      Passed on as it is.

    Returns
    -------

    Optional[QTransform]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTransform &QTransform::scale(qreal sx, qreal sy)
    address = self.uglySide.call('ritual_ZN10QTransform5scaleEdd', sx, sy)
    return QTransform._cuteAt(address)

  @overload(float, float)
  def shear(self, sh: float, sv: float) -> Optional[QTransform]:
    """
    Calls Qt's 'QTransform &QTransform::shear(qreal sh, qreal sv)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#shear

    Parameters
    ----------

    sh : float
      Passed on as it is.

    sv : float
      Passed on as it is.

    Returns
    -------

    Optional[QTransform]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTransform &QTransform::shear(qreal sh, qreal sv)
    address = self.uglySide.call('ritual_ZN10QTransform5shearEdd', sh, sv)
    return QTransform._cuteAt(address)

  @overload(float, Qt.Axis, float)
  def rotate(
      self,
      a: float,
      axis: Qt.Axis,
      distanceToPlane: float,
  ) -> Optional[QTransform]:
    """
    Calls Qt's 'QTransform &QTransform::rotate(qreal a, Qt::Axis axis, qreal
    distanceToPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#rotate

    Parameters
    ----------

    a : float
      Passed on as it is.

    axis : Qt.Axis
      Passed on as its number.

    distanceToPlane : float
      Passed on as it is.

    Returns
    -------

    Optional[QTransform]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTransform &QTransform::rotate(qreal a, Qt::Axis axis, qreal
    #      distanceToPlane)
    address = self.uglySide.call(
        'ritual_ZN10QTransform6rotateEdN2Qt4AxisEd',
        a, axis.value, distanceToPlane,
    )
    return QTransform._cuteAt(address)

  @overload(float)
  @overload(float, Qt.Axis)
  def rotate(
      self,
      a: float,
      axis: Qt.Axis = Qt.Axis.ZAxis,
  ) -> Optional[QTransform]:
    """
    Calls Qt's 'QTransform &QTransform::rotate(qreal a, Qt::Axis axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#rotate

    Parameters
    ----------

    a : float
      Passed on as it is.

    axis : Qt.Axis
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Axis.ZAxis.

    Returns
    -------

    Optional[QTransform]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTransform &QTransform::rotate(qreal a, Qt::Axis axis)
    address = self.uglySide.call(
        'ritual_ZN10QTransform6rotateEdN2Qt4AxisE', a, axis.value,
    )
    return QTransform._cuteAt(address)

  @overload(float, Qt.Axis, float)
  def rotateRadians(
      self,
      a: float,
      axis: Qt.Axis,
      distanceToPlane: float,
  ) -> Optional[QTransform]:
    """
    Calls Qt's 'QTransform &QTransform::rotateRadians(qreal a, Qt::Axis axis,
    qreal distanceToPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#rotateRadians

    Parameters
    ----------

    a : float
      Passed on as it is.

    axis : Qt.Axis
      Passed on as its number.

    distanceToPlane : float
      Passed on as it is.

    Returns
    -------

    Optional[QTransform]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTransform &QTransform::rotateRadians(qreal a, Qt::Axis axis, qreal
    #      distanceToPlane)
    address = self.uglySide.call(
        'ritual_ZN10QTransform13rotateRadiansEdN2Qt4AxisEd',
        a, axis.value, distanceToPlane,
    )
    return QTransform._cuteAt(address)

  @overload(float)
  @overload(float, Qt.Axis)
  def rotateRadians(
      self,
      a: float,
      axis: Qt.Axis = Qt.Axis.ZAxis,
  ) -> Optional[QTransform]:
    """
    Calls Qt's 'QTransform &QTransform::rotateRadians(qreal a, Qt::Axis
    axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#rotateRadians

    Parameters
    ----------

    a : float
      Passed on as it is.

    axis : Qt.Axis
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Axis.ZAxis.

    Returns
    -------

    Optional[QTransform]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTransform &QTransform::rotateRadians(qreal a, Qt::Axis axis)
    address = self.uglySide.call(
        'ritual_ZN10QTransform13rotateRadiansEdN2Qt4AxisE', a, axis.value,
    )
    return QTransform._cuteAt(address)

  def reset(self) -> None:
    """
    Calls Qt's 'void QTransform::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#reset
    """
    #  void QTransform::reset()
    self.uglySide.call('ritual_ZN10QTransform5resetEv')

  def asAffineMatrix(self) -> Affine:
    """
    Calls Qt's 'Affine QTransform::asAffineMatrix()'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#asAffineMatrix

    Returns
    -------

    Affine
      A new cute QTransform::Affine around the copy Qt gave back. Python owns
      it.
    """
    #  Affine QTransform::asAffineMatrix()
    address = self.uglySide.call('ritual_ZN10QTransform14asAffineMatrixEv')
    return QTransform.Affine._cuteOwning(address)

  @overload(float, float, float, float)
  def do_map(
      self,
      x: float,
      y: float,
      nx: float,
      ny: float,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void QTransform::do_map(qreal x, qreal y, qreal &nx, qreal
    &ny) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtransform.html#do_map

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    nx : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    ny : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'nx' and 'ny', in that order.
    """
    #  void QTransform::do_map(qreal x, qreal y, qreal &nx, qreal &ny) const
    nx = ctypes.c_double(nx)
    ny = ctypes.c_double(ny)
    self.uglySide.call(
        'ritual_ZNK10QTransform6do_mapEddRdS0_',
        x, y, ctypes.addressof(nx), ctypes.addressof(ny),
    )
    return nx.value, ny.value


#  Qt's 'QList<QTransform>': the list of QTransform, which
#  'QList[QTransform]' gives. It is made here, so that there is one as soon
#  as there can be a QTransform.
QList.createSpecialization(
    QTransform, 'value',
    make='ritual_list_make_QTransform',
    add='ritual_list_add_QTransform',
    size='ritual_list_size_QTransform',
    at='ritual_list_at_QTransform',
    drop='ritual_list_drop_QTransform',
)
