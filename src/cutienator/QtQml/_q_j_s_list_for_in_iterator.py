"""
QJSListForInIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtQml/qjslist.h,
#  Qt 6.12.0. Changes made here are lost.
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
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QJSListForInIterator that Python can read are attributes, 2 in all:
  'm_index', 'm_size'; see the section 'NAMESPACE'.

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
  #  The data members of Qt's QJSListForInIterator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_index = Field()
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'qsizetype QJSListForInIterator::m_index'.
    """
    #  reads the data member qsizetype QJSListForInIterator::m_index
    return self.uglySide.call('ritual_get_20QJSListForInIterator7m_index')

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'qsizetype QJSListForInIterator::m_size'.
    """
    #  reads the data member qsizetype QJSListForInIterator::m_size
    return self.uglySide.call('ritual_get_20QJSListForInIterator6m_size')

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

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QJSListForInIterator::m_index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member qsizetype QJSListForInIterator::m_index
    self.uglySide.call('ritual_set_20QJSListForInIterator7m_index', value)

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QJSListForInIterator::m_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member qsizetype QJSListForInIterator::m_size
    self.uglySide.call('ritual_set_20QJSListForInIterator6m_size', value)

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
    Notes what was given, for Qt's
    'QJSListForInIterator::QJSListForInIterator(const QJSListForInIterator
    &other)', which is called at the first use.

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
    Qt's 'QJSListForInIterator::init': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QJSListForInIterator.init' has no cute function yet. Qt's "
        "'QJSListForInIterator::init': a template: a pattern and no single "
        "function.")
