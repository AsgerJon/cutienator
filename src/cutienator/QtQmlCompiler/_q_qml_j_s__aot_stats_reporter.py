"""
QQmlJS::AotStatsReporter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilerstatsreporter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlJS::AotStatsReporter to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QTextStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextStream = WAIT['QTextStream']


class AotStatsReporter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AotStatsReporter: a plain Python object
  standing in front of one C++ QQmlJS::AotStatsReporter.

  C++ hands a QQmlJS::AotStatsReporter around as a copy, so every C++
  QQmlJS::AotStatsReporter behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJS::AotStatsReporter that has a ritual and that
  Python can call so far, 4 names in all: 'format', 'formatDetailedStats',
  'formatSummary', 'formatSuccessRate'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AotStatsReporter::~AotStatsReporter()': the destructor:
    Python removes its C++ QQmlJS::AotStatsReporter by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQmlJS::AotStatsReporter is created at the first use, not by
    'QQmlJS::AotStatsReporter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::AotStatsReporter back gives a copy the ritual
    made for Python, in a new cute QQmlJS::AotStatsReporter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AotStatsReporter'

  #  Qt's '~QQmlJS::AotStatsReporter()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::AotStatsReporter behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS16AotStatsReporterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def format(self) -> str:
    """
    Calls Qt's 'QString QQmlJS::AotStatsReporter::format() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsreporter.html#format

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJS::AotStatsReporter::format() const
    return self.uglySide.call('ritual_ZNK6QQmlJS16AotStatsReporter6formatEv')

  @overload(int, int, int)
  def formatSuccessRate(
      self,
      codegens: int,
      successes: int,
      skips: int,
  ) -> str:
    """
    Calls Qt's 'QString QQmlJS::AotStatsReporter::formatSuccessRate(int
    codegens, int successes, int skips) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsreporter.html#formatSuccessRate

    Parameters
    ----------

    codegens : int
      Passed on as it is.

    successes : int
      Passed on as it is.

    skips : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJS::AotStatsReporter::formatSuccessRate(int codegens, int
    #      successes, int skips) const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS16AotStatsReporter17formatSuccessRateEiii',
        codegens, successes, skips,
    )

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

  @overload(WAIT['QQmlJS.AotStats'], QStringList, QStringList)
  def __init__(
      self,
      stats: QQmlJS.AotStats,
      emptyModules: QStringList,
      onlyBytecodeModules: QStringList,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AotStatsReporter::AotStatsReporter(const QQmlJS::AotStats
    &stats, const QStringList &emptyModules, const QStringList
    &onlyBytecodeModules)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsreporter.html#AotStatsReporter

    Parameters
    ----------

    stats : QQmlJS.AotStats
      Passed on as a value: Qt reads the C++ QQmlJS::AotStats, which stays
      Python's own.

    emptyModules : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    onlyBytecodeModules : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QQmlJS::AotStatsReporter::AotStatsReporter(const QQmlJS::AotStats
    #      &stats, const QStringList &emptyModules, const QStringList
    #      &onlyBytecodeModules)
    self._noteCreation(AotStatsReporter, lambda: Rituals.call(
        'ritual_ZN6QQmlJS16AotStatsReporterC1ERKNS_8AotStatsERK5QListI7QStr'
        'ingES8_',
        self._valueOf(stats), self._valueOf(emptyModules),
        self._valueOf(onlyBytecodeModules),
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

  @overload(QTextStream)
  def formatDetailedStats(self, s: QTextStream) -> None:
    """
    Calls Qt's 'void
    QQmlJS::AotStatsReporter::formatDetailedStats(QTextStream &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsreporter.html#formatDetailedStats

    Parameters
    ----------

    s : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlJS::AotStatsReporter::formatDetailedStats(QTextStream &a0)
    #      const
    self.uglySide.call(
        'ritual_ZNK6QQmlJS16AotStatsReporter19formatDetailedStatsER11QTextS'
        'tream',
        self._addressOf(s),
    )

  @overload(QTextStream)
  def formatSummary(self, s: QTextStream) -> None:
    """
    Calls Qt's 'void QQmlJS::AotStatsReporter::formatSummary(QTextStream &a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsreporter.html#formatSummary

    Parameters
    ----------

    s : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlJS::AotStatsReporter::formatSummary(QTextStream &a0) const
    self.uglySide.call(
        'ritual_ZNK6QQmlJS16AotStatsReporter13formatSummaryER11QTextStream',
        self._addressOf(s),
    )
