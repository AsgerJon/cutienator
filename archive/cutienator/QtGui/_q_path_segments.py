"""
QPathSegments binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPathSegments to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QLineF, QPointF, QRectF
  from . import QPainterPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QPointF = WAIT['QPointF']


class QPathSegments(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPathSegments: a plain Python object standing in
  front of one C++ QPathSegments.

  What exists
  -----------

  Every function of Qt's QPathSegments that has a ritual and that Python can
  call so far, 13 names in all: 'setPath', 'addPath', 'intersections',
  'segments', 'points', 'segmentAt', 'lineAt', 'elementBounds', 'pathId',
  'pointAt', 'addPoint', 'intersectionAt', 'addIntersection'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QPathSegments that Python can read are attributes, 1 in all: 'm_pathId';
  see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 15 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QPathSegments is created at the first use, not by
    'QPathSegments(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPathSegments.
  - Each name of Qt's QPathSegments that has no cute function yet,
    'mergePoints', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QPathSegments, each a class in here as in
  #  C++.

  class Intersection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPathSegments::Intersection: a plain Python object
    standing in front of one C++ QPathSegments::Intersection.

    C++ hands a QPathSegments::Intersection around as a copy, so every C++
    QPathSegments::Intersection behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QPathSegments::Intersection that has a ritual and
    that Python can call so far, 1 name in all: '__lt__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QPathSegments::Intersection that Python can read are attributes, 3 in
    all: 't', 'vertex', 'next'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPathSegments::Intersection::~Intersection()': the destructor:
      Python removes its C++ QPathSegments::Intersection by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QPathSegments::Intersection is created at the first use, not by
      'QPathSegments::Intersection(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPathSegments::Intersection back gives a copy the
      ritual made for Python, in a new cute QPathSegments::Intersection.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPathSegments::Intersection'

    #  Qt's '~QPathSegments::Intersection()'. Naming it makes this a value
    #  class: Python owns every C++ QPathSegments::Intersection behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QPathSegments12IntersectionD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPathSegments::Intersection, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    t = Field()
    vertex = Field()
    next = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @t.GET
    def _getT(self) -> float:
      """
      Reads Qt's data member 'qreal QPathSegments::Intersection::t'.
      """
      #  reads the data member qreal QPathSegments::Intersection::t
      return self.uglySide.call('ritual_get_13QPathSegments12Intersection1t')

    @vertex.GET
    def _getVertex(self) -> int:
      """
      Reads Qt's data member 'int QPathSegments::Intersection::vertex'.
      """
      #  reads the data member int QPathSegments::Intersection::vertex
      return self.uglySide.call(
          'ritual_get_13QPathSegments12Intersection6vertex',
      )

    @next.GET
    def _getNext(self) -> int:
      """
      Reads Qt's data member 'int QPathSegments::Intersection::next'.
      """
      #  reads the data member int QPathSegments::Intersection::next
      return self.uglySide.call(
          'ritual_get_13QPathSegments12Intersection4next',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @t.SET
    def _setT(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QPathSegments::Intersection::t'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('t', value, int, float)
      #  writes the data member qreal QPathSegments::Intersection::t
      self.uglySide.call('ritual_set_13QPathSegments12Intersection1t', value)

    @vertex.SET
    def _setVertex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPathSegments::Intersection::vertex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vertex', value, int)
      #  writes the data member int QPathSegments::Intersection::vertex
      self.uglySide.call(
          'ritual_set_13QPathSegments12Intersection6vertex', value,
      )

    @next.SET
    def _setNext(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPathSegments::Intersection::next'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('next', value, int)
      #  writes the data member int QPathSegments::Intersection::next
      self.uglySide.call(
          'ritual_set_13QPathSegments12Intersection4next', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Intersection:
      """
      Gives a new QPathSegments::Intersection made by Qt's copy constructor:
      a C++ QPathSegments::Intersection of its own, which Python owns,
      holding what this one holds.
      """
      return QPathSegments.Intersection(self)

    def __deepcopy__(self, memo: dict) -> Intersection:
      """As '__copy__': C++ copies a QPathSegments::Intersection whole."""
      return QPathSegments.Intersection(self)

    @overload(THIS)
    def __lt__(self, o: QPathSegments.Intersection) -> bool:
      """
      Calls Qt's 'bool QPathSegments::Intersection::operator<(const
      Intersection &o) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpathsegments-intersection.html#operator<

      Parameters
      ----------

      o : QPathSegments.Intersection
        Passed on as a value: Qt reads the C++ QPathSegments::Intersection,
        which stays Python's own.
      """
      #  bool QPathSegments::Intersection::operator<(const Intersection &o)
      #      const
      return self.uglySide.call(
          'ritual_ZNK13QPathSegments12IntersectionltERKS0_',
          self._valueOf(o),
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPathSegments::Intersection::Intersection()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpathsegments-intersection.html#Intersection
      """
      #  QPathSegments::Intersection::Intersection()
      self._noteCreation(
          QPathSegments.Intersection, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN13QPathSegments12IntersectionC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QPathSegments.Intersection) -> None:
      """
      Notes what was given, for Qt's
      'QPathSegments::Intersection::Intersection(const
      QPathSegments::Intersection &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpathsegments-intersection.html#Intersection

      Parameters
      ----------

      other : QPathSegments.Intersection
        Passed on as a value: Qt reads the C++ QPathSegments::Intersection,
        which stays Python's own.
      """
      #  QPathSegments::Intersection::Intersection(const
      #      QPathSegments::Intersection &other)
      self._noteCreation(
          QPathSegments.Intersection, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN13QPathSegments12IntersectionC1ERKS0_',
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

  class Segment(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPathSegments::Segment: a plain Python object
    standing in front of one C++ QPathSegments::Segment.

    C++ hands a QPathSegments::Segment around as a copy, so every C++
    QPathSegments::Segment behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QPathSegments::Segment yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QPathSegments::Segment that Python can read are attributes, 5 in all:
    'path', 'va', 'vb', 'intersection', 'bounds'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPathSegments::Segment::~Segment()': the destructor: Python
      removes its C++ QPathSegments::Segment by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QPathSegments::Segment is created at the first use, not by
      'QPathSegments::Segment(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPathSegments::Segment back gives a copy the ritual
      made for Python, in a new cute QPathSegments::Segment.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPathSegments::Segment'

    #  Qt's '~QPathSegments::Segment()'. Naming it makes this a value class:
    #  Python owns every C++ QPathSegments::Segment behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QPathSegments7SegmentD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPathSegments::Segment, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    path = Field()
    va = Field()
    vb = Field()
    intersection = Field()
    bounds = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.GET
    def _getPath(self) -> int:
      """
      Reads Qt's data member 'int QPathSegments::Segment::path'.
      """
      #  reads the data member int QPathSegments::Segment::path
      return self.uglySide.call('ritual_get_13QPathSegments7Segment4path')

    @va.GET
    def _getVa(self) -> int:
      """
      Reads Qt's data member 'int QPathSegments::Segment::va'.
      """
      #  reads the data member int QPathSegments::Segment::va
      return self.uglySide.call('ritual_get_13QPathSegments7Segment2va')

    @vb.GET
    def _getVb(self) -> int:
      """
      Reads Qt's data member 'int QPathSegments::Segment::vb'.
      """
      #  reads the data member int QPathSegments::Segment::vb
      return self.uglySide.call('ritual_get_13QPathSegments7Segment2vb')

    @intersection.GET
    def _getIntersection(self) -> int:
      """
      Reads Qt's data member 'int QPathSegments::Segment::intersection'.
      """
      #  reads the data member int QPathSegments::Segment::intersection
      return self.uglySide.call(
          'ritual_get_13QPathSegments7Segment12intersection',
      )

    @bounds.GET
    def _getBounds(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF QPathSegments::Segment::bounds' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QPathSegments::Segment. It keeps this object
      alive while it is held.
      """
      #  reads the data member QRectF QPathSegments::Segment::bounds
      address = self.uglySide.call(
          'ritual_get_13QPathSegments7Segment6bounds',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.SET
    def _setPath(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPathSegments::Segment::path'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('path', value, int)
      #  writes the data member int QPathSegments::Segment::path
      self.uglySide.call('ritual_set_13QPathSegments7Segment4path', value)

    @va.SET
    def _setVa(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPathSegments::Segment::va'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('va', value, int)
      #  writes the data member int QPathSegments::Segment::va
      self.uglySide.call('ritual_set_13QPathSegments7Segment2va', value)

    @vb.SET
    def _setVb(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPathSegments::Segment::vb'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vb', value, int)
      #  writes the data member int QPathSegments::Segment::vb
      self.uglySide.call('ritual_set_13QPathSegments7Segment2vb', value)

    @intersection.SET
    def _setIntersection(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPathSegments::Segment::intersection'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('intersection', value, int)
      #  writes the data member int QPathSegments::Segment::intersection
      self.uglySide.call(
          'ritual_set_13QPathSegments7Segment12intersection', value,
      )

    @bounds.SET
    def _setBounds(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF QPathSegments::Segment::bounds'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('bounds', value, QRectF)
      #  writes the data member QRectF QPathSegments::Segment::bounds
      self.uglySide.call(
          'ritual_set_13QPathSegments7Segment6bounds', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Segment:
      """
      Gives a new QPathSegments::Segment made by Qt's copy constructor: a C++
      QPathSegments::Segment of its own, which Python owns, holding what this
      one holds.
      """
      return QPathSegments.Segment(self)

    def __deepcopy__(self, memo: dict) -> Segment:
      """As '__copy__': C++ copies a QPathSegments::Segment whole."""
      return QPathSegments.Segment(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int, int, int)
    def __init__(self, pathId: int, vertexA: int, vertexB: int) -> None:
      """
      Notes what was given, for Qt's 'QPathSegments::Segment::Segment(int
      pathId, int vertexA, int vertexB)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpathsegments-segment.html#Segment

      Parameters
      ----------

      pathId : int
        Passed on as it is.

      vertexA : int
        Passed on as it is.

      vertexB : int
        Passed on as it is.
      """
      #  QPathSegments::Segment::Segment(int pathId, int vertexA, int
      #      vertexB)
      self._noteCreation(QPathSegments.Segment, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QPathSegments7SegmentC1Eiii',
          pathId, vertexA, vertexB,
      ))

    @overload(THIS)
    def __init__(self, other: QPathSegments.Segment) -> None:
      """
      Notes what was given, for Qt's 'QPathSegments::Segment::Segment(const
      QPathSegments::Segment &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpathsegments-segment.html#Segment

      Parameters
      ----------

      other : QPathSegments.Segment
        Passed on as a value: Qt reads the C++ QPathSegments::Segment, which
        stays Python's own.
      """
      #  QPathSegments::Segment::Segment(const QPathSegments::Segment &other)
      self._noteCreation(QPathSegments.Segment, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QPathSegments7SegmentC1ERKS0_',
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
  __qt_class__ = 'QPathSegments'

  #  What C++ makes a QPathSegments of, unasked, where a QPathSegments is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QPathSegments is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPathSegments, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_pathId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pathId.GET
  def _getM_pathId(self) -> int:
    """
    Reads Qt's data member 'int QPathSegments::m_pathId'.
    """
    #  reads the data member int QPathSegments::m_pathId
    return self.uglySide.call('ritual_get_13QPathSegments8m_pathId')

  def intersections(self) -> int:
    """
    Calls Qt's 'int QPathSegments::intersections() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#intersections
    """
    #  int QPathSegments::intersections() const
    return self.uglySide.call('ritual_ZNK13QPathSegments13intersectionsEv')

  def segments(self) -> int:
    """
    Calls Qt's 'int QPathSegments::segments() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#segments
    """
    #  int QPathSegments::segments() const
    return self.uglySide.call('ritual_ZNK13QPathSegments8segmentsEv')

  def points(self) -> int:
    """
    Calls Qt's 'int QPathSegments::points() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#points
    """
    #  int QPathSegments::points() const
    return self.uglySide.call('ritual_ZNK13QPathSegments6pointsEv')

  @overload(int)
  def segmentAt(self, index: int) -> Segment:
    """
    Calls Qt's 'const Segment &QPathSegments::segmentAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#segmentAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Segment
      A new cute QPathSegments::Segment around the copy Qt gave back. Python
      owns it.
    """
    #  const Segment &QPathSegments::segmentAt(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13QPathSegments9segmentAtEi', index,
    )
    return QPathSegments.Segment._cuteOwning(address)

  @overload(int)
  def lineAt(self, index: int) -> QLineF:
    """
    Calls Qt's 'const QLineF QPathSegments::lineAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#lineAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QLineF
      A new cute QLineF around the copy Qt gave back. Python owns it.
    """
    #  const QLineF QPathSegments::lineAt(int index) const
    address = self.uglySide.call('ritual_ZNK13QPathSegments6lineAtEi', index)
    from ..QtCore import QLineF
    return QLineF._cuteOwning(address)

  @overload(int)
  def elementBounds(self, index: int) -> QRectF:
    """
    Calls Qt's 'const QRectF &QPathSegments::elementBounds(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#elementBounds

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  const QRectF &QPathSegments::elementBounds(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13QPathSegments13elementBoundsEi', index,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(int)
  def pathId(self, index: int) -> int:
    """
    Calls Qt's 'int QPathSegments::pathId(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#pathId

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QPathSegments::pathId(int index) const
    return self.uglySide.call('ritual_ZNK13QPathSegments6pathIdEi', index)

  @overload(int)
  def pointAt(self, vertex: int) -> QPointF:
    """
    Calls Qt's 'const QPointF &QPathSegments::pointAt(int vertex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#pointAt

    Parameters
    ----------

    vertex : int
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  const QPointF &QPathSegments::pointAt(int vertex) const
    address = self.uglySide.call(
        'ritual_ZNK13QPathSegments7pointAtEi', vertex,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(int)
  def intersectionAt(self, index: int) -> Optional[Intersection]:
    """
    Calls Qt's 'const Intersection *QPathSegments::intersectionAt(int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#intersectionAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[Intersection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Intersection *QPathSegments::intersectionAt(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13QPathSegments14intersectionAtEi', index,
    )
    return QPathSegments.Intersection._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pathId.SET
  def _setM_pathId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPathSegments::m_pathId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pathId', value, int)
    #  writes the data member int QPathSegments::m_pathId
    self.uglySide.call('ritual_set_13QPathSegments8m_pathId', value)

  @overload(QPainterPath)
  def setPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QPathSegments::setPath(const QPainterPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#setPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QPathSegments::setPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN13QPathSegments7setPathERK12QPainterPath',
        self._valueOf(path),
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

  @overload(int)
  def __init__(self, reserve: int) -> None:
    """
    Notes what was given, for Qt's 'QPathSegments::QPathSegments(int
    reserve)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#QPathSegments

    Parameters
    ----------

    reserve : int
      Passed on as it is.
    """
    #  QPathSegments::QPathSegments(int reserve)
    self._noteCreation(QPathSegments, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QPathSegmentsC1Ei', reserve,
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

  @overload(QPainterPath)
  def addPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QPathSegments::addPath(const QPainterPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#addPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QPathSegments::addPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN13QPathSegments7addPathERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(QPointF)
  def addPoint(self, point: QPointF) -> int:
    """
    Calls Qt's 'int QPathSegments::addPoint(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#addPoint

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  int QPathSegments::addPoint(const QPointF &point)
    return self.uglySide.call(
        'ritual_ZN13QPathSegments8addPointERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  @overload(int, Intersection)
  def addIntersection(self, index: int, intersection: Intersection) -> None:
    """
    Calls Qt's 'void QPathSegments::addIntersection(int index, const
    Intersection &intersection)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathsegments.html#addIntersection

    Parameters
    ----------

    index : int
      Passed on as it is.

    intersection : Intersection
      Passed on as a value: Qt reads the C++ QPathSegments::Intersection,
      which stays Python's own.
    """
    #  void QPathSegments::addIntersection(int index, const Intersection
    #      &intersection)
    self.uglySide.call(
        'ritual_ZN13QPathSegments15addIntersectionEiRKNS_12IntersectionE',
        index, self._valueOf(intersection),
    )

  @staticmethod
  def mergePoints(*__, **_) -> Never:
    """
    Qt's 'void QPathSegments::mergePoints()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: no
    member named 'qTraverseKdPointTree' in the global namespace.
    """
    raise NotImplementedError(
        "'QPathSegments.mergePoints' has no cute function yet. Qt's 'void "
        "QPathSegments::mergePoints()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "no member named 'qTraverseKdPointTree' in the global namespace.")
