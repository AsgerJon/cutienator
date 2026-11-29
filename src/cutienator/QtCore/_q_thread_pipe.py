"""
QThreadPipe binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QThreadPipe to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QThreadPipe(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QThreadPipe: a plain Python object standing in front
  of one C++ QThreadPipe.

  C++ hands a QThreadPipe around as a copy, so every C++ QThreadPipe behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QThreadPipe that has a ritual and that Python can
  call so far, 1 name in all: 'wakeUp'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QThreadPipe that Python can
  read are attributes, 1 in all: 'wakeUps'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QThreadPipe::~QThreadPipe()': the destructor: Python removes its
    C++ QThreadPipe by it, and has no other use for it.
  - Qt's 'pollfd QThreadPipe::prepare() const': gives a type Python has no
    way to take yet.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QThreadPipe is created at the first use, not by
    'QThreadPipe(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QThreadPipe back gives a copy the ritual made for
    Python, in a new cute QThreadPipe.
  - Each name of Qt's QThreadPipe that has no cute function yet, 'check',
    'init', 'prepare', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QThreadPipe'

  #  Qt's '~QThreadPipe()'. Naming it makes this a value class: Python owns
  #  every C++ QThreadPipe behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QThreadPipeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QThreadPipe, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  wakeUps = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wakeUps.GET
  def _getWakeUps(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QThreadPipe::wakeUps' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QThreadPipe. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QThreadPipe::wakeUps
    address = self.uglySide.call('ritual_get_11QThreadPipe7wakeUps')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wakeUps.SET
  def _setWakeUps(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QThreadPipe::wakeUps'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('wakeUps', value, QAtomicInt)
    #  writes the data member QAtomicInt QThreadPipe::wakeUps
    self.uglySide.call(
        'ritual_set_11QThreadPipe7wakeUps', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QThreadPipe:
    """
    Gives a new QThreadPipe made by Qt's copy constructor: a C++ QThreadPipe
    of its own, which Python owns, holding what this one holds.
    """
    return QThreadPipe(self)

  def __deepcopy__(self, memo: dict) -> QThreadPipe:
    """As '__copy__': C++ copies a QThreadPipe whole."""
    return QThreadPipe(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QThreadPipe::QThreadPipe()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qthreadpipe.html#QThreadPipe
    """
    #  QThreadPipe::QThreadPipe()
    self._noteCreation(QThreadPipe, lambda: Rituals.call(
        'ritual_ZN11QThreadPipeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QThreadPipe) -> None:
    """
    Notes what was given, for Qt's 'QThreadPipe::QThreadPipe(const
    QThreadPipe &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qthreadpipe.html#QThreadPipe

    Parameters
    ----------

    other : QThreadPipe
      Passed on as a value: Qt reads the C++ QThreadPipe, which stays
      Python's own.
    """
    #  QThreadPipe::QThreadPipe(const QThreadPipe &other)
    self._noteCreation(QThreadPipe, lambda: Rituals.call(
        'ritual_ZN11QThreadPipeC1ERKS_', self._valueOf(other),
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

  def wakeUp(self) -> None:
    """
    Calls Qt's 'void QThreadPipe::wakeUp()'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadpipe.html#wakeUp
    """
    #  void QThreadPipe::wakeUp()
    self.uglySide.call('ritual_ZN11QThreadPipe6wakeUpEv')

  @staticmethod
  def check(*__, **_) -> Never:
    """
    Qt's 'int QThreadPipe::check(const pollfd &pfd)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'UsingEventfd'.
    """
    raise NotImplementedError(
        "'QThreadPipe.check' has no cute function yet. Qt's 'int "
        "QThreadPipe::check(const pollfd &pfd)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'UsingEventfd'.")

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'bool QThreadPipe::init()': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'UsingEventfd'.
    """
    raise NotImplementedError(
        "'QThreadPipe.init' has no cute function yet. Qt's 'bool "
        "QThreadPipe::init()': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'UsingEventfd'.")

  @staticmethod
  def prepare(*__, **_) -> Never:
    """
    Qt's 'pollfd QThreadPipe::prepare() const': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QThreadPipe.prepare' has no cute function yet. Qt's 'pollfd "
        "QThreadPipe::prepare() const': gives a type Python has no way to "
        "take yet.")
