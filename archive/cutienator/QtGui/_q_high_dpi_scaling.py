"""
QHighDpiScaling binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qhighdpiscaling_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QHighDpiScaling to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint
  from . import QPlatformScreen, QScreen, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPlatformScreen = WAIT['QPlatformScreen']
  QPoint = WAIT['QPoint']
  QScreen = WAIT['QScreen']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHighDpiScaling(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHighDpiScaling: a plain Python object standing in
  front of one C++ QHighDpiScaling.

  What exists
  -----------

  Every function of Qt's QHighDpiScaling that has a ritual and that Python
  can call so far, 13 names in all: 'initHighDpiScaling',
  'updateHighDpiScaling', 'setGlobalFactor', 'setScreenFactor', 'isActive',
  'scaleAndOrigin', 'mapPositionFromNative', 'mapPositionToNative',
  'roundScaleFactor', 'rawScaleFactor', 'screenSubfactor',
  'screenForPosition', 'parseScreenScaleFactorsSpec'. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDpi QHighDpiScaling::logicalDpi(const QScreen *screen)': gives a
    type Python has no way to take yet.
  - Qt's 'QDpi QHighDpiScaling::effectiveLogicalDpi(const QPlatformScreen
    *screen, qreal rawFactor, qreal roundedFactor)': gives a type Python has
    no way to take yet.
  - Qt's 'QDebug operator<<(QDebug a0, const ScreenFactor &a1)': an operator
    between other classes, written inside this one.

  What has no ritual
  ------------------

  10 of the 28 functions Qt declares: 6 forbidden; 3 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QHighDpiScaling is created at the first use, not by
    'QHighDpiScaling(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHighDpiScaling.
  - Each name of Qt's QHighDpiScaling that has no cute function yet,
    'effectiveLogicalDpi', 'factor', 'logicalDpi', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QHighDpiScaling, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DpiAdjustmentPolicy(CuteNum, scoped=True):
    """
    The enum 'QHighDpiScaling::DpiAdjustmentPolicy' of Qt, with the 4 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Unset = Kee[int](0)
    Enabled = Kee[int](1)
    Disabled = Kee[int](2)
    UpOnly = Kee[int](3)

  #  The classes Qt writes inside QHighDpiScaling, each a class in here as in
  #  C++.

  class Point(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHighDpiScaling::Point: a plain Python object
    standing in front of one C++ QHighDpiScaling::Point.

    C++ hands a QHighDpiScaling::Point around as a copy, so every C++
    QHighDpiScaling::Point behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QHighDpiScaling::Point yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QHighDpiScaling::Point that Python can read are attributes, 2 in all:
    'kind', 'point'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHighDpiScaling::Point::~Point()': the destructor: Python removes
      its C++ QHighDpiScaling::Point by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QHighDpiScaling::Point is created at the first use, not by
      'QHighDpiScaling::Point(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHighDpiScaling::Point back gives a copy the ritual
      made for Python, in a new cute QHighDpiScaling::Point.
    """

    #  The enums Qt writes inside QHighDpiScaling::Point, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Kind(CuteNum):
      """
      The enum 'QHighDpiScaling::Point::Kind' of Qt, with the 3 names Qt
      gives in it.
      """

      Invalid = Kee[int](0)
      DeviceIndependent = Kee[int](1)
      Native = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHighDpiScaling::Point'

    #  Qt's '~QHighDpiScaling::Point()'. Naming it makes this a value class:
    #  Python owns every C++ QHighDpiScaling::Point behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QHighDpiScaling5PointD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHighDpiScaling::Point, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    kind = Field()
    point = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @kind.GET
    def _getKind(self) -> Kind:
      """
      Reads Qt's data member 'QHighDpiScaling::Point::Kind
      QHighDpiScaling::Point::kind'.
      """
      #  reads the data member Kind QHighDpiScaling::Point::kind
      return QHighDpiScaling.Point.Kind(self.uglySide.call(
          'ritual_get_15QHighDpiScaling5Point4kind',
      ))

    @point.GET
    def _getPoint(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint QHighDpiScaling::Point::point' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QHighDpiScaling::Point. It keeps this object alive
      while it is held.
      """
      #  reads the data member QPoint QHighDpiScaling::Point::point
      address = self.uglySide.call(
          'ritual_get_15QHighDpiScaling5Point5point',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @kind.SET
    def _setKind(self, value: Kind) -> None:
      """
      Writes Qt's data member 'QHighDpiScaling::Point::Kind
      QHighDpiScaling::Point::kind'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QHighDpiScaling.Point.Kind):
        raise TypeException('kind', value, QHighDpiScaling.Point.Kind)
      #  writes the data member Kind QHighDpiScaling::Point::kind
      self.uglySide.call(
          'ritual_set_15QHighDpiScaling5Point4kind', value.value,
      )

    @point.SET
    def _setPoint(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint QHighDpiScaling::Point::point'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('point', value, QPoint)
      #  writes the data member QPoint QHighDpiScaling::Point::point
      self.uglySide.call(
          'ritual_set_15QHighDpiScaling5Point5point', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Point:
      """
      Gives a new QHighDpiScaling::Point made by Qt's copy constructor: a C++
      QHighDpiScaling::Point of its own, which Python owns, holding what this
      one holds.
      """
      return QHighDpiScaling.Point(self)

    def __deepcopy__(self, memo: dict) -> Point:
      """As '__copy__': C++ copies a QHighDpiScaling::Point whole."""
      return QHighDpiScaling.Point(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QHighDpiScaling::Point::Point()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qhighdpiscaling-point.html#Point
      """
      #  QHighDpiScaling::Point::Point()
      self._noteCreation(QHighDpiScaling.Point, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN15QHighDpiScaling5PointC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QHighDpiScaling.Point) -> None:
      """
      Notes what was given, for Qt's 'QHighDpiScaling::Point::Point(const
      QHighDpiScaling::Point &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qhighdpiscaling-point.html#Point

      Parameters
      ----------

      other : QHighDpiScaling.Point
        Passed on as a value: Qt reads the C++ QHighDpiScaling::Point, which
        stays Python's own.
      """
      #  QHighDpiScaling::Point::Point(const QHighDpiScaling::Point &other)
      self._noteCreation(QHighDpiScaling.Point, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN15QHighDpiScaling5PointC1ERKS0_',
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

  class ScaleAndOrigin(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHighDpiScaling::ScaleAndOrigin: a plain Python
    object standing in front of one C++ QHighDpiScaling::ScaleAndOrigin.

    C++ hands a QHighDpiScaling::ScaleAndOrigin around as a copy, so every
    C++ QHighDpiScaling::ScaleAndOrigin behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QHighDpiScaling::ScaleAndOrigin yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QHighDpiScaling::ScaleAndOrigin that Python can read are attributes, 2 in
    all: 'factor', 'origin'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHighDpiScaling::ScaleAndOrigin::~ScaleAndOrigin()': the
      destructor: Python removes its C++ QHighDpiScaling::ScaleAndOrigin by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QHighDpiScaling::ScaleAndOrigin is created at the first use,
      not by 'QHighDpiScaling::ScaleAndOrigin(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHighDpiScaling::ScaleAndOrigin back gives a copy
      the ritual made for Python, in a new cute
      QHighDpiScaling::ScaleAndOrigin.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHighDpiScaling::ScaleAndOrigin'

    #  Qt's '~QHighDpiScaling::ScaleAndOrigin()'. Naming it makes this a
    #  value class: Python owns every C++ QHighDpiScaling::ScaleAndOrigin
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QHighDpiScaling14ScaleAndOriginD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHighDpiScaling::ScaleAndOrigin, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    factor = Field()
    origin = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @factor.GET
    def _getFactor(self) -> float:
      """
      Reads Qt's data member 'qreal QHighDpiScaling::ScaleAndOrigin::factor'.
      """
      #  reads the data member qreal QHighDpiScaling::ScaleAndOrigin::factor
      return self.uglySide.call(
          'ritual_get_15QHighDpiScaling14ScaleAndOrigin6factor',
      )

    @origin.GET
    def _getOrigin(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint QHighDpiScaling::ScaleAndOrigin::origin'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QHighDpiScaling::ScaleAndOrigin. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint QHighDpiScaling::ScaleAndOrigin::origin
      address = self.uglySide.call(
          'ritual_get_15QHighDpiScaling14ScaleAndOrigin6origin',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @factor.SET
    def _setFactor(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QHighDpiScaling::ScaleAndOrigin::factor'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('factor', value, int, float)
      #  writes the data member qreal QHighDpiScaling::ScaleAndOrigin::factor
      self.uglySide.call(
          'ritual_set_15QHighDpiScaling14ScaleAndOrigin6factor', value,
      )

    @origin.SET
    def _setOrigin(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QHighDpiScaling::ScaleAndOrigin::origin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('origin', value, QPoint)
      #  writes the data member QPoint
      #      QHighDpiScaling::ScaleAndOrigin::origin
      self.uglySide.call(
          'ritual_set_15QHighDpiScaling14ScaleAndOrigin6origin',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScaleAndOrigin:
      """
      Gives a new QHighDpiScaling::ScaleAndOrigin made by Qt's copy
      constructor: a C++ QHighDpiScaling::ScaleAndOrigin of its own, which
      Python owns, holding what this one holds.
      """
      return QHighDpiScaling.ScaleAndOrigin(self)

    def __deepcopy__(self, memo: dict) -> ScaleAndOrigin:
      """As '__copy__': C++ copies a QHighDpiScaling::ScaleAndOrigin whole."""
      return QHighDpiScaling.ScaleAndOrigin(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHighDpiScaling::ScaleAndOrigin::ScaleAndOrigin()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhighdpiscaling-scaleandorigin.html
      """
      #  QHighDpiScaling::ScaleAndOrigin::ScaleAndOrigin()
      self._noteCreation(
          QHighDpiScaling.ScaleAndOrigin, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN15QHighDpiScaling14ScaleAndOriginC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QHighDpiScaling.ScaleAndOrigin) -> None:
      """
      Notes what was given, for Qt's
      'QHighDpiScaling::ScaleAndOrigin::ScaleAndOrigin(const
      QHighDpiScaling::ScaleAndOrigin &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhighdpiscaling-scaleandorigin.html

      Parameters
      ----------

      other : QHighDpiScaling.ScaleAndOrigin
        Passed on as a value: Qt reads the C++
        QHighDpiScaling::ScaleAndOrigin, which stays Python's own.
      """
      #  QHighDpiScaling::ScaleAndOrigin::ScaleAndOrigin(const
      #      QHighDpiScaling::ScaleAndOrigin &other)
      self._noteCreation(
          QHighDpiScaling.ScaleAndOrigin, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN15QHighDpiScaling14ScaleAndOriginC1ERKS0_',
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

  class ScreenFactor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHighDpiScaling::ScreenFactor: a plain Python
    object standing in front of one C++ QHighDpiScaling::ScreenFactor.

    C++ hands a QHighDpiScaling::ScreenFactor around as a copy, so every C++
    QHighDpiScaling::ScreenFactor behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QHighDpiScaling::ScreenFactor yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QHighDpiScaling::ScreenFactor that Python can read are attributes, 2 in
    all: 'name', 'factor'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHighDpiScaling::ScreenFactor::~ScreenFactor()': the destructor:
      Python removes its C++ QHighDpiScaling::ScreenFactor by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QHighDpiScaling::ScreenFactor is created at the first use, not
      by 'QHighDpiScaling::ScreenFactor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHighDpiScaling::ScreenFactor back gives a copy the
      ritual made for Python, in a new cute QHighDpiScaling::ScreenFactor.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHighDpiScaling::ScreenFactor'

    #  Qt's '~QHighDpiScaling::ScreenFactor()'. Naming it makes this a value
    #  class: Python owns every C++ QHighDpiScaling::ScreenFactor behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QHighDpiScaling12ScreenFactorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHighDpiScaling::ScreenFactor, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    factor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QHighDpiScaling::ScreenFactor::name'.
      """
      #  reads the data member QString QHighDpiScaling::ScreenFactor::name
      return self.uglySide.call(
          'ritual_get_15QHighDpiScaling12ScreenFactor4name',
      )

    @factor.GET
    def _getFactor(self) -> float:
      """
      Reads Qt's data member 'qreal QHighDpiScaling::ScreenFactor::factor'.
      """
      #  reads the data member qreal QHighDpiScaling::ScreenFactor::factor
      return self.uglySide.call(
          'ritual_get_15QHighDpiScaling12ScreenFactor6factor',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QHighDpiScaling::ScreenFactor::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QHighDpiScaling::ScreenFactor::name
      self.uglySide.call(
          'ritual_set_15QHighDpiScaling12ScreenFactor4name', value,
      )

    @factor.SET
    def _setFactor(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QHighDpiScaling::ScreenFactor::factor'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('factor', value, int, float)
      #  writes the data member qreal QHighDpiScaling::ScreenFactor::factor
      self.uglySide.call(
          'ritual_set_15QHighDpiScaling12ScreenFactor6factor', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScreenFactor:
      """
      Gives a new QHighDpiScaling::ScreenFactor made by Qt's copy
      constructor: a C++ QHighDpiScaling::ScreenFactor of its own, which
      Python owns, holding what this one holds.
      """
      return QHighDpiScaling.ScreenFactor(self)

    def __deepcopy__(self, memo: dict) -> ScreenFactor:
      """As '__copy__': C++ copies a QHighDpiScaling::ScreenFactor whole."""
      return QHighDpiScaling.ScreenFactor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str, float)
    def __init__(self, name: str, factor: float) -> None:
      """
      Notes what was given, for Qt's
      'QHighDpiScaling::ScreenFactor::ScreenFactor(QString name, qreal
      factor)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhighdpiscaling-screenfactor.html#ScreenFactor

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.

      factor : float
        Passed on as it is.
      """
      #  QHighDpiScaling::ScreenFactor::ScreenFactor(QString name, qreal
      #      factor)
      self._noteCreation(
          QHighDpiScaling.ScreenFactor, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN15QHighDpiScaling12ScreenFactorC1E7QStringd',
              name, factor,
          ))

    @overload(THIS)
    def __init__(self, other: QHighDpiScaling.ScreenFactor) -> None:
      """
      Notes what was given, for Qt's
      'QHighDpiScaling::ScreenFactor::ScreenFactor(const
      QHighDpiScaling::ScreenFactor &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhighdpiscaling-screenfactor.html#ScreenFactor

      Parameters
      ----------

      other : QHighDpiScaling.ScreenFactor
        Passed on as a value: Qt reads the C++ QHighDpiScaling::ScreenFactor,
        which stays Python's own.
      """
      #  QHighDpiScaling::ScreenFactor::ScreenFactor(const
      #      QHighDpiScaling::ScreenFactor &other)
      self._noteCreation(
          QHighDpiScaling.ScreenFactor, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN15QHighDpiScaling12ScreenFactorC1ERKS0_',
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

  #  Qt's 'QList<QHighDpiScaling::ScreenFactor>': the list of
  #  QHighDpiScaling::ScreenFactor, which 'QList[ScreenFactor]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QHighDpiScaling::ScreenFactor.
  QList.createSpecialization(
      ScreenFactor, 'value',
      make='ritual_list_make_QHighDpiScaling__ScreenFactor',
      add='ritual_list_add_QHighDpiScaling__ScreenFactor',
      size='ritual_list_size_QHighDpiScaling__ScreenFactor',
      at='ritual_list_at_QHighDpiScaling__ScreenFactor',
      drop='ritual_list_drop_QHighDpiScaling__ScreenFactor',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def initHighDpiScaling() -> None:
    """
    Calls Qt's 'void QHighDpiScaling::initHighDpiScaling()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#initHighDpiScaling
    """
    #  void QHighDpiScaling::initHighDpiScaling()
    Rituals.callFrom(
        'QtGui', 'ritual_ZN15QHighDpiScaling18initHighDpiScalingEv',
    )

  @staticmethod
  def updateHighDpiScaling() -> None:
    """
    Calls Qt's 'void QHighDpiScaling::updateHighDpiScaling()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#updateHighDpiScaling
    """
    #  void QHighDpiScaling::updateHighDpiScaling()
    Rituals.callFrom(
        'QtGui', 'ritual_ZN15QHighDpiScaling20updateHighDpiScalingEv',
    )

  @staticmethod
  @overload(float)
  def setGlobalFactor(factor: float) -> None:
    """
    Calls Qt's 'void QHighDpiScaling::setGlobalFactor(qreal factor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#setGlobalFactor

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  void QHighDpiScaling::setGlobalFactor(qreal factor)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN15QHighDpiScaling15setGlobalFactorEd', factor,
    )

  @staticmethod
  @overload(QScreen, float)
  @overload(NoneType, float)
  def setScreenFactor(screen: Optional[QScreen], factor: float) -> None:
    """
    Calls Qt's 'void QHighDpiScaling::setScreenFactor(QScreen *screen, qreal
    factor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#setScreenFactor

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    factor : float
      Passed on as it is.
    """
    #  void QHighDpiScaling::setScreenFactor(QScreen *screen, qreal factor)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN15QHighDpiScaling15setScreenFactorEP7QScreend',
        CuteMixin._addressOf(screen), factor,
    )

  @staticmethod
  def isActive() -> bool:
    """
    Calls Qt's 'bool QHighDpiScaling::isActive()'.

    Qt's own words: https://doc.qt.io/qt-6/qhighdpiscaling.html#isActive
    """
    #  bool QHighDpiScaling::isActive()
    return Rituals.callFrom('QtGui', 'ritual_ZN15QHighDpiScaling8isActiveEv')

  @staticmethod
  @overload(QPlatformScreen, Point)
  @overload(NoneType, Point)
  def scaleAndOrigin(
      platformScreen: Optional[QPlatformScreen],
      position: Point,
  ) -> ScaleAndOrigin:
    """
    Calls Qt's 'ScaleAndOrigin QHighDpiScaling::scaleAndOrigin(const
    QPlatformScreen *platformScreen, Point position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#scaleAndOrigin

    Parameters
    ----------

    platformScreen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    position : Point
      Passed on as a value: Qt reads the C++ QHighDpiScaling::Point, which
      stays Python's own.

    Returns
    -------

    ScaleAndOrigin
      A new cute QHighDpiScaling::ScaleAndOrigin around the copy Qt gave
      back. Python owns it.
    """
    #  ScaleAndOrigin QHighDpiScaling::scaleAndOrigin(const QPlatformScreen
    #      *platformScreen, Point position)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling14scaleAndOriginEPK15QPlatformScreenNS_5'
        'PointE',
        CuteMixin._addressOf(platformScreen), CuteMixin._valueOf(position),
    )
    return QHighDpiScaling.ScaleAndOrigin._cuteOwning(address)

  @staticmethod
  @overload(QScreen, Point)
  def scaleAndOrigin(
      screen: Optional[QScreen],
      position: Point,
  ) -> ScaleAndOrigin:
    """
    Calls Qt's 'ScaleAndOrigin QHighDpiScaling::scaleAndOrigin(const QScreen
    *screen, Point position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#scaleAndOrigin

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    position : Point
      Passed on as a value: Qt reads the C++ QHighDpiScaling::Point, which
      stays Python's own.

    Returns
    -------

    ScaleAndOrigin
      A new cute QHighDpiScaling::ScaleAndOrigin around the copy Qt gave
      back. Python owns it.
    """
    #  ScaleAndOrigin QHighDpiScaling::scaleAndOrigin(const QScreen *screen,
    #      Point position)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling14scaleAndOriginEPK7QScreenNS_5PointE',
        CuteMixin._addressOf(screen), CuteMixin._valueOf(position),
    )
    return QHighDpiScaling.ScaleAndOrigin._cuteOwning(address)

  @staticmethod
  @overload(QWindow, Point)
  def scaleAndOrigin(
      platformScreen: Optional[QWindow],
      position: Point,
  ) -> ScaleAndOrigin:
    """
    Calls Qt's 'ScaleAndOrigin QHighDpiScaling::scaleAndOrigin(const QWindow
    *platformScreen, Point position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#scaleAndOrigin

    Parameters
    ----------

    platformScreen : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    position : Point
      Passed on as a value: Qt reads the C++ QHighDpiScaling::Point, which
      stays Python's own.

    Returns
    -------

    ScaleAndOrigin
      A new cute QHighDpiScaling::ScaleAndOrigin around the copy Qt gave
      back. Python owns it.
    """
    #  ScaleAndOrigin QHighDpiScaling::scaleAndOrigin(const QWindow
    #      *platformScreen, Point position)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling14scaleAndOriginEPK7QWindowNS_5PointE',
        CuteMixin._addressOf(platformScreen), CuteMixin._valueOf(position),
    )
    return QHighDpiScaling.ScaleAndOrigin._cuteOwning(address)

  @staticmethod
  @overload(QPoint, QPlatformScreen)
  @overload(QPoint, NoneType)
  def mapPositionFromNative(
      pos: QPoint,
      platformScreen: Optional[QPlatformScreen],
  ) -> QPoint:
    """
    Calls Qt's 'QPoint QHighDpiScaling::mapPositionFromNative(const QPoint
    &pos, const QPlatformScreen *platformScreen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#mapPositionFromNative

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    platformScreen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QHighDpiScaling::mapPositionFromNative(const QPoint &pos, const
    #      QPlatformScreen *platformScreen)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling21mapPositionFromNativeERK6QPointPK15QPl'
        'atformScreen',
        CuteMixin._valueOf(pos), CuteMixin._addressOf(platformScreen),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @staticmethod
  @overload(QPoint, QPlatformScreen)
  @overload(QPoint, NoneType)
  def mapPositionToNative(
      pos: QPoint,
      platformScreen: Optional[QPlatformScreen],
  ) -> QPoint:
    """
    Calls Qt's 'QPoint QHighDpiScaling::mapPositionToNative(const QPoint
    &pos, const QPlatformScreen *platformScreen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#mapPositionToNative

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    platformScreen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QHighDpiScaling::mapPositionToNative(const QPoint &pos, const
    #      QPlatformScreen *platformScreen)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling19mapPositionToNativeERK6QPointPK15QPlat'
        'formScreen',
        CuteMixin._valueOf(pos), CuteMixin._addressOf(platformScreen),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @staticmethod
  @overload(float)
  def roundScaleFactor(rawFactor: float) -> float:
    """
    Calls Qt's 'qreal QHighDpiScaling::roundScaleFactor(qreal rawFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#roundScaleFactor

    Parameters
    ----------

    rawFactor : float
      Passed on as it is.
    """
    #  qreal QHighDpiScaling::roundScaleFactor(qreal rawFactor)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN15QHighDpiScaling16roundScaleFactorEd', rawFactor,
    )

  @staticmethod
  @overload(QPlatformScreen)
  @overload(NoneType)
  def rawScaleFactor(screen: Optional[QPlatformScreen]) -> float:
    """
    Calls Qt's 'qreal QHighDpiScaling::rawScaleFactor(const QPlatformScreen
    *screen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#rawScaleFactor

    Parameters
    ----------

    screen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qreal QHighDpiScaling::rawScaleFactor(const QPlatformScreen *screen)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling14rawScaleFactorEPK15QPlatformScreen',
        CuteMixin._addressOf(screen),
    )

  @staticmethod
  @overload(QPlatformScreen)
  @overload(NoneType)
  def screenSubfactor(screen: Optional[QPlatformScreen]) -> float:
    """
    Calls Qt's 'qreal QHighDpiScaling::screenSubfactor(const QPlatformScreen
    *screen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#screenSubfactor

    Parameters
    ----------

    screen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qreal QHighDpiScaling::screenSubfactor(const QPlatformScreen *screen)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling15screenSubfactorEPK15QPlatformScreen',
        CuteMixin._addressOf(screen),
    )

  @staticmethod
  @overload(Point, QScreen)
  @overload(Point, NoneType)
  def screenForPosition(
      position: Point,
      guess: Optional[QScreen],
  ) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *QHighDpiScaling::screenForPosition(Point position,
    QScreen *guess)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#screenForPosition

    Parameters
    ----------

    position : Point
      Passed on as a value: Qt reads the C++ QHighDpiScaling::Point, which
      stays Python's own.

    guess : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreen *QHighDpiScaling::screenForPosition(Point position, QScreen
    #      *guess)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling17screenForPositionENS_5PointEP7QScreen',
        CuteMixin._valueOf(position), CuteMixin._addressOf(guess),
    )
    from . import QScreen
    return QScreen._cuteAt(address)

  @staticmethod
  @overload(str)
  def parseScreenScaleFactorsSpec(
      screenScaleFactors: str,
  ) -> QList[ScreenFactor]:
    """
    Calls Qt's 'QList<QHighDpiScaling::ScreenFactor>
    QHighDpiScaling::parseScreenScaleFactorsSpec(QStringView
    screenScaleFactors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhighdpiscaling.html#parseScreenScaleFactorsSpec

    Parameters
    ----------

    screenScaleFactors : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[ScreenFactor]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QHighDpiScaling::ScreenFactor>
    #      QHighDpiScaling::parseScreenScaleFactorsSpec(QStringView
    #      screenScaleFactors)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QHighDpiScaling27parseScreenScaleFactorsSpecE11QStringV'
        'iew',
        screenScaleFactors,
    )
    return QList[QHighDpiScaling.ScreenFactor]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHighDpiScaling'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @staticmethod
  def effectiveLogicalDpi(*__, **_) -> Never:
    """
    Qt's 'QDpi QHighDpiScaling::effectiveLogicalDpi(const QPlatformScreen
    *screen, qreal rawFactor, qreal roundedFactor)': gives a type Python has
    no way to take yet.
    """
    raise NotImplementedError(
        "'QHighDpiScaling.effectiveLogicalDpi' has no cute function yet. "
        "Qt's 'QDpi QHighDpiScaling::effectiveLogicalDpi(const "
        "QPlatformScreen *screen, qreal rawFactor, qreal roundedFactor)': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def factor(*__, **_) -> Never:
    """
    Qt's 'QHighDpiScaling::factor': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QHighDpiScaling.factor' has no cute function yet. Qt's "
        "'QHighDpiScaling::factor': a template: a pattern and no single "
        "function.")

  @staticmethod
  def logicalDpi(*__, **_) -> Never:
    """
    Qt's 'QDpi QHighDpiScaling::logicalDpi(const QScreen *screen)': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QHighDpiScaling.logicalDpi' has no cute function yet. Qt's 'QDpi "
        "QHighDpiScaling::logicalDpi(const QScreen *screen)': gives a type "
        "Python has no way to take yet.")
