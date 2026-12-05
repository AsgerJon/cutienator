"""
QUpdateLaterEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUpdateLaterEvent to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
  from ..QtGui import QRegion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRegion = WAIT['QRegion']


class QUpdateLaterEvent(QEvent):
  """
  The cute side of Qt's QUpdateLaterEvent: a plain Python object standing in
  front of one C++ QUpdateLaterEvent.

  It is built on the cute 'QEvent', as Qt's QUpdateLaterEvent is built on
  Qt's QEvent, and has everything that class has.

  C++ hands a QUpdateLaterEvent around as a copy, so every C++
  QUpdateLaterEvent behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUpdateLaterEvent that has a ritual and that Python
  can call so far, 1 name in all: 'region'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QUpdateLaterEvent that
  Python can read are attributes, 1 in all: 'm_region'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUpdateLaterEvent::~QUpdateLaterEvent()': the destructor: Python
    removes its C++ QUpdateLaterEvent by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QUpdateLaterEvent is created at the first use, not by
    'QUpdateLaterEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUpdateLaterEvent back gives a copy the ritual made
    for Python, in a new cute QUpdateLaterEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUpdateLaterEvent'

  #  A C++ QUpdateLaterEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QUpdateLaterEvent'

  #  Qt's '~QUpdateLaterEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QUpdateLaterEvent behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QUpdateLaterEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUpdateLaterEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_region = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_region.GET
  def _getM_region(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QUpdateLaterEvent::m_region' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QUpdateLaterEvent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRegion QUpdateLaterEvent::m_region
    address = self.uglySide.call('ritual_get_17QUpdateLaterEvent8m_region')
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  def region(self) -> QRegion:
    """
    Calls Qt's 'const QRegion &QUpdateLaterEvent::region() const'.

    Qt's own words: https://doc.qt.io/qt-6/qupdatelaterevent.html#region

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  const QRegion &QUpdateLaterEvent::region() const
    address = self.uglySide.call('ritual_ZNK17QUpdateLaterEvent6regionEv')
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_region.SET
  def _setM_region(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QUpdateLaterEvent::m_region'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_region', value, QRegion)
    #  writes the data member QRegion QUpdateLaterEvent::m_region
    self.uglySide.call(
        'ritual_set_17QUpdateLaterEvent8m_region', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUpdateLaterEvent:
    """
    Gives a new QUpdateLaterEvent made by Qt's copy constructor: a C++
    QUpdateLaterEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QUpdateLaterEvent(self)

  def __deepcopy__(self, memo: dict) -> QUpdateLaterEvent:
    """As '__copy__': C++ copies a QUpdateLaterEvent whole."""
    return QUpdateLaterEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRegion)
  def __init__(self, paintRegion: QRegion) -> None:
    """
    Notes what was given, for Qt's
    'QUpdateLaterEvent::QUpdateLaterEvent(const QRegion &paintRegion)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qupdatelaterevent.html#QUpdateLaterEvent

    Parameters
    ----------

    paintRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QUpdateLaterEvent::QUpdateLaterEvent(const QRegion &paintRegion)
    self._noteCreation(QUpdateLaterEvent, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QUpdateLaterEventC1ERK7QRegion',
        self._valueOf(paintRegion),
    ))

  @overload(THIS)
  def __init__(self, other: QUpdateLaterEvent) -> None:
    """
    Notes what was given, for Qt's
    'QUpdateLaterEvent::QUpdateLaterEvent(const QUpdateLaterEvent &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qupdatelaterevent.html#QUpdateLaterEvent

    Parameters
    ----------

    other : QUpdateLaterEvent
      Passed on as a value: Qt reads the C++ QUpdateLaterEvent, which stays
      Python's own.
    """
    #  QUpdateLaterEvent::QUpdateLaterEvent(const QUpdateLaterEvent &other)
    self._noteCreation(QUpdateLaterEvent, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QUpdateLaterEventC1ERKS_',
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
