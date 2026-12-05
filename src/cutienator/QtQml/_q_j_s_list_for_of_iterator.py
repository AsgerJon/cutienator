"""
QJSListForOfIterator binding of the Qt C++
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


class QJSListForOfIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSListForOfIterator: a plain Python object standing
  in front of one C++ QJSListForOfIterator.

  C++ hands a QJSListForOfIterator around as a copy, so every C++
  QJSListForOfIterator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJSListForOfIterator that has a ritual and that
  Python can call so far, 1 name in all: 'init'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QJSListForOfIterator
  that Python can read are attributes, 1 in all: 'm_index'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJSListForOfIterator::~QJSListForOfIterator()': the destructor:
    Python removes its C++ QJSListForOfIterator by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QJSListForOfIterator is created at the first use, not by
    'QJSListForOfIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJSListForOfIterator back gives a copy the ritual
    made for Python, in a new cute QJSListForOfIterator.
  - Each name of Qt's QJSListForOfIterator that has no cute function yet,
    'hasNext', 'next', holds a function that raises 'NotImplementedError',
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
  __qt_class__ = 'QJSListForOfIterator'

  #  Qt's '~QJSListForOfIterator()'. Naming it makes this a value class:
  #  Python owns every C++ QJSListForOfIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QJSListForOfIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QJSListForOfIterator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'qsizetype QJSListForOfIterator::m_index'.
    """
    #  reads the data member qsizetype QJSListForOfIterator::m_index
    return self.uglySide.call('ritual_get_20QJSListForOfIterator7m_index')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QJSListForOfIterator::m_index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member qsizetype QJSListForOfIterator::m_index
    self.uglySide.call('ritual_set_20QJSListForOfIterator7m_index', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJSListForOfIterator:
    """
    Gives a new QJSListForOfIterator made by Qt's copy constructor: a C++
    QJSListForOfIterator of its own, which Python owns, holding what this one
    holds.
    """
    return QJSListForOfIterator(self)

  def __deepcopy__(self, memo: dict) -> QJSListForOfIterator:
    """As '__copy__': C++ copies a QJSListForOfIterator whole."""
    return QJSListForOfIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QJSListForOfIterator::QJSListForOfIterator()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjslistforofiterator.html#QJSListForOfIterator
    """
    #  QJSListForOfIterator::QJSListForOfIterator()
    self._noteCreation(QJSListForOfIterator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QJSListForOfIteratorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJSListForOfIterator) -> None:
    """
    Notes what was given, for Qt's
    'QJSListForOfIterator::QJSListForOfIterator(const QJSListForOfIterator
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjslistforofiterator.html#QJSListForOfIterator

    Parameters
    ----------

    other : QJSListForOfIterator
      Passed on as a value: Qt reads the C++ QJSListForOfIterator, which
      stays Python's own.
    """
    #  QJSListForOfIterator::QJSListForOfIterator(const QJSListForOfIterator
    #      &other)
    self._noteCreation(QJSListForOfIterator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QJSListForOfIteratorC1ERKS_',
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

  def init(self) -> None:
    """
    Calls Qt's 'void QJSListForOfIterator::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qjslistforofiterator.html#init
    """
    #  void QJSListForOfIterator::init()
    self.uglySide.call('ritual_ZN20QJSListForOfIterator4initEv')

  @staticmethod
  def hasNext(*__, **_) -> Never:
    """
    Qt's 'QJSListForOfIterator::hasNext': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QJSListForOfIterator.hasNext' has no cute function yet. Qt's "
        "'QJSListForOfIterator::hasNext': a template: a pattern and no "
        "single function.")

  @staticmethod
  def next(*__, **_) -> Never:
    """
    Qt's 'QJSListForOfIterator::next': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QJSListForOfIterator.next' has no cute function yet. Qt's "
        "'QJSListForOfIterator::next': a template: a pattern and no single "
        "function.")
