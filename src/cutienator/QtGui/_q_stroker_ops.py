"""
QStrokerOps binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qstroker_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QStrokerOps to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QPainterPath

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF
  from . import QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStrokerOps(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStrokerOps: a plain Python object standing in front
  of one C++ QStrokerOps.

  What exists
  -----------

  Every function of Qt's QStrokerOps that has a ritual and that Python can
  call so far, 20 names in all: 'setMoveToHook', 'setLineToHook',
  'setCubicToHook', 'begin', 'end', 'moveTo', 'lineTo', 'cubicTo',
  'strokePath', 'strokePolygon', 'strokeEllipse', 'clipRect', 'setClipRect',
  'setCurveThresholdFromTransform', 'setCurveThreshold', 'curveThreshold',
  'emitMoveTo', 'emitLineTo', 'emitCubicTo', 'processCurrentSubpath'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QStrokerOps that Python can read are attributes, 7 in all: 'm_clip_rect',
  'm_curveThreshold', 'm_dashThreshold', 'm_customData', 'm_moveTo',
  'm_lineTo', 'm_cubicTo'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStrokerOps::~QStrokerOps()': the destructor: Python never removes
    a C++ QStrokerOps.
  - Qt's 'writes the data member void * QStrokerOps::m_customData': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member qStrokerMoveToHook QStrokerOps::m_moveTo': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member qStrokerLineToHook QStrokerOps::m_lineTo': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member qStrokerCubicToHook QStrokerOps::m_cubicTo':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QStrokerOps is created at the first use, not by
    'QStrokerOps(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStrokerOps.
  - A class of a program built on QStrokerOps writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The classes Qt writes inside QStrokerOps, each a class in here as in
  #  C++.

  class Element(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStrokerOps::Element: a plain Python object
    standing in front of one C++ QStrokerOps::Element.

    C++ hands a QStrokerOps::Element around as a copy, so every C++
    QStrokerOps::Element behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QStrokerOps::Element that has a ritual and that
    Python can call so far, 3 names in all: 'isMoveTo', 'isLineTo',
    'isCurveTo'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QStrokerOps::Element that Python can read are
    attributes, 3 in all: 'type', 'x', 'y'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'qfixed2d QStrokerOps::Element::operator qfixed2d()': an operator
      Python has no name for.
    - Qt's 'QStrokerOps::Element::~Element()': the destructor: Python removes
      its C++ QStrokerOps::Element by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QStrokerOps::Element is created at the first use, not by
      'QStrokerOps::Element(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStrokerOps::Element back gives a copy the ritual
      made for Python, in a new cute QStrokerOps::Element.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStrokerOps::Element'

    #  Qt's '~QStrokerOps::Element()'. Naming it makes this a value class:
    #  Python owns every C++ QStrokerOps::Element behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QStrokerOps7ElementD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStrokerOps::Element, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    type = Field()
    x = Field()
    y = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> QPainterPath.ElementType:
      """
      Reads Qt's data member 'QPainterPath::ElementType
      QStrokerOps::Element::type'.
      """
      #  reads the data member QPainterPath::ElementType
      #      QStrokerOps::Element::type
      return QPainterPath.ElementType(self.uglySide.call(
          'ritual_get_11QStrokerOps7Element4type',
      ))

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'qfixed QStrokerOps::Element::x'.
      """
      #  reads the data member qfixed QStrokerOps::Element::x
      return self.uglySide.call('ritual_get_11QStrokerOps7Element1x')

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'qfixed QStrokerOps::Element::y'.
      """
      #  reads the data member qfixed QStrokerOps::Element::y
      return self.uglySide.call('ritual_get_11QStrokerOps7Element1y')

    def isMoveTo(self) -> bool:
      """
      Calls Qt's 'bool QStrokerOps::Element::isMoveTo() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstrokerops-element.html#isMoveTo
      """
      #  bool QStrokerOps::Element::isMoveTo() const
      return self.uglySide.call('ritual_ZNK11QStrokerOps7Element8isMoveToEv')

    def isLineTo(self) -> bool:
      """
      Calls Qt's 'bool QStrokerOps::Element::isLineTo() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstrokerops-element.html#isLineTo
      """
      #  bool QStrokerOps::Element::isLineTo() const
      return self.uglySide.call('ritual_ZNK11QStrokerOps7Element8isLineToEv')

    def isCurveTo(self) -> bool:
      """
      Calls Qt's 'bool QStrokerOps::Element::isCurveTo() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstrokerops-element.html#isCurveTo
      """
      #  bool QStrokerOps::Element::isCurveTo() const
      return self.uglySide.call(
          'ritual_ZNK11QStrokerOps7Element9isCurveToEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: QPainterPath.ElementType) -> None:
      """
      Writes Qt's data member 'QPainterPath::ElementType
      QStrokerOps::Element::type'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QPainterPath.ElementType):
        raise TypeException('type', value, QPainterPath.ElementType)
      #  writes the data member QPainterPath::ElementType
      #      QStrokerOps::Element::type
      self.uglySide.call(
          'ritual_set_11QStrokerOps7Element4type', value.value,
      )

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'qfixed QStrokerOps::Element::x'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member qfixed QStrokerOps::Element::x
      self.uglySide.call('ritual_set_11QStrokerOps7Element1x', value)

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'qfixed QStrokerOps::Element::y'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member qfixed QStrokerOps::Element::y
      self.uglySide.call('ritual_set_11QStrokerOps7Element1y', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Element:
      """
      Gives a new QStrokerOps::Element made by Qt's copy constructor: a C++
      QStrokerOps::Element of its own, which Python owns, holding what this
      one holds.
      """
      return QStrokerOps.Element(self)

    def __deepcopy__(self, memo: dict) -> Element:
      """As '__copy__': C++ copies a QStrokerOps::Element whole."""
      return QStrokerOps.Element(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QStrokerOps::Element::Element()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qstrokerops-element.html#Element
      """
      #  QStrokerOps::Element::Element()
      self._noteCreation(QStrokerOps.Element, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QStrokerOps7ElementC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QStrokerOps.Element) -> None:
      """
      Notes what was given, for Qt's 'QStrokerOps::Element::Element(const
      QStrokerOps::Element &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qstrokerops-element.html#Element

      Parameters
      ----------

      other : QStrokerOps.Element
        Passed on as a value: Qt reads the C++ QStrokerOps::Element, which
        stays Python's own.
      """
      #  QStrokerOps::Element::Element(const QStrokerOps::Element &other)
      self._noteCreation(QStrokerOps.Element, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QStrokerOps7ElementC1ERKS0_',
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
  __qt_class__ = 'QStrokerOps'

  #  A C++ QStrokerOps Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QStrokerOps'

  #  The functions Qt calls itself that QStrokerOps is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'begin': (
          ('_ZN11QStrokerOps5beginEPv',
           ('nothing', 'nothing', ''),
           (
               ('address', 'memory', ''),
           )),
      ),
      'end': (
          ('_ZN11QStrokerOps3endEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'processCurrentSubpath': (
          ('_ZN11QStrokerOps21processCurrentSubpathEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStrokerOps, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_clip_rect = Field()
  m_curveThreshold = Field()
  m_dashThreshold = Field()
  m_customData = Field()
  m_moveTo = Field()
  m_lineTo = Field()
  m_cubicTo = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clip_rect.GET
  def _getM_clip_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QStrokerOps::m_clip_rect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStrokerOps. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QStrokerOps::m_clip_rect
    address = self.uglySide.call('ritual_get_11QStrokerOps11m_clip_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_curveThreshold.GET
  def _getM_curveThreshold(self) -> float:
    """
    Reads Qt's data member 'qfixed QStrokerOps::m_curveThreshold'.
    """
    #  reads the data member qfixed QStrokerOps::m_curveThreshold
    return self.uglySide.call('ritual_get_11QStrokerOps16m_curveThreshold')

  @m_dashThreshold.GET
  def _getM_dashThreshold(self) -> float:
    """
    Reads Qt's data member 'qfixed QStrokerOps::m_dashThreshold'.
    """
    #  reads the data member qfixed QStrokerOps::m_dashThreshold
    return self.uglySide.call('ritual_get_11QStrokerOps15m_dashThreshold')

  @m_customData.GET
  def _getM_customData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QStrokerOps::m_customData'.
    """
    #  reads the data member void * QStrokerOps::m_customData
    return self.uglySide.call('ritual_get_11QStrokerOps12m_customData')

  @m_moveTo.GET
  def _getM_moveTo(self) -> Optional[int]:
    """
    Reads Qt's data member 'qStrokerMoveToHook QStrokerOps::m_moveTo'.
    """
    #  reads the data member qStrokerMoveToHook QStrokerOps::m_moveTo
    return self.uglySide.call('ritual_get_11QStrokerOps8m_moveTo')

  @m_lineTo.GET
  def _getM_lineTo(self) -> Optional[int]:
    """
    Reads Qt's data member 'qStrokerLineToHook QStrokerOps::m_lineTo'.
    """
    #  reads the data member qStrokerLineToHook QStrokerOps::m_lineTo
    return self.uglySide.call('ritual_get_11QStrokerOps8m_lineTo')

  @m_cubicTo.GET
  def _getM_cubicTo(self) -> Optional[int]:
    """
    Reads Qt's data member 'qStrokerCubicToHook QStrokerOps::m_cubicTo'.
    """
    #  reads the data member qStrokerCubicToHook QStrokerOps::m_cubicTo
    return self.uglySide.call('ritual_get_11QStrokerOps9m_cubicTo')

  def clipRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QStrokerOps::clipRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#clipRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QStrokerOps::clipRect() const
    address = self.uglySide.call('ritual_ZNK11QStrokerOps8clipRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def curveThreshold(self) -> float:
    """
    Calls Qt's 'qfixed QStrokerOps::curveThreshold() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#curveThreshold
    """
    #  qfixed QStrokerOps::curveThreshold() const
    return self.uglySide.call('ritual_ZNK11QStrokerOps14curveThresholdEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clip_rect.SET
  def _setM_clip_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QStrokerOps::m_clip_rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_clip_rect', value, QRectF)
    #  writes the data member QRectF QStrokerOps::m_clip_rect
    self.uglySide.call(
        'ritual_set_11QStrokerOps11m_clip_rect', self._valueOf(value),
    )

  @m_curveThreshold.SET
  def _setM_curveThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'qfixed QStrokerOps::m_curveThreshold'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_curveThreshold', value, int, float)
    #  writes the data member qfixed QStrokerOps::m_curveThreshold
    self.uglySide.call('ritual_set_11QStrokerOps16m_curveThreshold', value)

  @m_dashThreshold.SET
  def _setM_dashThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'qfixed QStrokerOps::m_dashThreshold'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dashThreshold', value, int, float)
    #  writes the data member qfixed QStrokerOps::m_dashThreshold
    self.uglySide.call('ritual_set_11QStrokerOps15m_dashThreshold', value)

  @overload(int)
  @overload(NoneType)
  def setMoveToHook(self, moveToHook: Optional[int]) -> None:
    """
    Calls Qt's 'void QStrokerOps::setMoveToHook(qStrokerMoveToHook
    moveToHook)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#setMoveToHook

    Parameters
    ----------

    moveToHook : Optional[int]
      The address of a 'void (*)(qfixed, qfixed, void *)', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QStrokerOps::setMoveToHook(qStrokerMoveToHook moveToHook)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps13setMoveToHookEPFvddPvE', moveToHook,
    )

  @overload(int)
  @overload(NoneType)
  def setLineToHook(self, lineToHook: Optional[int]) -> None:
    """
    Calls Qt's 'void QStrokerOps::setLineToHook(qStrokerLineToHook
    lineToHook)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#setLineToHook

    Parameters
    ----------

    lineToHook : Optional[int]
      The address of a 'void (*)(qfixed, qfixed, void *)', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QStrokerOps::setLineToHook(qStrokerLineToHook lineToHook)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps13setLineToHookEPFvddPvE', lineToHook,
    )

  @overload(int)
  @overload(NoneType)
  def setCubicToHook(self, cubicToHook: Optional[int]) -> None:
    """
    Calls Qt's 'void QStrokerOps::setCubicToHook(qStrokerCubicToHook
    cubicToHook)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#setCubicToHook

    Parameters
    ----------

    cubicToHook : Optional[int]
      The address of a 'void (*)(qfixed, qfixed, qfixed, qfixed, qfixed,
      qfixed, void *)', which no cute class stands for, as a number: an int,
      passed on as it is. None is passed on as no address.
    """
    #  void QStrokerOps::setCubicToHook(qStrokerCubicToHook cubicToHook)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps14setCubicToHookEPFvddddddPvE', cubicToHook,
    )

  @overload(QRectF)
  def setClipRect(self, clip: QRectF) -> None:
    """
    Calls Qt's 'void QStrokerOps::setClipRect(const QRectF &clip)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#setClipRect

    Parameters
    ----------

    clip : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QStrokerOps::setClipRect(const QRectF &clip)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps11setClipRectERK6QRectF', self._valueOf(clip),
    )

  @overload(QTransform)
  def setCurveThresholdFromTransform(self, transform: QTransform) -> None:
    """
    Calls Qt's 'void QStrokerOps::setCurveThresholdFromTransform(const
    QTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstrokerops.html#setCurveThresholdFromTransform

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QStrokerOps::setCurveThresholdFromTransform(const QTransform
    #      &transform)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps30setCurveThresholdFromTransformERK10QTransf'
        'orm',
        self._valueOf(transform),
    )

  @overload(float)
  def setCurveThreshold(self, threshold: float) -> None:
    """
    Calls Qt's 'void QStrokerOps::setCurveThreshold(qfixed threshold)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#setCurveThreshold

    Parameters
    ----------

    threshold : float
      Passed on as it is.
    """
    #  void QStrokerOps::setCurveThreshold(qfixed threshold)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps17setCurveThresholdEd', threshold,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStrokerOps::QStrokerOps()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#QStrokerOps
    """
    #  QStrokerOps::QStrokerOps()
    self._noteCreation(QStrokerOps, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QStrokerOpsC1Ev',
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

  @overload(object)
  def begin(self, customData: object) -> None:
    """
    Calls Qt's 'void QStrokerOps::begin(void *customData)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#begin

    Parameters
    ----------

    customData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QStrokerOps::begin(void *customData)
    customData = self._memoryOf(customData, None, True)
    ritual = 'ritual_ZN11QStrokerOps5beginEPv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QStrokerOps5beginEPv'
    self.uglySide.call(ritual, customData[0])

  def end(self) -> None:
    """
    Calls Qt's 'void QStrokerOps::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#end
    """
    #  void QStrokerOps::end()
    ritual = 'ritual_ZN11QStrokerOps3endEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QStrokerOps3endEv'
    self.uglySide.call(ritual)

  @overload(float, float)
  def moveTo(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QStrokerOps::moveTo(qfixed x, qfixed y)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#moveTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QStrokerOps::moveTo(qfixed x, qfixed y)
    self.uglySide.call('ritual_ZN11QStrokerOps6moveToEdd', x, y)

  @overload(float, float)
  def lineTo(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QStrokerOps::lineTo(qfixed x, qfixed y)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#lineTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QStrokerOps::lineTo(qfixed x, qfixed y)
    self.uglySide.call('ritual_ZN11QStrokerOps6lineToEdd', x, y)

  @overload(float, float, float, float, float, float)
  def cubicTo(
      self,
      x1: float,
      y1: float,
      x2: float,
      y2: float,
      ex: float,
      ey: float,
  ) -> None:
    """
    Calls Qt's 'void QStrokerOps::cubicTo(qfixed x1, qfixed y1, qfixed x2,
    qfixed y2, qfixed ex, qfixed ey)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#cubicTo

    Parameters
    ----------

    x1 : float
      Passed on as it is.

    y1 : float
      Passed on as it is.

    x2 : float
      Passed on as it is.

    y2 : float
      Passed on as it is.

    ex : float
      Passed on as it is.

    ey : float
      Passed on as it is.
    """
    #  void QStrokerOps::cubicTo(qfixed x1, qfixed y1, qfixed x2, qfixed y2,
    #      qfixed ex, qfixed ey)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps7cubicToEdddddd', x1, y1, x2, y2, ex, ey,
    )

  @overload(QPainterPath, object, QTransform)
  def strokePath(
      self,
      path: QPainterPath,
      data: object,
      matrix: QTransform,
  ) -> None:
    """
    Calls Qt's 'void QStrokerOps::strokePath(const QPainterPath &path, void
    *data, const QTransform &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#strokePath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QStrokerOps::strokePath(const QPainterPath &path, void *data,
    #      const QTransform &matrix)
    data = self._memoryOf(data, None, True)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps10strokePathERK12QPainterPathPvRK10QTransfor'
        'm',
        self._valueOf(path), data[0], self._valueOf(matrix),
    )

  @overload(QList[QPointF], bool, object, QTransform)
  def strokePolygon(
      self,
      points: QList[QPointF],
      implicit_close: bool,
      data: object,
      matrix: QTransform,
  ) -> None:
    """
    Calls Qt's 'void QStrokerOps::strokePolygon(const QList<QPointF> &points,
    bool implicit_close, void *data, const QTransform &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#strokePolygon

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    implicit_close : bool
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QStrokerOps::strokePolygon(const QList<QPointF> &points, bool
    #      implicit_close, void *data, const QTransform &matrix)
    data = self._memoryOf(data, None, True)
    self.uglySide.call(
        'ritual_listed_ZN11QStrokerOps13strokePolygonEPK7QPointFibPvRK10QTr'
        'ansform',
        self._valueOf(points), implicit_close, data[0],
        self._valueOf(matrix),
    )

  @overload(QRectF, object, QTransform)
  def strokeEllipse(
      self,
      ellipse: QRectF,
      data: object,
      matrix: QTransform,
  ) -> None:
    """
    Calls Qt's 'void QStrokerOps::strokeEllipse(const QRectF &ellipse, void
    *data, const QTransform &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#strokeEllipse

    Parameters
    ----------

    ellipse : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QStrokerOps::strokeEllipse(const QRectF &ellipse, void *data,
    #      const QTransform &matrix)
    data = self._memoryOf(data, None, True)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps13strokeEllipseERK6QRectFPvRK10QTransform',
        self._valueOf(ellipse), data[0], self._valueOf(matrix),
    )

  @overload(float, float)
  def emitMoveTo(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QStrokerOps::emitMoveTo(qfixed x, qfixed y)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#emitMoveTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QStrokerOps::emitMoveTo(qfixed x, qfixed y)
    self.uglySide.call('ritual_ZN11QStrokerOps10emitMoveToEdd', x, y)

  @overload(float, float)
  def emitLineTo(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QStrokerOps::emitLineTo(qfixed x, qfixed y)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#emitLineTo

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QStrokerOps::emitLineTo(qfixed x, qfixed y)
    self.uglySide.call('ritual_ZN11QStrokerOps10emitLineToEdd', x, y)

  @overload(float, float, float, float, float, float)
  def emitCubicTo(
      self,
      c1x: float,
      c1y: float,
      c2x: float,
      c2y: float,
      ex: float,
      ey: float,
  ) -> None:
    """
    Calls Qt's 'void QStrokerOps::emitCubicTo(qfixed c1x, qfixed c1y, qfixed
    c2x, qfixed c2y, qfixed ex, qfixed ey)'.

    Qt's own words: https://doc.qt.io/qt-6/qstrokerops.html#emitCubicTo

    Parameters
    ----------

    c1x : float
      Passed on as it is.

    c1y : float
      Passed on as it is.

    c2x : float
      Passed on as it is.

    c2y : float
      Passed on as it is.

    ex : float
      Passed on as it is.

    ey : float
      Passed on as it is.
    """
    #  void QStrokerOps::emitCubicTo(qfixed c1x, qfixed c1y, qfixed c2x,
    #      qfixed c2y, qfixed ex, qfixed ey)
    self.uglySide.call(
        'ritual_ZN11QStrokerOps11emitCubicToEdddddd',
        c1x, c1y, c2x, c2y, ex, ey,
    )

  @abstract
  def processCurrentSubpath(self) -> None:
    """
    Qt's 'void QStrokerOps::processCurrentSubpath()', an abstract method: a
    class built on QStrokerOps writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qstrokerops.html#processCurrentSubpath
    """
