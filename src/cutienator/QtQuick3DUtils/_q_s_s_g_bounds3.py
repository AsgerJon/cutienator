"""
QSSGBounds3 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGBounds3 in the private header
#  'qssgbounds3_p.h'; 'QSSGDebugDrawSystem.drawBounds' takes one.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QMatrix3x3, QMatrix4x4, QVector3D

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The part of Qt whose target file has the rituals.
_PART = 'QtQuick3DUtils'


class QSSGBounds3(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGBounds3: a box of a 3D scene whose edges lie
  along its axes, kept as its smallest and its largest corner.
  'QSSGDebugDrawSystem.drawBounds' draws one.

    box = QSSGBounds3(QVector3D(-50, -50, -50), QVector3D(50, 50, 50))
    box.include(QVector3D(0, 90, 0))

  C++ copies one whole, so every C++ object behind a cute one is Python's
  own. A box made of nothing is empty: its smallest corner is larger than its
  largest one, and 'include' makes it as large as what it is handed.

  What exists
  -----------

  Every function of Qt's QSSGBounds3, 21 names in all: 'boundsOfPoints',
  'centerExtents', 'basisExtent', 'transform', 'setEmpty', 'setInfinite',
  'include', 'isEmpty', 'isFinite', 'intersects', 'intersects1D',
  'contains', 'isInside', 'center', 'extents', 'dimensions', 'scale',
  'fatten', 'toQSSGBoxPoints', 'toQSSGBoxPointsNoEmptyCheck' and
  'getSupport'; and the attributes 'minimum' and 'maximum'. It can be made
  from Python, in 4 ways; see '__init__'.

  What is left out
  ----------------

  The constructor taking 'Qt::Uninitialized', whose corners are what the
  memory held before.
  """

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVector3D, QVector3D)
  def boundsOfPoints(v0: QVector3D, v1: QVector3D) -> QSSGBounds3:
    """
    Qt's 'static QSSGBounds3 QSSGBounds3::boundsOfPoints(const QVector3D &v0,
    const QVector3D &v1)': the smallest box that holds two points, whichever
    of them is the larger.
    """
    #  static QSSGBounds3 QSSGBounds3::boundsOfPoints(const QVector3D &v0,
    #      const QVector3D &v1)
    return QSSGBounds3._cuteOwning(Rituals.callFrom(
        _PART, 'ritual_cute_bounds_of_points', CuteMixin._valueOf(v0),
        CuteMixin._valueOf(v1)))

  @staticmethod
  @overload(QVector3D, QVector3D)
  def centerExtents(center: QVector3D, extent: QVector3D) -> QSSGBounds3:
    """
    Calls Qt's 'static QSSGBounds3 QSSGBounds3::centerExtents(const QVector3D
    &center, const QVector3D &extent)': the box around a point that reaches
    'extent' to each side of it.
    """
    #  static QSSGBounds3 QSSGBounds3::centerExtents(const QVector3D &center,
    #      const QVector3D &extent)
    return QSSGBounds3._cuteOwning(Rituals.callFrom(
        _PART, 'ritual_cute_bounds_center_extents',
        CuteMixin._valueOf(center), CuteMixin._valueOf(extent)))

  @staticmethod
  @overload(QVector3D, QMatrix3x3, QVector3D)
  def basisExtent(
      center: QVector3D, basis: QMatrix3x3, extent: QVector3D,
  ) -> QSSGBounds3:
    """
    Qt's 'static QSSGBounds3 QSSGBounds3::basisExtent(const QVector3D
    &center, const QMatrix3x3 &basis, const QVector3D &extent)': the smallest
    box around one that lies askew, whose sides point along the columns of
    'basis' and reach 'extent' from the middle.
    """
    #  static QSSGBounds3 QSSGBounds3::basisExtent(const QVector3D &center,
    #      const QMatrix3x3 &basis, const QVector3D &extent)
    return QSSGBounds3._cuteOwning(Rituals.callFrom(
        _PART, 'ritual_cute_bounds_basis_extent',
        CuteMixin._valueOf(center), CuteMixin._valueOf(basis),
        CuteMixin._valueOf(extent)))

  @staticmethod
  @overload(QMatrix3x3, THIS)
  def transform(matrix: QMatrix3x3, bounds: QSSGBounds3) -> QSSGBounds3:
    """
    Calls Qt's 'static QSSGBounds3 QSSGBounds3::transform(const QMatrix3x3
    &matrix, const QSSGBounds3 &bounds)': a new box around 'bounds' turned
    and scaled. The other form changes the box itself.
    """
    #  static QSSGBounds3 QSSGBounds3::transform(const QMatrix3x3 &matrix,
    #      const QSSGBounds3 &bounds)
    return QSSGBounds3._cuteOwning(Rituals.callFrom(
        _PART, 'ritual_cute_bounds_transformed', CuteMixin._valueOf(matrix),
        CuteMixin._valueOf(bounds)))

  @staticmethod
  def _checkAxis(axis: int) -> int:
    """
    Gives the number of an axis as it is, once it is one.

    Raises
    ------

    ValueError
      It is not 0, 1 or 2, for x, y or z: Qt reads beside the corner there.
    """
    if not 0 <= axis <= 2:
      infoSpec = """An axis is 0, 1 or 2, for x, y or z, and not %d."""
      raise ValueError(infoSpec % axis)
    return axis

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBounds3'

  #  The destructor the compiler writes for the class. Naming it makes this
  #  a value class: Python owns every C++ object behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_bounds_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  minimum = Field()
  maximum = Field()

  #  Virtual Variables

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _readVector(self, ritual: str, *args: Any) -> QVector3D:
    """Gives the new QVector3D a ritual made for Python."""
    return QVector3D._cuteOwning(self.uglySide.call(ritual, *args))

  @minimum.GET
  def _getMinimum(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGBounds3::minimum': a copy of the
    smallest corner. Write a whole one to change it.
    """
    #  reads the data member QVector3D QSSGBounds3::minimum
    return self._readVector('ritual_cute_bounds_get', False)

  @maximum.GET
  def _getMaximum(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGBounds3::maximum': a copy of the
    largest corner. Write a whole one to change it.
    """
    #  reads the data member QVector3D QSSGBounds3::maximum
    return self._readVector('ritual_cute_bounds_get', True)

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimum.SET
  def _setMinimum(self, value: QVector3D) -> None:
    """Writes Qt's data member 'QVector3D QSSGBounds3::minimum'."""
    if not isinstance(value, QVector3D):
      raise TypeException('minimum', value, QVector3D)
    #  writes the data member QVector3D QSSGBounds3::minimum
    self.uglySide.call('ritual_cute_bounds_set', False, self._valueOf(value))

  @maximum.SET
  def _setMaximum(self, value: QVector3D) -> None:
    """Writes Qt's data member 'QVector3D QSSGBounds3::maximum'."""
    if not isinstance(value, QVector3D):
      raise TypeException('maximum', value, QVector3D)
    #  writes the data member QVector3D QSSGBounds3::maximum
    self.uglySide.call('ritual_cute_bounds_set', True, self._valueOf(value))

  def setEmpty(self) -> None:
    """Calls Qt's 'void QSSGBounds3::setEmpty()': a box that holds
    nothing."""
    #  void QSSGBounds3::setEmpty()
    self.uglySide.call('ritual_cute_bounds_set_empty')

  def setInfinite(self) -> None:
    """Calls Qt's 'void QSSGBounds3::setInfinite()': a box that reaches as
    far as a float does, to each side."""
    #  void QSSGBounds3::setInfinite()
    self.uglySide.call('ritual_cute_bounds_set_infinite')

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGBounds3:
    """Gives a new QSSGBounds3 made by C++'s copy constructor, of the same
    corners."""
    return QSSGBounds3(self)

  def __deepcopy__(self, memo: dict) -> QSSGBounds3:
    """As '__copy__': C++ copies a QSSGBounds3 whole."""
    return QSSGBounds3(self)

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """Calls Qt's 'QSSGBounds3::QSSGBounds3()': an empty box."""
    #  QSSGBounds3::QSSGBounds3()
    self._noteCreation(QSSGBounds3, lambda: Rituals.callFrom(
        _PART, 'ritual_cute_bounds_make'))

  @overload(QVector3D, QVector3D)
  def __init__(self, minimum: QVector3D, maximum: QVector3D) -> None:
    """
    Calls Qt's 'QSSGBounds3::QSSGBounds3(const QVector3D &minimum, const
    QVector3D &maximum)' at once.

    Parameters
    ----------

    minimum : QVector3D
      The smallest corner. Where one of its numbers is larger than that of
      the other corner, the box is empty: see 'boundsOfPoints' for two points
      in any order.

    maximum : QVector3D
      The largest corner.
    """
    #  QSSGBounds3::QSSGBounds3(const QVector3D &minimum, const QVector3D
    #      &maximum)
    self._noteCreation(QSSGBounds3, lambda: Rituals.callFrom(
        _PART, 'ritual_cute_bounds_make_of', self._valueOf(minimum),
        self._valueOf(maximum)))
    self._getUglySide()

  @overload(list)
  @overload(tuple)
  def __init__(self, points: Any) -> None:
    """
    Makes the smallest box around eight points, as Qt's
    'QSSGBounds3::QSSGBounds3(const QSSGBoxPoints &points)', whose
    'QSSGBoxPoints' are what 'toQSSGBoxPoints' gives.

    Raises
    ------

    ValueError
      They are not eight.

    TypeException
      One of them is no QVector3D.
    """
    if len(points) != 8:
      infoSpec = """The corners of a box are 8 points, and not %d."""
      raise ValueError(infoSpec % len(points))
    for point in points:
      if not isinstance(point, QVector3D):
        raise TypeException('point', point, QVector3D)
    #  QSSGBounds3::QSSGBounds3(const QSSGBoxPoints &points)
    self._noteCreation(QSSGBounds3, lambda: Rituals.callFrom(
        _PART, 'ritual_cute_bounds_make'))
    for point in points:
      self.include(point)

  @overload(THIS)
  def __init__(self, other: QSSGBounds3) -> None:
    """Calls the copy constructor the compiler writes for QSSGBounds3, at
    once."""
    #  QSSGBounds3::QSSGBounds3(const QSSGBounds3 &other)
    self._noteCreation(QSSGBounds3, lambda: Rituals.callFrom(
        _PART, 'ritual_cute_bounds_copy', self._valueOf(other)))
    self._getUglySide()

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMatrix4x4)
  def transform(self, inMatrix: QMatrix4x4) -> None:
    """
    Calls Qt's 'void QSSGBounds3::transform(const QMatrix4x4 &inMatrix)':
    makes this the smallest box around itself moved, turned and scaled.
    """
    #  void QSSGBounds3::transform(const QMatrix4x4 &inMatrix)
    self.uglySide.call(
        'ritual_cute_bounds_transform', self._valueOf(inMatrix))

  @overload(QVector3D)
  def include(self, v: QVector3D) -> None:
    """Calls Qt's 'void QSSGBounds3::include(const QVector3D &v)': makes the
    box just large enough to hold a point as well."""
    #  void QSSGBounds3::include(const QVector3D &v)
    self.uglySide.call('ritual_cute_bounds_include_point', self._valueOf(v))

  @overload(THIS)
  def include(self, b: QSSGBounds3) -> None:
    """Calls Qt's 'void QSSGBounds3::include(const QSSGBounds3 &b)': makes
    the box just large enough to hold another as well."""
    #  void QSSGBounds3::include(const QSSGBounds3 &b)
    self.uglySide.call('ritual_cute_bounds_include', self._valueOf(b))

  def isEmpty(self) -> bool:
    """Calls Qt's 'bool QSSGBounds3::isEmpty() const'."""
    #  bool QSSGBounds3::isEmpty() const
    return self.uglySide.call('ritual_cute_bounds_is_empty')

  def isFinite(self) -> bool:
    """Calls Qt's 'bool QSSGBounds3::isFinite() const': whether each number
    of its corners is one."""
    #  bool QSSGBounds3::isFinite() const
    return self.uglySide.call('ritual_cute_bounds_is_finite')

  @overload(THIS)
  def intersects(self, b: QSSGBounds3) -> bool:
    """Calls Qt's 'bool QSSGBounds3::intersects(const QSSGBounds3 &b)
    const': whether two boxes touch or share anything."""
    #  bool QSSGBounds3::intersects(const QSSGBounds3 &b) const
    return self.uglySide.call(
        'ritual_cute_bounds_intersects', self._valueOf(b))

  @overload(THIS, int)
  def intersects1D(self, a: QSSGBounds3, axis: int) -> bool:
    """
    Calls Qt's 'bool QSSGBounds3::intersects1D(const QSSGBounds3 &a, quint32
    axis) const': whether two boxes touch or share anything along one axis.

    Parameters
    ----------

    a : QSSGBounds3
      The other box.

    axis : int
      0, 1 or 2, for x, y or z. ValueError for any other.
    """
    #  bool QSSGBounds3::intersects1D(const QSSGBounds3 &a, quint32 axis)
    #      const
    return self.uglySide.call(
        'ritual_cute_bounds_intersects_axis', self._valueOf(a),
        self._checkAxis(axis))

  @overload(QVector3D)
  def contains(self, v: QVector3D) -> bool:
    """Calls Qt's 'bool QSSGBounds3::contains(const QVector3D &v) const',
    true on a side as well."""
    #  bool QSSGBounds3::contains(const QVector3D &v) const
    return self.uglySide.call(
        'ritual_cute_bounds_contains', self._valueOf(v))

  @overload(THIS)
  def isInside(self, box: QSSGBounds3) -> bool:
    """Calls Qt's 'bool QSSGBounds3::isInside(const QSSGBounds3 &box)
    const': whether all of this box is in another."""
    #  bool QSSGBounds3::isInside(const QSSGBounds3 &box) const
    return self.uglySide.call(
        'ritual_cute_bounds_is_inside', self._valueOf(box))

  @overload()
  def center(self) -> QVector3D:
    """Calls Qt's 'QVector3D QSSGBounds3::center() const'."""
    #  QVector3D QSSGBounds3::center() const
    return self._readVector('ritual_cute_bounds_center')

  @overload(int)
  def center(self, axis: int) -> float:
    """Calls Qt's 'float QSSGBounds3::center(quint32 axis) const': the middle
    along an axis, 0, 1 or 2. ValueError for any other."""
    #  float QSSGBounds3::center(quint32 axis) const
    return self.uglySide.call(
        'ritual_cute_bounds_center_axis', self._checkAxis(axis))

  @overload()
  def extents(self) -> QVector3D:
    """Calls Qt's 'QVector3D QSSGBounds3::extents() const': how far the box
    reaches from its middle, half of 'dimensions'."""
    #  QVector3D QSSGBounds3::extents() const
    return self._readVector('ritual_cute_bounds_extents')

  @overload(int)
  def extents(self, axis: int) -> float:
    """Calls Qt's 'float QSSGBounds3::extents(quint32 axis) const': the same
    along an axis, 0, 1 or 2. ValueError for any other."""
    #  float QSSGBounds3::extents(quint32 axis) const
    return self.uglySide.call(
        'ritual_cute_bounds_extents_axis', self._checkAxis(axis))

  def dimensions(self) -> QVector3D:
    """Calls Qt's 'QVector3D QSSGBounds3::dimensions() const': the width, the
    height and the depth."""
    #  QVector3D QSSGBounds3::dimensions() const
    return self._readVector('ritual_cute_bounds_dimensions')

  @overload(float)
  def scale(self, scale: float) -> None:
    """Calls Qt's 'void QSSGBounds3::scale(float scale)': makes the box so
    many times as large, around its middle."""
    #  void QSSGBounds3::scale(float scale)
    self.uglySide.call('ritual_cute_bounds_scale', scale)

  @overload(float)
  def fatten(self, distance: float) -> None:
    """Calls Qt's 'void QSSGBounds3::fatten(double distance)': moves each
    side out by a distance."""
    #  void QSSGBounds3::fatten(double distance)
    self.uglySide.call('ritual_cute_bounds_fatten', distance)

  def toQSSGBoxPoints(self) -> List[QVector3D]:
    """Calls Qt's 'QSSGBoxPoints QSSGBounds3::toQSSGBoxPoints() const': the 8
    corners, each (0, 0, 0) for an empty box."""
    #  QSSGBoxPoints QSSGBounds3::toQSSGBoxPoints() const
    return [self._readVector('ritual_cute_bounds_corner', place)
            for place in range(8)]

  def toQSSGBoxPointsNoEmptyCheck(self) -> List[QVector3D]:
    """
    Qt's 'QSSGBoxPoints QSSGBounds3::toQSSGBoxPointsNoEmptyCheck() const',
    the 8 corners of a box known not to be empty. Here it is looked at, and
    those of an empty one are as 'toQSSGBoxPoints' gives them.
    """
    #  QSSGBoxPoints QSSGBounds3::toQSSGBoxPointsNoEmptyCheck() const
    return self.toQSSGBoxPoints()

  @overload(QVector3D)
  def getSupport(self, direction: QVector3D) -> QVector3D:
    """Calls Qt's 'QVector3D QSSGBounds3::getSupport(const QVector3D
    &direction) const': the corner that lies farthest in a direction."""
    #  QVector3D QSSGBounds3::getSupport(const QVector3D &direction) const
    return self._readVector(
        'ritual_cute_bounds_support', self._valueOf(direction))
