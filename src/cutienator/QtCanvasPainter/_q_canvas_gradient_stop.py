"""
QCanvasGradientStop binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/qcanvasgradient.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QDebug = WAIT['QDebug']


class QCanvasGradientStop(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasGradientStop: a plain Python object standing
  in front of one C++ QCanvasGradientStop.

  C++ hands a QCanvasGradientStop around as a copy, so every C++
  QCanvasGradientStop behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanvasGradientStop that has a ritual and that
  Python can call so far, 3 names in all: '__eq__', '__ne__', '__rlshift__'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QCanvasGradientStop that Python can read are attributes, 2 in all:
  'position', 'color'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream &operator>>(QDataStream &a0, QCanvasGradientStop &a1)':
    an operator between other classes, written inside this one.
  - Qt's 'QCanvasGradientStop::~QCanvasGradientStop()': the destructor:
    Python removes its C++ QCanvasGradientStop by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCanvasGradientStop is created by 'QCanvasGradientStop(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasGradientStop back gives a copy the ritual made
    for Python, in a new cute QCanvasGradientStop.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasGradientStop'

  #  Qt's '~QCanvasGradientStop()'. Naming it makes this a value class:
  #  Python owns every C++ QCanvasGradientStop behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QCanvasGradientStopD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasGradientStop, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  position = Field()
  color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGradientStop::position'.
    """
    #  reads the data member qreal QCanvasGradientStop::position
    return self.uglySide.call('ritual_get_19QCanvasGradientStop8position')

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCanvasGradientStop::color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QCanvasGradientStop. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QCanvasGradientStop::color
    address = self.uglySide.call('ritual_get_19QCanvasGradientStop5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGradientStop::position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('position', value, int, float)
    #  writes the data member qreal QCanvasGradientStop::position
    self.uglySide.call('ritual_set_19QCanvasGradientStop8position', value)

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCanvasGradientStop::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QCanvasGradientStop::color
    self.uglySide.call(
        'ritual_set_19QCanvasGradientStop5color', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasGradientStop:
    """
    Gives a new QCanvasGradientStop made by Qt's copy constructor: a C++
    QCanvasGradientStop of its own, which Python owns, holding what this one
    holds.
    """
    return QCanvasGradientStop(self)

  def __deepcopy__(self, memo: dict) -> QCanvasGradientStop:
    """As '__copy__': C++ copies a QCanvasGradientStop whole."""
    return QCanvasGradientStop(self)

  @overload(THIS)
  def __eq__(self, rhs: QCanvasGradientStop) -> bool:
    """
    Calls Qt's 'bool operator==(const QCanvasGradientStop &lhs, const
    QCanvasGradientStop &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientstop.html#operator==

    Parameters
    ----------

    rhs : QCanvasGradientStop
      Passed on as a value: Qt reads the C++ QCanvasGradientStop, which stays
      Python's own.
    """
    #  bool operator==(const QCanvasGradientStop &lhs, const
    #      QCanvasGradientStop &rhs)
    return Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZeqRK19QCanvasGradientStopS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QCanvasGradientStop) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCanvasGradientStop &lhs, const
    QCanvasGradientStop &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientstop.html#operator!=

    Parameters
    ----------

    rhs : QCanvasGradientStop
      Passed on as a value: Qt reads the C++ QCanvasGradientStop, which stays
      Python's own.
    """
    #  bool operator!=(const QCanvasGradientStop &lhs, const
    #      QCanvasGradientStop &rhs)
    return Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZneRK19QCanvasGradientStopS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, dbg: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug dbg, const QCanvasGradientStop
    &stop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientstop.html#operator<<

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
    #  QDebug operator<<(QDebug dbg, const QCanvasGradientStop &stop)
    address = Rituals.callFrom(
        'QtCanvasPainter', 'ritual_Zls6QDebugRK19QCanvasGradientStop',
        CuteMixin._valueOf(dbg), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const
    QCanvasGradientStop &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientstop.html#operator<<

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
    #  QDataStream &operator<<(QDataStream &a0, const QCanvasGradientStop
    #      &a1)
    address = Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZlsR11QDataStreamRK19QCanvasGradientStop',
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
    Notes what was given, for Qt's
    'QCanvasGradientStop::QCanvasGradientStop()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientstop.html#QCanvasGradientStop
    """
    #  QCanvasGradientStop::QCanvasGradientStop()
    self._noteCreation(QCanvasGradientStop, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN19QCanvasGradientStopC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCanvasGradientStop) -> None:
    """
    Calls Qt's 'QCanvasGradientStop::QCanvasGradientStop(const
    QCanvasGradientStop &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientstop.html#QCanvasGradientStop

    Parameters
    ----------

    other : QCanvasGradientStop
      Passed on as a value: Qt reads the C++ QCanvasGradientStop, which stays
      Python's own.
    """
    #  QCanvasGradientStop::QCanvasGradientStop(const QCanvasGradientStop
    #      &other)
    self._noteCreation(QCanvasGradientStop, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN19QCanvasGradientStopC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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


#  Qt's 'QList<QCanvasGradientStop>': the list of QCanvasGradientStop, which
#  'QList[QCanvasGradientStop]' gives. It is made here, so that there is one
#  as soon as there can be a QCanvasGradientStop. Qt has a name of its own
#  for it.
QCanvasGradientStops = QList.createSpecialization(
    QCanvasGradientStop, 'value',
    name='QCanvasGradientStops',
    make='ritual_list_make_QCanvasGradientStop',
    add='ritual_list_add_QCanvasGradientStop',
    size='ritual_list_size_QCanvasGradientStop',
    at='ritual_list_at_QCanvasGradientStop',
    drop='ritual_list_drop_QCanvasGradientStop',
)
