"""
QQuaternion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qquaternion.h, Qt 6.12.0. Changes made here are lost, save
#  'eulerAngles', written by hand on 2026-12-06, and 'fromRotationMatrix',
#  'toRotationMatrix', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QVector3D, QVector4D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuaternion(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuaternion: a plain Python object standing in front
  of one C++ QQuaternion.

  C++ hands a QQuaternion around as a copy, so every C++ QQuaternion behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuaternion that has a ritual and that Python can
  call so far, 48 names in all: 'isNull', 'isIdentity', 'vector',
  'setVector', 'x', 'y', 'z', 'scalar', 'setX', 'setY', 'setZ', 'setScalar',
  'dotProduct', 'length', 'lengthSquared', 'normalized', 'normalize',
  'inverted', 'conjugated', 'rotatedVector', '__iadd__', '__isub__',
  '__imul__', '__itruediv__', '__eq__', '__ne__', '__add__', '__sub__',
  '__rmul__', '__mul__', '__neg__', '__truediv__', 'toVector4D',
  'getAxisAndAngle', 'fromAxisAndAngle', 'toEulerAngles', 'getEulerAngles',
  'fromEulerAngles', 'toAxes', 'fromAxes', 'getAxes', 'fromDirection',
  'rotationTo', 'slerp', 'nlerp', 'eulerAngles', 'fromRotationMatrix',
  'toRotationMatrix'. It can be made from Python, in 6 ways; see
  '__init__'. The data members of Qt's QQuaternion that Python can read
  are attributes, 4 in all: 'wp', 'xp', 'yp', 'zp'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant QQuaternion::operator QVariant() const': an operator
    Python has no name for.
  - Qt's 'QQuaternion::~QQuaternion()': the destructor: Python removes its
    C++ QQuaternion by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 64 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here; 1 a template.

  What to expect
  --------------

  - The C++ QQuaternion is created at the first use, not by
    'QQuaternion(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuaternion back gives a copy the ritual made for
    Python, in a new cute QQuaternion.
  - Qt's 'fromRotationMatrix' and 'toRotationMatrix' take and give a
    cute QMatrix3x3, a class written by hand for Qt's QGenericMatrix<3, 3,
    float>.
  - Qt's 'eulerAngles', whose ritual the compiler refused as it would be
    written, is written by hand on a hand ritual: Qt's struct
    'QQuaternion::EulerAngles<float>' has no cute class, so its three
    members come as a tuple, as 'pitch, yaw, roll = q.eulerAngles()'.
  """

  #  The classes Qt writes inside QQuaternion, each a class in here as in
  #  C++.

  class Axes(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuaternion::Axes: a plain Python object standing
    in front of one C++ QQuaternion::Axes.

    C++ hands a QQuaternion::Axes around as a copy, so every C++
    QQuaternion::Axes behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuaternion::Axes yet. It can be made from Python, in
    2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuaternion::Axes::~Axes()': the destructor: Python removes its
      C++ QQuaternion::Axes by it, and has no other use for it.
    - Qt's 'reads the data member Axis QQuaternion::Axes::x': names
      'QQuaternion::Axis', which stands beside this class inside
      'QQuaternion' and cannot be named from here.
    - Qt's 'reads the data member Axis QQuaternion::Axes::y': names
      'QQuaternion::Axis', which stands beside this class inside
      'QQuaternion' and cannot be named from here.
    - Qt's 'reads the data member Axis QQuaternion::Axes::z': names
      'QQuaternion::Axis', which stands beside this class inside
      'QQuaternion' and cannot be named from here.

    What to expect
    --------------

    - The C++ QQuaternion::Axes is created at the first use, not by
      'QQuaternion::Axes(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuaternion::Axes back gives a copy the ritual made
      for Python, in a new cute QQuaternion::Axes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuaternion::Axes'

    #  Qt's '~QQuaternion::Axes()'. Naming it makes this a value class:
    #  Python owns every C++ QQuaternion::Axes behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQuaternion4AxesD1Ev'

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

    def __copy__(self) -> Axes:
      """
      Gives a new QQuaternion::Axes made by Qt's copy constructor: a C++
      QQuaternion::Axes of its own, which Python owns, holding what this one
      holds.
      """
      return QQuaternion.Axes(self)

    def __deepcopy__(self, memo: dict) -> Axes:
      """As '__copy__': C++ copies a QQuaternion::Axes whole."""
      return QQuaternion.Axes(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQuaternion::Axes::Axes()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qquaternion-axes.html#Axes
      """
      #  QQuaternion::Axes::Axes()
      self._noteCreation(QQuaternion.Axes, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QQuaternion4AxesC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQuaternion.Axes) -> None:
      """
      Notes what was given, for Qt's 'QQuaternion::Axes::Axes(const
      QQuaternion::Axes &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qquaternion-axes.html#Axes

      Parameters
      ----------

      other : QQuaternion.Axes
        Passed on as a value: Qt reads the C++ QQuaternion::Axes, which stays
        Python's own.
      """
      #  QQuaternion::Axes::Axes(const QQuaternion::Axes &other)
      self._noteCreation(QQuaternion.Axes, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QQuaternion4AxesC1ERKS0_',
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

  class Axis(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuaternion::Axis: a plain Python object standing
    in front of one C++ QQuaternion::Axis.

    C++ hands a QQuaternion::Axis around as a copy, so every C++
    QQuaternion::Axis behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuaternion::Axis that has a ritual and that
    Python can call so far, 2 names in all: 'fromVector3D', 'toVector3D'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuaternion::Axis that Python can read are attributes, 3 in all:
    'x', 'y', 'z'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuaternion::Axis::~Axis()': the destructor: Python removes its
      C++ QQuaternion::Axis by it, and has no other use for it.

    What has no ritual
    ------------------

    2 of the 7 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QQuaternion::Axis is created at the first use, not by
      'QQuaternion::Axis(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuaternion::Axis back gives a copy the ritual made
      for Python, in a new cute QQuaternion::Axis.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QVector3D = WAIT['QVector3D']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QVector3D)
    def fromVector3D(v: QVector3D) -> QQuaternion.Axis:
      """
      Calls Qt's 'Axis QQuaternion::Axis::fromVector3D(QVector3D v)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquaternion-axis.html#fromVector3D

      Parameters
      ----------

      v : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.

      Returns
      -------

      QQuaternion.Axis
        A new cute QQuaternion::Axis around the copy Qt gave back. Python
        owns it.
      """
      #  Axis QQuaternion::Axis::fromVector3D(QVector3D v)
      address = Rituals.callFrom(
          'QtGui', 'ritual_ZN11QQuaternion4Axis12fromVector3DE9QVector3D',
          CuteMixin._valueOf(v),
      )
      return QQuaternion.Axis._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuaternion::Axis'

    #  Qt's '~QQuaternion::Axis()'. Naming it makes this a value class:
    #  Python owns every C++ QQuaternion::Axis behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQuaternion4AxisD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuaternion::Axis, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    x = Field()
    y = Field()
    z = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'float QQuaternion::Axis::x'.
      """
      #  reads the data member float QQuaternion::Axis::x
      return self.uglySide.call('ritual_get_11QQuaternion4Axis1x')

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'float QQuaternion::Axis::y'.
      """
      #  reads the data member float QQuaternion::Axis::y
      return self.uglySide.call('ritual_get_11QQuaternion4Axis1y')

    @z.GET
    def _getZ(self) -> float:
      """
      Reads Qt's data member 'float QQuaternion::Axis::z'.
      """
      #  reads the data member float QQuaternion::Axis::z
      return self.uglySide.call('ritual_get_11QQuaternion4Axis1z')

    def toVector3D(self) -> QVector3D:
      """
      Calls Qt's 'QVector3D QQuaternion::Axis::toVector3D() const'.

      Qt's own words: https://doc.qt.io/qt-6/qquaternion-axis.html#toVector3D

      Returns
      -------

      QVector3D
        A new cute QVector3D around the copy Qt gave back. Python owns it.
      """
      #  QVector3D QQuaternion::Axis::toVector3D() const
      address = self.uglySide.call(
          'ritual_ZNK11QQuaternion4Axis10toVector3DEv',
      )
      from . import QVector3D
      return QVector3D._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'float QQuaternion::Axis::x'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member float QQuaternion::Axis::x
      self.uglySide.call('ritual_set_11QQuaternion4Axis1x', value)

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'float QQuaternion::Axis::y'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member float QQuaternion::Axis::y
      self.uglySide.call('ritual_set_11QQuaternion4Axis1y', value)

    @z.SET
    def _setZ(self, value: float) -> None:
      """
      Writes Qt's data member 'float QQuaternion::Axis::z'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('z', value, int, float)
      #  writes the data member float QQuaternion::Axis::z
      self.uglySide.call('ritual_set_11QQuaternion4Axis1z', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Axis:
      """
      Gives a new QQuaternion::Axis made by Qt's copy constructor: a C++
      QQuaternion::Axis of its own, which Python owns, holding what this one
      holds.
      """
      return QQuaternion.Axis(self)

    def __deepcopy__(self, memo: dict) -> Axis:
      """As '__copy__': C++ copies a QQuaternion::Axis whole."""
      return QQuaternion.Axis(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQuaternion::Axis::Axis()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qquaternion-axis.html#Axis
      """
      #  QQuaternion::Axis::Axis()
      self._noteCreation(QQuaternion.Axis, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QQuaternion4AxisC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQuaternion.Axis) -> None:
      """
      Notes what was given, for Qt's 'QQuaternion::Axis::Axis(const
      QQuaternion::Axis &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qquaternion-axis.html#Axis

      Parameters
      ----------

      other : QQuaternion.Axis
        Passed on as a value: Qt reads the C++ QQuaternion::Axis, which stays
        Python's own.
      """
      #  QQuaternion::Axis::Axis(const QQuaternion::Axis &other)
      self._noteCreation(QQuaternion.Axis, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QQuaternion4AxisC1ERKS0_',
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
  @overload(THIS, THIS)
  def dotProduct(q1: QQuaternion, q2: QQuaternion) -> float:
    """
    Calls Qt's 'float QQuaternion::dotProduct(const QQuaternion &q1, const
    QQuaternion &q2)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#dotProduct

    Parameters
    ----------

    q1 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  float QQuaternion::dotProduct(const QQuaternion &q1, const QQuaternion
    #      &q2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion10dotProductERKS_S1_',
        CuteMixin._valueOf(q1), CuteMixin._valueOf(q2),
    )

  @staticmethod
  @overload(QVector3D, float)
  def fromAxisAndAngle(axis: QVector3D, angle: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::fromAxisAndAngle(const QVector3D
    &axis, float angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#fromAxisAndAngle

    Parameters
    ----------

    axis : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    angle : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::fromAxisAndAngle(const QVector3D &axis, float
    #      angle)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion16fromAxisAndAngleERK9QVector3Df',
        CuteMixin._valueOf(axis), angle,
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(float, float, float, float)
  def fromAxisAndAngle(
      x: float,
      y: float,
      z: float,
      angle: float,
  ) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::fromAxisAndAngle(float x, float y,
    float z, float angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#fromAxisAndAngle

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    angle : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::fromAxisAndAngle(float x, float y, float z,
    #      float angle)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion16fromAxisAndAngleEffff',
        x, y, z, angle,
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(float, float, float)
  def fromEulerAngles(pitch: float, yaw: float, roll: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::fromEulerAngles(float pitch, float
    yaw, float roll)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#fromEulerAngles

    Parameters
    ----------

    pitch : float
      Passed on as it is.

    yaw : float
      Passed on as it is.

    roll : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::fromEulerAngles(float pitch, float yaw, float
    #      roll)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion15fromEulerAnglesEfff',
        pitch, yaw, roll,
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(Axes)
  def fromAxes(axes: Axes) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::fromAxes(Axes axes)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#fromAxes

    Parameters
    ----------

    axes : Axes
      Passed on as a value: Qt reads the C++ QQuaternion::Axes, which stays
      Python's own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::fromAxes(Axes axes)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion8fromAxesENS_4AxesE',
        CuteMixin._valueOf(axes),
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(QVector3D, QVector3D, QVector3D)
  def fromAxes(
      xAxis: QVector3D,
      yAxis: QVector3D,
      zAxis: QVector3D,
  ) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::fromAxes(const QVector3D &xAxis,
    const QVector3D &yAxis, const QVector3D &zAxis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#fromAxes

    Parameters
    ----------

    xAxis : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    yAxis : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    zAxis : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::fromAxes(const QVector3D &xAxis, const
    #      QVector3D &yAxis, const QVector3D &zAxis)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion8fromAxesERK9QVector3DS2_S2_',
        CuteMixin._valueOf(xAxis), CuteMixin._valueOf(yAxis),
        CuteMixin._valueOf(zAxis),
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(QVector3D, QVector3D)
  def fromDirection(direction: QVector3D, up: QVector3D) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::fromDirection(const QVector3D
    &direction, const QVector3D &up)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#fromDirection

    Parameters
    ----------

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    up : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::fromDirection(const QVector3D &direction,
    #      const QVector3D &up)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion13fromDirectionERK9QVector3DS2_',
        CuteMixin._valueOf(direction), CuteMixin._valueOf(up),
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(QVector3D, QVector3D)
  def rotationTo(from_: QVector3D, to: QVector3D) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::rotationTo(const QVector3D &from,
    const QVector3D &to)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#rotationTo

    Parameters
    ----------

    from_ : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    to : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::rotationTo(const QVector3D &from, const
    #      QVector3D &to)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion10rotationToERK9QVector3DS2_',
        CuteMixin._valueOf(from_), CuteMixin._valueOf(to),
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(THIS, THIS, float)
  def slerp(q1: QQuaternion, q2: QQuaternion, t: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::slerp(const QQuaternion &q1, const
    QQuaternion &q2, float t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#slerp

    Parameters
    ----------

    q1 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    t : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::slerp(const QQuaternion &q1, const
    #      QQuaternion &q2, float t)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion5slerpERKS_S1_f',
        CuteMixin._valueOf(q1), CuteMixin._valueOf(q2), t,
    )
    return QQuaternion._cuteOwning(address)

  @staticmethod
  @overload(THIS, THIS, float)
  def nlerp(q1: QQuaternion, q2: QQuaternion, t: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::nlerp(const QQuaternion &q1, const
    QQuaternion &q2, float t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#nlerp

    Parameters
    ----------

    q1 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    t : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::nlerp(const QQuaternion &q1, const
    #      QQuaternion &q2, float t)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternion5nlerpERKS_S1_f',
        CuteMixin._valueOf(q1), CuteMixin._valueOf(q2), t,
    )
    return QQuaternion._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuaternion'

  #  Qt's '~QQuaternion()'. Naming it makes this a value class: Python owns
  #  every C++ QQuaternion behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQuaternionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuaternion, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  wp = Field()
  xp = Field()
  yp = Field()
  zp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wp.GET
  def _getWp(self) -> float:
    """
    Reads Qt's data member 'float QQuaternion::wp'.
    """
    #  reads the data member float QQuaternion::wp
    return self.uglySide.call('ritual_get_11QQuaternion2wp')

  @xp.GET
  def _getXp(self) -> float:
    """
    Reads Qt's data member 'float QQuaternion::xp'.
    """
    #  reads the data member float QQuaternion::xp
    return self.uglySide.call('ritual_get_11QQuaternion2xp')

  @yp.GET
  def _getYp(self) -> float:
    """
    Reads Qt's data member 'float QQuaternion::yp'.
    """
    #  reads the data member float QQuaternion::yp
    return self.uglySide.call('ritual_get_11QQuaternion2yp')

  @zp.GET
  def _getZp(self) -> float:
    """
    Reads Qt's data member 'float QQuaternion::zp'.
    """
    #  reads the data member float QQuaternion::zp
    return self.uglySide.call('ritual_get_11QQuaternion2zp')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQuaternion::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#isNull
    """
    #  bool QQuaternion::isNull() const
    return self.uglySide.call('ritual_ZNK11QQuaternion6isNullEv')

  def isIdentity(self) -> bool:
    """
    Calls Qt's 'bool QQuaternion::isIdentity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#isIdentity
    """
    #  bool QQuaternion::isIdentity() const
    return self.uglySide.call('ritual_ZNK11QQuaternion10isIdentityEv')

  def vector(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuaternion::vector() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#vector

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuaternion::vector() const
    address = self.uglySide.call('ritual_ZNK11QQuaternion6vectorEv')
    from . import QVector3D
    return QVector3D._cuteOwning(address)

  def x(self) -> float:
    """
    Calls Qt's 'float QQuaternion::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#x
    """
    #  float QQuaternion::x() const
    return self.uglySide.call('ritual_ZNK11QQuaternion1xEv')

  def y(self) -> float:
    """
    Calls Qt's 'float QQuaternion::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#y
    """
    #  float QQuaternion::y() const
    return self.uglySide.call('ritual_ZNK11QQuaternion1yEv')

  def z(self) -> float:
    """
    Calls Qt's 'float QQuaternion::z() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#z
    """
    #  float QQuaternion::z() const
    return self.uglySide.call('ritual_ZNK11QQuaternion1zEv')

  def scalar(self) -> float:
    """
    Calls Qt's 'float QQuaternion::scalar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#scalar
    """
    #  float QQuaternion::scalar() const
    return self.uglySide.call('ritual_ZNK11QQuaternion6scalarEv')

  def length(self) -> float:
    """
    Calls Qt's 'float QQuaternion::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#length
    """
    #  float QQuaternion::length() const
    return self.uglySide.call('ritual_ZNK11QQuaternion6lengthEv')

  def lengthSquared(self) -> float:
    """
    Calls Qt's 'float QQuaternion::lengthSquared() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#lengthSquared
    """
    #  float QQuaternion::lengthSquared() const
    return self.uglySide.call('ritual_ZNK11QQuaternion13lengthSquaredEv')

  def normalized(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::normalized() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#normalized

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::normalized() const
    address = self.uglySide.call('ritual_ZNK11QQuaternion10normalizedEv')
    return QQuaternion._cuteOwning(address)

  def inverted(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::inverted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#inverted

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::inverted() const
    address = self.uglySide.call('ritual_ZNK11QQuaternion8invertedEv')
    return QQuaternion._cuteOwning(address)

  def conjugated(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::conjugated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#conjugated

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::conjugated() const
    address = self.uglySide.call('ritual_ZNK11QQuaternion10conjugatedEv')
    return QQuaternion._cuteOwning(address)

  @overload(QVector3D)
  def rotatedVector(self, vector: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuaternion::rotatedVector(const QVector3D &vector)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#rotatedVector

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
    #  QVector3D QQuaternion::rotatedVector(const QVector3D &vector) const
    address = self.uglySide.call(
        'ritual_ZNK11QQuaternion13rotatedVectorERK9QVector3D',
        self._valueOf(vector),
    )
    from . import QVector3D
    return QVector3D._cuteOwning(address)

  def toVector4D(self) -> QVector4D:
    """
    Calls Qt's 'QVector4D QQuaternion::toVector4D() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#toVector4D

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QQuaternion::toVector4D() const
    address = self.uglySide.call('ritual_ZNK11QQuaternion10toVector4DEv')
    from . import QVector4D
    return QVector4D._cuteOwning(address)

  def toEulerAngles(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuaternion::toEulerAngles() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#toEulerAngles

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuaternion::toEulerAngles() const
    address = self.uglySide.call('ritual_ZNK11QQuaternion13toEulerAnglesEv')
    from . import QVector3D
    return QVector3D._cuteOwning(address)

  def toAxes(self) -> Axes:
    """
    Calls Qt's 'Axes QQuaternion::toAxes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#toAxes

    Returns
    -------

    Axes
      A new cute QQuaternion::Axes around the copy Qt gave back. Python owns
      it.
    """
    #  Axes QQuaternion::toAxes() const
    address = self.uglySide.call('ritual_ZNK11QQuaternion6toAxesEv')
    return QQuaternion.Axes._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wp.SET
  def _setWp(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuaternion::wp'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('wp', value, int, float)
    #  writes the data member float QQuaternion::wp
    self.uglySide.call('ritual_set_11QQuaternion2wp', value)

  @xp.SET
  def _setXp(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuaternion::xp'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xp', value, int, float)
    #  writes the data member float QQuaternion::xp
    self.uglySide.call('ritual_set_11QQuaternion2xp', value)

  @yp.SET
  def _setYp(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuaternion::yp'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yp', value, int, float)
    #  writes the data member float QQuaternion::yp
    self.uglySide.call('ritual_set_11QQuaternion2yp', value)

  @zp.SET
  def _setZp(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuaternion::zp'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('zp', value, int, float)
    #  writes the data member float QQuaternion::zp
    self.uglySide.call('ritual_set_11QQuaternion2zp', value)

  @overload(QVector3D)
  def setVector(self, vector: QVector3D) -> None:
    """
    Calls Qt's 'void QQuaternion::setVector(const QVector3D &vector)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#setVector

    Parameters
    ----------

    vector : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuaternion::setVector(const QVector3D &vector)
    self.uglySide.call(
        'ritual_ZN11QQuaternion9setVectorERK9QVector3D',
        self._valueOf(vector),
    )

  @overload(float, float, float)
  def setVector(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QQuaternion::setVector(float x, float y, float z)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#setVector

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QQuaternion::setVector(float x, float y, float z)
    self.uglySide.call('ritual_ZN11QQuaternion9setVectorEfff', x, y, z)

  @overload(float)
  def setX(self, x: float) -> None:
    """
    Calls Qt's 'void QQuaternion::setX(float x)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#setX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuaternion::setX(float x)
    self.uglySide.call('ritual_ZN11QQuaternion4setXEf', x)

  @overload(float)
  def setY(self, y: float) -> None:
    """
    Calls Qt's 'void QQuaternion::setY(float y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#setY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuaternion::setY(float y)
    self.uglySide.call('ritual_ZN11QQuaternion4setYEf', y)

  @overload(float)
  def setZ(self, z: float) -> None:
    """
    Calls Qt's 'void QQuaternion::setZ(float z)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#setZ

    Parameters
    ----------

    z : float
      Passed on as it is.
    """
    #  void QQuaternion::setZ(float z)
    self.uglySide.call('ritual_ZN11QQuaternion4setZEf', z)

  @overload(float)
  def setScalar(self, scalar: float) -> None:
    """
    Calls Qt's 'void QQuaternion::setScalar(float scalar)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#setScalar

    Parameters
    ----------

    scalar : float
      Passed on as it is.
    """
    #  void QQuaternion::setScalar(float scalar)
    self.uglySide.call('ritual_ZN11QQuaternion9setScalarEf', scalar)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuaternion:
    """
    Gives a new QQuaternion made by Qt's copy constructor: a C++ QQuaternion
    of its own, which Python owns, holding what this one holds.
    """
    return QQuaternion(self)

  def __deepcopy__(self, memo: dict) -> QQuaternion:
    """As '__copy__': C++ copies a QQuaternion whole."""
    return QQuaternion(self)

  @overload(THIS)
  def __iadd__(self, quaternion: QQuaternion) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion &QQuaternion::operator+=(const QQuaternion
    &quaternion)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator+=

    Parameters
    ----------

    quaternion : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  QQuaternion &QQuaternion::operator+=(const QQuaternion &quaternion)
    self.uglySide.call(
        'ritual_ZN11QQuaternionpLERKS_', self._valueOf(quaternion),
    )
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
  def __isub__(self, quaternion: QQuaternion) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion &QQuaternion::operator-=(const QQuaternion
    &quaternion)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator-=

    Parameters
    ----------

    quaternion : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  QQuaternion &QQuaternion::operator-=(const QQuaternion &quaternion)
    self.uglySide.call(
        'ritual_ZN11QQuaternionmIERKS_', self._valueOf(quaternion),
    )
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __imul__(self, factor: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion &QQuaternion::operator*=(float factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator*=

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  QQuaternion &QQuaternion::operator*=(float factor)
    self.uglySide.call('ritual_ZN11QQuaternionmLEf', factor)
    return self

  @overload(THIS)
  def __imul__(self, quaternion: QQuaternion) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion &QQuaternion::operator*=(const QQuaternion
    &quaternion)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator*=

    Parameters
    ----------

    quaternion : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  QQuaternion &QQuaternion::operator*=(const QQuaternion &quaternion)
    self.uglySide.call(
        'ritual_ZN11QQuaternionmLERKS_', self._valueOf(quaternion),
    )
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
  def __itruediv__(self, divisor: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion &QQuaternion::operator/=(float divisor)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator/=

    Parameters
    ----------

    divisor : float
      Passed on as it is.
    """
    #  QQuaternion &QQuaternion::operator/=(float divisor)
    self.uglySide.call('ritual_ZN11QQuaterniondVEf', divisor)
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
  def __eq__(self, q2: QQuaternion) -> bool:
    """
    Calls Qt's 'bool operator==(const QQuaternion &q1, const QQuaternion
    &q2)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator==

    Parameters
    ----------

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  bool operator==(const QQuaternion &q1, const QQuaternion &q2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK11QQuaternionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(q2),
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
  def __ne__(self, q2: QQuaternion) -> bool:
    """
    Calls Qt's 'bool operator!=(const QQuaternion &q1, const QQuaternion
    &q2)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator!=

    Parameters
    ----------

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  bool operator!=(const QQuaternion &q1, const QQuaternion &q2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK11QQuaternionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(q2),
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
  def __add__(self, q2: QQuaternion) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion operator+(const QQuaternion &q1, const
    QQuaternion &q2)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator+

    Parameters
    ----------

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion operator+(const QQuaternion &q1, const QQuaternion &q2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZplRK11QQuaternionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(q2),
    )
    return QQuaternion._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __sub__(self, q2: QQuaternion) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion operator-(const QQuaternion &q1, const
    QQuaternion &q2)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator-

    Parameters
    ----------

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion operator-(const QQuaternion &q1, const QQuaternion &q2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmiRK11QQuaternionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(q2),
    )
    return QQuaternion._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __rmul__(self, factor: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion operator*(float factor, const QQuaternion
    &quaternion)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator*

    Parameters
    ----------

    factor : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion operator*(float factor, const QQuaternion &quaternion)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlfRK11QQuaternion',
        factor, CuteMixin._valueOf(self),
    )
    return QQuaternion._cuteOwning(address)

  @overload.fallback
  def __rmul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __mul__(self, factor: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion operator*(const QQuaternion &quaternion, float
    factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator*

    Parameters
    ----------

    factor : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion operator*(const QQuaternion &quaternion, float factor)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK11QQuaternionf',
        CuteMixin._valueOf(self), factor,
    )
    return QQuaternion._cuteOwning(address)

  @overload(THIS)
  def __mul__(self, q2: QQuaternion) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion operator*(const QQuaternion &q1, const
    QQuaternion &q2)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator*

    Parameters
    ----------

    q2 : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion operator*(const QQuaternion &q1, const QQuaternion &q2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZmlRK11QQuaternionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(q2),
    )
    return QQuaternion._cuteOwning(address)

  @overload.fallback
  def __mul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __neg__(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion operator-(const QQuaternion &quaternion)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator-

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion operator-(const QQuaternion &quaternion)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZngRK11QQuaternion', CuteMixin._valueOf(self),
    )
    return QQuaternion._cuteOwning(address)

  @overload(float)
  def __truediv__(self, divisor: float) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion operator/(const QQuaternion &quaternion, float
    divisor)'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#operator/

    Parameters
    ----------

    divisor : float
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion operator/(const QQuaternion &quaternion, float divisor)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZdvRK11QQuaternionf',
        CuteMixin._valueOf(self), divisor,
    )
    return QQuaternion._cuteOwning(address)

  @overload.fallback
  def __truediv__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QQuaternion::QQuaternion()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#QQuaternion
    """
    #  QQuaternion::QQuaternion()
    self._noteCreation(QQuaternion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternionC1Ev',
    ))

  @overload(Qt.Initialization)
  def __init__(self, a0: Qt.Initialization) -> None:
    """
    Notes what was given, for Qt's
    'QQuaternion::QQuaternion(Qt::Initialization a0)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#QQuaternion

    Parameters
    ----------

    a0 : Qt.Initialization
      Passed on as its number.
    """
    #  QQuaternion::QQuaternion(Qt::Initialization a0)
    self._noteCreation(QQuaternion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternionC1EN2Qt14InitializationE', a0.value,
    ))

  @overload(float, float, float, float)
  def __init__(
      self,
      scalar: float,
      xpos: float,
      ypos: float,
      zpos: float,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQuaternion::QQuaternion(float scalar,
    float xpos, float ypos, float zpos)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#QQuaternion

    Parameters
    ----------

    scalar : float
      Passed on as it is.

    xpos : float
      Passed on as it is.

    ypos : float
      Passed on as it is.

    zpos : float
      Passed on as it is.
    """
    #  QQuaternion::QQuaternion(float scalar, float xpos, float ypos, float
    #      zpos)
    self._noteCreation(QQuaternion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternionC1Effff', scalar, xpos, ypos, zpos,
    ))

  @overload(float, QVector3D)
  def __init__(self, scalar: float, vector: QVector3D) -> None:
    """
    Notes what was given, for Qt's 'QQuaternion::QQuaternion(float scalar,
    const QVector3D &vector)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#QQuaternion

    Parameters
    ----------

    scalar : float
      Passed on as it is.

    vector : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  QQuaternion::QQuaternion(float scalar, const QVector3D &vector)
    self._noteCreation(QQuaternion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternionC1EfRK9QVector3D',
        scalar, self._valueOf(vector),
    ))

  @overload(QVector4D)
  def __init__(self, vector: QVector4D) -> None:
    """
    Notes what was given, for Qt's 'QQuaternion::QQuaternion(const QVector4D
    &vector)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#QQuaternion

    Parameters
    ----------

    vector : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  QQuaternion::QQuaternion(const QVector4D &vector)
    self._noteCreation(QQuaternion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternionC1ERK9QVector4D',
        self._valueOf(vector),
    ))

  @overload(THIS)
  def __init__(self, other: QQuaternion) -> None:
    """
    Notes what was given, for Qt's 'QQuaternion::QQuaternion(const
    QQuaternion &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#QQuaternion

    Parameters
    ----------

    other : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  QQuaternion::QQuaternion(const QQuaternion &other)
    self._noteCreation(QQuaternion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QQuaternionC1ERKS_', self._valueOf(other),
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

  def normalize(self) -> None:
    """
    Calls Qt's 'void QQuaternion::normalize()'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#normalize
    """
    #  void QQuaternion::normalize()
    self.uglySide.call('ritual_ZN11QQuaternion9normalizeEv')

  @overload(QVector3D)
  @overload(NoneType)
  def getAxisAndAngle(self, axis: Optional[QVector3D]) -> float:
    """
    Calls Qt's 'void QQuaternion::getAxisAndAngle(QVector3D *axis, float
    *angle) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#getAxisAndAngle

    Parameters
    ----------

    axis : Optional[QVector3D]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    float
      What Qt left in 'angle', in that order.
    """
    #  void QQuaternion::getAxisAndAngle(QVector3D *axis, float *angle) const
    angle = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK11QQuaternion15getAxisAndAngleEP9QVector3DPf',
        self._addressOf(axis), ctypes.addressof(angle),
    )
    return angle.value

  @overload()
  def getAxisAndAngle(self) -> Tuple[float, float, float, float]:
    """
    Calls Qt's 'void QQuaternion::getAxisAndAngle(float *x, float *y, float
    *z, float *angle) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#getAxisAndAngle

    Returns
    -------

    Tuple[float, float, float, float]
      What Qt left in 'x', 'y', 'z' and 'angle', in that order.
    """
    #  void QQuaternion::getAxisAndAngle(float *x, float *y, float *z, float
    #      *angle) const
    x = ctypes.c_float()
    y = ctypes.c_float()
    z = ctypes.c_float()
    angle = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK11QQuaternion15getAxisAndAngleEPfS0_S0_S0_',
        ctypes.addressof(x), ctypes.addressof(y), ctypes.addressof(z),
        ctypes.addressof(angle),
    )
    return x.value, y.value, z.value, angle.value

  def getEulerAngles(self) -> Tuple[float, float, float]:
    """
    Calls Qt's 'void QQuaternion::getEulerAngles(float *pitch, float *yaw,
    float *roll) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#getEulerAngles

    Returns
    -------

    Tuple[float, float, float]
      What Qt left in 'pitch', 'yaw' and 'roll', in that order.
    """
    #  void QQuaternion::getEulerAngles(float *pitch, float *yaw, float
    #      *roll) const
    pitch = ctypes.c_float()
    yaw = ctypes.c_float()
    roll = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK11QQuaternion14getEulerAnglesEPfS0_S0_',
        ctypes.addressof(pitch), ctypes.addressof(yaw),
        ctypes.addressof(roll),
    )
    return pitch.value, yaw.value, roll.value

  @overload(QVector3D, QVector3D, QVector3D)
  @overload(QVector3D, QVector3D, NoneType)
  @overload(QVector3D, NoneType, QVector3D)
  @overload(QVector3D, NoneType, NoneType)
  @overload(NoneType, QVector3D, QVector3D)
  @overload(NoneType, QVector3D, NoneType)
  @overload(NoneType, NoneType, QVector3D)
  @overload(NoneType, NoneType, NoneType)
  def getAxes(
      self,
      xAxis: Optional[QVector3D],
      yAxis: Optional[QVector3D],
      zAxis: Optional[QVector3D],
  ) -> None:
    """
    Calls Qt's 'void QQuaternion::getAxes(QVector3D *xAxis, QVector3D *yAxis,
    QVector3D *zAxis) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#getAxes

    Parameters
    ----------

    xAxis : Optional[QVector3D]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    yAxis : Optional[QVector3D]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    zAxis : Optional[QVector3D]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuaternion::getAxes(QVector3D *xAxis, QVector3D *yAxis,
    #      QVector3D *zAxis) const
    self.uglySide.call(
        'ritual_ZNK11QQuaternion7getAxesEP9QVector3DS1_S1_',
        self._addressOf(xAxis), self._addressOf(yAxis),
        self._addressOf(zAxis),
    )

  def eulerAngles(self) -> Tuple[float, float, float]:
    """
    Gives the rotation as Euler angles, in degrees, as Qt's
    'EulerAngles<float> QQuaternion::eulerAngles() const'. Written by
    hand, on the hand ritual 'ritual_cute_quaternion_euler_angles': the
    ritual as RitualGenerator would write it names the type
    'EulerAngles<float>', which the compiler refuses outside QQuaternion,
    and Qt's struct 'QQuaternion::EulerAngles<float>' has no cute class,
    so its three members, 'pitch', 'yaw' and 'roll', come as a tuple in
    the order Qt declares them, as 'pitch, yaw, roll = q.eulerAngles()'.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#eulerAngles

    Returns
    -------

    Tuple[float, float, float]
      '(pitch, yaw, roll)', each the number C's 'float' holds, as Qt gives
      it.
    """
    angles = (ctypes.c_float * 3)()
    #  EulerAngles<float> QQuaternion::eulerAngles() const
    self.uglySide.call(
        'ritual_cute_quaternion_euler_angles', ctypes.addressof(angles))
    return angles[0], angles[1], angles[2]

  @staticmethod
  @overload(WAIT['QMatrix3x3'])
  def fromRotationMatrix(rot3x3: QMatrix3x3) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuaternion::fromRotationMatrix(const
    QMatrix3x3 &rot3x3)'. Written by hand on 2026-12-07: QMatrix3x3, Qt's
    name for QGenericMatrix<3, 3, float>, has a cute class written by
    hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qquaternion.html#fromRotationMatrix

    Parameters
    ----------

    rot3x3 : QMatrix3x3
      Passed on as a value: Qt reads the C++ QMatrix3x3, which stays
      Python's own.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuaternion::fromRotationMatrix(const QMatrix3x3 &rot3x3)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QQuaternion18fromRotationMatrixERK14QGenericMatrixILi3E'
        'Li3EfE',
        CuteMixin._valueOf(rot3x3),
    )
    return QQuaternion._cuteOwning(address)

  def toRotationMatrix(self) -> QMatrix3x3:
    """
    Calls Qt's 'QMatrix3x3 QQuaternion::toRotationMatrix() const'. Written
    by hand on 2026-12-07: QMatrix3x3, Qt's name for QGenericMatrix<3, 3,
    float>, has a cute class written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qquaternion.html#toRotationMatrix

    Returns
    -------

    QMatrix3x3
      A new cute QMatrix3x3 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix3x3 QQuaternion::toRotationMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK11QQuaternion16toRotationMatrixEv',
    )
    from . import QMatrix3x3
    return QMatrix3x3._cuteOwning(address)


#  Qt's 'QList<QQuaternion>': the list of QQuaternion, which
#  'QList[QQuaternion]' gives. It is made here, so that there is one as soon
#  as there can be a QQuaternion.
QList.createSpecialization(
    QQuaternion, 'value',
    make='ritual_list_make_QQuaternion',
    add='ritual_list_add_QQuaternion',
    size='ritual_list_size_QQuaternion',
    at='ritual_list_at_QQuaternion',
    drop='ritual_list_drop_QQuaternion',
)
