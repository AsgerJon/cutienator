"""
QSignalSpyCallbackSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSignalSpyCallbackSet to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSignalSpyCallbackSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSignalSpyCallbackSet: a plain Python object standing
  in front of one C++ QSignalSpyCallbackSet.

  C++ hands a QSignalSpyCallbackSet around as a copy, so every C++
  QSignalSpyCallbackSet behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSignalSpyCallbackSet yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSignalSpyCallbackSet
  that Python can read are attributes, 4 in all: 'signal_begin_callback',
  'slot_begin_callback', 'signal_end_callback', 'slot_end_callback'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSignalSpyCallbackSet::~QSignalSpyCallbackSet()': the destructor:
    Python removes its C++ QSignalSpyCallbackSet by it, and has no other use
    for it.
  - Qt's 'writes the data member BeginCallback
    QSignalSpyCallbackSet::signal_begin_callback': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member BeginCallback
    QSignalSpyCallbackSet::slot_begin_callback': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member EndCallback
    QSignalSpyCallbackSet::signal_end_callback': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member EndCallback
    QSignalSpyCallbackSet::slot_end_callback': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSignalSpyCallbackSet is created at the first use, not by
    'QSignalSpyCallbackSet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSignalSpyCallbackSet back gives a copy the ritual
    made for Python, in a new cute QSignalSpyCallbackSet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSignalSpyCallbackSet'

  #  Qt's '~QSignalSpyCallbackSet()'. Naming it makes this a value class:
  #  Python owns every C++ QSignalSpyCallbackSet behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSignalSpyCallbackSetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSignalSpyCallbackSet, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  signal_begin_callback = Field()
  slot_begin_callback = Field()
  signal_end_callback = Field()
  slot_end_callback = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @signal_begin_callback.GET
  def _getSignal_begin_callback(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSignalSpyCallbackSet::BeginCallback
    QSignalSpyCallbackSet::signal_begin_callback'.
    """
    #  reads the data member BeginCallback
    #      QSignalSpyCallbackSet::signal_begin_callback
    return self.uglySide.call(
        'ritual_get_21QSignalSpyCallbackSet21signal_begin_callback',
    )

  @slot_begin_callback.GET
  def _getSlot_begin_callback(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSignalSpyCallbackSet::BeginCallback
    QSignalSpyCallbackSet::slot_begin_callback'.
    """
    #  reads the data member BeginCallback
    #      QSignalSpyCallbackSet::slot_begin_callback
    return self.uglySide.call(
        'ritual_get_21QSignalSpyCallbackSet19slot_begin_callback',
    )

  @signal_end_callback.GET
  def _getSignal_end_callback(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSignalSpyCallbackSet::EndCallback
    QSignalSpyCallbackSet::signal_end_callback'.
    """
    #  reads the data member EndCallback
    #      QSignalSpyCallbackSet::signal_end_callback
    return self.uglySide.call(
        'ritual_get_21QSignalSpyCallbackSet19signal_end_callback',
    )

  @slot_end_callback.GET
  def _getSlot_end_callback(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSignalSpyCallbackSet::EndCallback
    QSignalSpyCallbackSet::slot_end_callback'.
    """
    #  reads the data member EndCallback
    #      QSignalSpyCallbackSet::slot_end_callback
    return self.uglySide.call(
        'ritual_get_21QSignalSpyCallbackSet17slot_end_callback',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSignalSpyCallbackSet:
    """
    Gives a new QSignalSpyCallbackSet made by Qt's copy constructor: a C++
    QSignalSpyCallbackSet of its own, which Python owns, holding what this
    one holds.
    """
    return QSignalSpyCallbackSet(self)

  def __deepcopy__(self, memo: dict) -> QSignalSpyCallbackSet:
    """As '__copy__': C++ copies a QSignalSpyCallbackSet whole."""
    return QSignalSpyCallbackSet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSignalSpyCallbackSet::QSignalSpyCallbackSet()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsignalspycallbackset.html#QSignalSpyCallbackSet
    """
    #  QSignalSpyCallbackSet::QSignalSpyCallbackSet()
    self._noteCreation(QSignalSpyCallbackSet, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QSignalSpyCallbackSetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSignalSpyCallbackSet) -> None:
    """
    Notes what was given, for Qt's
    'QSignalSpyCallbackSet::QSignalSpyCallbackSet(const QSignalSpyCallbackSet
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsignalspycallbackset.html#QSignalSpyCallbackSet

    Parameters
    ----------

    other : QSignalSpyCallbackSet
      Passed on as a value: Qt reads the C++ QSignalSpyCallbackSet, which
      stays Python's own.
    """
    #  QSignalSpyCallbackSet::QSignalSpyCallbackSet(const
    #      QSignalSpyCallbackSet &other)
    self._noteCreation(QSignalSpyCallbackSet, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QSignalSpyCallbackSetC1ERKS_',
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
