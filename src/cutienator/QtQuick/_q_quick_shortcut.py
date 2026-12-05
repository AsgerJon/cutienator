"""
QQuickShortcut binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickshortcut_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickShortcut to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QVariant
  from ..QtGui import QShortcutEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShortcut(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuickShortcut: a plain Python object standing in
  front of one C++ QQuickShortcut.

  It is built on the cute 'QObject', as Qt's QQuickShortcut is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQuickShortcut is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickShortcut that has a ritual and that Python can
  call so far, 28 names in all: 'metaObject', 'tr', 'sequence',
  'setSequence', 'sequences', 'setSequences', 'nativeText', 'portableText',
  'isEnabled', 'setEnabled', 'autoRepeat', 'setAutoRepeat', 'context',
  'setContext', 'sequenceChanged', 'sequencesChanged', 'nativeTextChanged',
  'portableTextChanged', 'enabledChanged', 'autoRepeatChanged',
  'contextChanged', 'activated', 'activatedAmbiguously', 'classBegin',
  'componentComplete', 'event', 'grabShortcut', 'ungrabShortcut'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickShortcut that Python can read are attributes, 6 in all: 'm_enabled',
  'm_completed', 'm_autorepeat', 'm_context', 'm_shortcut', 'm_shortcuts';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickShortcut::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuickShortcut::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickShortcut::~QQuickShortcut()': the destructor: Python never
    removes a C++ QQuickShortcut.

  What has no ritual
  ------------------

  2 of the 36 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickShortcut is created at the first use, not by
    'QQuickShortcut(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShortcut.
  - Qt tells when it has removed the C++ QQuickShortcut. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QQuickShortcut, each a class in here as in
  #  C++.

  class Shortcut(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickShortcut::Shortcut: a plain Python object
    standing in front of one C++ QQuickShortcut::Shortcut.

    C++ hands a QQuickShortcut::Shortcut around as a copy, so every C++
    QQuickShortcut::Shortcut behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQuickShortcut::Shortcut that has a ritual and
    that Python can call so far, 1 name in all: 'matches'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickShortcut::Shortcut that Python can read are attributes, 3 in all:
    'id', 'userValue', 'keySequence'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickShortcut::Shortcut::~Shortcut()': the destructor: Python
      removes its C++ QQuickShortcut::Shortcut by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuickShortcut::Shortcut is created at the first use, not by
      'QQuickShortcut::Shortcut(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickShortcut::Shortcut back gives a copy the
      ritual made for Python, in a new cute QQuickShortcut::Shortcut.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QShortcutEvent = WAIT['QShortcutEvent']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickShortcut::Shortcut'

    #  Qt's '~QQuickShortcut::Shortcut()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickShortcut::Shortcut behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQuickShortcut8ShortcutD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickShortcut::Shortcut, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    id = Field()
    userValue = Field()
    keySequence = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.GET
    def _getId(self) -> int:
      """
      Reads Qt's data member 'int QQuickShortcut::Shortcut::id'.
      """
      #  reads the data member int QQuickShortcut::Shortcut::id
      return self.uglySide.call('ritual_get_14QQuickShortcut8Shortcut2id')

    @userValue.GET
    def _getUserValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant QQuickShortcut::Shortcut::userValue'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQuickShortcut::Shortcut. It keeps this object
      alive while it is held.
      """
      #  reads the data member QVariant QQuickShortcut::Shortcut::userValue
      address = self.uglySide.call(
          'ritual_get_14QQuickShortcut8Shortcut9userValue',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @keySequence.GET
    def _getKeySequence(self) -> QKeySequence:
      """
      Reads Qt's data member 'QKeySequence
      QQuickShortcut::Shortcut::keySequence' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQuickShortcut::Shortcut. It keeps this object alive while it is held.
      """
      #  reads the data member QKeySequence
      #      QQuickShortcut::Shortcut::keySequence
      address = self.uglySide.call(
          'ritual_get_14QQuickShortcut8Shortcut11keySequence',
      )
      from ..QtGui import QKeySequence
      return QKeySequence._cuteInside(address, self)

    @overload(QShortcutEvent)
    @overload(NoneType)
    def matches(self, event: Optional[QShortcutEvent]) -> bool:
      """
      Calls Qt's 'bool QQuickShortcut::Shortcut::matches(QShortcutEvent
      *event) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshortcut-shortcut.html#matches

      Parameters
      ----------

      event : Optional[QShortcutEvent]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QQuickShortcut::Shortcut::matches(QShortcutEvent *event) const
      return self.uglySide.call(
          'ritual_ZNK14QQuickShortcut8Shortcut7matchesEP14QShortcutEvent',
          self._addressOf(event),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickShortcut::Shortcut::id'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member int QQuickShortcut::Shortcut::id
      self.uglySide.call('ritual_set_14QQuickShortcut8Shortcut2id', value)

    @userValue.SET
    def _setUserValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant QQuickShortcut::Shortcut::userValue'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('userValue', value, QVariant)
      #  writes the data member QVariant QQuickShortcut::Shortcut::userValue
      self.uglySide.call(
          'ritual_set_14QQuickShortcut8Shortcut9userValue',
          self._valueOf(value),
      )

    @keySequence.SET
    def _setKeySequence(self, value: QKeySequence) -> None:
      """
      Writes Qt's data member 'QKeySequence
      QQuickShortcut::Shortcut::keySequence'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QKeySequence
      if not isinstance(value, QKeySequence):
        raise TypeException('keySequence', value, QKeySequence)
      #  writes the data member QKeySequence
      #      QQuickShortcut::Shortcut::keySequence
      self.uglySide.call(
          'ritual_set_14QQuickShortcut8Shortcut11keySequence',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Shortcut:
      """
      Gives a new QQuickShortcut::Shortcut made by Qt's copy constructor: a
      C++ QQuickShortcut::Shortcut of its own, which Python owns, holding
      what this one holds.
      """
      return QQuickShortcut.Shortcut(self)

    def __deepcopy__(self, memo: dict) -> Shortcut:
      """As '__copy__': C++ copies a QQuickShortcut::Shortcut whole."""
      return QQuickShortcut.Shortcut(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQuickShortcut::Shortcut::Shortcut()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshortcut-shortcut.html#Shortcut
      """
      #  QQuickShortcut::Shortcut::Shortcut()
      self._noteCreation(QQuickShortcut.Shortcut, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN14QQuickShortcut8ShortcutC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQuickShortcut.Shortcut) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShortcut::Shortcut::Shortcut(const QQuickShortcut::Shortcut
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshortcut-shortcut.html#Shortcut

      Parameters
      ----------

      other : QQuickShortcut.Shortcut
        Passed on as a value: Qt reads the C++ QQuickShortcut::Shortcut,
        which stays Python's own.
      """
      #  QQuickShortcut::Shortcut::Shortcut(const QQuickShortcut::Shortcut
      #      &other)
      self._noteCreation(QQuickShortcut.Shortcut, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN14QQuickShortcut8ShortcutC1ERKS0_',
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

  #  Qt's 'QList<QQuickShortcut::Shortcut>': the list of
  #  QQuickShortcut::Shortcut, which 'QList[Shortcut]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQuickShortcut::Shortcut.
  QList.createSpecialization(
      Shortcut, 'value',
      make='ritual_list_make_QQuickShortcut__Shortcut',
      add='ritual_list_add_QQuickShortcut__Shortcut',
      size='ritual_list_size_QQuickShortcut__Shortcut',
      at='ritual_list_at_QQuickShortcut__Shortcut',
      drop='ritual_list_drop_QQuickShortcut__Shortcut',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickShortcut::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickShortcut::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN14QQuickShortcut2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShortcut'
  #  The signals Qt declares in QQuickShortcut, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'sequenceChanged', 'sequencesChanged', 'nativeTextChanged',
      'portableTextChanged', 'enabledChanged', 'autoRepeatChanged',
      'contextChanged', 'activated', 'activatedAmbiguously',
  )

  #  Qt's QQuickShortcut is built on more than one class. The part of a C++
  #  QQuickShortcut that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QQuickShortcut_QQmlParserStatus',
  }

  #  A C++ QQuickShortcut Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShortcut'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShortcut, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_enabled = Field()
  m_completed = Field()
  m_autorepeat = Field()
  m_context = Field()
  m_shortcut = Field()
  m_shortcuts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShortcut::m_enabled'.
    """
    #  reads the data member bool QQuickShortcut::m_enabled
    return self.uglySide.call('ritual_get_14QQuickShortcut9m_enabled')

  @m_completed.GET
  def _getM_completed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShortcut::m_completed'.
    """
    #  reads the data member bool QQuickShortcut::m_completed
    return self.uglySide.call('ritual_get_14QQuickShortcut11m_completed')

  @m_autorepeat.GET
  def _getM_autorepeat(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShortcut::m_autorepeat'.
    """
    #  reads the data member bool QQuickShortcut::m_autorepeat
    return self.uglySide.call('ritual_get_14QQuickShortcut12m_autorepeat')

  @m_context.GET
  def _getM_context(self) -> Qt.ShortcutContext:
    """
    Reads Qt's data member 'Qt::ShortcutContext QQuickShortcut::m_context'.
    """
    #  reads the data member Qt::ShortcutContext QQuickShortcut::m_context
    return Qt.ShortcutContext(self.uglySide.call(
        'ritual_get_14QQuickShortcut9m_context',
    ))

  @m_shortcut.GET
  def _getM_shortcut(self) -> Shortcut:
    """
    Reads Qt's data member 'QQuickShortcut::Shortcut
    QQuickShortcut::m_shortcut' in place: what it gives stands for the member
    itself, and a change made through it changes this QQuickShortcut. It
    keeps this object alive while it is held.
    """
    #  reads the data member Shortcut QQuickShortcut::m_shortcut
    address = self.uglySide.call('ritual_get_14QQuickShortcut10m_shortcut')
    return QQuickShortcut.Shortcut._cuteInside(address, self)

  @m_shortcuts.GET
  def _getM_shortcuts(self) -> QList[Shortcut]:
    """
    Reads Qt's data member 'QList<QQuickShortcut::Shortcut>
    QQuickShortcut::m_shortcuts' in place: what it gives stands for the
    member itself, and a change made through it changes this QQuickShortcut.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<Shortcut> QQuickShortcut::m_shortcuts
    address = self.uglySide.call('ritual_get_14QQuickShortcut11m_shortcuts')
    return QList[QQuickShortcut.Shortcut]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickShortcut::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickShortcut::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QQuickShortcut10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sequence(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickShortcut::sequence() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#sequence

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickShortcut::sequence() const
    address = self.uglySide.call('ritual_ZNK14QQuickShortcut8sequenceEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def sequences(self) -> QList[QVariant]:
    """
    Calls Qt's 'QVariantList QQuickShortcut::sequences() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#sequences

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVariantList QQuickShortcut::sequences() const
    address = self.uglySide.call('ritual_ZNK14QQuickShortcut9sequencesEv')
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)

  def nativeText(self) -> str:
    """
    Calls Qt's 'QString QQuickShortcut::nativeText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#nativeText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickShortcut::nativeText() const
    return self.uglySide.call('ritual_ZNK14QQuickShortcut10nativeTextEv')

  def portableText(self) -> str:
    """
    Calls Qt's 'QString QQuickShortcut::portableText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#portableText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickShortcut::portableText() const
    return self.uglySide.call('ritual_ZNK14QQuickShortcut12portableTextEv')

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickShortcut::isEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#isEnabled
    """
    #  bool QQuickShortcut::isEnabled() const
    return self.uglySide.call('ritual_ZNK14QQuickShortcut9isEnabledEv')

  def autoRepeat(self) -> bool:
    """
    Calls Qt's 'bool QQuickShortcut::autoRepeat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#autoRepeat
    """
    #  bool QQuickShortcut::autoRepeat() const
    return self.uglySide.call('ritual_ZNK14QQuickShortcut10autoRepeatEv')

  def context(self) -> Qt.ShortcutContext:
    """
    Calls Qt's 'Qt::ShortcutContext QQuickShortcut::context() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#context

    Returns
    -------

    Qt.ShortcutContext
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.ShortcutContext(number)' gives.
    """
    #  Qt::ShortcutContext QQuickShortcut::context() const
    return Qt.ShortcutContext(self.uglySide.call(
        'ritual_ZNK14QQuickShortcut7contextEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShortcut::m_enabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuickShortcut::m_enabled
    self.uglySide.call('ritual_set_14QQuickShortcut9m_enabled', value)

  @m_completed.SET
  def _setM_completed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShortcut::m_completed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_completed', value, bool)
    #  writes the data member bool QQuickShortcut::m_completed
    self.uglySide.call('ritual_set_14QQuickShortcut11m_completed', value)

  @m_autorepeat.SET
  def _setM_autorepeat(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShortcut::m_autorepeat'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autorepeat', value, bool)
    #  writes the data member bool QQuickShortcut::m_autorepeat
    self.uglySide.call('ritual_set_14QQuickShortcut12m_autorepeat', value)

  @m_context.SET
  def _setM_context(self, value: Qt.ShortcutContext) -> None:
    """
    Writes Qt's data member 'Qt::ShortcutContext QQuickShortcut::m_context'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ShortcutContext):
      raise TypeException('m_context', value, Qt.ShortcutContext)
    #  writes the data member Qt::ShortcutContext QQuickShortcut::m_context
    self.uglySide.call('ritual_set_14QQuickShortcut9m_context', value.value)

  @m_shortcut.SET
  def _setM_shortcut(self, value: Shortcut) -> None:
    """
    Writes Qt's data member 'QQuickShortcut::Shortcut
    QQuickShortcut::m_shortcut'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShortcut.Shortcut):
      raise TypeException('m_shortcut', value, QQuickShortcut.Shortcut)
    #  writes the data member Shortcut QQuickShortcut::m_shortcut
    self.uglySide.call(
        'ritual_set_14QQuickShortcut10m_shortcut', self._valueOf(value),
    )

  @m_shortcuts.SET
  def _setM_shortcuts(self, value: QList[Shortcut]) -> None:
    """
    Writes Qt's data member 'QList<QQuickShortcut::Shortcut>
    QQuickShortcut::m_shortcuts'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShortcut.Shortcut](value)
    if not isinstance(value, QList[QQuickShortcut.Shortcut]):
      raise TypeException(
          'm_shortcuts', value, QList[QQuickShortcut.Shortcut])
    #  writes the data member QList<Shortcut> QQuickShortcut::m_shortcuts
    self.uglySide.call(
        'ritual_set_14QQuickShortcut11m_shortcuts', self._valueOf(value),
    )

  @overload(QVariant)
  def setSequence(self, sequence: QVariant) -> None:
    """
    Calls Qt's 'void QQuickShortcut::setSequence(const QVariant &sequence)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#setSequence

    Parameters
    ----------

    sequence : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQuickShortcut::setSequence(const QVariant &sequence)
    self.uglySide.call(
        'ritual_ZN14QQuickShortcut11setSequenceERK8QVariant',
        self._valueOf(sequence),
    )

  @overload(QList[QVariant])
  def setSequences(self, sequences: QList[QVariant]) -> None:
    """
    Calls Qt's 'void QQuickShortcut::setSequences(const QVariantList
    &sequences)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#setSequences

    Parameters
    ----------

    sequences : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickShortcut::setSequences(const QVariantList &sequences)
    self.uglySide.call(
        'ritual_ZN14QQuickShortcut12setSequencesERK5QListI8QVariantE',
        self._valueOf(sequences),
    )

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickShortcut::setEnabled(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickShortcut::setEnabled(bool enabled)
    self.uglySide.call('ritual_ZN14QQuickShortcut10setEnabledEb', enabled)

  @overload(Shortcut, bool)
  def setEnabled(self, shortcut: Shortcut, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickShortcut::setEnabled(Shortcut &shortcut, bool
    enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#setEnabled

    Parameters
    ----------

    shortcut : Shortcut
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickShortcut::setEnabled(Shortcut &shortcut, bool enabled)
    self.uglySide.call(
        'ritual_ZN14QQuickShortcut10setEnabledERNS_8ShortcutEb',
        self._addressOf(shortcut), enabled,
    )

  @overload(bool)
  def setAutoRepeat(self, repeat: bool) -> None:
    """
    Calls Qt's 'void QQuickShortcut::setAutoRepeat(bool repeat)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#setAutoRepeat

    Parameters
    ----------

    repeat : bool
      Passed on as it is.
    """
    #  void QQuickShortcut::setAutoRepeat(bool repeat)
    self.uglySide.call('ritual_ZN14QQuickShortcut13setAutoRepeatEb', repeat)

  @overload(Shortcut, bool)
  def setAutoRepeat(self, shortcut: Shortcut, repeat: bool) -> None:
    """
    Calls Qt's 'void QQuickShortcut::setAutoRepeat(Shortcut &shortcut, bool
    repeat)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#setAutoRepeat

    Parameters
    ----------

    shortcut : Shortcut
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    repeat : bool
      Passed on as it is.
    """
    #  void QQuickShortcut::setAutoRepeat(Shortcut &shortcut, bool repeat)
    self.uglySide.call(
        'ritual_ZN14QQuickShortcut13setAutoRepeatERNS_8ShortcutEb',
        self._addressOf(shortcut), repeat,
    )

  @overload(Qt.ShortcutContext)
  def setContext(self, context: Qt.ShortcutContext) -> None:
    """
    Calls Qt's 'void QQuickShortcut::setContext(Qt::ShortcutContext
    context)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#setContext

    Parameters
    ----------

    context : Qt.ShortcutContext
      Passed on as its number.
    """
    #  void QQuickShortcut::setContext(Qt::ShortcutContext context)
    self.uglySide.call(
        'ritual_ZN14QQuickShortcut10setContextEN2Qt15ShortcutContextE',
        context.value,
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QQuickShortcut::QQuickShortcut(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#QQuickShortcut

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickShortcut::QQuickShortcut(QObject *parent)
    self._noteCreation(QQuickShortcut, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN14QQuickShortcutC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def sequenceChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::sequenceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcut.html#sequenceChanged
    """
    #  void QQuickShortcut::sequenceChanged()
    self.uglySide.call('ritual_ZN14QQuickShortcut15sequenceChangedEv')

  def sequencesChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::sequencesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcut.html#sequencesChanged
    """
    #  void QQuickShortcut::sequencesChanged()
    self.uglySide.call('ritual_ZN14QQuickShortcut16sequencesChangedEv')

  def nativeTextChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::nativeTextChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcut.html#nativeTextChanged
    """
    #  void QQuickShortcut::nativeTextChanged()
    self.uglySide.call('ritual_ZN14QQuickShortcut17nativeTextChangedEv')

  def portableTextChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::portableTextChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcut.html#portableTextChanged
    """
    #  void QQuickShortcut::portableTextChanged()
    self.uglySide.call('ritual_ZN14QQuickShortcut19portableTextChangedEv')

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::enabledChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#enabledChanged
    """
    #  void QQuickShortcut::enabledChanged()
    self.uglySide.call('ritual_ZN14QQuickShortcut14enabledChangedEv')

  def autoRepeatChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::autoRepeatChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcut.html#autoRepeatChanged
    """
    #  void QQuickShortcut::autoRepeatChanged()
    self.uglySide.call('ritual_ZN14QQuickShortcut17autoRepeatChangedEv')

  def contextChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::contextChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#contextChanged
    """
    #  void QQuickShortcut::contextChanged()
    self.uglySide.call('ritual_ZN14QQuickShortcut14contextChangedEv')

  def activated(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::activated()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#activated
    """
    #  void QQuickShortcut::activated()
    self.uglySide.call('ritual_ZN14QQuickShortcut9activatedEv')

  def activatedAmbiguously(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::activatedAmbiguously()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcut.html#activatedAmbiguously
    """
    #  void QQuickShortcut::activatedAmbiguously()
    self.uglySide.call('ritual_ZN14QQuickShortcut20activatedAmbiguouslyEv')

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#classBegin
    """
    #  void QQuickShortcut::classBegin()
    ritual = 'ritual_ZN14QQuickShortcut10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQuickShortcut10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickShortcut::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcut.html#componentComplete
    """
    #  void QQuickShortcut::componentComplete()
    ritual = 'ritual_ZN14QQuickShortcut17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQuickShortcut17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickShortcut::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickShortcut::event(QEvent *event)
    ritual = 'ritual_ZN14QQuickShortcut5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQuickShortcut5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(Shortcut, Qt.ShortcutContext)
  def grabShortcut(
      self,
      shortcut: Shortcut,
      context: Qt.ShortcutContext,
  ) -> None:
    """
    Calls Qt's 'void QQuickShortcut::grabShortcut(Shortcut &shortcut,
    Qt::ShortcutContext context)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#grabShortcut

    Parameters
    ----------

    shortcut : Shortcut
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    context : Qt.ShortcutContext
      Passed on as its number.
    """
    #  void QQuickShortcut::grabShortcut(Shortcut &shortcut,
    #      Qt::ShortcutContext context)
    self.uglySide.call(
        'ritual_ZN14QQuickShortcut12grabShortcutERNS_8ShortcutEN2Qt15Shortc'
        'utContextE',
        self._addressOf(shortcut), context.value,
    )

  @overload(Shortcut)
  def ungrabShortcut(self, shortcut: Shortcut) -> None:
    """
    Calls Qt's 'void QQuickShortcut::ungrabShortcut(Shortcut &shortcut)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcut.html#ungrabShortcut

    Parameters
    ----------

    shortcut : Shortcut
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickShortcut::ungrabShortcut(Shortcut &shortcut)
    self.uglySide.call(
        'ritual_ZN14QQuickShortcut14ungrabShortcutERNS_8ShortcutE',
        self._addressOf(shortcut),
    )
