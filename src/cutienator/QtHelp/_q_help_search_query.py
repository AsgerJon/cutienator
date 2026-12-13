"""
QHelpSearchQuery binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHelp/qhelpsearchengine.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QStringList


class QHelpSearchQuery(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHelpSearchQuery: a plain Python object standing in
  front of one C++ QHelpSearchQuery.

  C++ hands a QHelpSearchQuery around as a copy, so every C++
  QHelpSearchQuery behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QHelpSearchQuery yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QHelpSearchQuery that Python
  can read are attributes, 2 in all: 'fieldName', 'wordList'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHelpSearchQuery::~QHelpSearchQuery()': the destructor: Python
    removes its C++ QHelpSearchQuery by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QHelpSearchQuery is created by 'QHelpSearchQuery(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHelpSearchQuery back gives a copy the ritual made
    for Python, in a new cute QHelpSearchQuery.
  """

  #  The enums Qt writes inside QHelpSearchQuery, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class FieldName(CuteNum):
    """
    The enum 'QHelpSearchQuery::FieldName' of Qt, with the 6 names Qt gives
    in it.
    """

    DEFAULT = Kee[int](0)
    FUZZY = Kee[int](1)
    WITHOUT = Kee[int](2)
    PHRASE = Kee[int](3)
    ALL = Kee[int](4)
    ATLEAST = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHelpSearchQuery'

  #  Qt's '~QHelpSearchQuery()'. Naming it makes this a value class: Python
  #  owns every C++ QHelpSearchQuery behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QHelpSearchQueryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHelpSearchQuery, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fieldName = Field()
  wordList = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fieldName.GET
  def _getFieldName(self) -> FieldName:
    """
    Reads Qt's data member 'QHelpSearchQuery::FieldName
    QHelpSearchQuery::fieldName'.
    """
    #  reads the data member FieldName QHelpSearchQuery::fieldName
    return QHelpSearchQuery.FieldName(self.uglySide.call(
        'ritual_get_16QHelpSearchQuery9fieldName',
    ))

  @wordList.GET
  def _getWordList(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QHelpSearchQuery::wordList' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHelpSearchQuery. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QHelpSearchQuery::wordList
    address = self.uglySide.call('ritual_get_16QHelpSearchQuery8wordList')
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fieldName.SET
  def _setFieldName(self, value: FieldName) -> None:
    """
    Writes Qt's data member 'QHelpSearchQuery::FieldName
    QHelpSearchQuery::fieldName'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QHelpSearchQuery.FieldName):
      raise TypeException('fieldName', value, QHelpSearchQuery.FieldName)
    #  writes the data member FieldName QHelpSearchQuery::fieldName
    self.uglySide.call(
        'ritual_set_16QHelpSearchQuery9fieldName', value.value,
    )

  @wordList.SET
  def _setWordList(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QHelpSearchQuery::wordList'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('wordList', value, QStringList)
    #  writes the data member QStringList QHelpSearchQuery::wordList
    self.uglySide.call(
        'ritual_set_16QHelpSearchQuery8wordList', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHelpSearchQuery:
    """
    Gives a new QHelpSearchQuery made by Qt's copy constructor: a C++
    QHelpSearchQuery of its own, which Python owns, holding what this one
    holds.
    """
    return QHelpSearchQuery(self)

  def __deepcopy__(self, memo: dict) -> QHelpSearchQuery:
    """As '__copy__': C++ copies a QHelpSearchQuery whole."""
    return QHelpSearchQuery(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHelpSearchQuery::QHelpSearchQuery()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchquery.html#QHelpSearchQuery
    """
    #  QHelpSearchQuery::QHelpSearchQuery()
    self._noteCreation(QHelpSearchQuery, lambda: Rituals.callFrom(
        'QtHelp', 'ritual_ZN16QHelpSearchQueryC1Ev',
    ))

  @overload(FieldName, QStringList)
  def __init__(self, field: FieldName, wordList_: QStringList) -> None:
    """
    Calls Qt's 'QHelpSearchQuery::QHelpSearchQuery(FieldName field, const
    QStringList &wordList_)' at once, as C++ does: Qt reads what it is handed
    as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchquery.html#QHelpSearchQuery

    Parameters
    ----------

    field : FieldName
      Passed on as its number.

    wordList_ : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QHelpSearchQuery::QHelpSearchQuery(FieldName field, const QStringList
    #      &wordList_)
    self._noteCreation(QHelpSearchQuery, lambda: Rituals.callFrom(
        'QtHelp',
        'ritual_ZN16QHelpSearchQueryC1ENS_9FieldNameERK5QListI7QStringE',
        field.value, self._valueOf(wordList_),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QHelpSearchQuery) -> None:
    """
    Calls Qt's 'QHelpSearchQuery::QHelpSearchQuery(const QHelpSearchQuery
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchquery.html#QHelpSearchQuery

    Parameters
    ----------

    other : QHelpSearchQuery
      Passed on as a value: Qt reads the C++ QHelpSearchQuery, which stays
      Python's own.
    """
    #  QHelpSearchQuery::QHelpSearchQuery(const QHelpSearchQuery &other)
    self._noteCreation(QHelpSearchQuery, lambda: Rituals.callFrom(
        'QtHelp', 'ritual_ZN16QHelpSearchQueryC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QHelpSearchQuery>': the list of QHelpSearchQuery, which
#  'QList[QHelpSearchQuery]' gives. It is made here, so that there is one as
#  soon as there can be a QHelpSearchQuery.
QList.createSpecialization(
    QHelpSearchQuery, 'value',
    make='ritual_list_make_QHelpSearchQuery',
    add='ritual_list_add_QHelpSearchQuery',
    size='ritual_list_size_QHelpSearchQuery',
    at='ritual_list_at_QHelpSearchQuery',
    drop='ritual_list_drop_QHelpSearchQuery',
)
