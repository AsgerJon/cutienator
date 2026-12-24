"""
QFuture stands for the futures of Qt, of every type of result.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-07, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt's QFuture is a class template, a
#  pattern for classes, which ClassGenerator does not read. 'takeResult'
#  written by hand on 2026-12-12, and the docstrings of the functions that
#  stay stubs made to say the road to each. '__copy__' and '__deepcopy__'
#  written by hand on 2026-12-14, and 'begin', 'constBegin', 'end',
#  'constEnd', '_futureIterator' and the class 'const_iterator' the same
#  day (the ledger's P56). 'then', 'onFailed' and 'onCanceled' written by
#  hand on 2026-12-14 (the ledger's P90), stubs before, with '_futureGoOn',
#  '_futureKeep', '_futureCallForQt' and '_futureLetGoForQt'.
from __future__ import annotations

import ctypes
import inspect
import itertools
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtFuture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, Never, Optional, Tuple

  from . import QFutureInterfaceBase, QObject, QThreadPool
else:
  #  The cute classes this file names and is not built on. Each is brought
  #  in by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QObject = WAIT['QObject']
  QThreadPool = WAIT['QThreadPool']


class QFuture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFuture<T>: a plain Python object standing in
  front of one C++ QFuture, the result of work that may still be running,
  as 'QHelpEngineCore.requestIndex' gives it:

    future = engine.requestIndex('')
    future.waitForFinished()
    future.isFinished(), future.resultCount()
    names = future.result()

  C++ has one class for each type of result: QFuture<QStringList> is one,
  QFuture<void> another. Python has this one class for all of them. Each
  QFuture knows the type of its results: the function of Qt that gave it
  told it, and Qt's functions on the results ('result', 'resultAt',
  'results') give them as that function's cute class gives them. A
  QFuture Python makes itself, 'QFuture()' or 'QFuture(other)', is Qt's
  QFuture<void>, which gives no results.

  This file is written by hand on 2026-12-07; so are its rituals, in
  'q_future.cpp' for what does not depend on the type of the results and
  for QFuture<void>, and in the ritual file of each function giving a
  QFuture for its type.

  What exists
  -----------

  Every function of Qt's QFuture that Python can call so far, 35 names in
  all: 'then', 'onFailed', 'onCanceled', which take a function of Python,
  'begin', 'constBegin', 'end', 'constEnd', which give the class
  'const_iterator' written inside this one, 'takeResult', 'cancel',
  'isCanceled', 'cancelChain', 'setPaused',
  'isPaused', 'togglePaused', 'pause', 'isSuspending', 'isSuspended',
  'setSuspended', 'suspend', 'resume', 'toggleSuspended', 'isStarted',
  'isFinished', 'isRunning', 'resultCount', 'progressValue',
  'progressMinimum', 'progressMaximum', 'progressText', 'waitForFinished',
  'result', 'resultAt', 'isResultReadyAt', 'results', 'isValid'. It can be
  made from Python, in 2 ways; see '__init__'. 'QFutureInterfaceBase.get'
  takes a QFuture of any type.

  What has no cute function, and why
  ----------------------------------

  - Qt's 'unwrap': only for a QFuture of a QFuture, which no function of
    Qt gives.
  - Of Qt's 'then', 'onFailed' and 'onCanceled', a QFuture of the type
    the function gives: they are function templates taking a function of
    C++, whose QFuture is of the type that function gives, and a function
    of Python has no type of C++. Each gives a QFuture<void>, and what
    the function gives back is not used; see 'What to expect'.
  - Of Qt's class 'const_iterator', the iterator of C++ over the
    results, the steps back ('--it', 'it - n'): the rituals of each type
    of result step on alone. See the class.
  - Qt's copy and move constructors, its 'operator=' and its destructor:
    Python holds one C++ QFuture for each cute one and removes it when
    the cute object goes; 'QFuture(other)' gives a QFuture<void> sharing
    the state of 'other'. Qt's constructors marked internal, of a
    QFutureInterface: Qt's own inner workings.
  - Qt's 'results' of a QFuture whose results are smart pointers, as
    QFuture<std::shared_ptr<QHelpContentItem>>: the list of them has no
    cute class yet, and 'results' raises 'NotImplementedError'; 'result'
    and 'resultAt' give each result.

  What to expect
  --------------

  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - Python owns the C++ QFuture behind a cute one, a copy, and removes it
    when the cute object goes. A copy of a QFuture shares the one state
    of the work: the work goes on, and other copies see it.
  - 'result', 'resultAt', 'isResultReadyAt' and 'results' of a
    QFuture<void> are refused with 'TypeError', as C++ declares none of
    them for it.
  - 'resultAt' waits, as Qt's does, for the result at the index, or for
    the work to end. Where the work ended with no result there, it
    raises 'IndexError', where Qt's would read past its results; a
    negative index raises 'IndexError' and one outside what an 'int' of
    C++ holds 'OverflowError'.
  - 'takeResult', written by hand on 2026-12-12, calls, in the ritual
    file of the function that gave the future,
    'ritual_cute_future_take_result_<tag>', one more ritual for each type
    of result; it raises 'NotImplementedError' where that ritual file does
    not have it yet.
  - Where the work ended with an exception of C++, Qt throws it again
    from 'waitForFinished', 'result', 'resultAt', 'results' and
    'takeResult'. An exception of C++ cannot cross into Python: those
    raise 'RuntimeError' instead.
  - 'then', 'onFailed' and 'onCanceled', written by hand on 2026-12-14
    (the ledger's P90), take a function of Python, which Qt calls once:
    'then' with this QFuture, once its work has ended with its results;
    'onFailed' with nothing, where it ended with an exception of C++;
    'onCanceled' with nothing, where it was canceled. Each gives a
    QFuture<void>, the next to go on from, as
    'future.then(show).onFailed(tell)'; what the function gives back is
    not used. Qt calls the function in the thread that ends the work, at
    once where the work has ended already, or in the thread of a QObject
    or of a QThreadPool handed first. What it raises in that of a pool is
    raised by 'waitForFinished', or else out of 'app.exec()'; see
    'RaisedElsewhere'.
  """

  class const_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFuture<T>::const_iterator: a plain Python
    object standing in front of one, which stands at a result of a
    QFuture and steps on to the next. 'begin', 'constBegin', 'end' and
    'constEnd' of the QFuture give it. Written by hand on 2026-12-14 (the
    ledger's P56), on rituals written by hand on 2026-12-12; no class run
    writes it.

    As C++ has one QFuture<T> for each type of result, it has one
    'const_iterator' for each, and Python has this one class for all of
    them: each iterator knows its QFuture, and runs the rituals of the
    type of its results, 'ritual_cute_future_iterator_..._<tag>', in the
    ritual file of the function that gave the future. Python owns the C++
    iterator behind a cute one, made for it by a ritual, and removes it
    when the cute object goes. It holds the QFuture that gave it, which so
    lives at least as long.

    What exists
    -----------

    - 'it[0]', C++'s '*it': the result the iterator stands at, a copy, as
      'QFuture.resultAt' gives it. 'it[n]' is the result 'n' steps on, as
      C++'s '*std::next(it, n)'.
    - 'it += n' steps this one, 'n' times Qt's '++it', so C++'s '++it' is
      'it += 1'.
    - 'it + n' and 'n + it': a new iterator 'n' steps on, as C++'s
      'std::next(it, n)'; 'it + 0' is a copy of the iterator.
    - 'it == other' and 'it != other', as C++ compares them: whether both
      stand at the same place among the results.
    - 'for result in it': each result from the one it stands at to the
      last, as C++'s 'for (; it != future.end(); ++it)' reads them; the
      iterator itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QFuture gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - Qt's iterator waits as it steps, as 'resultAt' does: for the next
      result, or for the end of the work. A step from the last result,
      or from the end, stands at the end.
    - Where no result is to read, at the end or after 'takeResult' took
      the results out of the future, 'it[n]' raises 'IndexError', where
      Qt's would read past the results.
    - Where the work ended with an exception of C++, Qt throws it again
      from a step, and the step raises 'RuntimeError'.
    - Qt's iterator steps back as well, '--it', 'it - n' and 'it -= n'.
      The rituals written step on alone, so a step back raises
      'NotImplementedError', naming the road: a ritual
      'ritual_cute_future_iterator_back_<tag>' for each type of result,
      beside the others.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables

    #  Fallback Variables

    #  Private Variables
    #  The cute QFuture whose results the iterator reads, which tells it
    #  the part and the tag of its rituals and how a result is read; see
    #  '_cuteIterator'.
    __iterator_future__ = None

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @classmethod
    def _cuteIterator(cls, future: QFuture, address: int) -> Any:
      """Gives a new cute iterator around a C++ QFuture<T>::const_iterator
      a ritual has just made for Python, of the results of 'future'.
      Python owns it and removes it by the ritual of the type of the
      results, 'ritual_cute_future_iterator_drop_<tag>'; it holds
      'future', which C++'s iterator reads for as long as it lives."""
      cuteSide = cls.__new__(cls)
      ugly = cls._createUgly()
      ugly.setAddress(address)
      ugly.setDeleteRitual(
          'ritual_cute_future_iterator_drop_%s' % future.__future_tag__)
      ugly.setCuteSide(cuteSide)
      cuteSide.__ugly_side__ = ugly
      cuteSide.__iterator_future__ = future
      cuteSide._standOn(future)
      return cuteSide

    def _iteratorCall(self, name: str, *args: Any) -> Any:
      """Runs the ritual 'ritual_cute_future_iterator_<name>_<tag>' of
      the type of the results on the C++ iterator."""
      future = self.__iterator_future__
      ritual = 'ritual_cute_future_iterator_%s_%s' % (
          name, future.__future_tag__)
      return Rituals.callFrom(
          future.__future_part__, ritual, self.uglySide.getAddress(), *args)

    def _iteratorStep(self, n: int) -> None:
      """Steps the C++ iterator 'n' times on by Qt's 'operator++()',
      which waits for each result.

      Raises
      ------

      NotImplementedError
        'n' is below 0: the rituals written step on alone.

      RuntimeError
        The work ended with an exception of C++, which Qt threw again."""
      if n < 0:
        infoSpec = """A step back of a 'QFuture.const_iterator' has no
        ritual yet: Qt's 'const_iterator &const_iterator::operator--()'
        wants a ritual 'ritual_cute_future_iterator_back_%s', beside
        'ritual_cute_future_iterator_step_%s', in the ritual file of the
        function that gave the future. 'QFuture.resultAt' reads any
        result by its place."""
        tag = self.__iterator_future__.__future_tag__
        raise NotImplementedError(' '.join((infoSpec % (tag, tag)).split()))
      for _ in range(n):
        #  const_iterator &const_iterator::operator++()
        if not self._iteratorCall('step'):
          self.__iterator_future__._futureRaiseThrown(
              'const_iterator::operator++')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __getitem__(self, n: int) -> Any:
      """
      Calls Qt's 'const T &QFuture<T>::const_iterator::operator*() const':
      the result 'n' steps on from where the iterator stands, as C++'s
      '*std::next(it, n)'; 'it[0]' is the one it stands at, C++'s '*it'.

      Parameters
      ----------

      n : int
        How many steps on, 0 or more.

      Returns
      -------

      Any
        A copy of the result, as 'QFuture.resultAt' gives it.

      Raises
      ------

      IndexError
        No result is there to read: the iterator stands at the end
        there, or the results were taken out of the future.

      NotImplementedError
        'n' is below 0; see the class.
      """
      future = self.__iterator_future__
      walker = self + n if n else self
      #  const T &const_iterator::operator*() const
      address = walker._iteratorCall('read', future.uglySide.getAddress())
      if address is None:
        infoSpec = """No result of the QFuture is there to read: the
        iterator stands at the end %d step(s) on, or the results were
        taken out of the future."""
        raise IndexError(' '.join((infoSpec % n).split()))
      return future.__future_read__(address)

    @overload(THIS)
    def __eq__(self, other: QFuture.const_iterator) -> bool:
      """
      Calls Qt's 'bool QFuture<T>::const_iterator::operator==(const
      const_iterator &other) const': whether both stand at the same place
      among the results. Two iterators of futures of different types of
      result are never equal: C++ does not compare them at all.

      Parameters
      ----------

      other : QFuture.const_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      mine, theirs = self.__iterator_future__, other.__iterator_future__
      if mine.__future_tag__ != theirs.__future_tag__:
        return False
      #  bool const_iterator::operator==(const const_iterator &other) const
      return self._iteratorCall('equal', other.uglySide.getAddress())

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, other: QFuture.const_iterator) -> bool:
      """
      Calls Qt's 'bool QFuture<T>::const_iterator::operator!=(const
      const_iterator &other) const', which is '!(*this == other)': on the
      ritual of '__eq__'.

      Parameters
      ----------

      other : QFuture.const_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      return not self == other

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, n: int) -> QFuture.const_iterator:
      """
      Gives a new iterator 'n' steps on, as C++'s 'std::next(it, n)',
      which runs Qt's 'operator++()' 'n' times on a copy: Qt's copy
      constructor of the iterator, then the steps. 'it + 0' is a copy of
      the iterator. It holds the QFuture this one holds.

      Parameters
      ----------

      n : int
        How many steps on, 0 or more.

      Returns
      -------

      QFuture.const_iterator
        A new cute iterator around the one the ritual made. Python owns
        it.

      Raises
      ------

      NotImplementedError
        'n' is below 0; see the class.

      RuntimeError
        The work ended with an exception of C++, which Qt threw again.
      """
      if n < 0:
        self._iteratorStep(n)
      #  const_iterator::const_iterator(const const_iterator &other)
      address = self._iteratorCall('copy')
      made = QFuture.const_iterator._cuteIterator(
          self.__iterator_future__, address)
      made._iteratorStep(n)
      return made

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __radd__(self, n: int) -> QFuture.const_iterator:
      """Gives a new iterator 'n' steps on, C++'s 'n + it'; see
      '__add__'."""
      return self + n

    @overload.fallback
    def __radd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, n: int) -> QFuture.const_iterator:
      """Gives a new iterator 'n' steps back, C++'s 'it - n', which is
      'it + (-n)': so with 'n' above 0 it raises 'NotImplementedError',
      as the rituals written step on alone; see the class."""
      return self + (-n)

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, n: int) -> QFuture.const_iterator:
      """
      Steps this iterator 'n' times on by Qt's 'const_iterator
      &QFuture<T>::const_iterator::operator++()', which waits for each
      result, as C++'s 'std::advance(it, n)': C++'s '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        How many steps on, 0 or more.

      Raises
      ------

      NotImplementedError
        'n' is below 0; see the class.

      RuntimeError
        The work ended with an exception of C++, which Qt threw again.
      """
      self._iteratorStep(n)
      return self

    @overload.fallback
    def __iadd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __isub__(self, n: int) -> QFuture.const_iterator:
      """Steps this iterator 'n' times back, C++'s 'it -= n', which is
      'it += -n': so with 'n' above 0 it raises 'NotImplementedError',
      as the rituals written step on alone; see the class."""
      self._iteratorStep(-n)
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    def __iter__(self) -> Iterator[Any]:
      """Gives each result from the one the iterator stands at to the
      last, as C++'s 'for (; it != future.end(); ++it)' reads them, on a
      copy: the iterator itself stays where it stands. Qt waits for each
      result as the copy steps."""
      walker = self + 0
      end = self.__iterator_future__.end()
      while walker != end:
        yield walker[0]
        walker += 1

  #  Qt's other name for it: 'typedef const_iterator ConstIterator;'.
  ConstIterator = const_iterator

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFuture'

  #  Qt's '~QFuture<void>()', written by hand. A QFuture Python makes is
  #  a QFuture<void>, which Python owns and removes by this ritual. One a
  #  function of Qt gives is removed by the ritual of its own type.
  __delete_ritual__ = 'ritual_cute_future_void_drop'

  #  The largest 'int' of C++, which an index of a result is.
  __future_most_index__ = 2147483647

  #  Fallback Variables

  #  Private Variables
  #  What each QFuture knows of the type of its results: the type as C++
  #  writes it; the part of Qt whose ritual file has the rituals of that
  #  type; the tag those rituals are named by, as 'help_index' names
  #  'ritual_cute_future_result_at_help_index'; the function turning the
  #  address of one result into what Python gives; the one turning the
  #  address of the list of all results, None where that list has no cute
  #  class. As for a QFuture<void> here; see '_cuteFuture'.
  __future_type__ = 'void'
  __future_part__ = 'QtCore'
  __future_tag__ = 'void'
  __future_read__ = None
  __future_read_list__ = None
  #  The state of the future: a cute QFutureInterfaceBase, a copy of the
  #  one of the C++ QFuture, which shares it. Made at the first use.
  __future_state__ = None
  #  The functions of Python that Qt's 'then', 'onFailed' and 'onCanceled'
  #  have yet to call, each under its key: the function, what it is called
  #  with, and what is to live as long. One table for every QFuture, as
  #  C++ knows a function by its key alone; see '_futureKeep'.
  __future_functions__ = dict()
  #  The keys, counted from 1: C++ reads 0 as no key.
  __future_keys__ = itertools.count(1)
  #  The two functions of C that Qt's functors call, made at the first
  #  use and kept here, as C++ holds only their addresses.
  __future_calls__ = dict()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isCanceled(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isCanceled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isCanceled
    """
    #  bool QFuture<T>::isCanceled() const { return d.isCanceled(); }
    return self._futureState().isCanceled()

  def isPaused(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isPaused() const', which Qt deprecates
    since 6.0: "Use isSuspending() or isSuspended() instead."

    Qt's own words: https://doc.qt.io/qt-6/qfuture-obsolete.html#isPaused
    """
    #  bool QFuture<T>::isPaused() const { return d.isPaused(); }
    return self._futureState().isPaused()

  def isSuspending(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isSuspending() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isSuspending
    """
    #  bool QFuture<T>::isSuspending() const { return d.isSuspending(); }
    return self._futureState().isSuspending()

  def isSuspended(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isSuspended() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isSuspended
    """
    #  bool QFuture<T>::isSuspended() const { return d.isSuspended(); }
    return self._futureState().isSuspended()

  def isStarted(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isStarted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isStarted
    """
    #  bool QFuture<T>::isStarted() const { return d.isStarted(); }
    return self._futureState().isStarted()

  def isFinished(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isFinished() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isFinished
    """
    #  bool QFuture<T>::isFinished() const { return d.isFinished(); }
    return self._futureState().isFinished()

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isRunning() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isRunning
    """
    #  bool QFuture<T>::isRunning() const { return d.isRunning(); }
    return self._futureState().isRunning()

  def resultCount(self) -> int:
    """
    Calls Qt's 'int QFuture<T>::resultCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#resultCount
    """
    #  int QFuture<T>::resultCount() const { return d.resultCount(); }
    return self._futureState().resultCount()

  def progressValue(self) -> int:
    """
    Calls Qt's 'int QFuture<T>::progressValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#progressValue
    """
    #  int QFuture<T>::progressValue() const { return d.progressValue(); }
    return self._futureState().progressValue()

  def progressMinimum(self) -> int:
    """
    Calls Qt's 'int QFuture<T>::progressMinimum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#progressMinimum
    """
    #  int QFuture<T>::progressMinimum() const
    #      { return d.progressMinimum(); }
    return self._futureState().progressMinimum()

  def progressMaximum(self) -> int:
    """
    Calls Qt's 'int QFuture<T>::progressMaximum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#progressMaximum
    """
    #  int QFuture<T>::progressMaximum() const
    #      { return d.progressMaximum(); }
    return self._futureState().progressMaximum()

  def progressText(self) -> str:
    """
    Calls Qt's 'QString QFuture<T>::progressText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#progressText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFuture<T>::progressText() const { return d.progressText(); }
    return self._futureState().progressText()

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isValid
    """
    #  bool QFuture<T>::isValid() const { return d.isValid(); }
    return self._futureState().isValid()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setPaused(self, paused: bool) -> None:
    """
    Calls Qt's 'void QFuture<T>::setPaused(bool paused)', which Qt
    deprecates since 6.0: "Use setSuspended() instead."

    Qt's own words: https://doc.qt.io/qt-6/qfuture-obsolete.html#setPaused

    Parameters
    ----------

    paused : bool
      Passed on as it is.
    """
    #  void QFuture<T>::setPaused(bool paused) { d.setSuspended(paused); }
    self._futureState().setSuspended(paused)

  @overload(bool)
  def setSuspended(self, suspend: bool) -> None:
    """
    Calls Qt's 'void QFuture<T>::setSuspended(bool suspend)'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#setSuspended

    Parameters
    ----------

    suspend : bool
      Passed on as it is.
    """
    #  void QFuture<T>::setSuspended(bool suspend)
    #      { d.setSuspended(suspend); }
    self._futureState().setSuspended(suspend)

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
    Notes what was given, for Qt's 'QFuture<void>::QFuture()', which is
    called at the first use: a future that is canceled and finished, and
    gives no results.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#QFuture
    """
    #  QFuture<void>::QFuture()
    self._noteCreation(QFuture, lambda: Rituals.callFrom(
        'QtCore', 'ritual_cute_future_void_new',
    ))

  @overload(THIS)
  def __init__(self, other: QFuture) -> None:
    """
    Notes what was given, for Qt's 'template <typename U>
    QFuture<void>::QFuture(const QFuture<U> &other)', which is called at
    the first use: a QFuture<void> sharing the state of 'other', a QFuture
    of any type. It waits, cancels and tells what 'other' does, and gives
    no results.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#QFuture-1

    Parameters
    ----------

    other : QFuture
      The future whose state is shared. Its own C++ QFuture is made now
      where it was not yet.
    """
    #  template <typename U> QFuture<void>::QFuture(const QFuture<U>
    #      &other) : d(other.d)
    state = other._futureState()
    self._noteCreation(QFuture, lambda: Rituals.callFrom(
        'QtCore', 'ritual_cute_future_void_of',
        state.uglySide.getAddress(),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteFuture(
      cls,
      address: int,
      dropRitual: str,
      partName: str,
      tag: str,
      resultType: str,
      readResult: Optional[Callable[[int], Any]] = None,
      readResults: Optional[Callable[[int], Any]] = None,
  ) -> QFuture:
    """
    Gives a new cute QFuture around a C++ QFuture<T> a ritual has just
    made as a copy for Python, as a function of Qt giving a QFuture ends:

      address = self.uglySide.call('ritual_...requestIndex...', filter)
      return QFuture._cuteFuture(
          address, 'ritual_drop_QHelpEngineCore__QFuture_QStringList',
          'QtHelp', 'help_index', 'QStringList', QStringList._cuteOwning,
          QList[QStringList]._cuteOwning)

    Python owns the C++ QFuture<T>: it is removed when the cute object
    goes, by 'dropRitual'. The ritual file of the giving function has,
    under the tag, 'ritual_cute_future_base_<tag>', giving a copy of the
    state of the future, and for a type that is not void
    'ritual_cute_future_result_at_<tag>' and, where the list of results
    has a cute class, 'ritual_cute_future_results_<tag>'. Written by hand
    on 2026-12-07.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    dropRitual : str
      The ritual removing the C++ QFuture<T>.

    partName : str
      The part of Qt whose ritual file has the rituals of the tag.

    tag : str
      The tag of those rituals, as 'help_index'.

    resultType : str
      The type of the results as C++ writes it, as 'QStringList', or
      'void' for none.

    readResult : Optional[Callable[[int], Any]]
      Turns the address of a copy of one result, made for Python, into
      what Python gives. None for void.

    readResults : Optional[Callable[[int], Any]]
      Turns the address of a copy of the list of all results into what
      Python gives. None where that list has no cute class.

    Raises
    ------

    TypeError
      'readResult' is None for a type that is not void, or given for
      void.
    """
    if (resultType == 'void') != (readResult is None):
      infoSpec = """A QFuture<%s> %s a function reading its results."""
      info = infoSpec % (
          resultType, 'takes no' if resultType == 'void' else 'needs')
      raise TypeError(' '.join(info.split()))
    cuteSide = cls.__new__(cls)
    ugly = cls._createUgly()
    ugly.setAddress(address)
    ugly.setDeleteRitual(dropRitual)
    ugly.setCuteSide(cuteSide)
    cuteSide.__ugly_side__ = ugly
    cuteSide.__future_type__ = resultType
    cuteSide.__future_part__ = partName
    cuteSide.__future_tag__ = tag
    cuteSide.__future_read__ = readResult
    cuteSide.__future_read_list__ = readResults
    return cuteSide

  def __copy__(self) -> QFuture:
    """
    Gives a new QFuture of the same type sharing the state of this one,
    as Qt's copy constructor makes it: it waits, cancels and tells what
    this one does, and gives the same results. Written by hand on
    2026-12-14 (the ledger's P50).

    A QFuture<void> is made as 'QFuture(future)' makes it. One of
    another type is copied by the ritual of its tag,
    'ritual_cute_future_copy_<tag>', in the ritual file of the function
    that gave it, written on 2026-12-12, and is removed as the first is.
    """
    if self.__future_tag__ == 'void':
      return QFuture(self)
    address = Rituals.callFrom(
        self.__future_part__,
        'ritual_cute_future_copy_%s' % self.__future_tag__,
        self.uglySide.getAddress(),
    )
    return QFuture._cuteFuture(
        address, self.uglySide.getDeleteRitual(), self.__future_part__,
        self.__future_tag__, self.__future_type__, self.__future_read__,
        self.__future_read_list__)

  def __deepcopy__(self, memo: dict) -> QFuture:
    """As '__copy__': every copy of a future shares its one state, in
    C++ as here."""
    return self.__copy__()

  def _futureState(self) -> QFutureInterfaceBase:
    """
    Gives the state of the future, a cute QFutureInterfaceBase, made at
    the first asking: a copy of the one of the C++ QFuture, as Qt's
    'QFutureInterfaceBase::get' makes it, which shares it. Each function
    of Qt's QFuture that does not depend on the type of the results is
    the same function of this state, as 'd.isStarted()'. Written by hand
    on 2026-12-07.
    """
    if self.__future_state__ is None:
      from . import QFutureInterfaceBase
      address = Rituals.callFrom(
          self.__future_part__,
          'ritual_cute_future_base_%s' % self.__future_tag__,
          self.uglySide.getAddress(),
      )
      self.__future_state__ = QFutureInterfaceBase._cuteOwning(address)
    return self.__future_state__

  def _futureRefuseVoid(self, name: str) -> None:
    """Refuses, with TypeError, a function on the results of a
    QFuture<void>, which C++ declares for a QFuture of a type only.
    Written by hand on 2026-12-07."""
    if self.__future_read__ is not None:
      return
    infoSpec = """Qt's 'QFuture<T>::%s' is declared for a QFuture of a
    type only, and this is a QFuture<void>, which gives no results."""
    raise TypeError(' '.join((infoSpec % name).split()))

  def _futureRaiseThrown(self, name: str) -> Never:
    """Raises RuntimeError for an exception of C++ Qt threw again in
    'name', as the future holds one. Written by hand on 2026-12-07."""
    infoSpec = """The work of this QFuture<%s> ended with an exception
    of C++, which Qt's '%s' throws again. An exception of C++ cannot
    cross into Python."""
    info = infoSpec % (self.__future_type__, name)
    raise RuntimeError(' '.join(info.split()))

  def _futureResultAt(self, name: str, index: int) -> Any:
    """Gives the result at 'index' for Qt's 'name', 'result' or
    'resultAt', as the type of the results gives it, after Qt waited
    for it. Refuses an index C++ cannot hold or Qt would read past.
    Written by hand on 2026-12-07."""
    self._futureRefuseVoid(name)
    most = self.__future_most_index__
    if not -most - 1 <= index <= most:
      infoSpec = """Qt's 'QFuture<T>::%s' takes an 'int', %d to %d, not
      %d."""
      info = infoSpec % (name, -most - 1, most, index)
      raise OverflowError(' '.join(info.split()))
    if index < 0:
      infoSpec = """Qt counts the results of a QFuture from 0, and has
      none at %d."""
      raise IndexError(' '.join((infoSpec % index).split()))
    address = Rituals.callFrom(
        self.__future_part__,
        'ritual_cute_future_result_at_%s' % self.__future_tag__,
        self.uglySide.getAddress(), index,
    )
    if address is not None:
      return self.__future_read__(address)
    if self._futureState().hasException():
      self._futureRaiseThrown(name)
    infoSpec = """The work of this QFuture ended with %d result(s), and
    there is none at %d."""
    info = infoSpec % (self.resultCount(), index)
    raise IndexError(' '.join(info.split()))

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

  def cancel(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::cancel()'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#cancel
    """
    #  void QFuture<T>::cancel() { d.cancel(); }
    self._futureState().cancel()

  def cancelChain(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::cancelChain()'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#cancelChain
    """
    #  void QFuture<T>::cancelChain() { d.cancelChain(); }
    self._futureState().cancelChain()

  def togglePaused(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::togglePaused()', which Qt deprecates
    since 6.0: "Use toggleSuspended() instead."

    Qt's own words:
    https://doc.qt.io/qt-6/qfuture-obsolete.html#togglePaused
    """
    #  void QFuture<T>::togglePaused() { d.toggleSuspended(); }
    self._futureState().toggleSuspended()

  def pause(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::pause()', which Qt deprecates since 6.0:
    "Use suspend() instead."

    Qt's own words: https://doc.qt.io/qt-6/qfuture-obsolete.html#pause
    """
    #  void QFuture<T>::pause() { suspend(); }
    self.suspend()

  def suspend(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::suspend()'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#suspend
    """
    #  void QFuture<T>::suspend() { setSuspended(true); }
    self.setSuspended(True)

  def resume(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::resume()'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#resume
    """
    #  void QFuture<T>::resume() { setSuspended(false); }
    self.setSuspended(False)

  def toggleSuspended(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::toggleSuspended()'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#toggleSuspended
    """
    #  void QFuture<T>::toggleSuspended() { d.toggleSuspended(); }
    self._futureState().toggleSuspended()

  def waitForFinished(self) -> None:
    """
    Calls Qt's 'void QFuture<T>::waitForFinished()': waits for the work
    to end, through the ritual 'ritual_cute_future_wait_for_finished',
    written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#waitForFinished

    Raises
    ------

    RuntimeError
      The work ended with an exception of C++, which Qt throws again.
    """
    #  void QFuture<T>::waitForFinished() { d.waitForFinished(); }
    state = self._futureState()
    if not Rituals.callFrom(
        'QtCore', 'ritual_cute_future_wait_for_finished',
        state.uglySide.getAddress()):
      self._futureRaiseThrown('waitForFinished')

  def result(self) -> Any:
    """
    Calls Qt's 'T QFuture<T>::result() const': waits for the first
    result and gives it, as the function that gave the future gives a T,
    as a cute QStringList for a QFuture<QStringList>. Written by hand on
    2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#result

    Raises
    ------

    TypeError
      The future is a QFuture<void>.

    IndexError
      The work ended with no result.

    RuntimeError
      The work ended with an exception of C++, which Qt throws again.
    """
    #  T QFuture<T>::result() const
    #      { d.waitForResult(0); return d.resultReference(0); }
    return self._futureResultAt('result', 0)

  @overload(int)
  def resultAt(self, index: int) -> Any:
    """
    Calls Qt's 'T QFuture<T>::resultAt(int index) const': waits for the
    result at 'index' and gives it, as the function that gave the future
    gives a T. Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#resultAt

    Parameters
    ----------

    index : int
      Where the result is, from 0.

    Raises
    ------

    TypeError
      The future is a QFuture<void>.

    IndexError
      'index' is negative, or the work ended with no result there.

    OverflowError
      'index' is outside what an 'int' of C++ holds.

    RuntimeError
      The work ended with an exception of C++, which Qt throws again.
    """
    #  T QFuture<T>::resultAt(int index) const
    #      { d.waitForResult(index); return d.resultReference(index); }
    return self._futureResultAt('resultAt', index)

  @overload(int)
  def isResultReadyAt(self, resultIndex: int) -> bool:
    """
    Calls Qt's 'bool QFuture<T>::isResultReadyAt(int resultIndex) const'.
    Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#isResultReadyAt

    Parameters
    ----------

    resultIndex : int
      Passed on as it is.

    Raises
    ------

    TypeError
      The future is a QFuture<void>.

    OverflowError
      'resultIndex' is outside what an 'int' of C++ holds.
    """
    #  bool QFuture<T>::isResultReadyAt(int resultIndex) const
    #      { return d.isResultReadyAt(resultIndex); }
    self._futureRefuseVoid('isResultReadyAt')
    most = self.__future_most_index__
    if not -most - 1 <= resultIndex <= most:
      infoSpec = """Qt's 'QFuture<T>::isResultReadyAt' takes an 'int',
      %d to %d, not %d."""
      info = infoSpec % (-most - 1, most, resultIndex)
      raise OverflowError(' '.join(info.split()))
    return self._futureState().isResultReadyAt(resultIndex)

  def results(self) -> Any:
    """
    Calls Qt's 'QList<T> QFuture<T>::results() const': waits for the work
    to end and gives all its results, in the cute class of the list of T,
    as a 'QList[QStringList]' for a QFuture<QStringList>. Empty where the
    work was canceled. Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#results

    Raises
    ------

    TypeError
      The future is a QFuture<void>.

    NotImplementedError
      The list of T has no cute class yet, as the list of smart pointers
      of a QFuture<std::shared_ptr<QHelpContentItem>>.

    RuntimeError
      The work ended with an exception of C++, which Qt throws again.
    """
    #  QList<T> QFuture<T>::results() const { return d.results(); }
    self._futureRefuseVoid('results')
    if self.__future_read_list__ is None:
      infoSpec = """Qt's 'QList<%s> QFuture<%s>::results() const' has
      no cute function yet: 'QList<%s>' has no cute class. Read each
      result by 'resultAt', from 0 to 'resultCount()'."""
      resultType = self.__future_type__
      info = infoSpec % (resultType, resultType, resultType)
      raise NotImplementedError(' '.join(info.split()))
    address = Rituals.callFrom(
        self.__future_part__,
        'ritual_cute_future_results_%s' % self.__future_tag__,
        self.uglySide.getAddress(),
    )
    if address is None:
      self._futureRaiseThrown('results')
    return self.__future_read_list__(address)

  def takeResult(self) -> Any:
    """
    Calls Qt's 'T QFuture<T>::takeResult()': waits for the work to end,
    and moves the first result out of the future, which then holds no
    results and is no longer valid, as 'isValid' tells. The result is
    given as the function that gave the future gives a T, as 'result'
    gives it. Written by hand on 2026-12-12, on the ritual
    'ritual_cute_future_take_result_<tag>' in the ritual file of the
    function that gave the future, as 'result' is on
    'ritual_cute_future_result_at_<tag>'.

    Qt asserts that the future is valid, holds no exception and has a
    result, and reads past its results where it has none; the ritual
    takes nothing then, and Python raises instead.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#takeResult

    Raises
    ------

    TypeError
      The future is a QFuture<void>, for which C++ declares no
      'takeResult'.

    NotImplementedError
      The ritual file of the function that gave the future has no
      'ritual_cute_future_take_result_<tag>' yet.

    RuntimeError
      The work ended with an exception of C++, which Qt throws again; or
      the result was taken already, and the future is not valid.

    IndexError
      The work ended with no result, as where it was canceled.
    """
    #  template<typename U = T, typename = QtPrivate::EnableForNonVoid<U>>
    #      T QFuture<T>::takeResult() { return d.takeResult(); }
    self._futureRefuseVoid('takeResult')
    address = Rituals.callFrom(
        self.__future_part__,
        'ritual_cute_future_take_result_%s' % self.__future_tag__,
        self.uglySide.getAddress(),
    )
    if address is not None:
      return self.__future_read__(address)
    state = self._futureState()
    if state.hasException():
      self._futureRaiseThrown('takeResult')
    if not state.isValid():
      infoSpec = """This QFuture<%s> is not valid: its result was taken
      already, and Qt's 'takeResult' asserts that there is one to
      take."""
      info = infoSpec % self.__future_type__
      raise RuntimeError(' '.join(info.split()))
    infoSpec = """The work of this QFuture<%s> ended with no result, and
    Qt's 'takeResult' would read one past its results."""
    info = infoSpec % self.__future_type__
    raise IndexError(' '.join(info.split()))

  @overload(Callable)
  def then(self, function: Callable[[QFuture], Any]) -> QFuture:
    """
    Has a function of Python called once the work of this future has
    ended with its results, as Qt's 'template <class Function>
    QFuture<ResultType<Function>> QFuture<T>::then(Function &&function)'
    does with a function of C++:

      def show(future: QFuture) -> None:
        print(future.result())

      engine.requestIndex('').then(show)

    Written by hand on 2026-12-14 (the ledger's P90), on the ritual
    'ritual_cute_future_then', which runs Qt's 'then' on a QFuture<void>
    made of the state of this future, with a functor of C++ that calls
    the function of Python.

    Qt calls the function once, with this cute QFuture, whose work has
    ended, so 'future.result()' waits for nothing: at once, before 'then'
    comes back, where the work has ended already; else in the thread that
    ends the work. It is not called where the work was canceled or ended
    with an exception of C++: the QFuture given is then canceled, or holds
    that exception, and its 'onCanceled' or 'onFailed' is called. What the
    function raises is raised where Python called Qt in that thread, else
    as 'RaisedElsewhere' says. What it gives back is not used: the
    QFuture given is a QFuture<void>, which ends as the function comes
    back and gives no results.

    Python holds the function and this QFuture until the work has ended.
    Qt keeps one function for a future: a second 'then', 'onFailed' or
    'onCanceled' of the same future takes the place of the first, which
    is then never called, and the QFuture the first gave ends canceled.
    Each goes on from the QFuture the one before gave:
    'future.then(show).onFailed(tell)'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#then

    Parameters
    ----------

    function : Callable[[QFuture], Any]
      The function, called with this QFuture.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns: it ends
      when the function has run.

    Raises
    ------

    TypeError
      'function' cannot be called with one argument. Nothing reaches C++
      then.
    """
    #  template <class Function> QFuture<ResultType<Function>>
    #      QFuture<T>::then(Function &&function)
    return self._futureGoOn('then', 'ritual_cute_future_then', function, 1)

  @overload(QtFuture.Launch, Callable)
  def then(
      self,
      policy: QtFuture.Launch,
      function: Callable[[QFuture], Any],
  ) -> QFuture:
    """
    Has a function of Python called once the work of this future has
    ended with its results, as Qt's 'template <class Function>
    QFuture<ResultType<Function>> QFuture<T>::then(QtFuture::Launch
    policy, Function &&function)' does with a function of C++. Written by
    hand on 2026-12-14 (the ledger's P90), on the ritual
    'ritual_cute_future_then_launch'; see the form taking the function
    alone, which is this one with 'QtFuture.Launch.Sync'.

    With 'QtFuture.Launch.Async' Qt calls the function in a thread of its
    global thread pool, and 'then' does not wait for it; with 'Inherit',
    as the work of this future was started.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#then-1

    Parameters
    ----------

    policy : QtFuture.Launch
      Passed on as its number.

    function : Callable[[QFuture], Any]
      The function, called with this QFuture.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns.

    Raises
    ------

    TypeError
      'function' cannot be called with one argument. Nothing reaches C++
      then.
    """
    #  template <class Function> QFuture<ResultType<Function>>
    #      QFuture<T>::then(QtFuture::Launch policy, Function &&function)
    return self._futureGoOn(
        'then', 'ritual_cute_future_then_launch', function, 1,
        policy.value)

  @overload(QThreadPool, Callable)
  def then(
      self,
      pool: QThreadPool,
      function: Callable[[QFuture], Any],
  ) -> QFuture:
    """
    Has a function of Python called in a thread of 'pool' once the work
    of this future has ended with its results, as Qt's 'template <class
    Function> QFuture<ResultType<Function>> QFuture<T>::then(QThreadPool
    *pool, Function &&function)' does with a function of C++. Written by
    hand on 2026-12-14 (the ledger's P90), on the ritual
    'ritual_cute_future_then_pool'; see the form taking the function
    alone.

    Qt only borrows the pool. Python holds the cute QThreadPool with the
    function, until the work has ended.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#then-2

    Parameters
    ----------

    pool : QThreadPool
      The pool whose thread runs the function. Qt asserts there is one:
      None is refused.

    function : Callable[[QFuture], Any]
      The function, called with this QFuture.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns.

    Raises
    ------

    TypeError
      'function' cannot be called with one argument. Nothing reaches C++
      then.
    """
    #  template <class Function> QFuture<ResultType<Function>>
    #      QFuture<T>::then(QThreadPool *pool, Function &&function)
    return self._futureGoOn(
        'then', 'ritual_cute_future_then_pool', function, 1,
        CuteMixin._lentAddressOf(pool, 'QThreadPool'), kept=pool)

  @overload(QObject, Callable)
  def then(
      self,
      context: QObject,
      function: Callable[[QFuture], Any],
  ) -> QFuture:
    """
    Has a function of Python called in the thread of 'context' once the
    work of this future has ended with its results, as Qt's 'template
    <class Function> QFuture<ResultType<Function>>
    QFuture<T>::then(QObject *context, Function &&function)' does with a
    function of C++. Written by hand on 2026-12-14 (the ledger's P90), on
    the ritual 'ritual_cute_future_then_context'; see the form taking the
    function alone.

    Qt calls the function by a signal it connects to 'context': at once
    where the work ends in the thread of 'context', or has ended already;
    else from the loop of events of that thread. Where Qt removes
    'context' first, the function is never called, Python lets go of it,
    and the QFuture given is canceled. Qt only borrows 'context'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#then-3

    Parameters
    ----------

    context : QObject
      The object whose thread runs the function. Qt asserts there is one:
      None is refused.

    function : Callable[[QFuture], Any]
      The function, called with this QFuture.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns.

    Raises
    ------

    TypeError
      'function' cannot be called with one argument. Nothing reaches C++
      then.
    """
    #  template <class Function> QFuture<ResultType<Function>>
    #      QFuture<T>::then(QObject *context, Function &&function)
    return self._futureGoOn(
        'then', 'ritual_cute_future_then_context', function, 1,
        CuteMixin._lentAddressOf(context, 'QObject'))

  @overload(Callable)
  def onFailed(self, function: Callable[[], Any]) -> QFuture:
    """
    Has a function of Python called where the work of this future ended
    with an exception of C++, as Qt's 'template <class Function>
    QFuture<T> QFuture<T>::onFailed(Function &&handler)' does with a
    function of C++:

      future.then(show).onFailed(lambda: print('no index'))

    Written by hand on 2026-12-14 (the ledger's P90), on the ritual
    'ritual_cute_future_on_failed', which runs Qt's 'onFailed' on a
    QFuture<void> made of the state of this future, as 'then'.

    Qt calls the function once, with nothing: an exception of C++ cannot
    cross into Python and is not handed over; 'waitForFinished' and
    'result' of this future raise 'RuntimeError' for it. It is called at
    once where the work has ended so already, else in the thread that
    ends the work; and not at all where the work ended with its results
    or was canceled. The QFuture given is a QFuture<void>: where the
    function ran, it ends with the exception handled; else it ends as
    this one did, canceled where this one was. What the function raises
    is kept by 'Rituals.keepException'; what it gives back is not used.

    Python holds the function until the work has ended. Qt keeps one
    function for a future; see 'then'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#onFailed

    Parameters
    ----------

    function : Callable[[], Any]
      The function, called with nothing.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns.

    Raises
    ------

    TypeError
      'function' cannot be called with nothing. Nothing reaches C++ then.
    """
    #  template <class Function> QFuture<T> QFuture<T>::onFailed(Function
    #      &&handler)
    return self._futureGoOn(
        'onFailed', 'ritual_cute_future_on_failed', function, 0)

  @overload(QObject, Callable)
  def onFailed(
      self,
      context: QObject,
      function: Callable[[], Any],
  ) -> QFuture:
    """
    Has a function of Python called in the thread of 'context' where the
    work of this future ended with an exception of C++, as Qt's 'template
    <class Function> QFuture<T> QFuture<T>::onFailed(QObject *context,
    Function &&handler)' does with a function of C++. Written by hand on
    2026-12-14 (the ledger's P90), on the ritual
    'ritual_cute_future_on_failed_context'; see the form taking the
    function alone, and 'then' for what a context does.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#onFailed-1

    Parameters
    ----------

    context : QObject
      The object whose thread runs the function. Qt asserts there is one:
      None is refused.

    function : Callable[[], Any]
      The function, called with nothing.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns.

    Raises
    ------

    TypeError
      'function' cannot be called with nothing. Nothing reaches C++ then.
    """
    #  template <class Function> QFuture<T> QFuture<T>::onFailed(QObject
    #      *context, Function &&handler)
    return self._futureGoOn(
        'onFailed', 'ritual_cute_future_on_failed_context', function, 0,
        CuteMixin._lentAddressOf(context, 'QObject'))

  @overload(Callable)
  def onCanceled(self, function: Callable[[], Any]) -> QFuture:
    """
    Has a function of Python called where the work of this future was
    canceled, as Qt's 'template <class Function> QFuture<T>
    QFuture<T>::onCanceled(Function &&handler)' does with a function of
    C++:

      future.then(show).onCanceled(lambda: print('canceled'))

    Written by hand on 2026-12-14 (the ledger's P90), on the ritual
    'ritual_cute_future_on_canceled', which runs Qt's 'onCanceled' on a
    QFuture<void> made of the state of this future, as 'then'.

    Qt calls the function once, with nothing: at once where the work was
    canceled already, as that of 'QFuture()' is; else in the thread that
    cancels it. It is not called where the work ended with its results or
    with an exception of C++. The QFuture given is a QFuture<void>: where
    the function ran, it ends, not canceled; else it ends as this one
    did. What the function raises is kept by 'Rituals.keepException';
    what it gives back is not used.

    Python holds the function until it is called, and else for as long as
    Qt keeps it, which is for as long as the state of this future lives.
    Qt keeps one function for a future; see 'then'.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#onCanceled

    Parameters
    ----------

    function : Callable[[], Any]
      The function, called with nothing.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns.

    Raises
    ------

    TypeError
      'function' cannot be called with nothing. Nothing reaches C++ then.
    """
    #  template <class Function> QFuture<T> QFuture<T>::onCanceled(
    #      Function &&handler)
    return self._futureGoOn(
        'onCanceled', 'ritual_cute_future_on_canceled', function, 0)

  @overload(QObject, Callable)
  def onCanceled(
      self,
      context: QObject,
      function: Callable[[], Any],
  ) -> QFuture:
    """
    Has a function of Python called in the thread of 'context' where the
    work of this future was canceled, as Qt's 'template <class Function>
    QFuture<T> QFuture<T>::onCanceled(QObject *context, Function
    &&handler)' does with a function of C++. Written by hand on
    2026-12-14 (the ledger's P90), on the ritual
    'ritual_cute_future_on_canceled_context'; see the form taking the
    function alone, and 'then' for what a context does.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#onCanceled-1

    Parameters
    ----------

    context : QObject
      The object whose thread runs the function. Qt asserts there is one:
      None is refused.

    function : Callable[[], Any]
      The function, called with nothing.

    Returns
    -------

    QFuture
      A new cute QFuture, a QFuture<void>, which Python owns.

    Raises
    ------

    TypeError
      'function' cannot be called with nothing. Nothing reaches C++ then.
    """
    #  template <class Function> QFuture<T> QFuture<T>::onCanceled(
    #      QObject *context, Function &&handler)
    return self._futureGoOn(
        'onCanceled', 'ritual_cute_future_on_canceled_context', function,
        0, CuteMixin._lentAddressOf(context, 'QObject'))

  def _futureGoOn(
      self,
      name: str,
      ritual: str,
      function: Callable[..., Any],
      count: int,
      *first: Any,
      kept: Any = None,
  ) -> QFuture:
    """Runs the hand ritual 'ritual' of Qt's 'name', 'then', 'onFailed'
    or 'onCanceled', on the state of this future, with what the ritual
    takes before the function, as a context, and gives the QFuture<void>
    Qt gave as a new cute QFuture Python owns. The function is held by
    '_futureKeep', with this QFuture where 'count' is 1, which it is then
    called with, and with 'kept', which lives as long. Written by hand on
    2026-12-14 (the ledger's P90)."""
    state = self._futureState()
    handed = (self,) if count else ()
    call, drop, key = QFuture._futureKeep(name, function, handed, kept)
    try:
      address = Rituals.callFrom(
          'QtCore', ritual, state.uglySide.getAddress(), *first, call,
          drop, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      QFuture._futureLetGoForQt(key)
      raise
    return QFuture._cuteFuture(
        address, 'ritual_cute_future_void_drop', 'QtCore', 'void', 'void')

  @staticmethod
  def _futureKeep(
      name: str,
      function: Callable[..., Any],
      handed: Tuple[Any, ...],
      kept: Any,
  ) -> Tuple[int, int, int]:
    """Holds a function of Python for Qt's 'name', 'then', 'onFailed' or
    'onCanceled', under a new key, with what it is called with and what
    is to live as long, and gives what the hand rituals take for it: the
    address of the function of C that Qt's functor calls, that of the one
    Qt's functor calls as it goes, and the key. Refuses, with TypeError,
    a function that cannot be called with what it is handed. The two
    functions of C are made once and kept by the class, as C++ holds only
    their addresses. Written by hand on 2026-12-14 (the ledger's P90)."""
    try:
      signature = inspect.signature(function)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it
      #  is.
      signature = None
    if signature is not None:
      try:
        signature.bind(*handed)
      except TypeError as typeError:
        infoSpec = """Qt's 'QFuture<T>::%s' calls its function with %s,
        and %r cannot be called so: %s."""
        info = infoSpec % (
            name, 'the QFuture' if handed else 'nothing', function,
            typeError)
        raise TypeError(' '.join(info.split())) from typeError
    calls = QFuture.__future_calls__
    if not calls:
      shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      #  Of two threads asking at once, the second takes what the first
      #  made.
      calls.setdefault('made', (
          shape(QFuture._futureCallForQt),
          shape(QFuture._futureLetGoForQt)))
    call, drop = calls['made']
    key = next(QFuture.__future_keys__)
    QFuture.__future_functions__[key] = (function, handed, kept)
    return (
        ctypes.cast(call, ctypes.c_void_p).value,
        ctypes.cast(drop, ctypes.c_void_p).value, key)

  @staticmethod
  def _futureCallForQt(key: Optional[int]) -> None:
    """Calls for Qt the function of Python held under 'key', with what
    it is handed, and lets go of it: Qt calls it once. What it raises is
    kept by 'Rituals.keepException'. Written by hand on 2026-12-14 (the
    ledger's P90)."""
    try:
      held = QFuture.__future_functions__.pop(key, None)
      if held is not None:
        held[0](*held[1])
    except BaseException as exception:
      Rituals.keepException(exception)

  @staticmethod
  def _futureLetGoForQt(key: Optional[int]) -> None:
    """Lets go of the function of Python held under 'key', for Qt, whose
    functor goes, called or not. Written by hand on 2026-12-14 (the
    ledger's P90)."""
    QFuture.__future_functions__.pop(key, None)

  @staticmethod
  def unwrap(*__, **_) -> Never:
    """
    Qt's 'auto QFuture<T>::unwrap()': only for a QFuture of a QFuture,
    'QFuture<QFuture<U>>', which no function of Qt gives, so there is no
    QFuture to call it on.

    The road, once a function of Qt gives a QFuture<QFuture<U>>: the ritual
    'ritual_cute_future_unwrap_<tag>' in the ritual file of that function,
    under its tag, giving the QFuture<U> with the rituals of its own tag, as
    'result' is on 'ritual_cute_future_result_at_<tag>'.
    """
    raise NotImplementedError(
        "'QFuture.unwrap' has no cute function yet. Qt's 'unwrap' is only "
        "for a QFuture of a QFuture; the road is in the docstring.")

  def _futureIterator(self, name: str, which: str) -> Any:
    """Gives the iterator of Qt's 'name', 'begin' or 'end', made by the
    ritual 'ritual_cute_future_<which>_<tag>' of the type of the results.
    Written by hand on 2026-12-14."""
    self._futureRefuseVoid(name)
    address = Rituals.callFrom(
        self.__future_part__,
        'ritual_cute_future_%s_%s' % (which, self.__future_tag__),
        self.uglySide.getAddress(),
    )
    if address is None:
      self._futureRaiseThrown(name)
    return QFuture.const_iterator._cuteIterator(self, address)

  def begin(self) -> QFuture.const_iterator:
    """
    Calls Qt's 'const_iterator QFuture<T>::begin() const': an iterator
    standing at the first result, after Qt waited for that result, or for
    the end of the work; at the end, as 'end' gives it, where the work
    ended with no result. Written by hand on 2026-12-14 (the ledger's
    P56), on 'ritual_cute_future_begin_<tag>' in the ritual file of the
    function that gave the future.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#begin

    Returns
    -------

    QFuture.const_iterator
      A new cute iterator around the one the ritual made. Python owns it,
      and it holds this QFuture.

    Raises
    ------

    TypeError
      This is a QFuture<void>, for which C++ declares no 'begin'.

    RuntimeError
      The work ended with an exception of C++, which Qt throws again.

    NotImplementedError
      The ritual file of the function that gave the future has no
      rituals of the iterator for its type yet.
    """
    #  const_iterator QFuture<T>::begin() const
    return self._futureIterator('begin', 'begin')

  def constBegin(self) -> QFuture.const_iterator:
    """
    Calls Qt's 'const_iterator QFuture<T>::constBegin() const', which is
    'begin'; see there. Written by hand on 2026-12-14 (the ledger's P56).

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#constBegin
    """
    #  const_iterator QFuture<T>::constBegin() const
    return self._futureIterator('constBegin', 'begin')

  def end(self) -> QFuture.const_iterator:
    """
    Calls Qt's 'const_iterator QFuture<T>::end() const': an iterator
    standing past the last result, where no result is. Qt waits for
    nothing here. Written by hand on 2026-12-14 (the ledger's P56), on
    'ritual_cute_future_end_<tag>' in the ritual file of the function
    that gave the future.

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#end

    Returns
    -------

    QFuture.const_iterator
      A new cute iterator around the one the ritual made. Python owns it,
      and it holds this QFuture.

    Raises
    ------

    TypeError
      This is a QFuture<void>, for which C++ declares no 'end'.

    NotImplementedError
      The ritual file of the function that gave the future has no
      rituals of the iterator for its type yet.
    """
    #  const_iterator QFuture<T>::end() const
    return self._futureIterator('end', 'end')

  def constEnd(self) -> QFuture.const_iterator:
    """
    Calls Qt's 'const_iterator QFuture<T>::constEnd() const', which is
    'end'; see there. Written by hand on 2026-12-14 (the ledger's P56).

    Qt's own words: https://doc.qt.io/qt-6/qfuture.html#constEnd
    """
    #  const_iterator QFuture<T>::constEnd() const
    return self._futureIterator('constEnd', 'end')
