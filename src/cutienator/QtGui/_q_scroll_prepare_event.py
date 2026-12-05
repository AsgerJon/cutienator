"""
QScrollPrepareEvent binding of the Qt C++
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

  from ..QtCore import QPointF, QRectF, QSizeF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']


class QScrollPrepareEvent(QEvent):
  """
  The cute side of Qt's QScrollPrepareEvent: a plain Python object standing
  in front of one C++ QScrollPrepareEvent.

  It is built on the cute 'QEvent', as Qt's QScrollPrepareEvent is built on
  Qt's QEvent, and has everything that class has.

  C++ hands a QScrollPrepareEvent around as a copy, so every C++
  QScrollPrepareEvent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScrollPrepareEvent that has a ritual and that
  Python can call so far, 8 names in all: 'clone', 'startPos',
  'viewportSize', 'contentPosRange', 'contentPos', 'setViewportSize',
  'setContentPosRange', 'setContentPos'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QScrollPrepareEvent that
  Python can read are attributes, 4 in all: 'm_contentPosRange',
  'm_viewportSize', 'm_startPos', 'm_contentPos'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScrollPrepareEvent &QScrollPrepareEvent::operator=(const
    QScrollPrepareEvent &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QScrollPrepareEvent::~QScrollPrepareEvent()': the destructor:
    Python removes its C++ QScrollPrepareEvent by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QScrollPrepareEvent is created at the first use, not by
    'QScrollPrepareEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScrollPrepareEvent back gives a copy the ritual made
    for Python, in a new cute QScrollPrepareEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScrollPrepareEvent'

  #  A C++ QScrollPrepareEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScrollPrepareEvent'

  #  Qt's '~QScrollPrepareEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QScrollPrepareEvent behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QScrollPrepareEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScrollPrepareEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_contentPosRange = Field()
  m_viewportSize = Field()
  m_startPos = Field()
  m_contentPos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contentPosRange.GET
  def _getM_contentPosRange(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QScrollPrepareEvent::m_contentPosRange' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollPrepareEvent. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QScrollPrepareEvent::m_contentPosRange
    address = self.uglySide.call(
        'ritual_get_19QScrollPrepareEvent17m_contentPosRange',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_viewportSize.GET
  def _getM_viewportSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QScrollPrepareEvent::m_viewportSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollPrepareEvent. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QScrollPrepareEvent::m_viewportSize
    address = self.uglySide.call(
        'ritual_get_19QScrollPrepareEvent14m_viewportSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_startPos.GET
  def _getM_startPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollPrepareEvent::m_startPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollPrepareEvent. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QScrollPrepareEvent::m_startPos
    address = self.uglySide.call(
        'ritual_get_19QScrollPrepareEvent10m_startPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_contentPos.GET
  def _getM_contentPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollPrepareEvent::m_contentPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollPrepareEvent. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QScrollPrepareEvent::m_contentPos
    address = self.uglySide.call(
        'ritual_get_19QScrollPrepareEvent12m_contentPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  def clone(self) -> Optional[QScrollPrepareEvent]:
    """
    Calls Qt's 'QScrollPrepareEvent *QScrollPrepareEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollprepareevent.html#clone

    Returns
    -------

    Optional[QScrollPrepareEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScrollPrepareEvent *QScrollPrepareEvent::clone() const
    ritual = 'ritual_ZNK19QScrollPrepareEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QScrollPrepareEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QScrollPrepareEvent._cuteAt(address)

  def startPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QScrollPrepareEvent::startPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollprepareevent.html#startPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QScrollPrepareEvent::startPos() const
    address = self.uglySide.call(
        'ritual_ZNK19QScrollPrepareEvent8startPosEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def viewportSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QScrollPrepareEvent::viewportSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#viewportSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QScrollPrepareEvent::viewportSize() const
    address = self.uglySide.call(
        'ritual_ZNK19QScrollPrepareEvent12viewportSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def contentPosRange(self) -> QRectF:
    """
    Calls Qt's 'QRectF QScrollPrepareEvent::contentPosRange() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#contentPosRange

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QScrollPrepareEvent::contentPosRange() const
    address = self.uglySide.call(
        'ritual_ZNK19QScrollPrepareEvent15contentPosRangeEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def contentPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QScrollPrepareEvent::contentPos() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#contentPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QScrollPrepareEvent::contentPos() const
    address = self.uglySide.call(
        'ritual_ZNK19QScrollPrepareEvent10contentPosEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contentPosRange.SET
  def _setM_contentPosRange(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QScrollPrepareEvent::m_contentPosRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_contentPosRange', value, QRectF)
    #  writes the data member QRectF QScrollPrepareEvent::m_contentPosRange
    self.uglySide.call(
        'ritual_set_19QScrollPrepareEvent17m_contentPosRange',
        self._valueOf(value),
    )

  @m_viewportSize.SET
  def _setM_viewportSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QScrollPrepareEvent::m_viewportSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_viewportSize', value, QSizeF)
    #  writes the data member QSizeF QScrollPrepareEvent::m_viewportSize
    self.uglySide.call(
        'ritual_set_19QScrollPrepareEvent14m_viewportSize',
        self._valueOf(value),
    )

  @m_startPos.SET
  def _setM_startPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollPrepareEvent::m_startPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_startPos', value, QPointF)
    #  writes the data member QPointF QScrollPrepareEvent::m_startPos
    self.uglySide.call(
        'ritual_set_19QScrollPrepareEvent10m_startPos',
        self._valueOf(value, 'QPointF'),
    )

  @m_contentPos.SET
  def _setM_contentPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollPrepareEvent::m_contentPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_contentPos', value, QPointF)
    #  writes the data member QPointF QScrollPrepareEvent::m_contentPos
    self.uglySide.call(
        'ritual_set_19QScrollPrepareEvent12m_contentPos',
        self._valueOf(value, 'QPointF'),
    )

  @overload(QSizeF)
  def setViewportSize(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QScrollPrepareEvent::setViewportSize(const QSizeF
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#setViewportSize

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QScrollPrepareEvent::setViewportSize(const QSizeF &size)
    self.uglySide.call(
        'ritual_ZN19QScrollPrepareEvent15setViewportSizeERK6QSizeF',
        self._valueOf(size),
    )

  @overload(QRectF)
  def setContentPosRange(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QScrollPrepareEvent::setContentPosRange(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#setContentPosRange

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QScrollPrepareEvent::setContentPosRange(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN19QScrollPrepareEvent18setContentPosRangeERK6QRectF',
        self._valueOf(rect),
    )

  @overload(QPointF)
  def setContentPos(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QScrollPrepareEvent::setContentPos(const QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#setContentPos

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QScrollPrepareEvent::setContentPos(const QPointF &pos)
    self.uglySide.call(
        'ritual_ZN19QScrollPrepareEvent13setContentPosERK7QPointF',
        self._valueOf(pos, 'QPointF'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScrollPrepareEvent:
    """
    Gives a new QScrollPrepareEvent made by Qt's copy constructor: a C++
    QScrollPrepareEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QScrollPrepareEvent(self)

  def __deepcopy__(self, memo: dict) -> QScrollPrepareEvent:
    """As '__copy__': C++ copies a QScrollPrepareEvent whole."""
    return QScrollPrepareEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, startPos: QScrollPrepareEvent) -> None:
    """
    Notes what was given, for Qt's
    'QScrollPrepareEvent::QScrollPrepareEvent(const QScrollPrepareEvent
    &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#QScrollPrepareEvent

    Parameters
    ----------

    startPos : QScrollPrepareEvent
      Passed on as a value: Qt reads the C++ QScrollPrepareEvent, which stays
      Python's own.
    """
    #  QScrollPrepareEvent::QScrollPrepareEvent(const QScrollPrepareEvent
    #      &a0)
    self._noteCreation(QScrollPrepareEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QScrollPrepareEventC1ERKS_',
        self._valueOf(startPos),
    ))

  @overload(QPointF)
  def __init__(self, startPos: QPointF) -> None:
    """
    Notes what was given, for Qt's
    'QScrollPrepareEvent::QScrollPrepareEvent(const QPointF &startPos)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollprepareevent.html#QScrollPrepareEvent

    Parameters
    ----------

    startPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QScrollPrepareEvent::QScrollPrepareEvent(const QPointF &startPos)
    self._noteCreation(QScrollPrepareEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QScrollPrepareEventC1ERK7QPointF',
        self._valueOf(startPos, 'QPointF'),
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
