"""
QShortcutEvent binding of the Qt C++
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

  from . import QKeySequence, QShortcut
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QKeySequence = WAIT['QKeySequence']
  QShortcut = WAIT['QShortcut']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShortcutEvent(QEvent):
  """
  The cute side of Qt's QShortcutEvent: a plain Python object standing in
  front of one C++ QShortcutEvent.

  It is built on the cute 'QEvent', as Qt's QShortcutEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QShortcutEvent around as a copy, so every C++ QShortcutEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QShortcutEvent that has a ritual and that Python can
  call so far, 4 names in all: 'clone', 'key', 'shortcutId', 'isAmbiguous'.
  It can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QShortcutEvent that Python can read are attributes, 3 in all:
  'm_sequence', 'm_shortcutId', 'm_ambiguous'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QShortcutEvent &QShortcutEvent::operator=(const QShortcutEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QShortcutEvent::~QShortcutEvent()': the destructor: Python removes
    its C++ QShortcutEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QShortcutEvent is created by 'QShortcutEvent(...)' at once, as
    C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShortcutEvent back gives a copy the ritual made for
    Python, in a new cute QShortcutEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShortcutEvent'

  #  What C++ makes a QShortcutEvent of, unasked, where a QShortcutEvent is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QShortcutEvent is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QKeySequence',)

  #  A C++ QShortcutEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QShortcutEvent'

  #  Qt's '~QShortcutEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QShortcutEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QShortcutEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShortcutEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sequence = Field()
  m_shortcutId = Field()
  m_ambiguous = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sequence.GET
  def _getM_sequence(self) -> QKeySequence:
    """
    Reads Qt's data member 'QKeySequence QShortcutEvent::m_sequence' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QShortcutEvent. It keeps this object alive while
    it is held.
    """
    #  reads the data member QKeySequence QShortcutEvent::m_sequence
    address = self.uglySide.call('ritual_get_14QShortcutEvent10m_sequence')
    from . import QKeySequence
    return QKeySequence._cuteInside(address, self)

  @m_shortcutId.GET
  def _getM_shortcutId(self) -> int:
    """
    Reads Qt's data member 'int QShortcutEvent::m_shortcutId'.
    """
    #  reads the data member int QShortcutEvent::m_shortcutId
    return self.uglySide.call('ritual_get_14QShortcutEvent12m_shortcutId')

  @m_ambiguous.GET
  def _getM_ambiguous(self) -> bool:
    """
    Reads Qt's data member 'bool QShortcutEvent::m_ambiguous'.
    """
    #  reads the data member bool QShortcutEvent::m_ambiguous
    return self.uglySide.call('ritual_get_14QShortcutEvent11m_ambiguous')

  def clone(self) -> Optional[QShortcutEvent]:
    """
    Calls Qt's 'QShortcutEvent *QShortcutEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutevent.html#clone

    Returns
    -------

    Optional[QShortcutEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QShortcutEvent *QShortcutEvent::clone() const
    ritual = 'ritual_ZNK14QShortcutEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QShortcutEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QShortcutEvent._cuteOwning(address)

  def key(self) -> QKeySequence:
    """
    Calls Qt's 'const QKeySequence &QShortcutEvent::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutevent.html#key

    Returns
    -------

    QKeySequence
      A new cute QKeySequence around the copy Qt gave back. Python owns it.
    """
    #  const QKeySequence &QShortcutEvent::key() const
    address = self.uglySide.call('ritual_ZNK14QShortcutEvent3keyEv')
    from . import QKeySequence
    return QKeySequence._cuteOwning(address)

  def shortcutId(self) -> int:
    """
    Calls Qt's 'int QShortcutEvent::shortcutId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutevent.html#shortcutId
    """
    #  int QShortcutEvent::shortcutId() const
    return self.uglySide.call('ritual_ZNK14QShortcutEvent10shortcutIdEv')

  def isAmbiguous(self) -> bool:
    """
    Calls Qt's 'bool QShortcutEvent::isAmbiguous() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutevent.html#isAmbiguous
    """
    #  bool QShortcutEvent::isAmbiguous() const
    return self.uglySide.call('ritual_ZNK14QShortcutEvent11isAmbiguousEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sequence.SET
  def _setM_sequence(self, value: QKeySequence) -> None:
    """
    Writes Qt's data member 'QKeySequence QShortcutEvent::m_sequence'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QKeySequence
    if not isinstance(value, QKeySequence):
      raise TypeException('m_sequence', value, QKeySequence)
    #  writes the data member QKeySequence QShortcutEvent::m_sequence
    self.uglySide.call(
        'ritual_set_14QShortcutEvent10m_sequence', self._valueOf(value),
    )

  @m_shortcutId.SET
  def _setM_shortcutId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QShortcutEvent::m_shortcutId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortcutId', value, int)
    #  writes the data member int QShortcutEvent::m_shortcutId
    self.uglySide.call('ritual_set_14QShortcutEvent12m_shortcutId', value)

  @m_ambiguous.SET
  def _setM_ambiguous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QShortcutEvent::m_ambiguous'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ambiguous', value, bool)
    #  writes the data member bool QShortcutEvent::m_ambiguous
    self.uglySide.call('ritual_set_14QShortcutEvent11m_ambiguous', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShortcutEvent:
    """
    Gives a new QShortcutEvent made by Qt's copy constructor: a C++
    QShortcutEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QShortcutEvent(self)

  def __deepcopy__(self, memo: dict) -> QShortcutEvent:
    """As '__copy__': C++ copies a QShortcutEvent whole."""
    return QShortcutEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QShortcutEvent) -> None:
    """
    Calls Qt's 'QShortcutEvent::QShortcutEvent(const QShortcutEvent &a0)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutevent.html#QShortcutEvent

    Parameters
    ----------

    a0 : QShortcutEvent
      Passed on as a value: Qt reads the C++ QShortcutEvent, which stays
      Python's own.
    """
    #  QShortcutEvent::QShortcutEvent(const QShortcutEvent &a0)
    self._noteCreation(QShortcutEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QShortcutEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QKeySequence, int)
  @overload(QKeySequence, int, bool)
  def __init__(
      self,
      key: QKeySequence,
      id: int,
      ambiguous: bool = False,
  ) -> None:
    """
    Calls Qt's 'QShortcutEvent::QShortcutEvent(const QKeySequence &key, int
    id, bool ambiguous)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutevent.html#QShortcutEvent

    Parameters
    ----------

    key : QKeySequence
      Passed on as a value: Qt reads the C++ QKeySequence, which stays
      Python's own.

    id : int
      Passed on as it is.

    ambiguous : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QShortcutEvent::QShortcutEvent(const QKeySequence &key, int id, bool
    #      ambiguous)
    self._noteCreation(QShortcutEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QShortcutEventC1ERK12QKeySequenceib',
        self._valueOf(key), id, ambiguous,
    ))
    self._getUglySide()

  @overload(QKeySequence)
  @overload(QKeySequence, QShortcut)
  @overload(QKeySequence, NoneType)
  @overload(QKeySequence, QShortcut, bool)
  @overload(QKeySequence, NoneType, bool)
  def __init__(
      self,
      key: QKeySequence,
      shortcut: Optional[QShortcut] = None,
      ambiguous: bool = False,
  ) -> None:
    """
    Calls Qt's 'QShortcutEvent::QShortcutEvent(const QKeySequence &key, const
    QShortcut *shortcut, bool ambiguous)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutevent.html#QShortcutEvent

    Parameters
    ----------

    key : QKeySequence
      Passed on as a value: Qt reads the C++ QKeySequence, which stays
      Python's own.

    shortcut : Optional[QShortcut]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    ambiguous : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QShortcutEvent::QShortcutEvent(const QKeySequence &key, const
    #      QShortcut *shortcut, bool ambiguous)
    self._noteCreation(QShortcutEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QShortcutEventC1ERK12QKeySequencePK9QShortcutb',
        self._valueOf(key), self._addressOf(shortcut), ambiguous,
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
