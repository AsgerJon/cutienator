"""
MouseEventResponse binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtChartsQml/6.12.0/QtChartsQml/private/declarativeabstractrendernode_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means MouseEventResponse to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
  from typing import Optional

  from ..QtCore import QPoint
  from ..QtCharts import QXYSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QXYSeries = WAIT['QtCharts:QXYSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MouseEventResponse(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's MouseEventResponse: a plain Python object standing in
  front of one C++ MouseEventResponse.

  C++ hands a MouseEventResponse around as a copy, so every C++
  MouseEventResponse behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's MouseEventResponse yet. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's MouseEventResponse that
  Python can read are attributes, 3 in all: 'type', 'point', 'series'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'MouseEventResponse::~MouseEventResponse()': the destructor: Python
    removes its C++ MouseEventResponse by it, and has no other use for it.

  What to expect
  --------------

  - The C++ MouseEventResponse is created at the first use, not by
    'MouseEventResponse(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a MouseEventResponse back gives a copy the ritual made
    for Python, in a new cute MouseEventResponse.
  """

  #  The enums Qt writes inside MouseEventResponse, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class MouseEventType(CuteNum):
    """
    The enum 'MouseEventResponse::MouseEventType' of Qt, with the 7 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    Pressed = Kee[int](1)
    Released = Kee[int](2)
    Clicked = Kee[int](3)
    DoubleClicked = Kee[int](4)
    HoverEnter = Kee[int](5)
    HoverLeave = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'MouseEventResponse'

  #  Qt's '~MouseEventResponse()'. Naming it makes this a value class: Python
  #  owns every C++ MouseEventResponse behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18MouseEventResponseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's MouseEventResponse, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  type = Field()
  point = Field()
  series = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> MouseEventType:
    """
    Reads Qt's data member 'MouseEventResponse::MouseEventType
    MouseEventResponse::type'.
    """
    #  reads the data member MouseEventType MouseEventResponse::type
    return MouseEventResponse.MouseEventType(self.uglySide.call(
        'ritual_get_18MouseEventResponse4type',
    ))

  @point.GET
  def _getPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint MouseEventResponse::point' in place: what
    it gives stands for the member itself, and a change made through it
    changes this MouseEventResponse. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint MouseEventResponse::point
    address = self.uglySide.call('ritual_get_18MouseEventResponse5point')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @series.GET
  def _getSeries(self) -> Optional[QXYSeries]:
    """
    Reads Qt's data member 'const QXYSeries * MouseEventResponse::series'.
    """
    #  reads the data member const QXYSeries * MouseEventResponse::series
    address = self.uglySide.call('ritual_get_18MouseEventResponse6series')
    from ..QtCharts import QXYSeries
    return QXYSeries._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: MouseEventType) -> None:
    """
    Writes Qt's data member 'MouseEventResponse::MouseEventType
    MouseEventResponse::type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, MouseEventResponse.MouseEventType):
      raise TypeException('type', value, MouseEventResponse.MouseEventType)
    #  writes the data member MouseEventType MouseEventResponse::type
    self.uglySide.call('ritual_set_18MouseEventResponse4type', value.value)

  @point.SET
  def _setPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint MouseEventResponse::point'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('point', value, QPoint)
    #  writes the data member QPoint MouseEventResponse::point
    self.uglySide.call(
        'ritual_set_18MouseEventResponse5point', self._valueOf(value),
    )

  @series.SET
  def _setSeries(self, value: QXYSeries) -> None:
    """
    Writes Qt's data member 'const QXYSeries * MouseEventResponse::series'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCharts import QXYSeries
    if not isinstance(value, (QXYSeries, NoneType)):
      raise TypeException('series', value, QXYSeries, NoneType)
    #  writes the data member const QXYSeries * MouseEventResponse::series
    self.uglySide.call(
        'ritual_set_18MouseEventResponse6series', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MouseEventResponse:
    """
    Gives a new MouseEventResponse made by Qt's copy constructor: a C++
    MouseEventResponse of its own, which Python owns, holding what this one
    holds.
    """
    return MouseEventResponse(self)

  def __deepcopy__(self, memo: dict) -> MouseEventResponse:
    """As '__copy__': C++ copies a MouseEventResponse whole."""
    return MouseEventResponse(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'MouseEventResponse::MouseEventResponse()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/mouseeventresponse.html#MouseEventResponse
    """
    #  MouseEventResponse::MouseEventResponse()
    self._noteCreation(MouseEventResponse, lambda: Rituals.callFrom(
        'QtChartsQml', 'ritual_ZN18MouseEventResponseC1Ev',
    ))

  @overload(MouseEventType, QPoint, QXYSeries)
  @overload(MouseEventType, QPoint, NoneType)
  def __init__(
      self,
      t: MouseEventType,
      p: QPoint,
      s: Optional[QXYSeries],
  ) -> None:
    """
    Notes what was given, for Qt's
    'MouseEventResponse::MouseEventResponse(MouseEventType t, const QPoint
    &p, const QXYSeries *s)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/mouseeventresponse.html#MouseEventResponse

    Parameters
    ----------

    t : MouseEventType
      Passed on as its number.

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    s : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  MouseEventResponse::MouseEventResponse(MouseEventType t, const QPoint
    #      &p, const QXYSeries *s)
    self._noteCreation(MouseEventResponse, lambda: Rituals.callFrom(
        'QtChartsQml',
        'ritual_ZN18MouseEventResponseC1ENS_14MouseEventTypeERK6QPointPK9QX'
        'YSeries',
        t.value, self._valueOf(p), self._addressOf(s),
    ))

  @overload(THIS)
  def __init__(self, other: MouseEventResponse) -> None:
    """
    Notes what was given, for Qt's
    'MouseEventResponse::MouseEventResponse(const MouseEventResponse
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/mouseeventresponse.html#MouseEventResponse

    Parameters
    ----------

    other : MouseEventResponse
      Passed on as a value: Qt reads the C++ MouseEventResponse, which stays
      Python's own.
    """
    #  MouseEventResponse::MouseEventResponse(const MouseEventResponse
    #      &other)
    self._noteCreation(MouseEventResponse, lambda: Rituals.callFrom(
        'QtChartsQml', 'ritual_ZN18MouseEventResponseC1ERKS_',
        self._valueOf(other),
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


#  Qt's 'QList<MouseEventResponse>': the list of MouseEventResponse, which
#  'QList[MouseEventResponse]' gives. It is made here, so that there is one
#  as soon as there can be a MouseEventResponse.
QList.createSpecialization(
    MouseEventResponse, 'value',
    make='ritual_list_make_MouseEventResponse',
    add='ritual_list_add_MouseEventResponse',
    size='ritual_list_size_MouseEventResponse',
    at='ritual_list_at_MouseEventResponse',
    drop='ritual_list_drop_MouseEventResponse',
)
