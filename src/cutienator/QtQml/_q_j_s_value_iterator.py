"""
QJSValueIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qjsvalueiterator.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QJSValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']


class QJSValueIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSValueIterator: a plain Python object standing in
  front of one C++ QJSValueIterator.

  Nothing of Qt takes a QJSValueIterator over once a program made it, so the
  C++ QJSValueIterator behind a cute one a program made is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes, and its destructor runs then, as it does in C++ at the end of
  a block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QJSValueIterator that has a ritual and that Python
  can call so far, 4 names in all: 'hasNext', 'next', 'name', 'value'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJSValueIterator::~QJSValueIterator()': the destructor: Python
    removes its C++ QJSValueIterator by it, and has no other use for it.
  - Qt's 'QJSValueIterator &QJSValueIterator::operator=(QJSValue &value)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QJSValueIterator is created by 'QJSValueIterator(...)' at once,
    as C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QJSValueIterator a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSValueIterator'

  #  What C++ makes a QJSValueIterator of, unasked, where a QJSValueIterator
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QJSValueIterator is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QJSValue',)

  #  Qt's '~QJSValueIterator()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QJSValueIterator behind a cute
  #  one a program made, and removes it by this ritual when the cute object
  #  goes.
  __delete_ritual__ = 'ritual_ZN16QJSValueIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hasNext(self) -> bool:
    """
    Calls Qt's 'bool QJSValueIterator::hasNext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsvalueiterator.html#hasNext
    """
    #  bool QJSValueIterator::hasNext() const
    return self.uglySide.call('ritual_ZNK16QJSValueIterator7hasNextEv')

  def name(self) -> str:
    """
    Calls Qt's 'QString QJSValueIterator::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsvalueiterator.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJSValueIterator::name() const
    return self.uglySide.call('ritual_ZNK16QJSValueIterator4nameEv')

  def value(self) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSValueIterator::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsvalueiterator.html#value

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSValueIterator::value() const
    address = self.uglySide.call('ritual_ZNK16QJSValueIterator5valueEv')
    from . import QJSValue
    return QJSValue._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QJSValue)
  def __init__(self, value: QJSValue) -> None:
    """
    Calls Qt's 'QJSValueIterator::QJSValueIterator(const QJSValue &value)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsvalueiterator.html#QJSValueIterator

    Parameters
    ----------

    value : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  QJSValueIterator::QJSValueIterator(const QJSValue &value)
    self._noteCreation(QJSValueIterator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QJSValueIteratorC1ERK8QJSValue',
        self._valueOf(value),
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

  def next(self) -> bool:
    """
    Calls Qt's 'bool QJSValueIterator::next()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsvalueiterator.html#next
    """
    #  bool QJSValueIterator::next()
    return self.uglySide.call('ritual_ZN16QJSValueIterator4nextEv')
