"""
QInputMethodQueryEvent binding of the Qt C++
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

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QInputMethodQueryEvent(QEvent):
  """
  The cute side of Qt's QInputMethodQueryEvent: a plain Python object
  standing in front of one C++ QInputMethodQueryEvent.

  It is built on the cute 'QEvent', as Qt's QInputMethodQueryEvent is built
  on Qt's QEvent, and has everything that class has.

  C++ hands a QInputMethodQueryEvent around as a copy, so every C++
  QInputMethodQueryEvent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QInputMethodQueryEvent that has a ritual and that
  Python can call so far, 4 names in all: 'clone', 'queries', 'setValue',
  'value'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QInputMethodQueryEvent &QInputMethodQueryEvent::operator=(const
    QInputMethodQueryEvent &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QInputMethodQueryEvent::~QInputMethodQueryEvent()': the destructor:
    Python removes its C++ QInputMethodQueryEvent by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QInputMethodQueryEvent is created by
    'QInputMethodQueryEvent(...)' at once where it is handed a cute object, a
    list, a map or memory, which Qt reads as it is then, as C++ does; else at
    the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QInputMethodQueryEvent back gives a copy the ritual
    made for Python, in a new cute QInputMethodQueryEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QInputMethodQueryEvent'

  #  A C++ QInputMethodQueryEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QInputMethodQueryEvent'

  #  Qt's '~QInputMethodQueryEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QInputMethodQueryEvent behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QInputMethodQueryEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QInputMethodQueryEvent]:
    """
    Calls Qt's 'QInputMethodQueryEvent *QInputMethodQueryEvent::clone()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputmethodqueryevent.html#clone

    Returns
    -------

    Optional[QInputMethodQueryEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QInputMethodQueryEvent *QInputMethodQueryEvent::clone() const
    ritual = 'ritual_ZNK22QInputMethodQueryEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QInputMethodQueryEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QInputMethodQueryEvent._cuteOwning(address)

  def queries(self) -> Qt.InputMethodQueries:
    """
    Calls Qt's 'Qt::InputMethodQueries QInputMethodQueryEvent::queries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodqueryevent.html#queries

    Returns
    -------

    Qt.InputMethodQueries
      The value standing for the combination Qt gave back.
    """
    #  Qt::InputMethodQueries QInputMethodQueryEvent::queries() const
    return Qt.InputMethodQueries(self.uglySide.call(
        'ritual_ZNK22QInputMethodQueryEvent7queriesEv',
    ))

  @overload(Qt.InputMethodQuery)
  def value(self, query: Qt.InputMethodQuery) -> QVariant:
    """
    Calls Qt's 'QVariant QInputMethodQueryEvent::value(Qt::InputMethodQuery
    query) const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputmethodqueryevent.html#value

    Parameters
    ----------

    query : Qt.InputMethodQuery
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QInputMethodQueryEvent::value(Qt::InputMethodQuery query)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK22QInputMethodQueryEvent5valueEN2Qt16InputMethodQueryE',
        query.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.InputMethodQuery, QVariant)
  def setValue(self, query: Qt.InputMethodQuery, value: QVariant) -> None:
    """
    Calls Qt's 'void QInputMethodQueryEvent::setValue(Qt::InputMethodQuery
    query, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodqueryevent.html#setValue

    Parameters
    ----------

    query : Qt.InputMethodQuery
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QInputMethodQueryEvent::setValue(Qt::InputMethodQuery query,
    #      const QVariant &value)
    self.uglySide.call(
        'ritual_ZN22QInputMethodQueryEvent8setValueEN2Qt16InputMethodQueryE'
        'RK8QVariant',
        query.value, self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QInputMethodQueryEvent:
    """
    Gives a new QInputMethodQueryEvent made by Qt's copy constructor: a C++
    QInputMethodQueryEvent of its own, which Python owns, holding what this
    one holds.
    """
    return QInputMethodQueryEvent(self)

  def __deepcopy__(self, memo: dict) -> QInputMethodQueryEvent:
    """As '__copy__': C++ copies a QInputMethodQueryEvent whole."""
    return QInputMethodQueryEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, queries: QInputMethodQueryEvent) -> None:
    """
    Calls Qt's 'QInputMethodQueryEvent::QInputMethodQueryEvent(const
    QInputMethodQueryEvent &a0)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodqueryevent.html#QInputMethodQueryEvent

    Parameters
    ----------

    queries : QInputMethodQueryEvent
      Passed on as a value: Qt reads the C++ QInputMethodQueryEvent, which
      stays Python's own.
    """
    #  QInputMethodQueryEvent::QInputMethodQueryEvent(const
    #      QInputMethodQueryEvent &a0)
    self._noteCreation(QInputMethodQueryEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QInputMethodQueryEventC1ERKS_',
        self._valueOf(queries),
    ))
    self._getUglySide()

  @overload(Qt.InputMethodQueries)
  def __init__(self, queries: Qt.InputMethodQueries) -> None:
    """
    Notes what was given, for Qt's
    'QInputMethodQueryEvent::QInputMethodQueryEvent(Qt::InputMethodQueries
    queries)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodqueryevent.html#QInputMethodQueryEvent

    Parameters
    ----------

    queries : Qt.InputMethodQueries
      Passed on as its number.
    """
    #  QInputMethodQueryEvent::QInputMethodQueryEvent(Qt::InputMethodQueries
    #      queries)
    self._noteCreation(QInputMethodQueryEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QInputMethodQueryEventC1E6QFlagsIN2Qt16InputMethodQuery'
        'EE',
        queries.value,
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
