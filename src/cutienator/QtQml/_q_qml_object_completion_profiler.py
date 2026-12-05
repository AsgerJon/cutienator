"""
QQmlObjectCompletionProfiler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlObjectCompletionProfiler to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlVmeProfiler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlVmeProfiler = WAIT['QQmlVmeProfiler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlObjectCompletionProfiler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlObjectCompletionProfiler: a plain Python object
  standing in front of one C++ QQmlObjectCompletionProfiler.

  C++ hands a QQmlObjectCompletionProfiler around as a copy, so every C++
  QQmlObjectCompletionProfiler behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlObjectCompletionProfiler yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlObjectCompletionProfiler that Python can read are attributes, 1 in all:
  'profiler'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlObjectCompletionProfiler::~QQmlObjectCompletionProfiler()': the
    destructor: Python removes its C++ QQmlObjectCompletionProfiler by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlObjectCompletionProfiler is created at the first use, not by
    'QQmlObjectCompletionProfiler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlObjectCompletionProfiler back gives a copy the
    ritual made for Python, in a new cute QQmlObjectCompletionProfiler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlObjectCompletionProfiler'

  #  What C++ makes a QQmlObjectCompletionProfiler of, unasked, where a
  #  QQmlObjectCompletionProfiler is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlObjectCompletionProfiler is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlVmeProfiler',)

  #  Qt's '~QQmlObjectCompletionProfiler()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlObjectCompletionProfiler behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QQmlObjectCompletionProfilerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlObjectCompletionProfiler, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  profiler = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profiler.GET
  def _getProfiler(self) -> Optional[QQmlProfiler]:
    """
    Reads Qt's data member 'QQmlProfiler *
    QQmlObjectCompletionProfiler::profiler'.
    """
    #  reads the data member QQmlProfiler *
    #      QQmlObjectCompletionProfiler::profiler
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCompletionProfiler8profiler',
    )
    from . import QQmlProfiler
    return QQmlProfiler._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profiler.SET
  def _setProfiler(self, value: QQmlProfiler) -> None:
    """
    Writes Qt's data member 'QQmlProfiler *
    QQmlObjectCompletionProfiler::profiler'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlProfiler
    if not isinstance(value, (QQmlProfiler, NoneType)):
      raise TypeException('profiler', value, QQmlProfiler, NoneType)
    #  writes the data member QQmlProfiler *
    #      QQmlObjectCompletionProfiler::profiler
    self.uglySide.call(
        'ritual_set_28QQmlObjectCompletionProfiler8profiler',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlObjectCompletionProfiler:
    """
    Gives a new QQmlObjectCompletionProfiler made by Qt's copy constructor: a
    C++ QQmlObjectCompletionProfiler of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlObjectCompletionProfiler(self)

  def __deepcopy__(self, memo: dict) -> QQmlObjectCompletionProfiler:
    """As '__copy__': C++ copies a QQmlObjectCompletionProfiler whole."""
    return QQmlObjectCompletionProfiler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlVmeProfiler)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQmlVmeProfiler]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlObjectCompletionProfiler::QQmlObjectCompletionProfiler(
    QQmlVmeProfiler *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcompletionprofiler.html

    Parameters
    ----------

    parent : Optional[QQmlVmeProfiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlObjectCompletionProfiler::QQmlObjectCompletionProfiler(
    #      QQmlVmeProfiler *parent)
    self._noteCreation(
        QQmlObjectCompletionProfiler, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN28QQmlObjectCompletionProfilerC1EP15QQmlVmeProfiler',
            self._addressOf(parent),
        ))

  @overload(THIS)
  def __init__(self, other: QQmlObjectCompletionProfiler) -> None:
    """
    Notes what was given, for Qt's
    'QQmlObjectCompletionProfiler::QQmlObjectCompletionProfiler(const
    QQmlObjectCompletionProfiler &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcompletionprofiler.html

    Parameters
    ----------

    other : QQmlObjectCompletionProfiler
      Passed on as a value: Qt reads the C++ QQmlObjectCompletionProfiler,
      which stays Python's own.
    """
    #  QQmlObjectCompletionProfiler::QQmlObjectCompletionProfiler(const
    #      QQmlObjectCompletionProfiler &other)
    self._noteCreation(
        QQmlObjectCompletionProfiler, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN28QQmlObjectCompletionProfilerC1ERKS_',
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
