"""
QHelpEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']


class QHelpEvent(QEvent):
  """
  The cute side of Qt's QHelpEvent: a plain Python object standing in front
  of one C++ QHelpEvent.

  It is built on the cute 'QEvent', as Qt's QHelpEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QHelpEvent around as a copy, so every C++ QHelpEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHelpEvent that has a ritual and that Python can
  call so far, 7 names in all: 'clone', 'x', 'y', 'globalX', 'globalY',
  'pos', 'globalPos'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QHelpEvent that Python can read are attributes, 2
  in all: 'm_pos', 'm_globalPos'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHelpEvent &QHelpEvent::operator=(const QHelpEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QHelpEvent::~QHelpEvent()': the destructor: Python removes its C++
    QHelpEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QHelpEvent is created at the first use, not by 'QHelpEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHelpEvent back gives a copy the ritual made for
    Python, in a new cute QHelpEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHelpEvent'

  #  A C++ QHelpEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHelpEvent'

  #  Qt's '~QHelpEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QHelpEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QHelpEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHelpEvent, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_pos = Field()
  m_globalPos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.GET
  def _getM_pos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QHelpEvent::m_pos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHelpEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QHelpEvent::m_pos
    address = self.uglySide.call('ritual_get_10QHelpEvent5m_pos')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_globalPos.GET
  def _getM_globalPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QHelpEvent::m_globalPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QHelpEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QHelpEvent::m_globalPos
    address = self.uglySide.call('ritual_get_10QHelpEvent11m_globalPos')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  def clone(self) -> Optional[QHelpEvent]:
    """
    Calls Qt's 'QHelpEvent *QHelpEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#clone

    Returns
    -------

    Optional[QHelpEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHelpEvent *QHelpEvent::clone() const
    ritual = 'ritual_ZNK10QHelpEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QHelpEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QHelpEvent._cuteAt(address)

  def x(self) -> int:
    """
    Calls Qt's 'int QHelpEvent::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#x
    """
    #  int QHelpEvent::x() const
    return self.uglySide.call('ritual_ZNK10QHelpEvent1xEv')

  def y(self) -> int:
    """
    Calls Qt's 'int QHelpEvent::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#y
    """
    #  int QHelpEvent::y() const
    return self.uglySide.call('ritual_ZNK10QHelpEvent1yEv')

  def globalX(self) -> int:
    """
    Calls Qt's 'int QHelpEvent::globalX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#globalX
    """
    #  int QHelpEvent::globalX() const
    return self.uglySide.call('ritual_ZNK10QHelpEvent7globalXEv')

  def globalY(self) -> int:
    """
    Calls Qt's 'int QHelpEvent::globalY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#globalY
    """
    #  int QHelpEvent::globalY() const
    return self.uglySide.call('ritual_ZNK10QHelpEvent7globalYEv')

  def pos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint &QHelpEvent::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#pos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint &QHelpEvent::pos() const
    address = self.uglySide.call('ritual_ZNK10QHelpEvent3posEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def globalPos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint &QHelpEvent::globalPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#globalPos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint &QHelpEvent::globalPos() const
    address = self.uglySide.call('ritual_ZNK10QHelpEvent9globalPosEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.SET
  def _setM_pos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QHelpEvent::m_pos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_pos', value, QPoint)
    #  writes the data member QPoint QHelpEvent::m_pos
    self.uglySide.call('ritual_set_10QHelpEvent5m_pos', self._valueOf(value))

  @m_globalPos.SET
  def _setM_globalPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QHelpEvent::m_globalPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_globalPos', value, QPoint)
    #  writes the data member QPoint QHelpEvent::m_globalPos
    self.uglySide.call(
        'ritual_set_10QHelpEvent11m_globalPos', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHelpEvent:
    """
    Gives a new QHelpEvent made by Qt's copy constructor: a C++ QHelpEvent of
    its own, which Python owns, holding what this one holds.
    """
    return QHelpEvent(self)

  def __deepcopy__(self, memo: dict) -> QHelpEvent:
    """As '__copy__': C++ copies a QHelpEvent whole."""
    return QHelpEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QHelpEvent) -> None:
    """
    Notes what was given, for Qt's 'QHelpEvent::QHelpEvent(const QHelpEvent
    &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#QHelpEvent

    Parameters
    ----------

    a0 : QHelpEvent
      Passed on as a value: Qt reads the C++ QHelpEvent, which stays Python's
      own.
    """
    #  QHelpEvent::QHelpEvent(const QHelpEvent &a0)
    self._noteCreation(QHelpEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QHelpEventC1ERKS_', self._valueOf(a0),
    ))

  @overload(QEvent.Type, QPoint, QPoint)
  def __init__(
      self,
      type: QEvent.Type,
      pos: QPoint,
      globalPos: QPoint,
  ) -> None:
    """
    Notes what was given, for Qt's 'QHelpEvent::QHelpEvent(Type type, const
    QPoint &pos, const QPoint &globalPos)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhelpevent.html#QHelpEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    globalPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  QHelpEvent::QHelpEvent(Type type, const QPoint &pos, const QPoint
    #      &globalPos)
    self._noteCreation(QHelpEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QHelpEventC1EN6QEvent4TypeERK6QPointS4_',
        type.value, self._valueOf(pos), self._valueOf(globalPos),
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
