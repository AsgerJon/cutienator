"""
QPlaceProposedSearchResultPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplaceproposedsearchresult_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPlaceProposedSearchResultPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QPlaceSearchResult, QPlaceSearchResultPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlaceProposedSearchResultPrivate(QPlaceSearchResultPrivate):
  """
  The cute side of Qt's QPlaceProposedSearchResultPrivate: a plain Python
  object standing in front of one C++ QPlaceProposedSearchResultPrivate.

  It is built on the cute 'QPlaceSearchResultPrivate', as Qt's
  QPlaceProposedSearchResultPrivate is built on Qt's
  QPlaceSearchResultPrivate, and has everything that class has.

  C++ hands a QPlaceProposedSearchResultPrivate around as a copy, so every
  C++ QPlaceProposedSearchResultPrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QPlaceProposedSearchResultPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'compare', 'clone',
  'type'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QPlaceProposedSearchResultPrivate that Python can read are
  attributes, 1 in all: 'searchRequest'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QPlaceProposedSearchResultPrivate::copyIfPossible(
    QSharedDataPointer<QPlaceSearchResultPrivate> &d_ptr, const
    QPlaceSearchResult &other)': names
    'QSharedDataPointer<QPlaceSearchResultPrivate>', which has no cute class
    yet.
  - Qt's
    'QPlaceProposedSearchResultPrivate::~QPlaceProposedSearchResultPrivate(
    )': the destructor: Python removes its C++
    QPlaceProposedSearchResultPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceProposedSearchResultPrivate is created at the first use,
    not by 'QPlaceProposedSearchResultPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceProposedSearchResultPrivate back gives a copy
    the ritual made for Python, in a new cute
    QPlaceProposedSearchResultPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceProposedSearchResultPrivate'

  #  A C++ QPlaceProposedSearchResultPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlaceProposedSearchResultPrivate'

  #  Qt's '~QPlaceProposedSearchResultPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QPlaceProposedSearchResultPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QPlaceProposedSearchResultPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceProposedSearchResultPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  searchRequest = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @searchRequest.GET
  def _getSearchRequest(self) -> QPlaceSearchRequest:
    """
    Reads Qt's data member 'QPlaceSearchRequest
    QPlaceProposedSearchResultPrivate::searchRequest' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QPlaceProposedSearchResultPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPlaceSearchRequest
    #      QPlaceProposedSearchResultPrivate::searchRequest
    address = self.uglySide.call(
        'ritual_get_33QPlaceProposedSearchResultPrivate13searchRequest',
    )
    from . import QPlaceSearchRequest
    return QPlaceSearchRequest._cuteInside(address, self)

  @overload(QPlaceSearchResultPrivate)
  @overload(NoneType)
  def compare(self, other: Optional[QPlaceSearchResultPrivate]) -> bool:
    """
    Calls Qt's 'bool QPlaceProposedSearchResultPrivate::compare(const
    QPlaceSearchResultPrivate *other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceproposedsearchresultprivate.html#compare

    Parameters
    ----------

    other : Optional[QPlaceSearchResultPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPlaceProposedSearchResultPrivate::compare(const
    #      QPlaceSearchResultPrivate *other) const
    ritual = (
        'ritual_ZNK33QPlaceProposedSearchResultPrivate7compareEPK25QPlaceSe'
        'archResultPrivate')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK33QPlaceProposedSearchResultPrivate7compareEPK25QP'
          'laceSearchResultPrivate')
    return self.uglySide.call(ritual, self._addressOf(other))

  def clone(self) -> Optional[QPlaceSearchResultPrivate]:
    """
    Calls Qt's 'QPlaceSearchResultPrivate
    *QPlaceProposedSearchResultPrivate::clone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceproposedsearchresultprivate.html#clone

    Returns
    -------

    Optional[QPlaceSearchResultPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlaceSearchResultPrivate *QPlaceProposedSearchResultPrivate::clone()
    #      const
    ritual = 'ritual_ZNK33QPlaceProposedSearchResultPrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK33QPlaceProposedSearchResultPrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QPlaceSearchResultPrivate._cuteAt(address)

  def type(self) -> QPlaceSearchResult.SearchResultType:
    """
    Calls Qt's 'QPlaceSearchResult::SearchResultType
    QPlaceProposedSearchResultPrivate::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceproposedsearchresultprivate.html#type

    Returns
    -------

    QPlaceSearchResult.SearchResultType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPlaceSearchResult.SearchResultType(number)' gives.
    """
    #  QPlaceSearchResult::SearchResultType
    #      QPlaceProposedSearchResultPrivate::type() const
    ritual = 'ritual_ZNK33QPlaceProposedSearchResultPrivate4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK33QPlaceProposedSearchResultPrivate4typeEv'
    return QPlaceSearchResult.SearchResultType(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @searchRequest.SET
  def _setSearchRequest(self, value: QPlaceSearchRequest) -> None:
    """
    Writes Qt's data member 'QPlaceSearchRequest
    QPlaceProposedSearchResultPrivate::searchRequest'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QPlaceSearchRequest
    if not isinstance(value, QPlaceSearchRequest):
      raise TypeException('searchRequest', value, QPlaceSearchRequest)
    #  writes the data member QPlaceSearchRequest
    #      QPlaceProposedSearchResultPrivate::searchRequest
    self.uglySide.call(
        'ritual_set_33QPlaceProposedSearchResultPrivate13searchRequest',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceProposedSearchResultPrivate:
    """
    Gives a new QPlaceProposedSearchResultPrivate made by Qt's copy
    constructor: a C++ QPlaceProposedSearchResultPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QPlaceProposedSearchResultPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceProposedSearchResultPrivate:
    """As '__copy__': C++ copies a QPlaceProposedSearchResultPrivate whole."""
    return QPlaceProposedSearchResultPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceProposedSearchResultPrivate::QPlaceProposedSearchResultPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceproposedsearchresultprivate.html
    """
    #  QPlaceProposedSearchResultPrivate::QPlaceProposedSearchResultPrivate()
    self._noteCreation(
        QPlaceProposedSearchResultPrivate, lambda: Rituals.callFrom(
            'QtLocation', 'ritual_ZN33QPlaceProposedSearchResultPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QPlaceProposedSearchResultPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceProposedSearchResultPrivate::QPlaceProposedSearchResultPrivate(
    const QPlaceProposedSearchResultPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceproposedsearchresultprivate.html

    Parameters
    ----------

    other : QPlaceProposedSearchResultPrivate
      Passed on as a value: Qt reads the C++
      QPlaceProposedSearchResultPrivate, which stays Python's own.
    """
    #  QPlaceProposedSearchResultPrivate::
    #      QPlaceProposedSearchResultPrivate(const
    #      QPlaceProposedSearchResultPrivate &other)
    self._noteCreation(
        QPlaceProposedSearchResultPrivate, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN33QPlaceProposedSearchResultPrivateC1ERKS_',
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
