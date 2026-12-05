"""
QInputMethodQueryEvent binding of the Qt C++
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

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QList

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
  'value'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QInputMethodQueryEvent that Python can read are attributes,
  2 in all: 'm_queries', 'm_values'; see the section 'NAMESPACE'.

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

  - The C++ QInputMethodQueryEvent is created at the first use, not by
    'QInputMethodQueryEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QInputMethodQueryEvent back gives a copy the ritual
    made for Python, in a new cute QInputMethodQueryEvent.
  """

  #  The classes Qt writes inside QInputMethodQueryEvent, each a class in
  #  here as in C++.

  class QueryPair(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QInputMethodQueryEvent::QueryPair: a plain Python
    object standing in front of one C++ QInputMethodQueryEvent::QueryPair.

    C++ hands a QInputMethodQueryEvent::QueryPair around as a copy, so every
    C++ QInputMethodQueryEvent::QueryPair behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QInputMethodQueryEvent::QueryPair yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QInputMethodQueryEvent::QueryPair that Python can read are attributes, 2
    in all: 'query', 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QInputMethodQueryEvent::QueryPair::~QueryPair()': the destructor:
      Python removes its C++ QInputMethodQueryEvent::QueryPair by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QInputMethodQueryEvent::QueryPair is created at the first use,
      not by 'QInputMethodQueryEvent::QueryPair(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QInputMethodQueryEvent::QueryPair back gives a copy
      the ritual made for Python, in a new cute
      QInputMethodQueryEvent::QueryPair.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QInputMethodQueryEvent::QueryPair'

    #  Qt's '~QInputMethodQueryEvent::QueryPair()'. Naming it makes this a
    #  value class: Python owns every C++ QInputMethodQueryEvent::QueryPair
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QInputMethodQueryEvent9QueryPairD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QInputMethodQueryEvent::QueryPair, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    query = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @query.GET
    def _getQuery(self) -> Qt.InputMethodQuery:
      """
      Reads Qt's data member 'Qt::InputMethodQuery
      QInputMethodQueryEvent::QueryPair::query'.
      """
      #  reads the data member Qt::InputMethodQuery
      #      QInputMethodQueryEvent::QueryPair::query
      return Qt.InputMethodQuery(self.uglySide.call(
          'ritual_get_22QInputMethodQueryEvent9QueryPair5query',
      ))

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      QInputMethodQueryEvent::QueryPair::value' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QInputMethodQueryEvent::QueryPair. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVariant
      #      QInputMethodQueryEvent::QueryPair::value
      address = self.uglySide.call(
          'ritual_get_22QInputMethodQueryEvent9QueryPair5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @query.SET
    def _setQuery(self, value: Qt.InputMethodQuery) -> None:
      """
      Writes Qt's data member 'Qt::InputMethodQuery
      QInputMethodQueryEvent::QueryPair::query'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.InputMethodQuery):
        raise TypeException('query', value, Qt.InputMethodQuery)
      #  writes the data member Qt::InputMethodQuery
      #      QInputMethodQueryEvent::QueryPair::query
      self.uglySide.call(
          'ritual_set_22QInputMethodQueryEvent9QueryPair5query', value.value,
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      QInputMethodQueryEvent::QueryPair::value'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant
      #      QInputMethodQueryEvent::QueryPair::value
      self.uglySide.call(
          'ritual_set_22QInputMethodQueryEvent9QueryPair5value',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QueryPair:
      """
      Gives a new QInputMethodQueryEvent::QueryPair made by Qt's copy
      constructor: a C++ QInputMethodQueryEvent::QueryPair of its own, which
      Python owns, holding what this one holds.
      """
      return QInputMethodQueryEvent.QueryPair(self)

    def __deepcopy__(self, memo: dict) -> QueryPair:
      """As '__copy__': C++ copies a QInputMethodQueryEvent::QueryPair whole."""
      return QInputMethodQueryEvent.QueryPair(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QInputMethodQueryEvent::QueryPair::QueryPair()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qinputmethodqueryevent-querypair.html#QueryPair
      """
      #  QInputMethodQueryEvent::QueryPair::QueryPair()
      self._noteCreation(
          QInputMethodQueryEvent.QueryPair, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN22QInputMethodQueryEvent9QueryPairC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QInputMethodQueryEvent.QueryPair) -> None:
      """
      Notes what was given, for Qt's
      'QInputMethodQueryEvent::QueryPair::QueryPair(const
      QInputMethodQueryEvent::QueryPair &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qinputmethodqueryevent-querypair.html#QueryPair

      Parameters
      ----------

      other : QInputMethodQueryEvent.QueryPair
        Passed on as a value: Qt reads the C++
        QInputMethodQueryEvent::QueryPair, which stays Python's own.
      """
      #  QInputMethodQueryEvent::QueryPair::QueryPair(const
      #      QInputMethodQueryEvent::QueryPair &other)
      self._noteCreation(
          QInputMethodQueryEvent.QueryPair, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN22QInputMethodQueryEvent9QueryPairC1ERKS0_',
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

  #  Qt's 'QList<QInputMethodQueryEvent::QueryPair>': the list of
  #  QInputMethodQueryEvent::QueryPair, which 'QList[QueryPair]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QInputMethodQueryEvent::QueryPair.
  QList.createSpecialization(
      QueryPair, 'value',
      make='ritual_list_make_QInputMethodQueryEvent__QueryPair',
      add='ritual_list_add_QInputMethodQueryEvent__QueryPair',
      size='ritual_list_size_QInputMethodQueryEvent__QueryPair',
      at='ritual_list_at_QInputMethodQueryEvent__QueryPair',
      drop='ritual_list_drop_QInputMethodQueryEvent__QueryPair',
  )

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
  #  The data members of Qt's QInputMethodQueryEvent, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_queries = Field()
  m_values = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_queries.GET
  def _getM_queries(self) -> Qt.InputMethodQueries:
    """
    Reads Qt's data member 'Qt::InputMethodQueries
    QInputMethodQueryEvent::m_queries'.
    """
    #  reads the data member Qt::InputMethodQueries
    #      QInputMethodQueryEvent::m_queries
    return Qt.InputMethodQueries(self.uglySide.call(
        'ritual_get_22QInputMethodQueryEvent9m_queries',
    ))

  @m_values.GET
  def _getM_values(self) -> QList[QueryPair]:
    """
    Reads Qt's data member 'QList<QInputMethodQueryEvent::QueryPair>
    QInputMethodQueryEvent::m_values' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QInputMethodQueryEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QueryPair>
    #      QInputMethodQueryEvent::m_values
    address = self.uglySide.call(
        'ritual_get_22QInputMethodQueryEvent8m_values',
    )
    return QList[QInputMethodQueryEvent.QueryPair]._cuteInside(address, self)

  def clone(self) -> Optional[QInputMethodQueryEvent]:
    """
    Calls Qt's 'QInputMethodQueryEvent *QInputMethodQueryEvent::clone()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputmethodqueryevent.html#clone

    Returns
    -------

    Optional[QInputMethodQueryEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputMethodQueryEvent *QInputMethodQueryEvent::clone() const
    ritual = 'ritual_ZNK22QInputMethodQueryEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QInputMethodQueryEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QInputMethodQueryEvent._cuteAt(address)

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

  @m_queries.SET
  def _setM_queries(self, value: Qt.InputMethodQueries) -> None:
    """
    Writes Qt's data member 'Qt::InputMethodQueries
    QInputMethodQueryEvent::m_queries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.InputMethodQueries):
      raise TypeException('m_queries', value, Qt.InputMethodQueries)
    #  writes the data member Qt::InputMethodQueries
    #      QInputMethodQueryEvent::m_queries
    self.uglySide.call(
        'ritual_set_22QInputMethodQueryEvent9m_queries', value.value,
    )

  @m_values.SET
  def _setM_values(self, value: QList[QueryPair]) -> None:
    """
    Writes Qt's data member 'QList<QInputMethodQueryEvent::QueryPair>
    QInputMethodQueryEvent::m_values'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QInputMethodQueryEvent.QueryPair](value)
    if not isinstance(value, QList[QInputMethodQueryEvent.QueryPair]):
      raise TypeException(
          'm_values', value, QList[QInputMethodQueryEvent.QueryPair])
    #  writes the data member QList<QueryPair>
    #      QInputMethodQueryEvent::m_values
    self.uglySide.call(
        'ritual_set_22QInputMethodQueryEvent8m_values', self._valueOf(value),
    )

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
    Notes what was given, for Qt's
    'QInputMethodQueryEvent::QInputMethodQueryEvent(const
    QInputMethodQueryEvent &a0)', which is called at the first use.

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
