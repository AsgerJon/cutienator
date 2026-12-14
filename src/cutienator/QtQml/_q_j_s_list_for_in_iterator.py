"""
QJSListForInIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtQml/qjslist.h,
#  Qt 6.12.0. Changes made here are lost, save 'init', whose docstring and
#  message were written by hand on 2026-12-12, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QJSListForInIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSListForInIterator: a plain Python object standing
  in front of one C++ QJSListForInIterator.

  C++ hands a QJSListForInIterator around as a copy, so every C++
  QJSListForInIterator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJSListForInIterator that has a ritual and that
  Python can call so far, 2 names in all: 'hasNext', 'next'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJSListForInIterator::~QJSListForInIterator()': the destructor:
    Python removes its C++ QJSListForInIterator by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QJSListForInIterator is created at the first use, not by
    'QJSListForInIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJSListForInIterator back gives a copy the ritual
    made for Python, in a new cute QJSListForInIterator.
  - Each name of Qt's QJSListForInIterator that has no cute function yet,
    'init', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSListForInIterator'

  #  Qt's '~QJSListForInIterator()'. Naming it makes this a value class:
  #  Python owns every C++ QJSListForInIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QJSListForInIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hasNext(self) -> bool:
    """
    Calls Qt's 'bool QJSListForInIterator::hasNext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjslistforiniterator.html#hasNext
    """
    #  bool QJSListForInIterator::hasNext() const
    return self.uglySide.call('ritual_ZNK20QJSListForInIterator7hasNextEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJSListForInIterator:
    """
    Gives a new QJSListForInIterator made by Qt's copy constructor: a C++
    QJSListForInIterator of its own, which Python owns, holding what this one
    holds.
    """
    return QJSListForInIterator(self)

  def __deepcopy__(self, memo: dict) -> QJSListForInIterator:
    """As '__copy__': C++ copies a QJSListForInIterator whole."""
    return QJSListForInIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QJSListForInIterator::QJSListForInIterator()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjslistforiniterator.html#QJSListForInIterator
    """
    #  QJSListForInIterator::QJSListForInIterator()
    self._noteCreation(QJSListForInIterator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QJSListForInIteratorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJSListForInIterator) -> None:
    """
    Calls Qt's 'QJSListForInIterator::QJSListForInIterator(const
    QJSListForInIterator &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjslistforiniterator.html#QJSListForInIterator

    Parameters
    ----------

    other : QJSListForInIterator
      Passed on as a value: Qt reads the C++ QJSListForInIterator, which
      stays Python's own.
    """
    #  QJSListForInIterator::QJSListForInIterator(const QJSListForInIterator
    #      &other)
    self._noteCreation(QJSListForInIterator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QJSListForInIteratorC1ERKS_',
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

  def next(self) -> int:
    """
    Calls Qt's 'qsizetype QJSListForInIterator::next()'.

    Qt's own words: https://doc.qt.io/qt-6/qjslistforiniterator.html#next
    """
    #  qsizetype QJSListForInIterator::next()
    return self.uglySide.call('ritual_ZN20QJSListForInIterator4nextEv')

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QJSListForInIterator::init<List, Value>(const QJSList<List,
    Value> &list)': not a gap: names 'QJSList', which Qt keeps out of its
    public API: the heading of qjslist.h says 'This file is not part of the
    Qt API', and the class template serves the C++ that qmlcachegen writes
    from QML alone. cutienator covers Qt's public API alone, so it has no
    cute class of QJSList, and there is no QJSList to hand over.

    The road, should QJSList ever be taken in, which is his to rule: cute
    specializations of QJSList, as of 'QJSList<QList<QString>, QString>' and
    of 'QJSList<QQmlListProperty<QObject>, QObject *>', each on rituals
    written by hand in this part, and in this class's ritual file an instance
    of this template for each of them; then this function, taking such a
    list. Written by hand on 2026-12-12, and worded as no gap on 2026-12-14.
    """
    raise NotImplementedError(
        "'QJSListForInIterator.init' has no cute function yet. Qt's "
        "template 'QJSListForInIterator::init<List, Value>(const "
        "QJSList<List, Value> &list)' takes a QJSList, of qjslist.h, which "
        "Qt says is no part of its API, and which has no cute class; see "
        "the docstring.")
