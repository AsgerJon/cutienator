"""
QCosmeticStroker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcosmeticstroker_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCosmeticStroker to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QPoint, QPointF
  from . import QVectorPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QVectorPath = WAIT['QVectorPath']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCosmeticStroker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCosmeticStroker: a plain Python object standing in
  front of one C++ QCosmeticStroker.

  C++ hands a QCosmeticStroker around as a copy, so every C++
  QCosmeticStroker behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCosmeticStroker that has a ritual and that Python
  can call so far, 7 names in all: 'drawLine', 'drawPath', 'drawPoints',
  'renderCubic', 'renderCubicSubdivision', 'calculateLastPoint', 'clipLine'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QCosmeticStroker that Python can read are attributes, 20 in all:
  'state', 'deviceRect', 'clip', 'xmin', 'xmax', 'ymin', 'ymax', 'stroke',
  'drawCaps', 'patternSize', 'patternLength', 'patternOffset',
  'current_span', 'blend', 'opacity', 'color', 'ppl', 'lastDir', 'lastPixel',
  'lastAxisAligned'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCosmeticStroker::~QCosmeticStroker()': the destructor: Python
    removes its C++ QCosmeticStroker by it, and has no other use for it.
  - Qt's 'writes the data member StrokeLine QCosmeticStroker::stroke': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ProcessSpans QCosmeticStroker::blend': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QCosmeticStroker.

  What to expect
  --------------

  - The C++ QCosmeticStroker is created at the first use, not by
    'QCosmeticStroker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCosmeticStroker back gives a copy the ritual made
    for Python, in a new cute QCosmeticStroker.
  - Each name of Qt's QCosmeticStroker that has no cute function yet,
    'setup', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QCosmeticStroker, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Caps(CuteNum):
    """
    The enum 'QCosmeticStroker::Caps' of Qt, with the 3 names Qt gives in it.
    """

    NoCaps = Kee[int](0)
    CapBegin = Kee[int](1)
    CapEnd = Kee[int](2)

  class Direction(CuteNum):
    """
    The enum 'QCosmeticStroker::Direction' of Qt, with the 7 names Qt gives
    in it.
    """

    NoDirection = Kee[int](0)
    TopToBottom = Kee[int](1)
    BottomToTop = Kee[int](2)
    LeftToRight = Kee[int](4)
    RightToLeft = Kee[int](8)
    VerticalMask = Kee[int](3)
    HorizontalMask = Kee[int](12)

  #  The classes Qt writes inside QCosmeticStroker, each a class in here as
  #  in C++.

  class Point(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCosmeticStroker::Point: a plain Python object
    standing in front of one C++ QCosmeticStroker::Point.

    C++ hands a QCosmeticStroker::Point around as a copy, so every C++
    QCosmeticStroker::Point behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCosmeticStroker::Point yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QCosmeticStroker::Point that Python can read are attributes, 2 in all:
    'x', 'y'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCosmeticStroker::Point::~Point()': the destructor: Python
      removes its C++ QCosmeticStroker::Point by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QCosmeticStroker::Point is created at the first use, not by
      'QCosmeticStroker::Point(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCosmeticStroker::Point back gives a copy the
      ritual made for Python, in a new cute QCosmeticStroker::Point.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCosmeticStroker::Point'

    #  Qt's '~QCosmeticStroker::Point()'. Naming it makes this a value class:
    #  Python owns every C++ QCosmeticStroker::Point behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QCosmeticStroker5PointD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCosmeticStroker::Point, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    x = Field()
    y = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> int:
      """
      Reads Qt's data member 'int QCosmeticStroker::Point::x'.
      """
      #  reads the data member int QCosmeticStroker::Point::x
      return self.uglySide.call('ritual_get_16QCosmeticStroker5Point1x')

    @y.GET
    def _getY(self) -> int:
      """
      Reads Qt's data member 'int QCosmeticStroker::Point::y'.
      """
      #  reads the data member int QCosmeticStroker::Point::y
      return self.uglySide.call('ritual_get_16QCosmeticStroker5Point1y')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: int) -> None:
      """
      Writes Qt's data member 'int QCosmeticStroker::Point::x'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('x', value, int)
      #  writes the data member int QCosmeticStroker::Point::x
      self.uglySide.call('ritual_set_16QCosmeticStroker5Point1x', value)

    @y.SET
    def _setY(self, value: int) -> None:
      """
      Writes Qt's data member 'int QCosmeticStroker::Point::y'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('y', value, int)
      #  writes the data member int QCosmeticStroker::Point::y
      self.uglySide.call('ritual_set_16QCosmeticStroker5Point1y', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Point:
      """
      Gives a new QCosmeticStroker::Point made by Qt's copy constructor: a
      C++ QCosmeticStroker::Point of its own, which Python owns, holding what
      this one holds.
      """
      return QCosmeticStroker.Point(self)

    def __deepcopy__(self, memo: dict) -> Point:
      """As '__copy__': C++ copies a QCosmeticStroker::Point whole."""
      return QCosmeticStroker.Point(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QCosmeticStroker::Point::Point()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcosmeticstroker-point.html#Point
      """
      #  QCosmeticStroker::Point::Point()
      self._noteCreation(QCosmeticStroker.Point, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QCosmeticStroker5PointC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QCosmeticStroker.Point) -> None:
      """
      Notes what was given, for Qt's 'QCosmeticStroker::Point::Point(const
      QCosmeticStroker::Point &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcosmeticstroker-point.html#Point

      Parameters
      ----------

      other : QCosmeticStroker.Point
        Passed on as a value: Qt reads the C++ QCosmeticStroker::Point, which
        stays Python's own.
      """
      #  QCosmeticStroker::Point::Point(const QCosmeticStroker::Point &other)
      self._noteCreation(QCosmeticStroker.Point, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QCosmeticStroker5PointC1ERKS0_',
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

  class PointF(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCosmeticStroker::PointF: a plain Python object
    standing in front of one C++ QCosmeticStroker::PointF.

    C++ hands a QCosmeticStroker::PointF around as a copy, so every C++
    QCosmeticStroker::PointF behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QCosmeticStroker::PointF yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QCosmeticStroker::PointF that Python can read are attributes, 2 in all:
    'x', 'y'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCosmeticStroker::PointF::~PointF()': the destructor: Python
      removes its C++ QCosmeticStroker::PointF by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QCosmeticStroker::PointF is created at the first use, not by
      'QCosmeticStroker::PointF(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCosmeticStroker::PointF back gives a copy the
      ritual made for Python, in a new cute QCosmeticStroker::PointF.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCosmeticStroker::PointF'

    #  Qt's '~QCosmeticStroker::PointF()'. Naming it makes this a value
    #  class: Python owns every C++ QCosmeticStroker::PointF behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QCosmeticStroker6PointFD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCosmeticStroker::PointF, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    x = Field()
    y = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'qreal QCosmeticStroker::PointF::x'.
      """
      #  reads the data member qreal QCosmeticStroker::PointF::x
      return self.uglySide.call('ritual_get_16QCosmeticStroker6PointF1x')

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'qreal QCosmeticStroker::PointF::y'.
      """
      #  reads the data member qreal QCosmeticStroker::PointF::y
      return self.uglySide.call('ritual_get_16QCosmeticStroker6PointF1y')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QCosmeticStroker::PointF::x'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member qreal QCosmeticStroker::PointF::x
      self.uglySide.call('ritual_set_16QCosmeticStroker6PointF1x', value)

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QCosmeticStroker::PointF::y'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member qreal QCosmeticStroker::PointF::y
      self.uglySide.call('ritual_set_16QCosmeticStroker6PointF1y', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PointF:
      """
      Gives a new QCosmeticStroker::PointF made by Qt's copy constructor: a
      C++ QCosmeticStroker::PointF of its own, which Python owns, holding
      what this one holds.
      """
      return QCosmeticStroker.PointF(self)

    def __deepcopy__(self, memo: dict) -> PointF:
      """As '__copy__': C++ copies a QCosmeticStroker::PointF whole."""
      return QCosmeticStroker.PointF(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QCosmeticStroker::PointF::PointF()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcosmeticstroker-pointf.html#PointF
      """
      #  QCosmeticStroker::PointF::PointF()
      self._noteCreation(QCosmeticStroker.PointF, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QCosmeticStroker6PointFC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QCosmeticStroker.PointF) -> None:
      """
      Notes what was given, for Qt's 'QCosmeticStroker::PointF::PointF(const
      QCosmeticStroker::PointF &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcosmeticstroker-pointf.html#PointF

      Parameters
      ----------

      other : QCosmeticStroker.PointF
        Passed on as a value: Qt reads the C++ QCosmeticStroker::PointF,
        which stays Python's own.
      """
      #  QCosmeticStroker::PointF::PointF(const QCosmeticStroker::PointF
      #      &other)
      self._noteCreation(QCosmeticStroker.PointF, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QCosmeticStroker6PointFC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCosmeticStroker'

  #  Qt's '~QCosmeticStroker()'. Naming it makes this a value class: Python
  #  owns every C++ QCosmeticStroker behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QCosmeticStrokerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCosmeticStroker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  state = Field()
  deviceRect = Field()
  clip = Field()
  xmin = Field()
  xmax = Field()
  ymin = Field()
  ymax = Field()
  stroke = Field()
  drawCaps = Field()
  patternSize = Field()
  patternLength = Field()
  patternOffset = Field()
  current_span = Field()
  blend = Field()
  opacity = Field()
  color = Field()
  ppl = Field()
  lastDir = Field()
  lastPixel = Field()
  lastAxisAligned = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> Optional[QRasterPaintEngineState]:
    """
    Reads Qt's data member 'QRasterPaintEngineState *
    QCosmeticStroker::state'.
    """
    #  reads the data member QRasterPaintEngineState *
    #      QCosmeticStroker::state
    address = self.uglySide.call('ritual_get_16QCosmeticStroker5state')
    from . import QRasterPaintEngineState
    return QRasterPaintEngineState._cuteAt(address)

  @deviceRect.GET
  def _getDeviceRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QCosmeticStroker::deviceRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCosmeticStroker. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QCosmeticStroker::deviceRect
    address = self.uglySide.call('ritual_get_16QCosmeticStroker10deviceRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @clip.GET
  def _getClip(self) -> QRect:
    """
    Reads Qt's data member 'QRect QCosmeticStroker::clip' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCosmeticStroker. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QCosmeticStroker::clip
    address = self.uglySide.call('ritual_get_16QCosmeticStroker4clip')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @xmin.GET
  def _getXmin(self) -> float:
    """
    Reads Qt's data member 'qreal QCosmeticStroker::xmin'.
    """
    #  reads the data member qreal QCosmeticStroker::xmin
    return self.uglySide.call('ritual_get_16QCosmeticStroker4xmin')

  @xmax.GET
  def _getXmax(self) -> float:
    """
    Reads Qt's data member 'qreal QCosmeticStroker::xmax'.
    """
    #  reads the data member qreal QCosmeticStroker::xmax
    return self.uglySide.call('ritual_get_16QCosmeticStroker4xmax')

  @ymin.GET
  def _getYmin(self) -> float:
    """
    Reads Qt's data member 'qreal QCosmeticStroker::ymin'.
    """
    #  reads the data member qreal QCosmeticStroker::ymin
    return self.uglySide.call('ritual_get_16QCosmeticStroker4ymin')

  @ymax.GET
  def _getYmax(self) -> float:
    """
    Reads Qt's data member 'qreal QCosmeticStroker::ymax'.
    """
    #  reads the data member qreal QCosmeticStroker::ymax
    return self.uglySide.call('ritual_get_16QCosmeticStroker4ymax')

  @stroke.GET
  def _getStroke(self) -> Optional[int]:
    """
    Reads Qt's data member 'StrokeLine QCosmeticStroker::stroke'.
    """
    #  reads the data member StrokeLine QCosmeticStroker::stroke
    return self.uglySide.call('ritual_get_16QCosmeticStroker6stroke')

  @drawCaps.GET
  def _getDrawCaps(self) -> bool:
    """
    Reads Qt's data member 'bool QCosmeticStroker::drawCaps'.
    """
    #  reads the data member bool QCosmeticStroker::drawCaps
    return self.uglySide.call('ritual_get_16QCosmeticStroker8drawCaps')

  @patternSize.GET
  def _getPatternSize(self) -> int:
    """
    Reads Qt's data member 'int QCosmeticStroker::patternSize'.
    """
    #  reads the data member int QCosmeticStroker::patternSize
    return self.uglySide.call('ritual_get_16QCosmeticStroker11patternSize')

  @patternLength.GET
  def _getPatternLength(self) -> int:
    """
    Reads Qt's data member 'int QCosmeticStroker::patternLength'.
    """
    #  reads the data member int QCosmeticStroker::patternLength
    return self.uglySide.call('ritual_get_16QCosmeticStroker13patternLength')

  @patternOffset.GET
  def _getPatternOffset(self) -> int:
    """
    Reads Qt's data member 'int QCosmeticStroker::patternOffset'.
    """
    #  reads the data member int QCosmeticStroker::patternOffset
    return self.uglySide.call('ritual_get_16QCosmeticStroker13patternOffset')

  @current_span.GET
  def _getCurrent_span(self) -> int:
    """
    Reads Qt's data member 'int QCosmeticStroker::current_span'.
    """
    #  reads the data member int QCosmeticStroker::current_span
    return self.uglySide.call('ritual_get_16QCosmeticStroker12current_span')

  @blend.GET
  def _getBlend(self) -> Optional[int]:
    """
    Reads Qt's data member 'ProcessSpans QCosmeticStroker::blend'.
    """
    #  reads the data member ProcessSpans QCosmeticStroker::blend
    return self.uglySide.call('ritual_get_16QCosmeticStroker5blend')

  @opacity.GET
  def _getOpacity(self) -> int:
    """
    Reads Qt's data member 'int QCosmeticStroker::opacity'.
    """
    #  reads the data member int QCosmeticStroker::opacity
    return self.uglySide.call('ritual_get_16QCosmeticStroker7opacity')

  @color.GET
  def _getColor(self) -> int:
    """
    Reads Qt's data member 'uint QCosmeticStroker::color'.
    """
    #  reads the data member uint QCosmeticStroker::color
    return self.uglySide.call('ritual_get_16QCosmeticStroker5color')

  @ppl.GET
  def _getPpl(self) -> int:
    """
    Reads Qt's data member 'int QCosmeticStroker::ppl'.
    """
    #  reads the data member int QCosmeticStroker::ppl
    return self.uglySide.call('ritual_get_16QCosmeticStroker3ppl')

  @lastDir.GET
  def _getLastDir(self) -> Direction:
    """
    Reads Qt's data member 'QCosmeticStroker::Direction
    QCosmeticStroker::lastDir'.
    """
    #  reads the data member Direction QCosmeticStroker::lastDir
    return QCosmeticStroker.Direction(self.uglySide.call(
        'ritual_get_16QCosmeticStroker7lastDir',
    ))

  @lastPixel.GET
  def _getLastPixel(self) -> Point:
    """
    Reads Qt's data member 'QCosmeticStroker::Point
    QCosmeticStroker::lastPixel' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCosmeticStroker. It keeps this object alive while it is held.
    """
    #  reads the data member Point QCosmeticStroker::lastPixel
    address = self.uglySide.call('ritual_get_16QCosmeticStroker9lastPixel')
    return QCosmeticStroker.Point._cuteInside(address, self)

  @lastAxisAligned.GET
  def _getLastAxisAligned(self) -> bool:
    """
    Reads Qt's data member 'bool QCosmeticStroker::lastAxisAligned'.
    """
    #  reads the data member bool QCosmeticStroker::lastAxisAligned
    return self.uglySide.call(
        'ritual_get_16QCosmeticStroker15lastAxisAligned',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: QRasterPaintEngineState) -> None:
    """
    Writes Qt's data member 'QRasterPaintEngineState *
    QCosmeticStroker::state'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QRasterPaintEngineState
    if not isinstance(value, (QRasterPaintEngineState, NoneType)):
      raise TypeException('state', value, QRasterPaintEngineState, NoneType)
    #  writes the data member QRasterPaintEngineState *
    #      QCosmeticStroker::state
    self.uglySide.call(
        'ritual_set_16QCosmeticStroker5state', self._addressOf(value),
    )

  @deviceRect.SET
  def _setDeviceRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QCosmeticStroker::deviceRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('deviceRect', value, QRect)
    #  writes the data member QRect QCosmeticStroker::deviceRect
    self.uglySide.call(
        'ritual_set_16QCosmeticStroker10deviceRect', self._valueOf(value),
    )

  @clip.SET
  def _setClip(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QCosmeticStroker::clip'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('clip', value, QRect)
    #  writes the data member QRect QCosmeticStroker::clip
    self.uglySide.call(
        'ritual_set_16QCosmeticStroker4clip', self._valueOf(value),
    )

  @xmin.SET
  def _setXmin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCosmeticStroker::xmin'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xmin', value, int, float)
    #  writes the data member qreal QCosmeticStroker::xmin
    self.uglySide.call('ritual_set_16QCosmeticStroker4xmin', value)

  @xmax.SET
  def _setXmax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCosmeticStroker::xmax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xmax', value, int, float)
    #  writes the data member qreal QCosmeticStroker::xmax
    self.uglySide.call('ritual_set_16QCosmeticStroker4xmax', value)

  @ymin.SET
  def _setYmin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCosmeticStroker::ymin'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ymin', value, int, float)
    #  writes the data member qreal QCosmeticStroker::ymin
    self.uglySide.call('ritual_set_16QCosmeticStroker4ymin', value)

  @ymax.SET
  def _setYmax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCosmeticStroker::ymax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ymax', value, int, float)
    #  writes the data member qreal QCosmeticStroker::ymax
    self.uglySide.call('ritual_set_16QCosmeticStroker4ymax', value)

  @drawCaps.SET
  def _setDrawCaps(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCosmeticStroker::drawCaps'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawCaps', value, bool)
    #  writes the data member bool QCosmeticStroker::drawCaps
    self.uglySide.call('ritual_set_16QCosmeticStroker8drawCaps', value)

  @patternSize.SET
  def _setPatternSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCosmeticStroker::patternSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('patternSize', value, int)
    #  writes the data member int QCosmeticStroker::patternSize
    self.uglySide.call('ritual_set_16QCosmeticStroker11patternSize', value)

  @patternLength.SET
  def _setPatternLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCosmeticStroker::patternLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('patternLength', value, int)
    #  writes the data member int QCosmeticStroker::patternLength
    self.uglySide.call('ritual_set_16QCosmeticStroker13patternLength', value)

  @patternOffset.SET
  def _setPatternOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCosmeticStroker::patternOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('patternOffset', value, int)
    #  writes the data member int QCosmeticStroker::patternOffset
    self.uglySide.call('ritual_set_16QCosmeticStroker13patternOffset', value)

  @current_span.SET
  def _setCurrent_span(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCosmeticStroker::current_span'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('current_span', value, int)
    #  writes the data member int QCosmeticStroker::current_span
    self.uglySide.call('ritual_set_16QCosmeticStroker12current_span', value)

  @opacity.SET
  def _setOpacity(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCosmeticStroker::opacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('opacity', value, int)
    #  writes the data member int QCosmeticStroker::opacity
    self.uglySide.call('ritual_set_16QCosmeticStroker7opacity', value)

  @color.SET
  def _setColor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QCosmeticStroker::color'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('color', value, int)
    #  writes the data member uint QCosmeticStroker::color
    self.uglySide.call('ritual_set_16QCosmeticStroker5color', value)

  @ppl.SET
  def _setPpl(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCosmeticStroker::ppl'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ppl', value, int)
    #  writes the data member int QCosmeticStroker::ppl
    self.uglySide.call('ritual_set_16QCosmeticStroker3ppl', value)

  @lastDir.SET
  def _setLastDir(self, value: Direction) -> None:
    """
    Writes Qt's data member 'QCosmeticStroker::Direction
    QCosmeticStroker::lastDir'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCosmeticStroker.Direction):
      raise TypeException('lastDir', value, QCosmeticStroker.Direction)
    #  writes the data member Direction QCosmeticStroker::lastDir
    self.uglySide.call('ritual_set_16QCosmeticStroker7lastDir', value.value)

  @lastPixel.SET
  def _setLastPixel(self, value: Point) -> None:
    """
    Writes Qt's data member 'QCosmeticStroker::Point
    QCosmeticStroker::lastPixel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCosmeticStroker.Point):
      raise TypeException('lastPixel', value, QCosmeticStroker.Point)
    #  writes the data member Point QCosmeticStroker::lastPixel
    self.uglySide.call(
        'ritual_set_16QCosmeticStroker9lastPixel', self._valueOf(value),
    )

  @lastAxisAligned.SET
  def _setLastAxisAligned(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCosmeticStroker::lastAxisAligned'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastAxisAligned', value, bool)
    #  writes the data member bool QCosmeticStroker::lastAxisAligned
    self.uglySide.call(
        'ritual_set_16QCosmeticStroker15lastAxisAligned', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCosmeticStroker:
    """
    Gives a new QCosmeticStroker made by Qt's copy constructor: a C++
    QCosmeticStroker of its own, which Python owns, holding what this one
    holds.
    """
    return QCosmeticStroker(self)

  def __deepcopy__(self, memo: dict) -> QCosmeticStroker:
    """As '__copy__': C++ copies a QCosmeticStroker whole."""
    return QCosmeticStroker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QCosmeticStroker) -> None:
    """
    Notes what was given, for Qt's 'QCosmeticStroker::QCosmeticStroker(const
    QCosmeticStroker &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcosmeticstroker.html#QCosmeticStroker

    Parameters
    ----------

    other : QCosmeticStroker
      Passed on as a value: Qt reads the C++ QCosmeticStroker, which stays
      Python's own.
    """
    #  QCosmeticStroker::QCosmeticStroker(const QCosmeticStroker &other)
    self._noteCreation(QCosmeticStroker, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QCosmeticStrokerC1ERKS_', self._valueOf(other),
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

  @overload(QPointF, QPointF)
  def drawLine(self, p1: QPointF, p2: QPointF) -> None:
    """
    Calls Qt's 'void QCosmeticStroker::drawLine(const QPointF &p1, const
    QPointF &p2)'.

    Qt's own words: https://doc.qt.io/qt-6/qcosmeticstroker.html#drawLine

    Parameters
    ----------

    p1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    p2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QCosmeticStroker::drawLine(const QPointF &p1, const QPointF &p2)
    self.uglySide.call(
        'ritual_ZN16QCosmeticStroker8drawLineERK7QPointFS2_',
        self._valueOf(p1, 'QPointF'), self._valueOf(p2, 'QPointF'),
    )

  @overload(QVectorPath)
  def drawPath(self, path: QVectorPath) -> None:
    """
    Calls Qt's 'void QCosmeticStroker::drawPath(const QVectorPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qcosmeticstroker.html#drawPath

    Parameters
    ----------

    path : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCosmeticStroker::drawPath(const QVectorPath &path)
    self.uglySide.call(
        'ritual_ZN16QCosmeticStroker8drawPathERK11QVectorPath',
        self._addressOf(path),
    )

  @overload(QPoint, int)
  @overload(NoneType, int)
  def drawPoints(self, points: Optional[QPoint], num: int) -> None:
    """
    Calls Qt's 'void QCosmeticStroker::drawPoints(const QPoint *points, int
    num)'.

    Qt's own words: https://doc.qt.io/qt-6/qcosmeticstroker.html#drawPoints

    Parameters
    ----------

    points : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    num : int
      Passed on as it is.
    """
    #  void QCosmeticStroker::drawPoints(const QPoint *points, int num)
    self.uglySide.call(
        'ritual_ZN16QCosmeticStroker10drawPointsEPK6QPointi',
        self._addressOf(points), num,
    )

  @overload(QPointF, int)
  def drawPoints(self, points: Optional[QPointF], num: int) -> None:
    """
    Calls Qt's 'void QCosmeticStroker::drawPoints(const QPointF *points, int
    num)'.

    Qt's own words: https://doc.qt.io/qt-6/qcosmeticstroker.html#drawPoints

    Parameters
    ----------

    points : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    num : int
      Passed on as it is.
    """
    #  void QCosmeticStroker::drawPoints(const QPointF *points, int num)
    self.uglySide.call(
        'ritual_ZN16QCosmeticStroker10drawPointsEPK7QPointFi',
        self._addressOf(points, 'QPointF'), num,
    )

  @overload(QPointF, QPointF, QPointF, QPointF, int)
  def renderCubic(
      self,
      p1: QPointF,
      p2: QPointF,
      p3: QPointF,
      p4: QPointF,
      caps: int,
  ) -> None:
    """
    Calls Qt's 'void QCosmeticStroker::renderCubic(const QPointF &p1, const
    QPointF &p2, const QPointF &p3, const QPointF &p4, int caps)'.

    Qt's own words: https://doc.qt.io/qt-6/qcosmeticstroker.html#renderCubic

    Parameters
    ----------

    p1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    p2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    p3 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    p4 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    caps : int
      Passed on as it is.
    """
    #  void QCosmeticStroker::renderCubic(const QPointF &p1, const QPointF
    #      &p2, const QPointF &p3, const QPointF &p4, int caps)
    self.uglySide.call(
        'ritual_ZN16QCosmeticStroker11renderCubicERK7QPointFS2_S2_S2_i',
        self._valueOf(p1, 'QPointF'), self._valueOf(p2, 'QPointF'),
        self._valueOf(p3, 'QPointF'), self._valueOf(p4, 'QPointF'), caps,
    )

  @overload(PointF, int, int)
  @overload(NoneType, int, int)
  def renderCubicSubdivision(
      self,
      points: Optional[PointF],
      level: int,
      caps: int,
  ) -> None:
    """
    Calls Qt's 'void QCosmeticStroker::renderCubicSubdivision(PointF *points,
    int level, int caps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcosmeticstroker.html#renderCubicSubdivision

    Parameters
    ----------

    points : Optional[PointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    level : int
      Passed on as it is.

    caps : int
      Passed on as it is.
    """
    #  void QCosmeticStroker::renderCubicSubdivision(PointF *points, int
    #      level, int caps)
    self.uglySide.call(
        'ritual_ZN16QCosmeticStroker22renderCubicSubdivisionEPNS_6PointFEii',
        self._addressOf(points), level, caps,
    )

  @overload(float, float, float, float)
  def calculateLastPoint(
      self,
      rx1: float,
      ry1: float,
      rx2: float,
      ry2: float,
  ) -> None:
    """
    Calls Qt's 'void QCosmeticStroker::calculateLastPoint(qreal rx1, qreal
    ry1, qreal rx2, qreal ry2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcosmeticstroker.html#calculateLastPoint

    Parameters
    ----------

    rx1 : float
      Passed on as it is.

    ry1 : float
      Passed on as it is.

    rx2 : float
      Passed on as it is.

    ry2 : float
      Passed on as it is.
    """
    #  void QCosmeticStroker::calculateLastPoint(qreal rx1, qreal ry1, qreal
    #      rx2, qreal ry2)
    self.uglySide.call(
        'ritual_ZN16QCosmeticStroker18calculateLastPointEdddd',
        rx1, ry1, rx2, ry2,
    )

  @overload(float, float, float, float)
  def clipLine(
      self,
      x1: float,
      y1: float,
      x2: float,
      y2: float,
  ) -> Tuple[bool, float, float, float, float]:
    """
    Calls Qt's 'bool QCosmeticStroker::clipLine(qreal &x1, qreal &y1, qreal
    &x2, qreal &y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qcosmeticstroker.html#clipLine

    Parameters
    ----------

    x1 : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    y1 : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    x2 : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    y2 : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[bool, float, float, float, float]
      What Qt gave back. Then what Qt left in 'x1', 'y1', 'x2' and 'y2'.
    """
    #  bool QCosmeticStroker::clipLine(qreal &x1, qreal &y1, qreal &x2, qreal
    #      &y2)
    x1 = ctypes.c_double(x1)
    y1 = ctypes.c_double(y1)
    x2 = ctypes.c_double(x2)
    y2 = ctypes.c_double(y2)
    given = self.uglySide.call(
        'ritual_ZN16QCosmeticStroker8clipLineERdS0_S0_S0_',
        ctypes.addressof(x1), ctypes.addressof(y1), ctypes.addressof(x2),
        ctypes.addressof(y2),
    )
    return given, x1.value, y1.value, x2.value, y2.value

  @staticmethod
  def setup(*__, **_) -> Never:
    """
    Qt's 'void QCosmeticStroker::setup()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'strokeLine'; did you mean 'StrokeLine'?.
    """
    raise NotImplementedError(
        "'QCosmeticStroker.setup' has no cute function yet. Qt's 'void "
        "QCosmeticStroker::setup()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'strokeLine'; did you mean 'StrokeLine'?.")
