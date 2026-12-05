"""
QQmlXmlListModelQueryResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlXmlListModelQueryResult to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQmlXmlListModelQueryResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlXmlListModelQueryResult: a plain Python object
  standing in front of one C++ QQmlXmlListModelQueryResult.

  C++ hands a QQmlXmlListModelQueryResult around as a copy, so every C++
  QQmlXmlListModelQueryResult behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlXmlListModelQueryResult yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlXmlListModelQueryResult that Python can read are attributes, 1 in all:
  'queryId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlXmlListModelQueryResult::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'QQmlXmlListModelQueryResult::~QQmlXmlListModelQueryResult()': the
    destructor: Python removes its C++ QQmlXmlListModelQueryResult by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlXmlListModelQueryResult is created at the first use, not by
    'QQmlXmlListModelQueryResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlXmlListModelQueryResult back gives a copy the
    ritual made for Python, in a new cute QQmlXmlListModelQueryResult.
  """

  #  The enums Qt writes inside QQmlXmlListModelQueryResult, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlXmlListModelQueryResult::QmlIsAnonymous' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlXmlListModelQueryResult'

  #  Qt's '~QQmlXmlListModelQueryResult()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlXmlListModelQueryResult behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQmlXmlListModelQueryResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlXmlListModelQueryResult, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  queryId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @queryId.GET
  def _getQueryId(self) -> int:
    """
    Reads Qt's data member 'int QQmlXmlListModelQueryResult::queryId'.
    """
    #  reads the data member int QQmlXmlListModelQueryResult::queryId
    return self.uglySide.call(
        'ritual_get_27QQmlXmlListModelQueryResult7queryId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @queryId.SET
  def _setQueryId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlXmlListModelQueryResult::queryId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('queryId', value, int)
    #  writes the data member int QQmlXmlListModelQueryResult::queryId
    self.uglySide.call(
        'ritual_set_27QQmlXmlListModelQueryResult7queryId', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlXmlListModelQueryResult:
    """
    Gives a new QQmlXmlListModelQueryResult made by Qt's copy constructor: a
    C++ QQmlXmlListModelQueryResult of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlXmlListModelQueryResult(self)

  def __deepcopy__(self, memo: dict) -> QQmlXmlListModelQueryResult:
    """As '__copy__': C++ copies a QQmlXmlListModelQueryResult whole."""
    return QQmlXmlListModelQueryResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlXmlListModelQueryResult::QQmlXmlListModelQueryResult()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodelqueryresult.html
    """
    #  QQmlXmlListModelQueryResult::QQmlXmlListModelQueryResult()
    self._noteCreation(QQmlXmlListModelQueryResult, lambda: Rituals.callFrom(
        'QtQmlXmlListModel', 'ritual_ZN27QQmlXmlListModelQueryResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlXmlListModelQueryResult) -> None:
    """
    Notes what was given, for Qt's
    'QQmlXmlListModelQueryResult::QQmlXmlListModelQueryResult(const
    QQmlXmlListModelQueryResult &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodelqueryresult.html

    Parameters
    ----------

    other : QQmlXmlListModelQueryResult
      Passed on as a value: Qt reads the C++ QQmlXmlListModelQueryResult,
      which stays Python's own.
    """
    #  QQmlXmlListModelQueryResult::QQmlXmlListModelQueryResult(const
    #      QQmlXmlListModelQueryResult &other)
    self._noteCreation(QQmlXmlListModelQueryResult, lambda: Rituals.callFrom(
        'QtQmlXmlListModel', 'ritual_ZN27QQmlXmlListModelQueryResultC1ERKS_',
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
