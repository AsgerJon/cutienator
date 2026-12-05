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

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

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
  'formatSummary', 'formatSuccessRate'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQmlJS::AotStatsReporter
  that Python can read are attributes, 4 in all: 'm_aotstats',
  'm_emptyModules', 'm_onlyBytecodeModules', 'm_totalCounters'; see the
  section 'NAMESPACE'.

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

  #  The classes Qt writes inside QQmlJS::AotStatsReporter, each a class in
  #  here as in C++.

  class Counters(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJS::AotStatsReporter::Counters: a plain Python
    object standing in front of one C++ QQmlJS::AotStatsReporter::Counters.

    C++ hands a QQmlJS::AotStatsReporter::Counters around as a copy, so every
    C++ QQmlJS::AotStatsReporter::Counters behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlJS::AotStatsReporter::Counters yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJS::AotStatsReporter::Counters that Python can read are attributes, 3
    in all: 'successes', 'skips', 'codegens'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJS::AotStatsReporter::Counters::~Counters()': the destructor:
      Python removes its C++ QQmlJS::AotStatsReporter::Counters by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJS::AotStatsReporter::Counters is created at the first use,
      not by 'QQmlJS::AotStatsReporter::Counters(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJS::AotStatsReporter::Counters back gives a
      copy the ritual made for Python, in a new cute
      QQmlJS::AotStatsReporter::Counters.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJS::AotStatsReporter::Counters'

    #  Qt's '~QQmlJS::AotStatsReporter::Counters()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJS::AotStatsReporter::Counters
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN6QQmlJS16AotStatsReporter8CountersD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJS::AotStatsReporter::Counters, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    successes = Field()
    skips = Field()
    codegens = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @successes.GET
    def _getSuccesses(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJS::AotStatsReporter::Counters::successes'.
      """
      #  reads the data member int
      #      QQmlJS::AotStatsReporter::Counters::successes
      return self.uglySide.call(
          'ritual_get_6QQmlJS16AotStatsReporter8Counters9successes',
      )

    @skips.GET
    def _getSkips(self) -> int:
      """
      Reads Qt's data member 'int QQmlJS::AotStatsReporter::Counters::skips'.
      """
      #  reads the data member int QQmlJS::AotStatsReporter::Counters::skips
      return self.uglySide.call(
          'ritual_get_6QQmlJS16AotStatsReporter8Counters5skips',
      )

    @codegens.GET
    def _getCodegens(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJS::AotStatsReporter::Counters::codegens'.
      """
      #  reads the data member int
      #      QQmlJS::AotStatsReporter::Counters::codegens
      return self.uglySide.call(
          'ritual_get_6QQmlJS16AotStatsReporter8Counters8codegens',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @successes.SET
    def _setSuccesses(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJS::AotStatsReporter::Counters::successes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('successes', value, int)
      #  writes the data member int
      #      QQmlJS::AotStatsReporter::Counters::successes
      self.uglySide.call(
          'ritual_set_6QQmlJS16AotStatsReporter8Counters9successes', value,
      )

    @skips.SET
    def _setSkips(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJS::AotStatsReporter::Counters::skips'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('skips', value, int)
      #  writes the data member int QQmlJS::AotStatsReporter::Counters::skips
      self.uglySide.call(
          'ritual_set_6QQmlJS16AotStatsReporter8Counters5skips', value,
      )

    @codegens.SET
    def _setCodegens(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJS::AotStatsReporter::Counters::codegens'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('codegens', value, int)
      #  writes the data member int
      #      QQmlJS::AotStatsReporter::Counters::codegens
      self.uglySide.call(
          'ritual_set_6QQmlJS16AotStatsReporter8Counters8codegens', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Counters:
      """
      Gives a new QQmlJS::AotStatsReporter::Counters made by Qt's copy
      constructor: a C++ QQmlJS::AotStatsReporter::Counters of its own, which
      Python owns, holding what this one holds.
      """
      return AotStatsReporter.Counters(self)

    def __deepcopy__(self, memo: dict) -> Counters:
      """As '__copy__': C++ copies a QQmlJS::AotStatsReporter::Counters whole."""
      return AotStatsReporter.Counters(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJS::AotStatsReporter::Counters::Counters()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljs-aotstatsreporter-counters.html#Counters
      """
      #  QQmlJS::AotStatsReporter::Counters::Counters()
      self._noteCreation(AotStatsReporter.Counters, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN6QQmlJS16AotStatsReporter8CountersC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: AotStatsReporter.Counters) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJS::AotStatsReporter::Counters::Counters(const
      QQmlJS::AotStatsReporter::Counters &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljs-aotstatsreporter-counters.html#Counters

      Parameters
      ----------

      other : AotStatsReporter.Counters
        Passed on as a value: Qt reads the C++
        QQmlJS::AotStatsReporter::Counters, which stays Python's own.
      """
      #  QQmlJS::AotStatsReporter::Counters::Counters(const
      #      QQmlJS::AotStatsReporter::Counters &other)
      self._noteCreation(AotStatsReporter.Counters, lambda: Rituals.callFrom(
          'QtQmlCompiler',
          'ritual_ZN6QQmlJS16AotStatsReporter8CountersC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  #  The data members of Qt's QQmlJS::AotStatsReporter, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_aotstats = Field()
  m_emptyModules = Field()
  m_onlyBytecodeModules = Field()
  m_totalCounters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aotstats.GET
  def _getM_aotstats(self) -> QQmlJS.AotStats:
    """
    Reads Qt's data member 'const QQmlJS::AotStats &
    QQmlJS::AotStatsReporter::m_aotstats'.
    """
    #  reads the data member const AotStats &
    #      QQmlJS::AotStatsReporter::m_aotstats
    address = self.uglySide.call(
        'ritual_get_6QQmlJS16AotStatsReporter10m_aotstats',
    )
    return QQmlJS.AotStats._cuteOwning(address)

  @m_emptyModules.GET
  def _getM_emptyModules(self) -> QStringList:
    """
    Reads Qt's data member 'const QStringList &
    QQmlJS::AotStatsReporter::m_emptyModules'.
    """
    #  reads the data member const QStringList &
    #      QQmlJS::AotStatsReporter::m_emptyModules
    address = self.uglySide.call(
        'ritual_get_6QQmlJS16AotStatsReporter14m_emptyModules',
    )
    return QStringList._cuteOwning(address)

  @m_onlyBytecodeModules.GET
  def _getM_onlyBytecodeModules(self) -> QStringList:
    """
    Reads Qt's data member 'const QStringList &
    QQmlJS::AotStatsReporter::m_onlyBytecodeModules'.
    """
    #  reads the data member const QStringList &
    #      QQmlJS::AotStatsReporter::m_onlyBytecodeModules
    address = self.uglySide.call(
        'ritual_get_6QQmlJS16AotStatsReporter21m_onlyBytecodeModules',
    )
    return QStringList._cuteOwning(address)

  @m_totalCounters.GET
  def _getM_totalCounters(self) -> Counters:
    """
    Reads Qt's data member 'QQmlJS::AotStatsReporter::Counters
    QQmlJS::AotStatsReporter::m_totalCounters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AotStatsReporter. It keeps this object alive while it is held.
    """
    #  reads the data member Counters
    #      QQmlJS::AotStatsReporter::m_totalCounters
    address = self.uglySide.call(
        'ritual_get_6QQmlJS16AotStatsReporter15m_totalCounters',
    )
    return QQmlJS.AotStatsReporter.Counters._cuteInside(address, self)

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

  @m_totalCounters.SET
  def _setM_totalCounters(self, value: Counters) -> None:
    """
    Writes Qt's data member 'QQmlJS::AotStatsReporter::Counters
    QQmlJS::AotStatsReporter::m_totalCounters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.AotStatsReporter.Counters):
      raise TypeException(
          'm_totalCounters', value, QQmlJS.AotStatsReporter.Counters)
    #  writes the data member Counters
    #      QQmlJS::AotStatsReporter::m_totalCounters
    self.uglySide.call(
        'ritual_set_6QQmlJS16AotStatsReporter15m_totalCounters',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AotStatsReporter:
    """
    Gives a new QQmlJS::AotStatsReporter made by Qt's copy constructor: a C++
    QQmlJS::AotStatsReporter of its own, which Python owns, holding what this
    one holds.
    """
    return AotStatsReporter(self)

  def __deepcopy__(self, memo: dict) -> AotStatsReporter:
    """As '__copy__': C++ copies a QQmlJS::AotStatsReporter whole."""
    return AotStatsReporter(self)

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
    self._noteCreation(AotStatsReporter, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlJS16AotStatsReporterC1ERKNS_8AotStatsERK5QListI7QStr'
        'ingES8_',
        self._valueOf(stats), self._valueOf(emptyModules),
        self._valueOf(onlyBytecodeModules),
    ))

  @overload(THIS)
  def __init__(self, other: AotStatsReporter) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AotStatsReporter::AotStatsReporter(const
    QQmlJS::AotStatsReporter &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsreporter.html#AotStatsReporter

    Parameters
    ----------

    other : AotStatsReporter
      Passed on as a value: Qt reads the C++ QQmlJS::AotStatsReporter, which
      stays Python's own.
    """
    #  QQmlJS::AotStatsReporter::AotStatsReporter(const
    #      QQmlJS::AotStatsReporter &other)
    self._noteCreation(AotStatsReporter, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS16AotStatsReporterC1ERKS0_',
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
