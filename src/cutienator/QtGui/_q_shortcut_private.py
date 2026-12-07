"""
QShortcutPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qshortcut_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QShortcutPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QShortcut, QShortcutMap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QShortcutMap = WAIT['QShortcutMap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShortcutPrivate(QObjectPrivate):
  """
  The cute side of Qt's QShortcutPrivate: a plain Python object standing in
  front of one C++ QShortcutPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QShortcutPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QShortcutPrivate that has a ritual and that Python
  can call so far, 5 names in all: 'q_func', 'contextMatcher',
  'handleWhatsThis', 'simpleContextMatcher', 'redoGrab'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QShortcutPrivate
  that Python can read are attributes, 6 in all: 'sc_sequences',
  'sc_whatsthis', 'sc_context', 'sc_enabled', 'sc_autorepeat', 'sc_ids'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QShortcut *QShortcutPrivate::q_func() const': takes in Python
    what 'QShortcut *QShortcutPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QShortcutPrivate is created at the first use, not by
    'QShortcutPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QShortcutPrivate.
  - A class of a program built on QShortcutPrivate writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject, Qt.ShortcutContext)
  @overload(NoneType, Qt.ShortcutContext)
  def simpleContextMatcher(
      object: Optional[QObject],
      context: Qt.ShortcutContext,
  ) -> bool:
    """
    Calls Qt's 'bool QShortcutPrivate::simpleContextMatcher(QObject *object,
    Qt::ShortcutContext context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshortcutprivate.html#simpleContextMatcher

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Qt.ShortcutContext
      Passed on as its number.
    """
    #  bool QShortcutPrivate::simpleContextMatcher(QObject *object,
    #      Qt::ShortcutContext context)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QShortcutPrivate20simpleContextMatcherEP7QObjectN2Qt15S'
        'hortcutContextE',
        CuteMixin._addressOf(object, 'QObject'), context.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShortcutPrivate'

  #  A C++ QShortcutPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QShortcutPrivate'

  #  The functions Qt calls itself that QShortcutPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'contextMatcher': (
          ('_ZNK16QShortcutPrivate14contextMatcherEv',
           ('address', 'memory', ''),
           ()),
      ),
      'handleWhatsThis': (
          ('_ZN16QShortcutPrivate15handleWhatsThisEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShortcutPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sc_sequences = Field()
  sc_whatsthis = Field()
  sc_context = Field()
  sc_enabled = Field()
  sc_autorepeat = Field()
  sc_ids = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sc_sequences.GET
  def _getSc_sequences(self) -> QList[QKeySequence]:
    """
    Reads Qt's data member 'QList<QKeySequence>
    QShortcutPrivate::sc_sequences' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QShortcutPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QKeySequence>
    #      QShortcutPrivate::sc_sequences
    address = self.uglySide.call(
        'ritual_get_16QShortcutPrivate12sc_sequences',
    )
    from . import QKeySequence
    return QList[QKeySequence]._cuteInside(address, self)

  @sc_whatsthis.GET
  def _getSc_whatsthis(self) -> str:
    """
    Reads Qt's data member 'QString QShortcutPrivate::sc_whatsthis'.
    """
    #  reads the data member QString QShortcutPrivate::sc_whatsthis
    return self.uglySide.call('ritual_get_16QShortcutPrivate12sc_whatsthis')

  @sc_context.GET
  def _getSc_context(self) -> Qt.ShortcutContext:
    """
    Reads Qt's data member 'Qt::ShortcutContext
    QShortcutPrivate::sc_context'.
    """
    #  reads the data member Qt::ShortcutContext QShortcutPrivate::sc_context
    return Qt.ShortcutContext(self.uglySide.call(
        'ritual_get_16QShortcutPrivate10sc_context',
    ))

  @sc_enabled.GET
  def _getSc_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QShortcutPrivate::sc_enabled'.
    """
    #  reads the data member bool QShortcutPrivate::sc_enabled
    return self.uglySide.call('ritual_get_16QShortcutPrivate10sc_enabled')

  @sc_autorepeat.GET
  def _getSc_autorepeat(self) -> bool:
    """
    Reads Qt's data member 'bool QShortcutPrivate::sc_autorepeat'.
    """
    #  reads the data member bool QShortcutPrivate::sc_autorepeat
    return self.uglySide.call('ritual_get_16QShortcutPrivate13sc_autorepeat')

  @sc_ids.GET
  def _getSc_ids(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QShortcutPrivate::sc_ids' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QShortcutPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int> QShortcutPrivate::sc_ids
    address = self.uglySide.call('ritual_get_16QShortcutPrivate6sc_ids')
    return QList[int]._cuteInside(address, self)

  def contextMatcher(self) -> Optional[int]:
    """
    Calls Qt's 'QShortcutMap::ContextMatcher
    QShortcutPrivate::contextMatcher() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshortcutprivate.html#contextMatcher

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'bool (*)(QObject *, Qt::ShortcutContext)',
      as a number; None when Qt gave back no address.
    """
    #  QShortcutMap::ContextMatcher QShortcutPrivate::contextMatcher() const
    ritual = 'ritual_ZNK16QShortcutPrivate14contextMatcherEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QShortcutPrivate14contextMatcherEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sc_sequences.SET
  def _setSc_sequences(self, value: QList[QKeySequence]) -> None:
    """
    Writes Qt's data member 'QList<QKeySequence>
    QShortcutPrivate::sc_sequences'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QKeySequence
    if isinstance(value, (list, tuple)):
      value = QList[QKeySequence](value)
    if not isinstance(value, QList[QKeySequence]):
      raise TypeException('sc_sequences', value, QList[QKeySequence])
    #  writes the data member QList<QKeySequence>
    #      QShortcutPrivate::sc_sequences
    self.uglySide.call(
        'ritual_set_16QShortcutPrivate12sc_sequences', self._valueOf(value),
    )

  @sc_whatsthis.SET
  def _setSc_whatsthis(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QShortcutPrivate::sc_whatsthis'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('sc_whatsthis', value, str)
    #  writes the data member QString QShortcutPrivate::sc_whatsthis
    self.uglySide.call('ritual_set_16QShortcutPrivate12sc_whatsthis', value)

  @sc_context.SET
  def _setSc_context(self, value: Qt.ShortcutContext) -> None:
    """
    Writes Qt's data member 'Qt::ShortcutContext
    QShortcutPrivate::sc_context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ShortcutContext):
      raise TypeException('sc_context', value, Qt.ShortcutContext)
    #  writes the data member Qt::ShortcutContext
    #      QShortcutPrivate::sc_context
    self.uglySide.call(
        'ritual_set_16QShortcutPrivate10sc_context', value.value,
    )

  @sc_enabled.SET
  def _setSc_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QShortcutPrivate::sc_enabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sc_enabled', value, bool)
    #  writes the data member bool QShortcutPrivate::sc_enabled
    self.uglySide.call('ritual_set_16QShortcutPrivate10sc_enabled', value)

  @sc_autorepeat.SET
  def _setSc_autorepeat(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QShortcutPrivate::sc_autorepeat'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sc_autorepeat', value, bool)
    #  writes the data member bool QShortcutPrivate::sc_autorepeat
    self.uglySide.call('ritual_set_16QShortcutPrivate13sc_autorepeat', value)

  @sc_ids.SET
  def _setSc_ids(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QShortcutPrivate::sc_ids'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('sc_ids', value, QList[int])
    #  writes the data member QList<int> QShortcutPrivate::sc_ids
    self.uglySide.call(
        'ritual_set_16QShortcutPrivate6sc_ids', self._valueOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QShortcutPrivate::QShortcutPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qshortcutprivate.html#QShortcutPrivate
    """
    #  QShortcutPrivate::QShortcutPrivate()
    self._noteCreation(QShortcutPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QShortcutPrivateC1Ev',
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

  def q_func(self) -> Optional[QShortcut]:
    """
    Calls Qt's 'QShortcut *QShortcutPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutprivate.html#q_func

    Returns
    -------

    Optional[QShortcut]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QShortcut *QShortcutPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QShortcutPrivate6q_funcEv')
    from . import QShortcut
    return QShortcut._cuteAt(address)

  def handleWhatsThis(self) -> bool:
    """
    Calls Qt's 'bool QShortcutPrivate::handleWhatsThis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshortcutprivate.html#handleWhatsThis
    """
    #  bool QShortcutPrivate::handleWhatsThis()
    ritual = 'ritual_ZN16QShortcutPrivate15handleWhatsThisEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QShortcutPrivate15handleWhatsThisEv'
    return self.uglySide.call(ritual)

  @overload(QShortcutMap)
  def redoGrab(self, map: QShortcutMap) -> None:
    """
    Calls Qt's 'void QShortcutPrivate::redoGrab(QShortcutMap &map)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcutprivate.html#redoGrab

    Parameters
    ----------

    map : QShortcutMap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QShortcutPrivate::redoGrab(QShortcutMap &map)
    self.uglySide.call(
        'ritual_ZN16QShortcutPrivate8redoGrabER12QShortcutMap',
        self._addressOf(map),
    )
