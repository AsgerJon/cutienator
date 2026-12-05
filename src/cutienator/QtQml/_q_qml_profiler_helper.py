"""
QQmlProfilerHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlProfilerHelper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlProfilerDefinitions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlProfiler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlProfiler = WAIT['QQmlProfiler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlProfilerHelper(QQmlProfilerDefinitions):
  """
  The cute side of Qt's QQmlProfilerHelper: a plain Python object standing in
  front of one C++ QQmlProfilerHelper.

  It is built on the cute 'QQmlProfilerDefinitions', as Qt's
  QQmlProfilerHelper is built on Qt's QQmlProfilerDefinitions, and has
  everything that class has.

  C++ hands a QQmlProfilerHelper around as a copy, so every C++
  QQmlProfilerHelper behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlProfilerHelper yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QQmlProfilerHelper that
  Python can read are attributes, 1 in all: 'profiler'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlProfilerHelper::~QQmlProfilerHelper()': the destructor: Python
    removes its C++ QQmlProfilerHelper by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlProfilerHelper is created at the first use, not by
    'QQmlProfilerHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProfilerHelper back gives a copy the ritual made
    for Python, in a new cute QQmlProfilerHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlProfilerHelper'

  #  What C++ makes a QQmlProfilerHelper of, unasked, where a
  #  QQmlProfilerHelper is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlProfilerHelper is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlProfiler',)

  #  Qt's '~QQmlProfilerHelper()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlProfilerHelper behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQmlProfilerHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlProfilerHelper, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  profiler = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profiler.GET
  def _getProfiler(self) -> Optional[QQmlProfiler]:
    """
    Reads Qt's data member 'QQmlProfiler * QQmlProfilerHelper::profiler'.
    """
    #  reads the data member QQmlProfiler * QQmlProfilerHelper::profiler
    address = self.uglySide.call('ritual_get_18QQmlProfilerHelper8profiler')
    from . import QQmlProfiler
    return QQmlProfiler._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profiler.SET
  def _setProfiler(self, value: QQmlProfiler) -> None:
    """
    Writes Qt's data member 'QQmlProfiler * QQmlProfilerHelper::profiler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlProfiler
    if not isinstance(value, (QQmlProfiler, NoneType)):
      raise TypeException('profiler', value, QQmlProfiler, NoneType)
    #  writes the data member QQmlProfiler * QQmlProfilerHelper::profiler
    self.uglySide.call(
        'ritual_set_18QQmlProfilerHelper8profiler', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlProfilerHelper:
    """
    Gives a new QQmlProfilerHelper made by Qt's copy constructor: a C++
    QQmlProfilerHelper of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlProfilerHelper(self)

  def __deepcopy__(self, memo: dict) -> QQmlProfilerHelper:
    """As '__copy__': C++ copies a QQmlProfilerHelper whole."""
    return QQmlProfilerHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlProfiler)
  @overload(NoneType)
  def __init__(self, profiler: Optional[QQmlProfiler]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProfilerHelper::QQmlProfilerHelper(QQmlProfiler *profiler)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprofilerhelper.html#QQmlProfilerHelper

    Parameters
    ----------

    profiler : Optional[QQmlProfiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlProfilerHelper::QQmlProfilerHelper(QQmlProfiler *profiler)
    self._noteCreation(QQmlProfilerHelper, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlProfilerHelperC1EP12QQmlProfiler',
        self._addressOf(profiler),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlProfilerHelper) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProfilerHelper::QQmlProfilerHelper(const QQmlProfilerHelper
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprofilerhelper.html#QQmlProfilerHelper

    Parameters
    ----------

    other : QQmlProfilerHelper
      Passed on as a value: Qt reads the C++ QQmlProfilerHelper, which stays
      Python's own.
    """
    #  QQmlProfilerHelper::QQmlProfilerHelper(const QQmlProfilerHelper
    #      &other)
    self._noteCreation(QQmlProfilerHelper, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlProfilerHelperC1ERKS_',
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
