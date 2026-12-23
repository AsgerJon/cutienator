"""
QShortcut binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qshortcut.h, Qt 6.12.0. Changes made here are lost, save
#  'parentWidget', written by hand on 2026-12-06, and '__init__', written by
#  hand on 2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from . import QKeySequence

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from ..QtCore import QEvent, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShortcut(QObject):
  """
  The cute side of Qt's QShortcut: a plain Python object standing in front of
  one C++ QShortcut.

  It is built on the cute 'QObject', as Qt's QShortcut is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QShortcut that has a ritual and that Python can call
  so far, 18 names in all: 'metaObject', 'tr', 'setKey', 'key', 'setKeys',
  'keys', 'setEnabled', 'isEnabled', 'setContext', 'context',
  'setAutoRepeat', 'autoRepeat', 'id', 'setWhatsThis', 'whatsThis',
  'activated', 'activatedAmbiguously', 'event'. It can be made from Python,
  in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QShortcut::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QShortcut::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QShortcut::~QShortcut()': the destructor: Python never removes a
    C++ QShortcut.

  What has no ritual
  ------------------

  11 of the 38 functions Qt declares: 9 a template; 2 not a gap.

  What to expect
  --------------

  - The C++ QShortcut is created at the first use, not by 'QShortcut(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QShortcut.
  - Qt tells when it has removed the C++ QShortcut. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's template 'parentWidget', whose one parameter has a default, is
    written by hand, as C++ calls it; Qt deprecates it.
  """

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
    Calls Qt's 'QString QShortcut::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#tr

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
    #  QString QShortcut::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN9QShortcut2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShortcut'
  #  The signals Qt declares in QShortcut, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('activated', 'activatedAmbiguously')

  #  A C++ QShortcut Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QShortcut'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QShortcut::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QShortcut::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QShortcut10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def key(self) -> QKeySequence:
    """
    Calls Qt's 'QKeySequence QShortcut::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#key

    Returns
    -------

    QKeySequence
      A new cute QKeySequence around the copy Qt gave back. Python owns it.
    """
    #  QKeySequence QShortcut::key() const
    address = self.uglySide.call('ritual_ZNK9QShortcut3keyEv')
    return QKeySequence._cuteOwning(address)

  def keys(self) -> QList[QKeySequence]:
    """
    Calls Qt's 'QList<QKeySequence> QShortcut::keys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#keys

    Returns
    -------

    QList[QKeySequence]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QKeySequence> QShortcut::keys() const
    address = self.uglySide.call('ritual_ZNK9QShortcut4keysEv')
    return QList[QKeySequence]._cuteOwning(address)

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QShortcut::isEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#isEnabled
    """
    #  bool QShortcut::isEnabled() const
    return self.uglySide.call('ritual_ZNK9QShortcut9isEnabledEv')

  def context(self) -> Qt.ShortcutContext:
    """
    Calls Qt's 'Qt::ShortcutContext QShortcut::context() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#context

    Returns
    -------

    Qt.ShortcutContext
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.ShortcutContext(number)' gives.
    """
    #  Qt::ShortcutContext QShortcut::context() const
    return Qt.ShortcutContext(self.uglySide.call(
        'ritual_ZNK9QShortcut7contextEv',
    ))

  def autoRepeat(self) -> bool:
    """
    Calls Qt's 'bool QShortcut::autoRepeat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#autoRepeat
    """
    #  bool QShortcut::autoRepeat() const
    return self.uglySide.call('ritual_ZNK9QShortcut10autoRepeatEv')

  def id(self) -> int:
    """
    Calls Qt's 'int QShortcut::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#id
    """
    #  int QShortcut::id() const
    return self.uglySide.call('ritual_ZNK9QShortcut2idEv')

  def whatsThis(self) -> str:
    """
    Calls Qt's 'QString QShortcut::whatsThis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#whatsThis

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QShortcut::whatsThis() const
    return self.uglySide.call('ritual_ZNK9QShortcut9whatsThisEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QKeySequence)
  def setKey(self, key: QKeySequence) -> None:
    """
    Calls Qt's 'void QShortcut::setKey(const QKeySequence &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#setKey

    Parameters
    ----------

    key : QKeySequence
      Passed on as a value: Qt reads the C++ QKeySequence, which stays
      Python's own.
    """
    #  void QShortcut::setKey(const QKeySequence &key)
    self.uglySide.call(
        'ritual_ZN9QShortcut6setKeyERK12QKeySequence', self._valueOf(key),
    )

  @overload(QKeySequence.StandardKey)
  def setKeys(self, key: QKeySequence.StandardKey) -> None:
    """
    Calls Qt's 'void QShortcut::setKeys(QKeySequence::StandardKey key)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#setKeys

    Parameters
    ----------

    key : QKeySequence.StandardKey
      Passed on as its number.
    """
    #  void QShortcut::setKeys(QKeySequence::StandardKey key)
    self.uglySide.call(
        'ritual_ZN9QShortcut7setKeysEN12QKeySequence11StandardKeyE',
        key.value,
    )

  @overload(QList[QKeySequence])
  def setKeys(self, keys: QList[QKeySequence]) -> None:
    """
    Calls Qt's 'void QShortcut::setKeys(const QList<QKeySequence> &keys)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#setKeys

    Parameters
    ----------

    keys : QList[QKeySequence]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QShortcut::setKeys(const QList<QKeySequence> &keys)
    self.uglySide.call(
        'ritual_ZN9QShortcut7setKeysERK5QListI12QKeySequenceE',
        self._valueOf(keys),
    )

  @overload(bool)
  def setEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QShortcut::setEnabled(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#setEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QShortcut::setEnabled(bool enable)
    self.uglySide.call('ritual_ZN9QShortcut10setEnabledEb', enable)

  @overload(Qt.ShortcutContext)
  def setContext(self, context: Qt.ShortcutContext) -> None:
    """
    Calls Qt's 'void QShortcut::setContext(Qt::ShortcutContext context)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#setContext

    Parameters
    ----------

    context : Qt.ShortcutContext
      Passed on as its number.
    """
    #  void QShortcut::setContext(Qt::ShortcutContext context)
    self.uglySide.call(
        'ritual_ZN9QShortcut10setContextEN2Qt15ShortcutContextE',
        context.value,
    )

  @overload(bool)
  def setAutoRepeat(self, on: bool) -> None:
    """
    Calls Qt's 'void QShortcut::setAutoRepeat(bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#setAutoRepeat

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QShortcut::setAutoRepeat(bool on)
    self.uglySide.call('ritual_ZN9QShortcut13setAutoRepeatEb', on)

  @overload(str)
  def setWhatsThis(self, text: str) -> None:
    """
    Calls Qt's 'void QShortcut::setWhatsThis(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#setWhatsThis

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QShortcut::setWhatsThis(const QString &text)
    self.uglySide.call('ritual_ZN9QShortcut12setWhatsThisERK7QString', text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'QShortcut::QShortcut(QObject *parent)' at once: Qt watches
    the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#QShortcut

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QShortcut::QShortcut(QObject *parent)
    self._noteCreation(QShortcut, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QShortcutC1EP7QObject', self._addressOf(parent),
    ))

  @overload(QKeySequence, QObject)
  @overload(QKeySequence, NoneType)
  @overload(QKeySequence, QObject, str)
  @overload(QKeySequence, QObject, NoneType)
  @overload(QKeySequence, NoneType, str)
  @overload(QKeySequence, NoneType, NoneType)
  @overload(QKeySequence, QObject, str, str)
  @overload(QKeySequence, QObject, str, NoneType)
  @overload(QKeySequence, QObject, NoneType, str)
  @overload(QKeySequence, QObject, NoneType, NoneType)
  @overload(QKeySequence, NoneType, str, str)
  @overload(QKeySequence, NoneType, str, NoneType)
  @overload(QKeySequence, NoneType, NoneType, str)
  @overload(QKeySequence, NoneType, NoneType, NoneType)
  @overload(QKeySequence, QObject, str, str, Qt.ShortcutContext)
  @overload(QKeySequence, QObject, str, NoneType, Qt.ShortcutContext)
  @overload(QKeySequence, QObject, NoneType, str, Qt.ShortcutContext)
  @overload(QKeySequence, QObject, NoneType, NoneType, Qt.ShortcutContext)
  @overload(QKeySequence, NoneType, str, str, Qt.ShortcutContext)
  @overload(QKeySequence, NoneType, str, NoneType, Qt.ShortcutContext)
  @overload(QKeySequence, NoneType, NoneType, str, Qt.ShortcutContext)
  @overload(QKeySequence, NoneType, NoneType, NoneType, Qt.ShortcutContext)
  def __init__(
      self,
      key: QKeySequence,
      parent: Optional[QObject],
      member: Optional[str] = None,
      ambiguousMember: Optional[str] = None,
      context: Qt.ShortcutContext = Qt.ShortcutContext.WindowShortcut,
  ) -> None:
    """
    Calls Qt's 'QShortcut::QShortcut(const QKeySequence &key, QObject
    *parent, const char *member, const char *ambiguousMember,
    Qt::ShortcutContext context)' at once: Qt watches the object from then
    on.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#QShortcut

    Parameters
    ----------

    key : QKeySequence
      Passed on as a value: Qt reads the C++ QKeySequence, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    ambiguousMember : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    context : Qt.ShortcutContext
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ShortcutContext.WindowShortcut.
    """
    #  QShortcut::QShortcut(const QKeySequence &key, QObject *parent, const
    #      char *member, const char *ambiguousMember, Qt::ShortcutContext
    #      context)
    self._noteCreation(QShortcut, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN9QShortcutC1ERK12QKeySequenceP7QObjectPKcS6_N2Qt15Shortcu'
        'tContextE',
        self._valueOf(key), self._addressOf(parent), self._bytesOf(member),
        self._bytesOf(ambiguousMember), context.value,
    ))

  @overload(QKeySequence.StandardKey, QObject)
  @overload(QKeySequence.StandardKey, NoneType)
  @overload(QKeySequence.StandardKey, QObject, str)
  @overload(QKeySequence.StandardKey, QObject, NoneType)
  @overload(QKeySequence.StandardKey, NoneType, str)
  @overload(QKeySequence.StandardKey, NoneType, NoneType)
  @overload(QKeySequence.StandardKey, QObject, str, str)
  @overload(QKeySequence.StandardKey, QObject, str, NoneType)
  @overload(QKeySequence.StandardKey, QObject, NoneType, str)
  @overload(QKeySequence.StandardKey, QObject, NoneType, NoneType)
  @overload(QKeySequence.StandardKey, NoneType, str, str)
  @overload(QKeySequence.StandardKey, NoneType, str, NoneType)
  @overload(QKeySequence.StandardKey, NoneType, NoneType, str)
  @overload(QKeySequence.StandardKey, NoneType, NoneType, NoneType)
  @overload(QKeySequence.StandardKey, QObject, str, str, Qt.ShortcutContext)
  @overload(
      QKeySequence.StandardKey, QObject, str, NoneType, Qt.ShortcutContext,
  )
  @overload(
      QKeySequence.StandardKey, QObject, NoneType, str, Qt.ShortcutContext,
  )
  @overload(
      QKeySequence.StandardKey, QObject, NoneType, NoneType,
      Qt.ShortcutContext,
  )
  @overload(QKeySequence.StandardKey, NoneType, str, str, Qt.ShortcutContext)
  @overload(
      QKeySequence.StandardKey, NoneType, str, NoneType, Qt.ShortcutContext,
  )
  @overload(
      QKeySequence.StandardKey, NoneType, NoneType, str, Qt.ShortcutContext,
  )
  @overload(
      QKeySequence.StandardKey, NoneType, NoneType, NoneType,
      Qt.ShortcutContext,
  )
  def __init__(
      self,
      key: QKeySequence.StandardKey,
      parent: Optional[QObject],
      member: Optional[str] = None,
      ambiguousMember: Optional[str] = None,
      context: Qt.ShortcutContext = Qt.ShortcutContext.WindowShortcut,
  ) -> None:
    """
    Calls Qt's 'QShortcut::QShortcut(QKeySequence::StandardKey key, QObject
    *parent, const char *member, const char *ambiguousMember,
    Qt::ShortcutContext context)' at once: Qt watches the object from then
    on.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#QShortcut

    Parameters
    ----------

    key : QKeySequence.StandardKey
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    ambiguousMember : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    context : Qt.ShortcutContext
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ShortcutContext.WindowShortcut.
    """
    #  QShortcut::QShortcut(QKeySequence::StandardKey key, QObject *parent,
    #      const char *member, const char *ambiguousMember,
    #      Qt::ShortcutContext context)
    self._noteCreation(QShortcut, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN9QShortcutC1EN12QKeySequence11StandardKeyEP7QObjectPKcS5_'
        'N2Qt15ShortcutContextE',
        key.value, self._addressOf(parent), self._bytesOf(member),
        self._bytesOf(ambiguousMember), context.value,
    ))

  @overload(QKeySequence, QObject, Callable)
  @overload(QKeySequence, QObject, Callable, Qt.ShortcutContext)
  @overload(QKeySequence, QObject, QObject, Callable)
  @overload(QKeySequence, QObject, QObject, Callable, Qt.ShortcutContext)
  @overload(QKeySequence, QObject, QObject, Callable, Callable)
  @overload(
      QKeySequence, QObject, QObject, Callable, Callable, Qt.ShortcutContext,
  )
  @overload(QKeySequence, QObject, QObject, Callable, QObject, Callable)
  @overload(
      QKeySequence, QObject, QObject, Callable, QObject, Callable,
      Qt.ShortcutContext,
  )
  @overload(QKeySequence.StandardKey, QObject, Callable)
  @overload(QKeySequence.StandardKey, QObject, Callable, Qt.ShortcutContext)
  @overload(QKeySequence.StandardKey, QObject, QObject, Callable)
  @overload(
      QKeySequence.StandardKey, QObject, QObject, Callable,
      Qt.ShortcutContext,
  )
  @overload(QKeySequence.StandardKey, QObject, QObject, Callable, Callable)
  @overload(
      QKeySequence.StandardKey, QObject, QObject, Callable, Callable,
      Qt.ShortcutContext,
  )
  @overload(
      QKeySequence.StandardKey, QObject, QObject, Callable, QObject,
      Callable,
  )
  @overload(
      QKeySequence.StandardKey, QObject, QObject, Callable, QObject,
      Callable, Qt.ShortcutContext,
  )
  def __init__(self, key: Any, parent: QObject, *args: Any) -> None:
    """
    Makes the shortcut and has it call a function, as Qt's templates do:
    'QShortcut(key, parent, function)', 'QShortcut(key, parent, object,
    function)', 'QShortcut(key, parent, object, function, other)' and
    'QShortcut(key, parent, object, function, object2, other)', each also
    with a 'Qt.ShortcutContext' at the end. Written by hand, as Qt's own
    lines: the first function is connected to 'activated', the second to
    'activatedAmbiguously'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#QShortcut-3

    Parameters
    ----------

    key : Union[QKeySequence, QKeySequence.StandardKey]
      The keys. For a 'StandardKey' they are all those the system has for it,
      as in Qt.

    parent : QObject
      The window, widget or other object the shortcut belongs to.

    args : Any
      The functions, called with nothing. With a QObject in front of one, it
      is called in the thread of that object, and no more once Qt has removed
      it; the second function goes with the object of the first where it has
      none of its own. Then, if wanted, where the shortcut is heard: it is
      'Qt.ShortcutContext.WindowShortcut' where left out.

    Raises
    ------

    TypeError
      A function cannot be connected. The C++ QShortcut is removed then.
    """
    where = Qt.ShortcutContext.WindowShortcut
    if isinstance(args[-1], Qt.ShortcutContext):
      *args, where = args
    QShortcut.__init__(self, key, parent, None, None, where)
    signals = [self.activatedAmbiguously, self.activated]
    context = None
    try:
      for each in args:
        if isinstance(each, QObject):
          context = each
        elif context is None:
          signals.pop().connect(each)
        else:
          self._connectIn(signals.pop(), context, each)
    except BaseException:
      QShortcut.deleteLater(self)
      raise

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

  def activated(self) -> None:
    """
    Calls Qt's 'void QShortcut::activated()'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#activated
    """
    #  void QShortcut::activated()
    self.uglySide.call('ritual_ZN9QShortcut9activatedEv')

  def activatedAmbiguously(self) -> None:
    """
    Calls Qt's 'void QShortcut::activatedAmbiguously()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshortcut.html#activatedAmbiguously
    """
    #  void QShortcut::activatedAmbiguously()
    self.uglySide.call('ritual_ZN9QShortcut20activatedAmbiguouslyEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QShortcut::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QShortcut::event(QEvent *e)
    ritual = 'ritual_ZN9QShortcut5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QShortcut5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  def parentWidget(self) -> Optional[QObject]:
    """
    Calls Qt's 'T QShortcut::parentWidget() const', of the template whose
    one parameter has a default, 'T = QWidget *', as C++ calls it: the
    parent, a widget, of the cute class it really is. Qt deprecates it
    since 6.0, in favor of 'parent()', which gives the same. Written by
    hand: a template is no single function the generator can call; the
    ritual, written by hand on 2026-11-25, takes it as
    'parentWidget<QObject *>()', so QtGui needs no QWidget.

    Qt's own words: https://doc.qt.io/qt-6/qshortcut-obsolete.html

    Returns
    -------

    Optional[QObject]
      The parent, or None for none.
    """
    #  QObject *QShortcut::parentWidget<QObject *>() const
    address = self.uglySide.call(
        'ritual_ZNK9QShortcut12parentWidgetIP7QObjectEET_v')
    return QObject._cuteAt(address)
