"""
QHttpHeaderRangeSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qhttpheaders.h, Qt 6.12.0. Changes made here are lost, save
#  'ranges', 'setRanges', written by hand on 2026-12-06, and '__init__',
#  '__implicit_from__', 'setRanges', '__doc__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterable, List, Never, Optional

  from ..QtCore import QDebug
  from . import QHttpHeaderRangeSpec
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QHttpHeaderRangeSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpHeaderRangeSet: a plain Python object standing
  in front of one C++ QHttpHeaderRangeSet.

  C++ hands a QHttpHeaderRangeSet around as a copy, so every C++
  QHttpHeaderRangeSet behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHttpHeaderRangeSet that has a ritual and that
  Python can call so far, 6 names in all: 'swap', '__rlshift__', '__eq__',
  '__ne__', 'ranges', 'setRanges'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpHeaderRangeSet::QHttpHeaderRangeSet(QHttpHeaderRangeSet
    &&a0)': takes a type Python has no way to hand over yet.
  - Qt's 'QHttpHeaderRangeSet::QHttpHeaderRangeSet(QSpan<const
    QHttpHeaderRangeSpec> r)' and 'QHttpHeaderRangeSet::QHttpHeaderRangeSet(
    std::initializer_list<QHttpHeaderRangeSpec> r)': the form taking a list
    or a tuple of Python calls 'setRanges' in their place.
  - Qt's 'QHttpHeaderRangeSet &QHttpHeaderRangeSet::operator=(const
    QHttpHeaderRangeSet &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QHttpHeaderRangeSet
    &QHttpHeaderRangeSet::operator=(QHttpHeaderRangeSet &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QHttpHeaderRangeSet::~QHttpHeaderRangeSet()': the destructor:
    Python removes its C++ QHttpHeaderRangeSet by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QHttpHeaderRangeSet is created at the first use, not by
    'QHttpHeaderRangeSet(...)', and at once where it is handed ranges.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpHeaderRangeSet back gives a copy the ritual made
    for Python, in a new cute QHttpHeaderRangeSet.
  - Qt's functions over a QSpan, 'ranges' and 'setRanges', are written by
    hand, on rituals written by hand: the span is a list of Python of
    copies of the ranges when given, and any iterable of
    QHttpHeaderRangeSpec objects when taken, as 'ranges.setRanges([first,
    second])'. A tuple of a start and an end is one, as '{0, 499}' in C++.
  - A list or a tuple of ranges is taken wherever a QHttpHeaderRangeSet is,
    as in C++: 'headers.setRangeValues([(0, 499), (500, None)])'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpHeaderRangeSet'

  #  Qt's '~QHttpHeaderRangeSet()'. Naming it makes this a value class:
  #  Python owns every C++ QHttpHeaderRangeSet behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QHttpHeaderRangeSetD1Ev'

  #  What C++ makes a QHttpHeaderRangeSet of, unasked, where one is taken:
  #  Qt marks its constructors of a span and of a list in braces
  #  'Q_IMPLICIT'.
  __implicit_from__ = ('list', 'tuple')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpHeaderRangeSet:
    """
    Gives a new QHttpHeaderRangeSet made by Qt's copy constructor: a C++
    QHttpHeaderRangeSet of its own, which Python owns, holding what this one
    holds.
    """
    return QHttpHeaderRangeSet(self)

  def __deepcopy__(self, memo: dict) -> QHttpHeaderRangeSet:
    """As '__copy__': C++ copies a QHttpHeaderRangeSet whole."""
    return QHttpHeaderRangeSet(self)

  @overload(QDebug)
  def __rlshift__(self, debug: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug debug, const QHttpHeaderRangeSet
    &ranges)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#operator<<

    Parameters
    ----------

    debug : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug debug, const QHttpHeaderRangeSet &ranges)
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_Zls6QDebugRK19QHttpHeaderRangeSet',
        CuteMixin._valueOf(debug), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QHttpHeaderRangeSet) -> bool:
    """
    Calls Qt's 'bool operator==(const QHttpHeaderRangeSet &lhs, const
    QHttpHeaderRangeSet &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#operator==

    Parameters
    ----------

    rhs : QHttpHeaderRangeSet
      Passed on as a value: Qt reads the C++ QHttpHeaderRangeSet, which stays
      Python's own.
    """
    #  bool operator==(const QHttpHeaderRangeSet &lhs, const
    #      QHttpHeaderRangeSet &rhs)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZeqRK19QHttpHeaderRangeSetS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QHttpHeaderRangeSet) -> bool:
    """
    Calls Qt's 'bool operator!=(const QHttpHeaderRangeSet &lhs, const
    QHttpHeaderRangeSet &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#operator!=

    Parameters
    ----------

    rhs : QHttpHeaderRangeSet
      Passed on as a value: Qt reads the C++ QHttpHeaderRangeSet, which stays
      Python's own.
    """
    #  bool operator!=(const QHttpHeaderRangeSet &lhs, const
    #      QHttpHeaderRangeSet &rhs)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZneRK19QHttpHeaderRangeSetS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttpHeaderRangeSet::QHttpHeaderRangeSet()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#QHttpHeaderRangeSet
    """
    #  QHttpHeaderRangeSet::QHttpHeaderRangeSet()
    self._noteCreation(QHttpHeaderRangeSet, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN19QHttpHeaderRangeSetC1Ev',
    ))

  @overload(list)
  @overload(tuple)
  def __init__(self, r: Iterable[QHttpHeaderRangeSpec]) -> None:
    """
    Makes a set of ranges, as Qt's
    'QHttpHeaderRangeSet::QHttpHeaderRangeSet(QSpan<const
    QHttpHeaderRangeSpec> r)' does: 'QHttpHeaderRangeSet([(0, 499), (500,
    None)])'. Written by hand: an empty set, and then 'setRanges'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#QHttpHeaderRangeSet-3

    Parameters
    ----------

    r : Iterable[QHttpHeaderRangeSpec]
      The ranges, as 'setRanges' takes them.

    Raises
    ------

    TypeException
      'r' holds something that is no range.
    """
    #  QHttpHeaderRangeSet::QHttpHeaderRangeSet(QSpan<const
    #      QHttpHeaderRangeSpec> r)
    self._noteCreation(QHttpHeaderRangeSet, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN19QHttpHeaderRangeSetC1Ev',
    ))
    QHttpHeaderRangeSet.setRanges(self, r)

  @overload(THIS)
  def __init__(self, other: QHttpHeaderRangeSet) -> None:
    """
    Calls Qt's 'QHttpHeaderRangeSet::QHttpHeaderRangeSet(const
    QHttpHeaderRangeSet &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#QHttpHeaderRangeSet

    Parameters
    ----------

    other : QHttpHeaderRangeSet
      Passed on as a value: Qt reads the C++ QHttpHeaderRangeSet, which stays
      Python's own.
    """
    #  QHttpHeaderRangeSet::QHttpHeaderRangeSet(const QHttpHeaderRangeSet
    #      &other)
    self._noteCreation(QHttpHeaderRangeSet, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN19QHttpHeaderRangeSetC1ERKS_',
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
  def swap(self, other: QHttpHeaderRangeSet) -> None:
    """
    Calls Qt's 'void QHttpHeaderRangeSet::swap(QHttpHeaderRangeSet &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpheaderrangeset.html#swap

    Parameters
    ----------

    other : QHttpHeaderRangeSet
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QHttpHeaderRangeSet::swap(QHttpHeaderRangeSet &other)
    self.uglySide.call(
        'ritual_ZN19QHttpHeaderRangeSet4swapERS_', self._valueOf(other),
    )

  def ranges(self) -> List[QHttpHeaderRangeSpec]:
    """
    Gives the ranges of the set, in their order, as Qt's
    'QSpan<const QHttpHeaderRangeSpec> QHttpHeaderRangeSet::ranges()
    const' gives a view of them: '[(r.start, r.end) for r in
    headers.rangeValues().ranges()]'. Written by hand: the span is a view
    into the set, so each range is copied at once, by rituals written by
    hand, while the set lives.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#ranges

    Returns
    -------

    List[QHttpHeaderRangeSpec]
      A list of Python, of a new cute QHttpHeaderRangeSpec for each range,
      each a copy Python owns: a change of the set later leaves them as
      they are, and a change of them leaves the set as it is.
    """
    #  QSpan<const QHttpHeaderRangeSpec> QHttpHeaderRangeSet::ranges()
    #      const
    from . import QHttpHeaderRangeSpec
    size = self.uglySide.call('ritual_cute_http_ranges_size')
    return [
        QHttpHeaderRangeSpec._cuteOwning(
            self.uglySide.call('ritual_cute_http_range_at', index))
        for index in range(size)
    ]

  def setRanges(self, r: Iterable[QHttpHeaderRangeSpec]) -> None:
    """
    Sets the ranges of the set, in their order, as Qt's 'void
    QHttpHeaderRangeSet::setRanges(QSpan<const QHttpHeaderRangeSpec> r)'
    does: 'ranges.setRanges([first, second])'. Written by hand: the span
    of C++ is one iterable of Python, which a ritual written by hand hands
    Qt as a span of copies; Qt keeps a copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpheaderrangeset.html#setRanges

    Parameters
    ----------

    r : Iterable[QHttpHeaderRangeSpec]
      A list, a tuple, a generator or any other iterable of Python, holding
      QHttpHeaderRangeSpec objects and nothing else, save that a tuple of
      two is made one, as '(0, 499)' or '(500, None)'. An empty one leaves
      the set without ranges.

    Raises
    ------

    TypeException
      'r' is no iterable, or holds something that is no
      QHttpHeaderRangeSpec. Nothing reaches C++ then, and the set keeps
      what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from collections.abc import Iterable as IterableType
    from worktoy.waitaminute import TypeException
    from . import QHttpHeaderRangeSpec
    try:
      iterator = iter(r)
    except TypeError as typeError:
      raise TypeException('r', r, IterableType) from typeError
    items = [
        QHttpHeaderRangeSpec(*item)
        if type(item) is tuple and len(item) == 2 else item
        for item in iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QHttpHeaderRangeSpec):
        raise TypeException('r[%d]' % index, item, QHttpHeaderRangeSpec)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [
        self._valueOf(item, 'QHttpHeaderRangeSpec') for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    #  void QHttpHeaderRangeSet::setRanges(QSpan<const
    #      QHttpHeaderRangeSpec> r)
    self.uglySide.call(
        'ritual_cute_http_set_ranges', ctypes.addressof(array), len(items),
    )
