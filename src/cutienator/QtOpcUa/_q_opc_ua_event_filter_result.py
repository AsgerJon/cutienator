"""
QOpcUaEventFilterResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuaeventfilterresult.h, Qt 6.12.0. Changes made here are lost,
#  save '_createUaStatusCodeList', 'selectClauseResults',
#  'selectClauseResultsRef', 'setSelectClauseResults',
#  'whereClauseResultsRef', written by hand on 2026-12-07 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never

  from . import QOpcUa, QOpcUaContentFilterElementResult
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaContentFilterElementResult = WAIT['QOpcUaContentFilterElementResult']


class QOpcUaEventFilterResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaEventFilterResult: a plain Python object
  standing in front of one C++ QOpcUaEventFilterResult.

  C++ hands a QOpcUaEventFilterResult around as a copy, so every C++
  QOpcUaEventFilterResult behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaEventFilterResult that has a ritual and that
  Python can call so far, 7 names in all: 'isGood', 'whereClauseResults',
  'setWhereClauseResults', 'selectClauseResults', 'selectClauseResultsRef',
  'setSelectClauseResults', 'whereClauseResultsRef'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaEventFilterResult &QOpcUaEventFilterResult::operator=(const
    QOpcUaEventFilterResult &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QOpcUaEventFilterResult::~QOpcUaEventFilterResult()': the
    destructor: Python removes its C++ QOpcUaEventFilterResult by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QOpcUaEventFilterResult is created at the first use, not by
    'QOpcUaEventFilterResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaEventFilterResult back gives a copy the ritual
    made for Python, in a new cute QOpcUaEventFilterResult.
  - Qt's 'selectClauseResults', 'selectClauseResultsRef' and
    'setSelectClauseResults' are written by hand: they give and take the
    cute 'QList[QOpcUa.UaStatusCode]', the list of an enum Qt declares in
    its namespace 'QOpcUa' and in no class, on rituals of that list written
    by hand in 'q_list_of_ua_status_codes.cpp'; see
    '_createUaStatusCodeList'. 'setSelectClauseResults' takes a list or
    tuple of Python of members as well, and refuses one holding anything
    else, and a list of Qt of another specialization, with 'TypeError'.
  - Qt's 'selectClauseResultsRef' and 'whereClauseResultsRef' are written
    by hand: each gives the cute list standing for the list this object
    holds, not a copy, and a change made through it changes this object,
    as C++'s reference does. As in C++, it is the list this object holds
    at the call: Qt shares what a copy of this object holds until one of
    the two is changed, so a list asked for before this object was copied
    and then changed stands for what the copy holds, and must not be used
    once the copy is gone.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaEventFilterResult'

  #  Qt's '~QOpcUaEventFilterResult()'. Naming it makes this a value class:
  #  Python owns every C++ QOpcUaEventFilterResult behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QOpcUaEventFilterResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isGood(self) -> bool:
    """
    Calls Qt's 'bool QOpcUaEventFilterResult::isGood() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html#isGood
    """
    #  bool QOpcUaEventFilterResult::isGood() const
    return self.uglySide.call('ritual_ZNK23QOpcUaEventFilterResult6isGoodEv')

  def whereClauseResults(self) -> QList[QOpcUaContentFilterElementResult]:
    """
    Calls Qt's 'QList<QOpcUaContentFilterElementResult>
    QOpcUaEventFilterResult::whereClauseResults() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html#whereClauseResults

    Returns
    -------

    QList[QOpcUaContentFilterElementResult]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QOpcUaContentFilterElementResult>
    #      QOpcUaEventFilterResult::whereClauseResults() const
    address = self.uglySide.call(
        'ritual_ZNK23QOpcUaEventFilterResult18whereClauseResultsEv',
    )
    from . import QOpcUaContentFilterElementResult
    return QList[QOpcUaContentFilterElementResult]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QOpcUaContentFilterElementResult])
  def setWhereClauseResults(
      self,
      whereClauseResult: QList[QOpcUaContentFilterElementResult],
  ) -> None:
    """
    Calls Qt's 'void QOpcUaEventFilterResult::setWhereClauseResults(const
    QList<QOpcUaContentFilterElementResult> &whereClauseResult)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html#setWhereClauseResults

    Parameters
    ----------

    whereClauseResult : QList[QOpcUaContentFilterElementResult]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOpcUaEventFilterResult::setWhereClauseResults(const
    #      QList<QOpcUaContentFilterElementResult> &whereClauseResult)
    self.uglySide.call(
        'ritual_ZN23QOpcUaEventFilterResult21setWhereClauseResultsERK5QList'
        'I32QOpcUaContentFilterElementResultE',
        self._valueOf(whereClauseResult),
    )

  @staticmethod
  def _createUaStatusCodeList() -> type:
    """
    Completes and gives the class of Qt's 'QList<QOpcUa::UaStatusCode>',
    which 'QList[QOpcUa.UaStatusCode]' gives, on the rituals written by
    hand on 2026-12-07 in 'q_list_of_ua_status_codes.cpp' of QtOpcUa. Qt
    declares the enum in its namespace 'QOpcUa' and in no class, so no
    class file completes this list as the class files complete the lists
    of their own enums. Called at the end of this file, and by each
    function giving or taking the list; completing it again changes
    nothing.
    """
    from . import QOpcUa
    return QList.createSpecialization(
        QOpcUa.UaStatusCode, 'enum',
        make='ritual_cute_ua_status_code_list_make',
        add='ritual_cute_ua_status_code_list_add',
        size='ritual_cute_ua_status_code_list_size',
        at='ritual_cute_ua_status_code_list_at',
        drop='ritual_cute_ua_status_code_list_drop',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaEventFilterResult:
    """
    Gives a new QOpcUaEventFilterResult made by Qt's copy constructor: a C++
    QOpcUaEventFilterResult of its own, which Python owns, holding what this
    one holds.
    """
    return QOpcUaEventFilterResult(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaEventFilterResult:
    """As '__copy__': C++ copies a QOpcUaEventFilterResult whole."""
    return QOpcUaEventFilterResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaEventFilterResult::QOpcUaEventFilterResult()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html
    """
    #  QOpcUaEventFilterResult::QOpcUaEventFilterResult()
    self._noteCreation(QOpcUaEventFilterResult, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN23QOpcUaEventFilterResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, rhs: QOpcUaEventFilterResult) -> None:
    """
    Calls Qt's 'QOpcUaEventFilterResult::QOpcUaEventFilterResult(const
    QOpcUaEventFilterResult &a0)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html

    Parameters
    ----------

    rhs : QOpcUaEventFilterResult
      Passed on as a value: Qt reads the C++ QOpcUaEventFilterResult, which
      stays Python's own.
    """
    #  QOpcUaEventFilterResult::QOpcUaEventFilterResult(const
    #      QOpcUaEventFilterResult &a0)
    self._noteCreation(QOpcUaEventFilterResult, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN23QOpcUaEventFilterResultC1ERKS_',
        self._valueOf(rhs),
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

  def selectClauseResults(self) -> QList[QOpcUa.UaStatusCode]:
    """
    Calls Qt's 'QList<QOpcUa::UaStatusCode>
    QOpcUaEventFilterResult::selectClauseResults() const'. Written by hand
    on 2026-12-07: the list of an enum Qt declares in no class has rituals
    written by hand; see '_createUaStatusCodeList'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html#selectClauseResults

    Returns
    -------

    QList[QOpcUa.UaStatusCode]
      A new cute list around the copy Qt gave back. Python owns it. Each
      element is the member of 'QOpcUa.UaStatusCode' of the number Qt gave.
    """
    kind = QOpcUaEventFilterResult._createUaStatusCodeList()
    #  QList<QOpcUa::UaStatusCode>
    #      QOpcUaEventFilterResult::selectClauseResults() const
    address = self.uglySide.call(
        'ritual_ZNK23QOpcUaEventFilterResult19selectClauseResultsEv',
    )
    return kind._cuteOwning(address)

  def selectClauseResultsRef(self) -> QList[QOpcUa.UaStatusCode]:
    """
    Calls Qt's 'QList<QOpcUa::UaStatusCode>
    &QOpcUaEventFilterResult::selectClauseResultsRef()'. Written by hand on
    2026-12-07: Qt gives the list this object holds, not a copy, and so
    does this function; see '_createUaStatusCodeList' for the list.

    Qt's own words, under 'selectClauseResultsRef':
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html

    Returns
    -------

    QList[QOpcUa.UaStatusCode]
      The cute list standing for the list this QOpcUaEventFilterResult
      holds itself: a change made through it, as 'append', changes this
      QOpcUaEventFilterResult, as in C++. It keeps this object alive while
      it is held, and Python never removes the C++ list.
    """
    kind = QOpcUaEventFilterResult._createUaStatusCodeList()
    #  QList<QOpcUa::UaStatusCode>
    #      &QOpcUaEventFilterResult::selectClauseResultsRef()
    address = self.uglySide.call(
        'ritual_ZN23QOpcUaEventFilterResult22selectClauseResultsRefEv',
    )
    return kind._cuteInside(address, self)

  @overload(QList)
  @overload(list)
  @overload(tuple)
  def setSelectClauseResults(self, selectClausesResult: Any) -> None:
    """
    Calls Qt's 'void QOpcUaEventFilterResult::setSelectClauseResults(const
    QList<QOpcUa::UaStatusCode> &selectClausesResult)'. Written by hand on
    2026-12-07: the list of an enum Qt declares in no class has rituals
    written by hand; see '_createUaStatusCodeList'.

    Qt's own words, under 'setSelectClauseResults':
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html

    Parameters
    ----------

    selectClausesResult : QList[QOpcUa.UaStatusCode]
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python of members of
      'QOpcUa.UaStatusCode' is made into one first.

    Raises
    ------

    TypeError
      A list of Qt of another specialization, or a list or tuple of Python
      holding something that is no member of 'QOpcUa.UaStatusCode', as a
      plain number. Nothing reaches C++.
    """
    kind = QOpcUaEventFilterResult._createUaStatusCodeList()
    if isinstance(selectClausesResult, (list, tuple)):
      selectClausesResult = kind(selectClausesResult)
    if not isinstance(selectClausesResult, kind):
      infoSpec = """'setSelectClauseResults' takes a '%s', or a list or
      tuple of its members, not a '%s'."""
      info = infoSpec % (kind.__name__, type(selectClausesResult).__name__)
      raise TypeError(' '.join(info.split()))
    #  void QOpcUaEventFilterResult::setSelectClauseResults(const
    #      QList<QOpcUa::UaStatusCode> &selectClausesResult)
    self.uglySide.call(
        'ritual_ZN23QOpcUaEventFilterResult22setSelectClauseResultsERK5QLi'
        'stIN6QOpcUa12UaStatusCodeEE',
        self._valueOf(selectClausesResult),
    )

  def whereClauseResultsRef(self) -> QList[QOpcUaContentFilterElementResult]:
    """
    Calls Qt's 'QList<QOpcUaContentFilterElementResult>
    &QOpcUaEventFilterResult::whereClauseResultsRef()'. Written by hand on
    2026-12-07: Qt gives the list this object holds, not a copy, and so
    does this function.

    Qt's own words, under 'whereClauseResultsRef':
    https://doc.qt.io/qt-6/qopcuaeventfilterresult.html

    Returns
    -------

    QList[QOpcUaContentFilterElementResult]
      The cute list standing for the list this QOpcUaEventFilterResult
      holds itself: a change made through it, as 'append', changes this
      QOpcUaEventFilterResult, as in C++. It keeps this object alive while
      it is held, and Python never removes the C++ list.
    """
    #  QList<QOpcUaContentFilterElementResult>
    #      &QOpcUaEventFilterResult::whereClauseResultsRef()
    address = self.uglySide.call(
        'ritual_ZN23QOpcUaEventFilterResult21whereClauseResultsRefEv',
    )
    from . import QOpcUaContentFilterElementResult
    return QList[QOpcUaContentFilterElementResult]._cuteInside(
        address, self)


#  Qt's 'QList<QOpcUa::UaStatusCode>', which 'QList[QOpcUa.UaStatusCode]'
#  gives, completed here, beside the functions giving and taking it (by
#  hand, 2026-12-07).
QOpcUaEventFilterResult._createUaStatusCodeList()
