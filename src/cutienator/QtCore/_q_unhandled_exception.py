"""
QUnhandledException binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qexception.h, Qt 6.12.0. Changes made here are lost, save
#  'exception', written by hand on 2026-12-06, and 'raise_', written by hand
#  on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QUnhandledException(QException):
  """
  The cute side of Qt's QUnhandledException: a plain Python object standing
  in front of one C++ QUnhandledException.

  It is built on the cute 'QException', as Qt's QUnhandledException is built
  on Qt's QException, and has everything that class has.

  C++ hands a QUnhandledException around as a copy, so every C++
  QUnhandledException behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUnhandledException that has a ritual and that
  Python can call so far, 4 names in all: 'swap', 'raise_', 'clone',
  'exception'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUnhandledException::QUnhandledException(std::exception_ptr
    exception)': takes a type Python has no way to hand over yet.
  - Qt's 'QUnhandledException::~QUnhandledException()': the destructor:
    Python removes its C++ QUnhandledException by it, and has no other use
    for it.
  - Qt's 'QUnhandledException::QUnhandledException(QUnhandledException
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QUnhandledException
    &QUnhandledException::operator=(QUnhandledException &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QUnhandledException &QUnhandledException::operator=(const
    QUnhandledException &other)': assignment: Python binds a name and has no
    operator for it.

  What to expect
  --------------

  - The C++ QUnhandledException is created at the first use, not by
    'QUnhandledException(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUnhandledException back gives a copy the ritual made
    for Python, in a new cute QUnhandledException.
  - Qt's function giving a std::exception_ptr, 'exception', is written by
    hand: an exception of C++ is no object Python can hold, and 'exception()'
    gives a Python exception standing for it, a 'RuntimeError' holding the
    words of its 'what()', or None where there is none.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUnhandledException'

  #  Qt's '~QUnhandledException()'. Naming it makes this a value class:
  #  Python owns every C++ QUnhandledException behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QUnhandledExceptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QUnhandledException]:
    """
    Calls Qt's 'QUnhandledException *QUnhandledException::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qunhandledexception.html#clone

    Returns
    -------

    Optional[QUnhandledException]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QUnhandledException *QUnhandledException::clone() const
    address = self.uglySide.call('ritual_ZNK19QUnhandledException5cloneEv')
    return QUnhandledException._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUnhandledException:
    """
    Gives a new QUnhandledException made by Qt's copy constructor: a C++
    QUnhandledException of its own, which Python owns, holding what this one
    holds.
    """
    return QUnhandledException(self)

  def __deepcopy__(self, memo: dict) -> QUnhandledException:
    """As '__copy__': C++ copies a QUnhandledException whole."""
    return QUnhandledException(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QUnhandledException) -> None:
    """
    Calls Qt's 'QUnhandledException::QUnhandledException(const
    QUnhandledException &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qunhandledexception.html#QUnhandledException

    Parameters
    ----------

    other : QUnhandledException
      Passed on as a value: Qt reads the C++ QUnhandledException, which stays
      Python's own.
    """
    #  QUnhandledException::QUnhandledException(const QUnhandledException
    #      &other)
    self._noteCreation(QUnhandledException, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QUnhandledExceptionC1ERKS_',
        self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QUnhandledException) -> None:
    """
    Calls Qt's 'void QUnhandledException::swap(QUnhandledException &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qunhandledexception.html#swap

    Parameters
    ----------

    other : QUnhandledException
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QUnhandledException::swap(QUnhandledException &other)
    self.uglySide.call(
        'ritual_ZN19QUnhandledException4swapERS_', self._valueOf(other),
    )

  def raise_(self) -> Never:
    """
    Stands for Qt's 'void QUnhandledException::raise() const', which throws
    the exception in C++. Nothing C++ throws gets through Python, whose
    program ends of it, so what 'exception()' gives is raised in its place.
    Written by hand on 2026-12-23 (the ledger's P247).

    Qt's own words: https://doc.qt.io/qt-6/qunhandledexception.html#raise

    Raises
    ------

    RuntimeError
      Always, with the words of the exception of C++ this one carries.
    """
    held = QUnhandledException.exception(self)
    raise held or RuntimeError('%r was raised.' % (self,))

  def exception(self) -> Optional[BaseException]:
    """
    Calls Qt's 'std::exception_ptr QUnhandledException::exception()
    const': the exception of C++ this one carries, which C++ code Qt ran
    for a QFuture threw and which was no QException. An exception of C++
    is no object Python can hold, so it is given as a Python exception
    standing for it, which Python may raise: a 'RuntimeError' holding the
    words of its 'what()', where it is of a class built on
    std::exception, or one saying it has none, where it is anything else
    C++ can throw. Written by hand: two rituals written by hand throw what
    the std::exception_ptr of Qt's function holds again, inside C++, and
    catch it, which is the only way C++ has to look into one; nothing
    thrown leaves them.

    Qt's own words: https://doc.qt.io/qt-6/qunhandledexception.html#exception

    Returns
    -------

    Optional[BaseException]
      A new 'RuntimeError' standing for the exception, or None where this
      one carries none, as one Qt made without an exception.
    """
    #  std::exception_ptr QUnhandledException::exception() const
    kind = self.uglySide.call('ritual_cute_unhandled_exception_kind')
    if kind == 0:
      return None
    if kind == 1:
      return RuntimeError(
          self.uglySide.call('ritual_cute_unhandled_exception_what'))
    infoSpec = """C++ threw something of a class not built on
    std::exception, which has no words to give."""
    return RuntimeError(' '.join(infoSpec.split()))
