"""
QPainterPath binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpainterpath.h, Qt 6.12.0. Changes made here are lost, save
#  'Element.__doc__', the docstring of the class Element, written by hand on
#  2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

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
  from typing import Optional

  from ..QtCore import QDataStream, QPointF, QRectF
  from . import QFont, QPainterPathPrivate, QPolygonF, QRegion, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QFont = WAIT['QFont']
  QPointF = WAIT['QPointF']
  QPolygonF = WAIT['QPolygonF']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPainterPath(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterPath: a plain Python object standing in front
  of one C++ QPainterPath.

  C++ hands a QPainterPath around as a copy, so every C++ QPainterPath behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPainterPath that has a ritual and that Python can
  call so far, 65 names in all: 'swap', 'clear', 'reserve', 'capacity',
  'closeSubpath', 'moveTo', 'lineTo', 'arcMoveTo', 'arcTo', 'cubicTo',
  'quadTo', 'currentPosition', 'addRect', 'addEllipse', 'addPolygon',
  'addText', 'addPath', 'addRegion', 'addRoundedRect', 'connectPath',
  'contains', 'intersects', 'translate', 'translated', 'boundingRect',
  'controlPointRect', 'fillRule', 'setFillRule', 'isEmpty', 'toReversed',
  'toSubpathPolygons', 'toFillPolygons', 'toFillPolygon', 'elementCount',
  'elementAt', 'setElementPositionAt', 'isCachingEnabled',
  'setCachingEnabled', 'length', 'percentAtLength', 'pointAtPercent',
  'angleAtPercent', 'slopeAtPercent', 'trimmed', 'united', 'intersected',
  'subtracted', 'simplified', '__eq__', '__ne__', '__and__', '__or__',
  '__add__', '__sub__', '__iand__', '__ior__', '__iadd__', '__isub__',
  'ensureData', 'ensureData_helper', 'setDirty', 'computeBoundingRect',
  'computeControlPointRect', 'd_func', '__rlshift__'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QPainterPath
  that Python can read are attributes, 1 in all: 'd_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterPath &QPainterPath::operator=(const QPainterPath &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QPainterPath::QPainterPath(QPainterPath &&other)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QPainterPath &QPainterPath::operator=(QPainterPath &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QPainterPath::~QPainterPath()': the destructor: Python removes its
    C++ QPainterPath by it, and has no other use for it.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QPainterPath &a1)': an
    operator between other classes, written inside this one.

  What to expect
  --------------

  - The C++ QPainterPath is created at the first use, not by
    'QPainterPath(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPainterPath back gives a copy the ritual made for
    Python, in a new cute QPainterPath.
  """

  #  The enums Qt writes inside QPainterPath, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ElementType(CuteNum):
    """
    The enum 'QPainterPath::ElementType' of Qt, with the 4 names Qt gives in
    it.
    """

    MoveToElement = Kee[int](0)
    LineToElement = Kee[int](1)
    CurveToElement = Kee[int](2)
    CurveToDataElement = Kee[int](3)

  #  Qt's 'QList<QPainterPath::ElementType>': the list of
  #  QPainterPath::ElementType, which 'QList[ElementType]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QPainterPath::ElementType.
  QList.createSpecialization(
      ElementType, 'enum',
      make='ritual_list_make_QPainterPath__ElementType',
      add='ritual_list_add_QPainterPath__ElementType',
      size='ritual_list_size_QPainterPath__ElementType',
      at='ritual_list_at_QPainterPath__ElementType',
      drop='ritual_list_drop_QPainterPath__ElementType',
  )

  #  The classes Qt writes inside QPainterPath, each a class in here as in
  #  C++.

  class Element(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPainterPath::Element: a plain Python object
    standing in front of one C++ QPainterPath::Element.

    C++ hands a QPainterPath::Element around as a copy, so every C++
    QPainterPath::Element behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QPainterPath::Element that has a ritual and that
    Python can call so far, 5 names in all: 'isMoveTo', 'isLineTo',
    'isCurveTo', '__eq__', '__ne__'. It can be made from Python, in 2 ways;
    see '__init__'. The data members of Qt's QPainterPath::Element that
    Python can read are attributes, 2 in all: 'x', 'y'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPainterPath::Element::~Element()': the destructor: Python
      removes its C++ QPainterPath::Element by it, and has no other use for
      it.
    - Qt's 'reads the data member ElementType QPainterPath::Element::type':
      gives the enum 'QPainterPath::ElementType', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QPainterPath::Element is created at the first use, not by
      'QPainterPath::Element(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPainterPath::Element back gives a copy the ritual
      made for Python, in a new cute QPainterPath::Element.
    - Qt's 'QPointF QPainterPath::Element::operator QPointF() const' is
      'QPointF(element)', the point made at once, and every function taking
      a QPointF takes a QPainterPath::Element as well, as in C++; see
      'QPointF.__init__'. Written by hand on 2026-12-07.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPainterPath::Element'

    #  Qt's '~QPainterPath::Element()'. Naming it makes this a value class:
    #  Python owns every C++ QPainterPath::Element behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QPainterPath7ElementD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPainterPath::Element, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    x = Field()
    y = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'qreal QPainterPath::Element::x'.
      """
      #  reads the data member qreal QPainterPath::Element::x
      return self.uglySide.call('ritual_get_12QPainterPath7Element1x')

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'qreal QPainterPath::Element::y'.
      """
      #  reads the data member qreal QPainterPath::Element::y
      return self.uglySide.call('ritual_get_12QPainterPath7Element1y')

    def isMoveTo(self) -> bool:
      """
      Calls Qt's 'bool QPainterPath::Element::isMoveTo() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpainterpath-element.html#isMoveTo
      """
      #  bool QPainterPath::Element::isMoveTo() const
      return self.uglySide.call(
          'ritual_ZNK12QPainterPath7Element8isMoveToEv',
      )

    def isLineTo(self) -> bool:
      """
      Calls Qt's 'bool QPainterPath::Element::isLineTo() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpainterpath-element.html#isLineTo
      """
      #  bool QPainterPath::Element::isLineTo() const
      return self.uglySide.call(
          'ritual_ZNK12QPainterPath7Element8isLineToEv',
      )

    def isCurveTo(self) -> bool:
      """
      Calls Qt's 'bool QPainterPath::Element::isCurveTo() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpainterpath-element.html#isCurveTo
      """
      #  bool QPainterPath::Element::isCurveTo() const
      return self.uglySide.call(
          'ritual_ZNK12QPainterPath7Element9isCurveToEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QPainterPath::Element::x'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member qreal QPainterPath::Element::x
      self.uglySide.call('ritual_set_12QPainterPath7Element1x', value)

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QPainterPath::Element::y'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member qreal QPainterPath::Element::y
      self.uglySide.call('ritual_set_12QPainterPath7Element1y', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Element:
      """
      Gives a new QPainterPath::Element made by Qt's copy constructor: a C++
      QPainterPath::Element of its own, which Python owns, holding what this
      one holds.
      """
      return QPainterPath.Element(self)

    def __deepcopy__(self, memo: dict) -> Element:
      """As '__copy__': C++ copies a QPainterPath::Element whole."""
      return QPainterPath.Element(self)

    @overload(THIS)
    def __eq__(self, e: QPainterPath.Element) -> bool:
      """
      Calls Qt's 'bool QPainterPath::Element::operator==(const Element &e)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpainterpath-element.html#operator==

      Parameters
      ----------

      e : QPainterPath.Element
        Passed on as a value: Qt reads the C++ QPainterPath::Element, which
        stays Python's own.
      """
      #  bool QPainterPath::Element::operator==(const Element &e) const
      return self.uglySide.call(
          'ritual_ZNK12QPainterPath7ElementeqERKS0_', self._valueOf(e),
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
    def __ne__(self, e: QPainterPath.Element) -> bool:
      """
      Calls Qt's 'bool QPainterPath::Element::operator!=(const Element &e)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpainterpath-element.html#operator!=

      Parameters
      ----------

      e : QPainterPath.Element
        Passed on as a value: Qt reads the C++ QPainterPath::Element, which
        stays Python's own.
      """
      #  bool QPainterPath::Element::operator!=(const Element &e) const
      return self.uglySide.call(
          'ritual_ZNK12QPainterPath7ElementneERKS0_', self._valueOf(e),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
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
      Notes what was given, for Qt's 'QPainterPath::Element::Element()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpainterpath-element.html#Element
      """
      #  QPainterPath::Element::Element()
      self._noteCreation(QPainterPath.Element, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QPainterPath7ElementC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QPainterPath.Element) -> None:
      """
      Notes what was given, for Qt's 'QPainterPath::Element::Element(const
      QPainterPath::Element &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpainterpath-element.html#Element

      Parameters
      ----------

      other : QPainterPath.Element
        Passed on as a value: Qt reads the C++ QPainterPath::Element, which
        stays Python's own.
      """
      #  QPainterPath::Element::Element(const QPainterPath::Element &other)
      self._noteCreation(QPainterPath.Element, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QPainterPath7ElementC1ERKS0_',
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

  #  Qt's 'QList<QPainterPath::Element>': the list of QPainterPath::Element,
  #  which 'QList[Element]' gives. It is made here, so that there is one as
  #  soon as there can be a QPainterPath::Element.
  QList.createSpecialization(
      Element, 'value',
      make='ritual_list_make_QPainterPath__Element',
      add='ritual_list_add_QPainterPath__Element',
      size='ritual_list_size_QPainterPath__Element',
      at='ritual_list_at_QPainterPath__Element',
      drop='ritual_list_drop_QPainterPath__Element',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterPath'

  #  Qt's '~QPainterPath()'. Naming it makes this a value class: Python owns
  #  every C++ QPainterPath behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QPainterPathD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPainterPath, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QPainterPathPrivate]:
    """
    Reads Qt's data member 'QPainterPathPrivate * QPainterPath::d_ptr'.
    """
    #  reads the data member QPainterPathPrivate * QPainterPath::d_ptr
    address = self.uglySide.call('ritual_get_12QPainterPath5d_ptr')
    from . import QPainterPathPrivate
    return QPainterPathPrivate._cuteAt(address)

  def capacity(self) -> int:
    """
    Calls Qt's 'int QPainterPath::capacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#capacity
    """
    #  int QPainterPath::capacity() const
    return self.uglySide.call('ritual_ZNK12QPainterPath8capacityEv')

  def currentPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QPainterPath::currentPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#currentPosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QPainterPath::currentPosition() const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath15currentPositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QPointF)
  def contains(self, pt: QPointF) -> bool:
    """
    Calls Qt's 'bool QPainterPath::contains(const QPointF &pt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#contains

    Parameters
    ----------

    pt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QPainterPath::contains(const QPointF &pt) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath8containsERK7QPointF',
        self._valueOf(pt, 'QPointF'),
    )

  @overload(QRectF)
  def contains(self, rect: QRectF) -> bool:
    """
    Calls Qt's 'bool QPainterPath::contains(const QRectF &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#contains

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QPainterPath::contains(const QRectF &rect) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath8containsERK6QRectF', self._valueOf(rect),
    )

  @overload(THIS)
  def contains(self, p: QPainterPath) -> bool:
    """
    Calls Qt's 'bool QPainterPath::contains(const QPainterPath &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#contains

    Parameters
    ----------

    p : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  bool QPainterPath::contains(const QPainterPath &p) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath8containsERKS_', self._valueOf(p),
    )

  @overload(QRectF)
  def intersects(self, rect: QRectF) -> bool:
    """
    Calls Qt's 'bool QPainterPath::intersects(const QRectF &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#intersects

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QPainterPath::intersects(const QRectF &rect) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath10intersectsERK6QRectF',
        self._valueOf(rect),
    )

  @overload(THIS)
  def intersects(self, p: QPainterPath) -> bool:
    """
    Calls Qt's 'bool QPainterPath::intersects(const QPainterPath &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#intersects

    Parameters
    ----------

    p : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  bool QPainterPath::intersects(const QPainterPath &p) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath10intersectsERKS_', self._valueOf(p),
    )

  @overload(float, float)
  def translated(self, dx: float, dy: float) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::translated(qreal dx, qreal dy)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#translated

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::translated(qreal dx, qreal dy) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath10translatedEdd', dx, dy,
    )
    return QPainterPath._cuteOwning(address)

  @overload(QPointF)
  def translated(self, offset: QPointF) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::translated(const QPointF &offset)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#translated

    Parameters
    ----------

    offset : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::translated(const QPointF &offset) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath10translatedERK7QPointF',
        self._valueOf(offset, 'QPointF'),
    )
    return QPainterPath._cuteOwning(address)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QPainterPath::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QPainterPath::boundingRect() const
    address = self.uglySide.call('ritual_ZNK12QPainterPath12boundingRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def controlPointRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QPainterPath::controlPointRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#controlPointRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QPainterPath::controlPointRect() const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath16controlPointRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def fillRule(self) -> Qt.FillRule:
    """
    Calls Qt's 'Qt::FillRule QPainterPath::fillRule() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#fillRule

    Returns
    -------

    Qt.FillRule
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.FillRule(number)'
      gives.
    """
    #  Qt::FillRule QPainterPath::fillRule() const
    return Qt.FillRule(self.uglySide.call(
        'ritual_ZNK12QPainterPath8fillRuleEv',
    ))

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPainterPath::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#isEmpty
    """
    #  bool QPainterPath::isEmpty() const
    return self.uglySide.call('ritual_ZNK12QPainterPath7isEmptyEv')

  def toReversed(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::toReversed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#toReversed

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::toReversed() const
    address = self.uglySide.call('ritual_ZNK12QPainterPath10toReversedEv')
    return QPainterPath._cuteOwning(address)

  @overload()
  @overload(QTransform)
  def toSubpathPolygons(
      self,
      matrix: Optional[QTransform] = None,
  ) -> QList[QPolygonF]:
    """
    Calls Qt's 'QList<QPolygonF> QPainterPath::toSubpathPolygons(const
    QTransform &matrix) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpath.html#toSubpathPolygons

    Parameters
    ----------

    matrix : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QList[QPolygonF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPolygonF> QPainterPath::toSubpathPolygons(const QTransform
    #      &matrix) const
    if matrix is None:
      from . import QTransform
      matrix = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath17toSubpathPolygonsERK10QTransform',
        self._valueOf(matrix),
    )
    from . import QPolygonF
    return QList[QPolygonF]._cuteOwning(address)

  @overload()
  @overload(QTransform)
  def toFillPolygons(
      self,
      matrix: Optional[QTransform] = None,
  ) -> QList[QPolygonF]:
    """
    Calls Qt's 'QList<QPolygonF> QPainterPath::toFillPolygons(const
    QTransform &matrix) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#toFillPolygons

    Parameters
    ----------

    matrix : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QList[QPolygonF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPolygonF> QPainterPath::toFillPolygons(const QTransform
    #      &matrix) const
    if matrix is None:
      from . import QTransform
      matrix = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath14toFillPolygonsERK10QTransform',
        self._valueOf(matrix),
    )
    from . import QPolygonF
    return QList[QPolygonF]._cuteOwning(address)

  @overload()
  @overload(QTransform)
  def toFillPolygon(self, matrix: Optional[QTransform] = None) -> QPolygonF:
    """
    Calls Qt's 'QPolygonF QPainterPath::toFillPolygon(const QTransform
    &matrix) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#toFillPolygon

    Parameters
    ----------

    matrix : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QPolygonF
      A new cute QPolygonF around the copy Qt gave back. Python owns it.
    """
    #  QPolygonF QPainterPath::toFillPolygon(const QTransform &matrix) const
    if matrix is None:
      from . import QTransform
      matrix = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath13toFillPolygonERK10QTransform',
        self._valueOf(matrix),
    )
    from . import QPolygonF
    return QPolygonF._cuteOwning(address)

  def elementCount(self) -> int:
    """
    Calls Qt's 'int QPainterPath::elementCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#elementCount
    """
    #  int QPainterPath::elementCount() const
    return self.uglySide.call('ritual_ZNK12QPainterPath12elementCountEv')

  @overload(int)
  def elementAt(self, i: int) -> Element:
    """
    Calls Qt's 'QPainterPath::Element QPainterPath::elementAt(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#elementAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Element
      A new cute QPainterPath::Element around the copy Qt gave back. Python
      owns it.
    """
    #  QPainterPath::Element QPainterPath::elementAt(int i) const
    address = self.uglySide.call('ritual_ZNK12QPainterPath9elementAtEi', i)
    return QPainterPath.Element._cuteOwning(address)

  def isCachingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QPainterPath::isCachingEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#isCachingEnabled
    """
    #  bool QPainterPath::isCachingEnabled() const
    return self.uglySide.call('ritual_ZNK12QPainterPath16isCachingEnabledEv')

  def length(self) -> float:
    """
    Calls Qt's 'qreal QPainterPath::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#length
    """
    #  qreal QPainterPath::length() const
    return self.uglySide.call('ritual_ZNK12QPainterPath6lengthEv')

  @overload(float)
  def percentAtLength(self, len: float) -> float:
    """
    Calls Qt's 'qreal QPainterPath::percentAtLength(qreal len) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#percentAtLength

    Parameters
    ----------

    len : float
      Passed on as it is.
    """
    #  qreal QPainterPath::percentAtLength(qreal len) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath15percentAtLengthEd', len,
    )

  @overload(float)
  def pointAtPercent(self, t: float) -> QPointF:
    """
    Calls Qt's 'QPointF QPainterPath::pointAtPercent(qreal t) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#pointAtPercent

    Parameters
    ----------

    t : float
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QPainterPath::pointAtPercent(qreal t) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath14pointAtPercentEd', t,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(float)
  def angleAtPercent(self, t: float) -> float:
    """
    Calls Qt's 'qreal QPainterPath::angleAtPercent(qreal t) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#angleAtPercent

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  qreal QPainterPath::angleAtPercent(qreal t) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath14angleAtPercentEd', t,
    )

  @overload(float)
  def slopeAtPercent(self, t: float) -> float:
    """
    Calls Qt's 'qreal QPainterPath::slopeAtPercent(qreal t) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#slopeAtPercent

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  qreal QPainterPath::slopeAtPercent(qreal t) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPath14slopeAtPercentEd', t,
    )

  @overload(float, float)
  @overload(float, float, float)
  def trimmed(
      self,
      fromFraction: float,
      toFraction: float,
      offset: float = 0.0,
  ) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::trimmed(qreal fromFraction, qreal
    toFraction, qreal offset) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#trimmed

    Parameters
    ----------

    fromFraction : float
      Passed on as it is.

    toFraction : float
      Passed on as it is.

    offset : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::trimmed(qreal fromFraction, qreal
    #      toFraction, qreal offset) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath7trimmedEddd',
        fromFraction, toFraction, offset,
    )
    return QPainterPath._cuteOwning(address)

  @overload(THIS)
  def united(self, r: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::united(const QPainterPath &r)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#united

    Parameters
    ----------

    r : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::united(const QPainterPath &r) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath6unitedERKS_', self._valueOf(r),
    )
    return QPainterPath._cuteOwning(address)

  @overload(THIS)
  def intersected(self, r: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::intersected(const QPainterPath &r)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#intersected

    Parameters
    ----------

    r : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::intersected(const QPainterPath &r) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath11intersectedERKS_', self._valueOf(r),
    )
    return QPainterPath._cuteOwning(address)

  @overload(THIS)
  def subtracted(self, r: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::subtracted(const QPainterPath &r)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#subtracted

    Parameters
    ----------

    r : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::subtracted(const QPainterPath &r) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPath10subtractedERKS_', self._valueOf(r),
    )
    return QPainterPath._cuteOwning(address)

  def simplified(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::simplified() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#simplified

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::simplified() const
    address = self.uglySide.call('ritual_ZNK12QPainterPath10simplifiedEv')
    return QPainterPath._cuteOwning(address)

  def d_func(self) -> Optional[QPainterPathPrivate]:
    """
    Calls Qt's 'QPainterPathPrivate *QPainterPath::d_func() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#d_func

    Returns
    -------

    Optional[QPainterPathPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPainterPathPrivate *QPainterPath::d_func() const
    address = self.uglySide.call('ritual_ZNK12QPainterPath6d_funcEv')
    from . import QPainterPathPrivate
    return QPainterPathPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QPainterPathPrivate) -> None:
    """
    Writes Qt's data member 'QPainterPathPrivate * QPainterPath::d_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPainterPathPrivate
    if not isinstance(value, (QPainterPathPrivate, NoneType)):
      raise TypeException('d_ptr', value, QPainterPathPrivate, NoneType)
    #  writes the data member QPainterPathPrivate * QPainterPath::d_ptr
    self.uglySide.call(
        'ritual_set_12QPainterPath5d_ptr', self._addressOf(value),
    )

  @overload(Qt.FillRule)
  def setFillRule(self, fillRule: Qt.FillRule) -> None:
    """
    Calls Qt's 'void QPainterPath::setFillRule(Qt::FillRule fillRule)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#setFillRule

    Parameters
    ----------

    fillRule : Qt.FillRule
      Passed on as its number.
    """
    #  void QPainterPath::setFillRule(Qt::FillRule fillRule)
    self.uglySide.call(
        'ritual_ZN12QPainterPath11setFillRuleEN2Qt8FillRuleE',
        fillRule.value,
    )

  @overload(int, float, float)
  def setElementPositionAt(self, i: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QPainterPath::setElementPositionAt(int i, qreal x, qreal
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpath.html#setElementPositionAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QPainterPath::setElementPositionAt(int i, qreal x, qreal y)
    self.uglySide.call(
        'ritual_ZN12QPainterPath20setElementPositionAtEidd', i, x, y,
    )

  @overload(bool)
  def setCachingEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QPainterPath::setCachingEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpath.html#setCachingEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QPainterPath::setCachingEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN12QPainterPath17setCachingEnabledEb', enabled,
    )

  @overload(bool)
  def setDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QPainterPath::setDirty(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#setDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QPainterPath::setDirty(bool a0)
    self.uglySide.call('ritual_ZN12QPainterPath8setDirtyEb', dirty)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPainterPath:
    """
    Gives a new QPainterPath made by Qt's copy constructor: a C++
    QPainterPath of its own, which Python owns, holding what this one holds.
    """
    return QPainterPath(self)

  def __deepcopy__(self, memo: dict) -> QPainterPath:
    """As '__copy__': C++ copies a QPainterPath whole."""
    return QPainterPath(self)

  @overload(THIS)
  def __eq__(self, other: QPainterPath) -> bool:
    """
    Calls Qt's 'bool QPainterPath::operator==(const QPainterPath &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator==

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  bool QPainterPath::operator==(const QPainterPath &other) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPatheqERKS_', self._valueOf(other),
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
  def __ne__(self, other: QPainterPath) -> bool:
    """
    Calls Qt's 'bool QPainterPath::operator!=(const QPainterPath &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator!=

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  bool QPainterPath::operator!=(const QPainterPath &other) const
    return self.uglySide.call(
        'ritual_ZNK12QPainterPathneERKS_', self._valueOf(other),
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
  def __and__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::operator&(const QPainterPath
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator&

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::operator&(const QPainterPath &other) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPathanERKS_', self._valueOf(other),
    )
    return QPainterPath._cuteOwning(address)

  @overload.fallback
  def __and__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __or__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::operator|(const QPainterPath
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator|

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::operator|(const QPainterPath &other) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPathorERKS_', self._valueOf(other),
    )
    return QPainterPath._cuteOwning(address)

  @overload.fallback
  def __or__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __add__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::operator+(const QPainterPath
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator+

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::operator+(const QPainterPath &other) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPathplERKS_', self._valueOf(other),
    )
    return QPainterPath._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __sub__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPath::operator-(const QPainterPath
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator-

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPath::operator-(const QPainterPath &other) const
    address = self.uglySide.call(
        'ritual_ZNK12QPainterPathmiERKS_', self._valueOf(other),
    )
    return QPainterPath._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __iand__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath &QPainterPath::operator&=(const QPainterPath
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator&=

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  QPainterPath &QPainterPath::operator&=(const QPainterPath &other)
    self.uglySide.call(
        'ritual_ZN12QPainterPathaNERKS_', self._valueOf(other),
    )
    return self

  @overload.fallback
  def __iand__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ior__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath &QPainterPath::operator|=(const QPainterPath
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator|=

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  QPainterPath &QPainterPath::operator|=(const QPainterPath &other)
    self.uglySide.call(
        'ritual_ZN12QPainterPathoRERKS_', self._valueOf(other),
    )
    return self

  @overload.fallback
  def __ior__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __iadd__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath &QPainterPath::operator+=(const QPainterPath
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator+=

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  QPainterPath &QPainterPath::operator+=(const QPainterPath &other)
    self.uglySide.call(
        'ritual_ZN12QPainterPathpLERKS_', self._valueOf(other),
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
  def __isub__(self, other: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath &QPainterPath::operator-=(const QPainterPath
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator-=

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  QPainterPath &QPainterPath::operator-=(const QPainterPath &other)
    self.uglySide.call(
        'ritual_ZN12QPainterPathmIERKS_', self._valueOf(other),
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

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QPainterPath
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QPainterPath &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK12QPainterPath',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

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
    Notes what was given, for Qt's 'QPainterPath::QPainterPath()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#QPainterPath
    """
    #  QPainterPath::QPainterPath()
    self._noteCreation(QPainterPath, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPainterPathC1Ev',
    ))

  @overload(QPointF)
  def __init__(self, startPoint: QPointF) -> None:
    """
    Notes what was given, for Qt's 'QPainterPath::QPainterPath(const QPointF
    &startPoint)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#QPainterPath

    Parameters
    ----------

    startPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QPainterPath::QPainterPath(const QPointF &startPoint)
    self._noteCreation(QPainterPath, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPainterPathC1ERK7QPointF',
        self._valueOf(startPoint, 'QPointF'),
    ))

  @overload(THIS)
  def __init__(self, other: QPainterPath) -> None:
    """
    Notes what was given, for Qt's 'QPainterPath::QPainterPath(const
    QPainterPath &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#QPainterPath

    Parameters
    ----------

    other : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  QPainterPath::QPainterPath(const QPainterPath &other)
    self._noteCreation(QPainterPath, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPainterPathC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QPainterPath) -> None:
    """
    Calls Qt's 'void QPainterPath::swap(QPainterPath &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#swap

    Parameters
    ----------

    other : QPainterPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QPainterPath::swap(QPainterPath &other)
    self.uglySide.call(
        'ritual_ZN12QPainterPath4swapERS_', self._addressOf(other),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QPainterPath::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#clear
    """
    #  void QPainterPath::clear()
    self.uglySide.call('ritual_ZN12QPainterPath5clearEv')

  @overload(int)
  def reserve(self, size: int) -> None:
    """
    Calls Qt's 'void QPainterPath::reserve(int size)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#reserve

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QPainterPath::reserve(int size)
    self.uglySide.call('ritual_ZN12QPainterPath7reserveEi', size)

  def closeSubpath(self) -> None:
    """
    Calls Qt's 'void QPainterPath::closeSubpath()'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#closeSubpath
    """
    #  void QPainterPath::closeSubpath()
    self.uglySide.call('ritual_ZN12QPainterPath12closeSubpathEv')

  @overload(QPointF)
  def moveTo(self, p: QPointF) -> None:
    """
    Calls Qt's 'void QPainterPath::moveTo(const QPointF &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#moveTo

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QPainterPath::moveTo(const QPointF &p)
    self.uglySide.call(
        'ritual_ZN12QPainterPath6moveToERK7QPointF',
        self._valueOf(p, 'QPointF'),
    )

  @overload(float, float)
  def moveTo(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QPainterPath::moveTo(qreal x, qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#moveTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QPainterPath::moveTo(qreal x, qreal y)
    self.uglySide.call('ritual_ZN12QPainterPath6moveToEdd', x, y)

  @overload(QPointF)
  def lineTo(self, p: QPointF) -> None:
    """
    Calls Qt's 'void QPainterPath::lineTo(const QPointF &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#lineTo

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QPainterPath::lineTo(const QPointF &p)
    self.uglySide.call(
        'ritual_ZN12QPainterPath6lineToERK7QPointF',
        self._valueOf(p, 'QPointF'),
    )

  @overload(float, float)
  def lineTo(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QPainterPath::lineTo(qreal x, qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#lineTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QPainterPath::lineTo(qreal x, qreal y)
    self.uglySide.call('ritual_ZN12QPainterPath6lineToEdd', x, y)

  @overload(QRectF, float)
  def arcMoveTo(self, rect: QRectF, angle: float) -> None:
    """
    Calls Qt's 'void QPainterPath::arcMoveTo(const QRectF &rect, qreal
    angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#arcMoveTo

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    angle : float
      Passed on as it is.
    """
    #  void QPainterPath::arcMoveTo(const QRectF &rect, qreal angle)
    self.uglySide.call(
        'ritual_ZN12QPainterPath9arcMoveToERK6QRectFd',
        self._valueOf(rect), angle,
    )

  @overload(float, float, float, float, float)
  def arcMoveTo(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      angle: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPath::arcMoveTo(qreal x, qreal y, qreal w, qreal
    h, qreal angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#arcMoveTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    angle : float
      Passed on as it is.
    """
    #  void QPainterPath::arcMoveTo(qreal x, qreal y, qreal w, qreal h, qreal
    #      angle)
    self.uglySide.call(
        'ritual_ZN12QPainterPath9arcMoveToEddddd', x, y, w, h, angle,
    )

  @overload(QRectF, float, float)
  def arcTo(self, rect: QRectF, startAngle: float, arcLength: float) -> None:
    """
    Calls Qt's 'void QPainterPath::arcTo(const QRectF &rect, qreal
    startAngle, qreal arcLength)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#arcTo

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    startAngle : float
      Passed on as it is.

    arcLength : float
      Passed on as it is.
    """
    #  void QPainterPath::arcTo(const QRectF &rect, qreal startAngle, qreal
    #      arcLength)
    self.uglySide.call(
        'ritual_ZN12QPainterPath5arcToERK6QRectFdd',
        self._valueOf(rect), startAngle, arcLength,
    )

  @overload(float, float, float, float, float, float)
  def arcTo(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      startAngle: float,
      arcLength: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPath::arcTo(qreal x, qreal y, qreal w, qreal h,
    qreal startAngle, qreal arcLength)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#arcTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    startAngle : float
      Passed on as it is.

    arcLength : float
      Passed on as it is.
    """
    #  void QPainterPath::arcTo(qreal x, qreal y, qreal w, qreal h, qreal
    #      startAngle, qreal arcLength)
    self.uglySide.call(
        'ritual_ZN12QPainterPath5arcToEdddddd',
        x, y, w, h, startAngle, arcLength,
    )

  @overload(QPointF, QPointF, QPointF)
  def cubicTo(
      self,
      ctrlPt1: QPointF,
      ctrlPt2: QPointF,
      endPt: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QPainterPath::cubicTo(const QPointF &ctrlPt1, const
    QPointF &ctrlPt2, const QPointF &endPt)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#cubicTo

    Parameters
    ----------

    ctrlPt1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    ctrlPt2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    endPt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QPainterPath::cubicTo(const QPointF &ctrlPt1, const QPointF
    #      &ctrlPt2, const QPointF &endPt)
    self.uglySide.call(
        'ritual_ZN12QPainterPath7cubicToERK7QPointFS2_S2_',
        self._valueOf(ctrlPt1, 'QPointF'), self._valueOf(ctrlPt2, 'QPointF'),
        self._valueOf(endPt, 'QPointF'),
    )

  @overload(float, float, float, float, float, float)
  def cubicTo(
      self,
      ctrlPt1x: float,
      ctrlPt1y: float,
      ctrlPt2x: float,
      ctrlPt2y: float,
      endPtx: float,
      endPty: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPath::cubicTo(qreal ctrlPt1x, qreal ctrlPt1y,
    qreal ctrlPt2x, qreal ctrlPt2y, qreal endPtx, qreal endPty)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#cubicTo

    Parameters
    ----------

    ctrlPt1x : float
      Passed on as it is.

    ctrlPt1y : float
      Passed on as it is.

    ctrlPt2x : float
      Passed on as it is.

    ctrlPt2y : float
      Passed on as it is.

    endPtx : float
      Passed on as it is.

    endPty : float
      Passed on as it is.
    """
    #  void QPainterPath::cubicTo(qreal ctrlPt1x, qreal ctrlPt1y, qreal
    #      ctrlPt2x, qreal ctrlPt2y, qreal endPtx, qreal endPty)
    self.uglySide.call(
        'ritual_ZN12QPainterPath7cubicToEdddddd',
        ctrlPt1x, ctrlPt1y, ctrlPt2x, ctrlPt2y, endPtx, endPty,
    )

  @overload(QPointF, QPointF)
  def quadTo(self, ctrlPt: QPointF, endPt: QPointF) -> None:
    """
    Calls Qt's 'void QPainterPath::quadTo(const QPointF &ctrlPt, const
    QPointF &endPt)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#quadTo

    Parameters
    ----------

    ctrlPt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    endPt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QPainterPath::quadTo(const QPointF &ctrlPt, const QPointF &endPt)
    self.uglySide.call(
        'ritual_ZN12QPainterPath6quadToERK7QPointFS2_',
        self._valueOf(ctrlPt, 'QPointF'), self._valueOf(endPt, 'QPointF'),
    )

  @overload(float, float, float, float)
  def quadTo(
      self,
      ctrlPtx: float,
      ctrlPty: float,
      endPtx: float,
      endPty: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPath::quadTo(qreal ctrlPtx, qreal ctrlPty, qreal
    endPtx, qreal endPty)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#quadTo

    Parameters
    ----------

    ctrlPtx : float
      Passed on as it is.

    ctrlPty : float
      Passed on as it is.

    endPtx : float
      Passed on as it is.

    endPty : float
      Passed on as it is.
    """
    #  void QPainterPath::quadTo(qreal ctrlPtx, qreal ctrlPty, qreal endPtx,
    #      qreal endPty)
    self.uglySide.call(
        'ritual_ZN12QPainterPath6quadToEdddd',
        ctrlPtx, ctrlPty, endPtx, endPty,
    )

  @overload(QRectF)
  def addRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QPainterPath::addRect(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QPainterPath::addRect(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN12QPainterPath7addRectERK6QRectF', self._valueOf(rect),
    )

  @overload(float, float, float, float)
  def addRect(self, x: float, y: float, w: float, h: float) -> None:
    """
    Calls Qt's 'void QPainterPath::addRect(qreal x, qreal y, qreal w, qreal
    h)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addRect

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QPainterPath::addRect(qreal x, qreal y, qreal w, qreal h)
    self.uglySide.call('ritual_ZN12QPainterPath7addRectEdddd', x, y, w, h)

  @overload(QRectF)
  def addEllipse(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QPainterPath::addEllipse(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addEllipse

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QPainterPath::addEllipse(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN12QPainterPath10addEllipseERK6QRectF', self._valueOf(rect),
    )

  @overload(float, float, float, float)
  def addEllipse(self, x: float, y: float, w: float, h: float) -> None:
    """
    Calls Qt's 'void QPainterPath::addEllipse(qreal x, qreal y, qreal w,
    qreal h)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addEllipse

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QPainterPath::addEllipse(qreal x, qreal y, qreal w, qreal h)
    self.uglySide.call(
        'ritual_ZN12QPainterPath10addEllipseEdddd', x, y, w, h,
    )

  @overload(QPointF, float, float)
  def addEllipse(self, center: QPointF, rx: float, ry: float) -> None:
    """
    Calls Qt's 'void QPainterPath::addEllipse(const QPointF &center, qreal
    rx, qreal ry)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addEllipse

    Parameters
    ----------

    center : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    rx : float
      Passed on as it is.

    ry : float
      Passed on as it is.
    """
    #  void QPainterPath::addEllipse(const QPointF &center, qreal rx, qreal
    #      ry)
    self.uglySide.call(
        'ritual_ZN12QPainterPath10addEllipseERK7QPointFdd',
        self._valueOf(center, 'QPointF'), rx, ry,
    )

  @overload(QPolygonF)
  def addPolygon(self, polygon: QPolygonF) -> None:
    """
    Calls Qt's 'void QPainterPath::addPolygon(const QPolygonF &polygon)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addPolygon

    Parameters
    ----------

    polygon : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.
    """
    #  void QPainterPath::addPolygon(const QPolygonF &polygon)
    self.uglySide.call(
        'ritual_ZN12QPainterPath10addPolygonERK9QPolygonF',
        self._valueOf(polygon),
    )

  @overload(QPointF, QFont, str)
  def addText(self, point: QPointF, f: QFont, text: str) -> None:
    """
    Calls Qt's 'void QPainterPath::addText(const QPointF &point, const QFont
    &f, const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addText

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    f : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPainterPath::addText(const QPointF &point, const QFont &f, const
    #      QString &text)
    self.uglySide.call(
        'ritual_ZN12QPainterPath7addTextERK7QPointFRK5QFontRK7QString',
        self._valueOf(point, 'QPointF'), self._valueOf(f), text,
    )

  @overload(float, float, QFont, str)
  def addText(self, x: float, y: float, f: QFont, text: str) -> None:
    """
    Calls Qt's 'void QPainterPath::addText(qreal x, qreal y, const QFont &f,
    const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addText

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    f : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPainterPath::addText(qreal x, qreal y, const QFont &f, const
    #      QString &text)
    self.uglySide.call(
        'ritual_ZN12QPainterPath7addTextEddRK5QFontRK7QString',
        x, y, self._valueOf(f), text,
    )

  @overload(THIS)
  def addPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QPainterPath::addPath(const QPainterPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QPainterPath::addPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN12QPainterPath7addPathERKS_', self._valueOf(path),
    )

  @overload(QRegion)
  def addRegion(self, region: QRegion) -> None:
    """
    Calls Qt's 'void QPainterPath::addRegion(const QRegion &region)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addRegion

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QPainterPath::addRegion(const QRegion &region)
    self.uglySide.call(
        'ritual_ZN12QPainterPath9addRegionERK7QRegion',
        self._valueOf(region),
    )

  @overload(QRectF, float, float)
  @overload(QRectF, float, float, Qt.SizeMode)
  def addRoundedRect(
      self,
      rect: QRectF,
      xRadius: float,
      yRadius: float,
      mode: Qt.SizeMode = Qt.SizeMode.AbsoluteSize,
  ) -> None:
    """
    Calls Qt's 'void QPainterPath::addRoundedRect(const QRectF &rect, qreal
    xRadius, qreal yRadius, Qt::SizeMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addRoundedRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    xRadius : float
      Passed on as it is.

    yRadius : float
      Passed on as it is.

    mode : Qt.SizeMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SizeMode.AbsoluteSize.
    """
    #  void QPainterPath::addRoundedRect(const QRectF &rect, qreal xRadius,
    #      qreal yRadius, Qt::SizeMode mode)
    self.uglySide.call(
        'ritual_ZN12QPainterPath14addRoundedRectERK6QRectFddN2Qt8SizeModeE',
        self._valueOf(rect), xRadius, yRadius, mode.value,
    )

  @overload(float, float, float, float, float, float)
  @overload(float, float, float, float, float, float, Qt.SizeMode)
  def addRoundedRect(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      xRadius: float,
      yRadius: float,
      mode: Qt.SizeMode = Qt.SizeMode.AbsoluteSize,
  ) -> None:
    """
    Calls Qt's 'void QPainterPath::addRoundedRect(qreal x, qreal y, qreal w,
    qreal h, qreal xRadius, qreal yRadius, Qt::SizeMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#addRoundedRect

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    xRadius : float
      Passed on as it is.

    yRadius : float
      Passed on as it is.

    mode : Qt.SizeMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SizeMode.AbsoluteSize.
    """
    #  void QPainterPath::addRoundedRect(qreal x, qreal y, qreal w, qreal h,
    #      qreal xRadius, qreal yRadius, Qt::SizeMode mode)
    self.uglySide.call(
        'ritual_ZN12QPainterPath14addRoundedRectEddddddN2Qt8SizeModeE',
        x, y, w, h, xRadius, yRadius, mode.value,
    )

  @overload(THIS)
  def connectPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QPainterPath::connectPath(const QPainterPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#connectPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QPainterPath::connectPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN12QPainterPath11connectPathERKS_', self._valueOf(path),
    )

  @overload(float, float)
  def translate(self, dx: float, dy: float) -> None:
    """
    Calls Qt's 'void QPainterPath::translate(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#translate

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.
    """
    #  void QPainterPath::translate(qreal dx, qreal dy)
    self.uglySide.call('ritual_ZN12QPainterPath9translateEdd', dx, dy)

  @overload(QPointF)
  def translate(self, offset: QPointF) -> None:
    """
    Calls Qt's 'void QPainterPath::translate(const QPointF &offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#translate

    Parameters
    ----------

    offset : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QPainterPath::translate(const QPointF &offset)
    self.uglySide.call(
        'ritual_ZN12QPainterPath9translateERK7QPointF',
        self._valueOf(offset, 'QPointF'),
    )

  def ensureData(self) -> None:
    """
    Calls Qt's 'void QPainterPath::ensureData()'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpath.html#ensureData
    """
    #  void QPainterPath::ensureData()
    self.uglySide.call('ritual_ZN12QPainterPath10ensureDataEv')

  def ensureData_helper(self) -> None:
    """
    Calls Qt's 'void QPainterPath::ensureData_helper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpath.html#ensureData_helper
    """
    #  void QPainterPath::ensureData_helper()
    self.uglySide.call('ritual_ZN12QPainterPath17ensureData_helperEv')

  def computeBoundingRect(self) -> None:
    """
    Calls Qt's 'void QPainterPath::computeBoundingRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpath.html#computeBoundingRect
    """
    #  void QPainterPath::computeBoundingRect() const
    self.uglySide.call('ritual_ZNK12QPainterPath19computeBoundingRectEv')

  def computeControlPointRect(self) -> None:
    """
    Calls Qt's 'void QPainterPath::computeControlPointRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpath.html#computeControlPointRect
    """
    #  void QPainterPath::computeControlPointRect() const
    self.uglySide.call('ritual_ZNK12QPainterPath23computeControlPointRectEv')


#  Qt's 'QList<QPainterPath>': the list of QPainterPath, which
#  'QList[QPainterPath]' gives. It is made here, so that there is one as soon
#  as there can be a QPainterPath.
QList.createSpecialization(
    QPainterPath, 'value',
    make='ritual_list_make_QPainterPath',
    add='ritual_list_add_QPainterPath',
    size='ritual_list_size_QPainterPath',
    at='ritual_list_at_QPainterPath',
    drop='ritual_list_drop_QPainterPath',
)
