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
#  written by hand on 2026-12-14.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional

  from . import QFutureInterfaceBase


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

  Every function of Qt's QFuture that Python can call so far, 28 names in
  all: 'takeResult', 'cancel', 'isCanceled', 'cancelChain', 'setPaused',
  'isPaused', 'togglePaused', 'pause', 'isSuspending', 'isSuspended',
  'setSuspended', 'suspend', 'resume', 'toggleSuspended', 'isStarted',
  'isFinished', 'isRunning', 'resultCount', 'progressValue',
  'progressMinimum', 'progressMaximum', 'progressText', 'waitForFinished',
  'result', 'resultAt', 'isResultReadyAt', 'results', 'isValid'. It can be
  made from Python, in 2 ways; see '__init__'. 'QFutureInterfaceBase.get'
  takes a QFuture of any type.

  What has no cute function, and why
  ----------------------------------

  - Qt's 'then', 'onFailed' and 'onCanceled': function templates taking
    a function of C++, whose QFuture is of the type that function gives.
    A function of Python has no type of C++, and a QFuture of a type no
    function of Qt gives has no compiled code. The road to each is in
    its docstring.
  - Qt's 'unwrap': only for a QFuture of a QFuture, which no function of
    Qt gives.
  - Qt's 'begin', 'end', 'constBegin', 'constEnd' and its class
    'const_iterator', the iterator of C++ over the results: Python reads
    them by 'resultAt' and 'results'. The road is in their docstrings.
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
  """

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

  @staticmethod
  def then(*__, **_) -> Never:
    """
    Qt's 'QFuture<ResultType<Function>> QFuture<T>::then(...)': with its
    overloads taking a QtFuture::Launch or a QObject context first, function
    templates taking a function of C++, whose QFuture is of the type that
    function gives. A function of Python has no type of C++, and a QFuture of
    a type no function of Qt gives has no compiled code.

    The road, in this file and 'q_future.cpp' alone, for the owner to say yes
    to its shape: 'then' written by hand on a ritual that runs
    'QFuture<void>(state).then([call, key] { call(key); })' on the state of
    the future ('QFutureInterfaceBase', which every QFuture<T> shares with
    its copies), where 'call' is a function of C made of the function of
    Python, as 'QMetaType.registerConverter' makes one, and held until Qt
    calls it; Python calls the function with this cute QFuture, as Qt lets a
    continuation take 'QFuture<T>' in the place of the result, and what it
    raises is kept by 'Rituals.keepException'. It gives a QFuture<void>, so
    the function gives nothing; the overloads with a QObject context and with
    a QtFuture::Launch are one ritual each, on Qt's 'then(QObject *context,
    Function &&)' and 'then(QtFuture::Launch policy, Function &&)'.
    """
    raise NotImplementedError(
        "'QFuture.then' has no cute function yet. Qt's 'then' is a function "
        "template taking a function of C++; the road is in the docstring.")

  @staticmethod
  def onFailed(*__, **_) -> Never:
    """
    Qt's 'QFuture<T> QFuture<T>::onFailed(...)', with its overload taking a
    QObject context first: function templates taking a function of C++ that
    handles the exception of C++ the work ended with, which cannot cross into
    Python, and gives a T in the place of the result.

    The road, in this file and 'q_future.cpp' alone, as for 'then': a ritual
    running 'QFuture<void>(state).onFailed([call, key] { call(key); })' on
    the state of the future, calling the function of Python with nothing
    where the work ended with an exception, which is not handed over (Python
    sees it as the 'RuntimeError' 'result' raises); it gives a QFuture<void>.
    """
    raise NotImplementedError(
        "'QFuture.onFailed' has no cute function yet. Qt's 'onFailed' is a "
        "function template taking a function of C++; the road is in the "
        "docstring.")

  @staticmethod
  def onCanceled(*__, **_) -> Never:
    """
    Qt's 'QFuture<T> QFuture<T>::onCanceled(...)', with its overload taking a
    QObject context first: function templates taking a function of C++ that
    gives a T in the place of the results, compiled for that T and that
    function.

    The road, in this file and 'q_future.cpp' alone, as for 'then': a ritual
    running 'QFuture<void>(state).onCanceled([call, key] { call(key); })' on
    the state of the future, calling the function of Python with nothing
    where the work was canceled; it gives a QFuture<void>.
    """
    raise NotImplementedError(
        "'QFuture.onCanceled' has no cute function yet. Qt's 'onCanceled' "
        "is a function template taking a function of C++; the road is in "
        "the docstring.")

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

  @staticmethod
  def begin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QFuture<T>::begin() const': the iterator of C++ over
    the results, a class of each QFuture<T>, which has no cute class. Python
    reads them by 'resultAt' and 'results'.

    The road, which needs files this one is not: a cute class
    'QFuture.const_iterator', written inside QFuture as
    'QJsonObject.iterator' is inside QJsonObject, with its line in the table
    '__late_names__' of QtCore/__init__.py, which PackageGenerator writes,
    without which the class cannot be made; and, as Qt's
    'QFuture<T>::const_iterator' is a class of each QFuture<T>, rituals for
    each type in the ritual file of the function that gives the future, under
    its tag, as 'ritual_cute_future_result_at_<tag>' stands in QtHelp's
    'q_help_engine_core.cpp': 'ritual_cute_future_begin_<tag>', '_end_<tag>',
    and the 'operator*', 'operator++', 'operator==' and removal of the
    iterator. Qt's iterator waits for each result as it steps, as 'resultAt'
    does.
    """
    raise NotImplementedError(
        "'QFuture.begin' has no cute function yet. Qt's 'begin' gives the "
        "iterator of C++ over the results: read them by 'resultAt' and "
        "'results'. The road is in the docstring.")

  @staticmethod
  def constBegin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QFuture<T>::constBegin() const': the iterator of C++
    over the results, a class of each QFuture<T>, which has no cute class.
    Python reads them by 'resultAt' and 'results'.

    The road, which needs files this one is not: a cute class
    'QFuture.const_iterator', written inside QFuture as
    'QJsonObject.iterator' is inside QJsonObject, with its line in the table
    '__late_names__' of QtCore/__init__.py, which PackageGenerator writes,
    without which the class cannot be made; and, as Qt's
    'QFuture<T>::const_iterator' is a class of each QFuture<T>, rituals for
    each type in the ritual file of the function that gives the future, under
    its tag, as 'ritual_cute_future_result_at_<tag>' stands in QtHelp's
    'q_help_engine_core.cpp': 'ritual_cute_future_begin_<tag>', '_end_<tag>',
    and the 'operator*', 'operator++', 'operator==' and removal of the
    iterator. Qt's iterator waits for each result as it steps, as 'resultAt'
    does.
    """
    raise NotImplementedError(
        "'QFuture.constBegin' has no cute function yet. Qt's 'constBegin' "
        "gives the iterator of C++ over the results: read them by "
        "'resultAt' and 'results'. The road is in the docstring.")

  @staticmethod
  def end(*__, **_) -> Never:
    """
    Qt's 'const_iterator QFuture<T>::end() const': the iterator of C++ past
    the results, a class of each QFuture<T>, which has no cute class. Python
    reads them by 'resultAt' and 'results'.

    The road, which needs files this one is not: a cute class
    'QFuture.const_iterator', written inside QFuture as
    'QJsonObject.iterator' is inside QJsonObject, with its line in the table
    '__late_names__' of QtCore/__init__.py, which PackageGenerator writes,
    without which the class cannot be made; and, as Qt's
    'QFuture<T>::const_iterator' is a class of each QFuture<T>, rituals for
    each type in the ritual file of the function that gives the future, under
    its tag, as 'ritual_cute_future_result_at_<tag>' stands in QtHelp's
    'q_help_engine_core.cpp': 'ritual_cute_future_begin_<tag>', '_end_<tag>',
    and the 'operator*', 'operator++', 'operator==' and removal of the
    iterator. Qt's iterator waits for each result as it steps, as 'resultAt'
    does.
    """
    raise NotImplementedError(
        "'QFuture.end' has no cute function yet. Qt's 'end' gives the "
        "iterator of C++ past the results: read them by 'resultAt' and "
        "'results'. The road is in the docstring.")

  @staticmethod
  def constEnd(*__, **_) -> Never:
    """
    Qt's 'const_iterator QFuture<T>::constEnd() const': the iterator of C++
    past the results, a class of each QFuture<T>, which has no cute class.
    Python reads them by 'resultAt' and 'results'.

    The road, which needs files this one is not: a cute class
    'QFuture.const_iterator', written inside QFuture as
    'QJsonObject.iterator' is inside QJsonObject, with its line in the table
    '__late_names__' of QtCore/__init__.py, which PackageGenerator writes,
    without which the class cannot be made; and, as Qt's
    'QFuture<T>::const_iterator' is a class of each QFuture<T>, rituals for
    each type in the ritual file of the function that gives the future, under
    its tag, as 'ritual_cute_future_result_at_<tag>' stands in QtHelp's
    'q_help_engine_core.cpp': 'ritual_cute_future_begin_<tag>', '_end_<tag>',
    and the 'operator*', 'operator++', 'operator==' and removal of the
    iterator. Qt's iterator waits for each result as it steps, as 'resultAt'
    does.
    """
    raise NotImplementedError(
        "'QFuture.constEnd' has no cute function yet. Qt's 'constEnd' gives "
        "the iterator of C++ past the results: read them by 'resultAt' and "
        "'results'. The road is in the docstring.")
