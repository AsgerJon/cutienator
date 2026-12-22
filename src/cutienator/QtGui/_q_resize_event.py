"""
QResizeEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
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

  from ..QtCore import QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']


class QResizeEvent(QEvent):
  """
  The cute side of Qt's QResizeEvent: a plain Python object standing in front
  of one C++ QResizeEvent.

  It is built on the cute 'QEvent', as Qt's QResizeEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QResizeEvent around as a copy, so every C++ QResizeEvent behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QResizeEvent that has a ritual and that Python can
  call so far, 3 names in all: 'clone', 'size', 'oldSize'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QResizeEvent that Python can read are attributes, 2 in all: 'm_size',
  'm_oldSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QResizeEvent &QResizeEvent::operator=(const QResizeEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QResizeEvent::~QResizeEvent()': the destructor: Python removes its
    C++ QResizeEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QResizeEvent is created by 'QResizeEvent(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QResizeEvent back gives a copy the ritual made for
    Python, in a new cute QResizeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QResizeEvent'

  #  A C++ QResizeEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QResizeEvent'

  #  Qt's '~QResizeEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QResizeEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QResizeEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QResizeEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_size = Field()
  m_oldSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QResizeEvent::m_size' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QResizeEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QResizeEvent::m_size
    address = self.uglySide.call('ritual_get_12QResizeEvent6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_oldSize.GET
  def _getM_oldSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QResizeEvent::m_oldSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QResizeEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QResizeEvent::m_oldSize
    address = self.uglySide.call('ritual_get_12QResizeEvent9m_oldSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  def clone(self) -> Optional[QResizeEvent]:
    """
    Calls Qt's 'QResizeEvent *QResizeEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresizeevent.html#clone

    Returns
    -------

    Optional[QResizeEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QResizeEvent *QResizeEvent::clone() const
    ritual = 'ritual_ZNK12QResizeEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QResizeEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QResizeEvent._cuteOwning(address)

  def size(self) -> QSize:
    """
    Calls Qt's 'const QSize &QResizeEvent::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresizeevent.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  const QSize &QResizeEvent::size() const
    address = self.uglySide.call('ritual_ZNK12QResizeEvent4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def oldSize(self) -> QSize:
    """
    Calls Qt's 'const QSize &QResizeEvent::oldSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresizeevent.html#oldSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  const QSize &QResizeEvent::oldSize() const
    address = self.uglySide.call('ritual_ZNK12QResizeEvent7oldSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QResizeEvent::m_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QResizeEvent::m_size
    self.uglySide.call(
        'ritual_set_12QResizeEvent6m_size', self._valueOf(value),
    )

  @m_oldSize.SET
  def _setM_oldSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QResizeEvent::m_oldSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_oldSize', value, QSize)
    #  writes the data member QSize QResizeEvent::m_oldSize
    self.uglySide.call(
        'ritual_set_12QResizeEvent9m_oldSize', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QResizeEvent:
    """
    Gives a new QResizeEvent made by Qt's copy constructor: a C++
    QResizeEvent of its own, which Python owns, holding what this one holds.
    """
    return QResizeEvent(self)

  def __deepcopy__(self, memo: dict) -> QResizeEvent:
    """As '__copy__': C++ copies a QResizeEvent whole."""
    return QResizeEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QResizeEvent) -> None:
    """
    Calls Qt's 'QResizeEvent::QResizeEvent(const QResizeEvent &a0)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qresizeevent.html#QResizeEvent

    Parameters
    ----------

    a0 : QResizeEvent
      Passed on as a value: Qt reads the C++ QResizeEvent, which stays
      Python's own.
    """
    #  QResizeEvent::QResizeEvent(const QResizeEvent &a0)
    self._noteCreation(QResizeEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QResizeEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QSize, QSize)
  def __init__(self, size: QSize, oldSize: QSize) -> None:
    """
    Calls Qt's 'QResizeEvent::QResizeEvent(const QSize &size, const QSize
    &oldSize)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qresizeevent.html#QResizeEvent

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    oldSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  QResizeEvent::QResizeEvent(const QSize &size, const QSize &oldSize)
    self._noteCreation(QResizeEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QResizeEventC1ERK5QSizeS2_',
        self._valueOf(size), self._valueOf(oldSize),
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
