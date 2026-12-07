"""
QEventLoopLocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qeventloop.h, Qt 6.12.0. Changes made here are lost, save 'visit',
#  written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QEventLoop, QThread
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventLoop = WAIT['QEventLoop']
  QThread = WAIT['QThread']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEventLoopLocker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QEventLoopLocker: a plain Python object standing in
  front of one C++ QEventLoopLocker.

  What exists
  -----------

  Every function of Qt's QEventLoopLocker that has a ritual and that Python
  can call so far, 3 names in all: 'swap', 'type', 'pointer'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QEventLoopLocker that Python can read are attributes, 1 in all: 'p'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEventLoopLocker::~QEventLoopLocker()': the destructor: Python
    never removes a C++ QEventLoopLocker.
  - Qt's 'QEventLoopLocker::QEventLoopLocker(QEventLoopLocker &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QEventLoopLocker &QEventLoopLocker::operator=(QEventLoopLocker
    &&other)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 2 forbidden; 1 a template; 1 leans on
  'void QEventLoopLocker.

  What to expect
  --------------

  - The C++ QEventLoopLocker is created at the first use, not by
    'QEventLoopLocker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QEventLoopLocker.
  - Qt's template taking a functor, 'visit', is written by hand, in Python
    as Qt's lines and on no ritual of its own: any callable of Python is
    taken, as 'visit(func)', and called at once with the QEventLoop, the
    QThread or the QCoreApplication the locker operates on.
  """

  #  The enums Qt writes inside QEventLoopLocker, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QEventLoopLocker::Type' of Qt, with the 3 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    EventLoop = Kee[int](0)
    Thread = Kee[int](1)
    Application = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventLoopLocker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEventLoopLocker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  p = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @p.GET
  def _getP(self) -> int:
    """
    Reads Qt's data member 'quintptr QEventLoopLocker::p'.
    """
    #  reads the data member quintptr QEventLoopLocker::p
    return self.uglySide.call('ritual_get_16QEventLoopLocker1p')

  def type(self) -> Type:
    """
    Calls Qt's 'Type QEventLoopLocker::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qeventlooplocker.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QEventLoopLocker::type() const
    return QEventLoopLocker.Type(self.uglySide.call(
        'ritual_ZNK16QEventLoopLocker4typeEv',
    ))

  def pointer(self) -> Optional[int]:
    """
    Calls Qt's 'void *QEventLoopLocker::pointer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qeventlooplocker.html#pointer

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QEventLoopLocker::pointer() const
    return self.uglySide.call('ritual_ZNK16QEventLoopLocker7pointerEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @p.SET
  def _setP(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QEventLoopLocker::p'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('p', value, int)
    #  writes the data member quintptr QEventLoopLocker::p
    self.uglySide.call('ritual_set_16QEventLoopLocker1p', value)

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
    Notes what was given, for Qt's 'QEventLoopLocker::QEventLoopLocker()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventlooplocker.html#QEventLoopLocker
    """
    #  QEventLoopLocker::QEventLoopLocker()
    self._noteCreation(QEventLoopLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QEventLoopLockerC1Ev',
    ))

  @overload(QEventLoop)
  @overload(NoneType)
  def __init__(self, loop: Optional[QEventLoop]) -> None:
    """
    Notes what was given, for Qt's
    'QEventLoopLocker::QEventLoopLocker(QEventLoop *loop)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventlooplocker.html#QEventLoopLocker

    Parameters
    ----------

    loop : Optional[QEventLoop]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QEventLoopLocker::QEventLoopLocker(QEventLoop *loop)
    self._noteCreation(QEventLoopLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QEventLoopLockerC1EP10QEventLoop',
        self._addressOf(loop),
    ))

  @overload(QThread)
  def __init__(self, thread: Optional[QThread]) -> None:
    """
    Notes what was given, for Qt's
    'QEventLoopLocker::QEventLoopLocker(QThread *thread)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventlooplocker.html#QEventLoopLocker

    Parameters
    ----------

    thread : Optional[QThread]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QEventLoopLocker::QEventLoopLocker(QThread *thread)
    self._noteCreation(QEventLoopLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QEventLoopLockerC1EP7QThread',
        self._addressOf(thread),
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

  @overload(THIS)
  def swap(self, other: QEventLoopLocker) -> None:
    """
    Calls Qt's 'void QEventLoopLocker::swap(QEventLoopLocker &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qeventlooplocker.html#swap

    Parameters
    ----------

    other : QEventLoopLocker
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QEventLoopLocker::swap(QEventLoopLocker &other)
    self.uglySide.call(
        'ritual_ZN16QEventLoopLocker4swapERS_', self._addressOf(other),
    )

  @overload(Callable)
  def visit(self, func: Callable) -> None:
    """
    Calls a function with what the locker operates on, as Qt's template
    'void QEventLoopLocker::visit(Func func) const' does: the QEventLoop,
    the QThread or the QCoreApplication the locker was made for, as an
    object of its cute class. Qt's own constructor and destructor use it
    to count the lockers of that object. Written by hand, in Python as
    Qt's lines, on 'pointer' and 'type': Qt writes the template in its
    source file alone, so its library offers none to call.

    The function is called before 'visit' returns, and not kept. What it
    raises is raised from 'visit', and what it gives is let go, as the
    functor of C++ gives nothing.

    Qt's own words: Qt documents no private function.

    Parameters
    ----------

    func : Callable
      Called with the one object. Not called where the locker operates
      on nothing, as one made for None or one moved from.

    Raises
    ------

    RuntimeError
      'type' gives a member without a name, which C++ calls unreachable.
    """
    from . import QCoreApplication, QEventLoop, QThread
    address = self.pointer()
    if not address:
      return
    kinds = {
        QEventLoopLocker.Type.EventLoop: QEventLoop,
        QEventLoopLocker.Type.Thread: QThread,
        QEventLoopLocker.Type.Application: QCoreApplication,
    }
    kind = self.type()
    if kind not in kinds:
      infoSpec = """The QEventLoopLocker says it operates on a '%r',
      which Qt has no object for."""
      raise RuntimeError(' '.join((infoSpec % (kind,)).split()))
    func(kinds[kind]._cuteAt(address))
