"""
QtPrivate::ExceptionStore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qexception.h, Qt 6.12.0. Changes made here are lost, save
#  'exception', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QException
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QException = WAIT['QException']


class ExceptionStore(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::ExceptionStore: a plain Python object
  standing in front of one C++ QtPrivate::ExceptionStore.

  C++ hands a QtPrivate::ExceptionStore around as a copy, so every C++
  QtPrivate::ExceptionStore behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::ExceptionStore that has a ritual and that
  Python can call so far, 5 names in all: 'setException', 'hasException',
  'throwPossibleException', 'rethrowException', 'exception'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QtPrivate::ExceptionStore::setException(std::exception_ptr
    e)': takes a type Python has no way to hand over yet.
  - Qt's 'QtPrivate::ExceptionStore::~ExceptionStore()': the destructor:
    Python removes its C++ QtPrivate::ExceptionStore by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtPrivate::ExceptionStore is created at the first use, not by
    'QtPrivate::ExceptionStore(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::ExceptionStore back gives a copy the
    ritual made for Python, in a new cute QtPrivate::ExceptionStore.
  - Qt's 'exception', which gives a 'std::exception_ptr', is written by
    hand, on the hand ritual 'ritual_cute_exception_store_exception': it
    gives the exception the store holds, a copy Python owns, as a cute
    QException of its own class, or None where it holds none; see
    'exception'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::ExceptionStore'

  #  Qt's '~QtPrivate::ExceptionStore()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::ExceptionStore behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate14ExceptionStoreD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hasException(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ExceptionStore::hasException() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-exceptionstore.html#hasException
    """
    #  bool QtPrivate::ExceptionStore::hasException() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate14ExceptionStore12hasExceptionEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QException)
  def setException(self, e: QException) -> None:
    """
    Calls Qt's 'void QtPrivate::ExceptionStore::setException(const QException
    &e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-exceptionstore.html#setException

    Parameters
    ----------

    e : QException
      Passed on as a value: Qt reads the C++ QException, which stays Python's
      own.
    """
    #  void QtPrivate::ExceptionStore::setException(const QException &e)
    self.uglySide.call(
        'ritual_ZN9QtPrivate14ExceptionStore12setExceptionERK10QException',
        self._valueOf(e),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ExceptionStore:
    """
    Gives a new QtPrivate::ExceptionStore made by Qt's copy constructor: a
    C++ QtPrivate::ExceptionStore of its own, which Python owns, holding what
    this one holds.
    """
    return ExceptionStore(self)

  def __deepcopy__(self, memo: dict) -> ExceptionStore:
    """As '__copy__': C++ copies a QtPrivate::ExceptionStore whole."""
    return ExceptionStore(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ExceptionStore::ExceptionStore()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-exceptionstore.html#ExceptionStore
    """
    #  QtPrivate::ExceptionStore::ExceptionStore()
    self._noteCreation(ExceptionStore, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14ExceptionStoreC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ExceptionStore) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ExceptionStore::ExceptionStore(const
    QtPrivate::ExceptionStore &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-exceptionstore.html#ExceptionStore

    Parameters
    ----------

    other : ExceptionStore
      Passed on as a value: Qt reads the C++ QtPrivate::ExceptionStore, which
      stays Python's own.
    """
    #  QtPrivate::ExceptionStore::ExceptionStore(const
    #      QtPrivate::ExceptionStore &other)
    self._noteCreation(ExceptionStore, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14ExceptionStoreC1ERKS0_',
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

  def throwPossibleException(self) -> None:
    """
    Calls Qt's 'void QtPrivate::ExceptionStore::throwPossibleException()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-exceptionstore.html
    """
    #  void QtPrivate::ExceptionStore::throwPossibleException()
    self.uglySide.call(
        'ritual_ZN9QtPrivate14ExceptionStore22throwPossibleExceptionEv',
    )

  def rethrowException(self) -> None:
    """
    Calls Qt's 'void QtPrivate::ExceptionStore::rethrowException() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-exceptionstore.html#rethrowException
    """
    #  void QtPrivate::ExceptionStore::rethrowException() const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate14ExceptionStore16rethrowExceptionEv',
    )

  def exception(self) -> Optional[QException]:
    """
    Gives the exception the store holds, as Qt's 'std::exception_ptr
    QtPrivate::ExceptionStore::exception() const'. Written by hand, on the
    hand ritual 'ritual_cute_exception_store_exception': a
    'std::exception_ptr' is C++'s pointer to an exception, which in Python
    is the exception object itself. C++ opens one only by throwing it
    again, which the ritual does and catches at once.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-exceptionstore.html#exception

    Returns
    -------

    Optional[QException]
      None where the store holds no exception. A QException as the copy
      Qt's 'clone' makes of it, in a new cute object of its class,
      QUnhandledException for one, QException for any other; Python owns
      it. An exception of C++ that is no QException comes in a new
      QUnhandledException holding it, as Qt's QtConcurrent wraps such an
      exception.
    """
    import ctypes
    unhandled = ctypes.c_bool(False)
    #  std::exception_ptr QtPrivate::ExceptionStore::exception() const
    address = self.uglySide.call(
        'ritual_cute_exception_store_exception',
        ctypes.addressof(unhandled),
    )
    if address is None:
      return None
    if unhandled.value:
      from . import QUnhandledException
      return QUnhandledException._cuteOwning(address)
    from . import QException
    return QException._cuteOwning(address)
