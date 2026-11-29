"""
QExposeEvent binding of the Qt C++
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

  from . import QRegion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRegion = WAIT['QRegion']


class QExposeEvent(QEvent):
  """
  The cute side of Qt's QExposeEvent: a plain Python object standing in front
  of one C++ QExposeEvent.

  It is built on the cute 'QEvent', as Qt's QExposeEvent is built on Qt's
  QEvent, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QExposeEvent that has a ritual and that Python can
  call so far, 2 names in all: 'clone', 'region'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QExposeEvent that
  Python can read are attributes, 1 in all: 'm_region'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QExposeEvent &QExposeEvent::operator=(const QExposeEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QExposeEvent::~QExposeEvent()': the destructor: Python never
    removes a C++ QExposeEvent.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QExposeEvent is created at the first use, not by
    'QExposeEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QExposeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QExposeEvent'

  #  A C++ QExposeEvent Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QExposeEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QExposeEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_region = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_region.GET
  def _getM_region(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QExposeEvent::m_region' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QExposeEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion QExposeEvent::m_region
    address = self.uglySide.call('ritual_get_12QExposeEvent8m_region')
    from . import QRegion
    return QRegion._cuteInside(address, self)

  def clone(self) -> Optional[QExposeEvent]:
    """
    Calls Qt's 'QExposeEvent *QExposeEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qexposeevent.html#clone

    Returns
    -------

    Optional[QExposeEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QExposeEvent *QExposeEvent::clone() const
    ritual = 'ritual_ZNK12QExposeEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QExposeEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QExposeEvent._cuteAt(address)

  def region(self) -> QRegion:
    """
    Calls Qt's 'const QRegion &QExposeEvent::region() const'.

    Qt's own words: https://doc.qt.io/qt-6/qexposeevent.html#region

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  const QRegion &QExposeEvent::region() const
    address = self.uglySide.call('ritual_ZNK12QExposeEvent6regionEv')
    from . import QRegion
    return QRegion._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_region.SET
  def _setM_region(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QExposeEvent::m_region'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_region', value, QRegion)
    #  writes the data member QRegion QExposeEvent::m_region
    self.uglySide.call(
        'ritual_set_12QExposeEvent8m_region', self._valueOf(value),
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

  @overload(THIS)
  def __init__(self, exposeRegion: QExposeEvent) -> None:
    """
    Notes what was given, for Qt's 'QExposeEvent::QExposeEvent(const
    QExposeEvent &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qexposeevent.html#QExposeEvent

    Parameters
    ----------

    exposeRegion : QExposeEvent
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QExposeEvent::QExposeEvent(const QExposeEvent &a0)
    self._noteCreation(QExposeEvent, lambda: Rituals.call(
        'ritual_ZN12QExposeEventC1ERKS_', self._addressOf(exposeRegion),
    ))

  @overload(QRegion)
  def __init__(self, m_region: QRegion) -> None:
    """
    Notes what was given, for Qt's 'QExposeEvent::QExposeEvent(const QRegion
    &m_region)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qexposeevent.html#QExposeEvent

    Parameters
    ----------

    m_region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QExposeEvent::QExposeEvent(const QRegion &m_region)
    self._noteCreation(QExposeEvent, lambda: Rituals.call(
        'ritual_ZN12QExposeEventC1ERK7QRegion', self._valueOf(m_region),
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
