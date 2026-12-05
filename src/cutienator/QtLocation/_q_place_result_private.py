"""
QPlaceResultPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplaceresult_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlaceResultPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class QPlaceResultPrivate(QPlaceSearchResultPrivate):
  """
  The cute side of Qt's QPlaceResultPrivate: a plain Python object standing
  in front of one C++ QPlaceResultPrivate.

  It is built on the cute 'QPlaceSearchResultPrivate', as Qt's
  QPlaceResultPrivate is built on Qt's QPlaceSearchResultPrivate, and has
  everything that class has.

  C++ hands a QPlaceResultPrivate around as a copy, so every C++
  QPlaceResultPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlaceResultPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'compare', 'clone', 'type'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlaceResultPrivate that Python can read are attributes, 3 in all:
  'distance', 'place', 'sponsored'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QPlaceResultPrivate::copyIfPossible(
    QSharedDataPointer<QPlaceSearchResultPrivate> &d_ptr, const
    QPlaceSearchResult &other)': names
    'QSharedDataPointer<QPlaceSearchResultPrivate>', which has no cute class
    yet.
  - Qt's 'QPlaceResultPrivate::~QPlaceResultPrivate()': the destructor:
    Python removes its C++ QPlaceResultPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPlaceResultPrivate is created at the first use, not by
    'QPlaceResultPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceResultPrivate back gives a copy the ritual made
    for Python, in a new cute QPlaceResultPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceResultPrivate'

  #  A C++ QPlaceResultPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlaceResultPrivate'

  #  Qt's '~QPlaceResultPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPlaceResultPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QPlaceResultPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceResultPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  distance = Field()
  place = Field()
  sponsored = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @distance.GET
  def _getDistance(self) -> float:
    """
    Reads Qt's data member 'qreal QPlaceResultPrivate::distance'.
    """
    #  reads the data member qreal QPlaceResultPrivate::distance
    return self.uglySide.call('ritual_get_19QPlaceResultPrivate8distance')

  @place.GET
  def _getPlace(self) -> QPlace:
    """
    Reads Qt's data member 'QPlace QPlaceResultPrivate::place' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPlaceResultPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPlace QPlaceResultPrivate::place
    address = self.uglySide.call('ritual_get_19QPlaceResultPrivate5place')
    from . import QPlace
    return QPlace._cuteInside(address, self)

  @sponsored.GET
  def _getSponsored(self) -> bool:
    """
    Reads Qt's data member 'bool QPlaceResultPrivate::sponsored'.
    """
    #  reads the data member bool QPlaceResultPrivate::sponsored
    return self.uglySide.call('ritual_get_19QPlaceResultPrivate9sponsored')

  @overload(QPlaceSearchResultPrivate)
  @overload(NoneType)
  def compare(self, other: Optional[QPlaceSearchResultPrivate]) -> bool:
    """
    Calls Qt's 'bool QPlaceResultPrivate::compare(const
    QPlaceSearchResultPrivate *other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceresultprivate.html#compare

    Parameters
    ----------

    other : Optional[QPlaceSearchResultPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPlaceResultPrivate::compare(const QPlaceSearchResultPrivate
    #      *other) const
    ritual = (
        'ritual_ZNK19QPlaceResultPrivate7compareEPK25QPlaceSearchResultPriv'
        'ate')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QPlaceResultPrivate7compareEPK25QPlaceSearchResu'
          'ltPrivate')
    return self.uglySide.call(ritual, self._addressOf(other))

  def clone(self) -> Optional[QPlaceSearchResultPrivate]:
    """
    Calls Qt's 'QPlaceSearchResultPrivate *QPlaceResultPrivate::clone()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceresultprivate.html#clone

    Returns
    -------

    Optional[QPlaceSearchResultPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlaceSearchResultPrivate *QPlaceResultPrivate::clone() const
    ritual = 'ritual_ZNK19QPlaceResultPrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QPlaceResultPrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QPlaceSearchResultPrivate._cuteAt(address)

  def type(self) -> QPlaceSearchResult.SearchResultType:
    """
    Calls Qt's 'QPlaceSearchResult::SearchResultType
    QPlaceResultPrivate::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceresultprivate.html#type

    Returns
    -------

    QPlaceSearchResult.SearchResultType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPlaceSearchResult.SearchResultType(number)' gives.
    """
    #  QPlaceSearchResult::SearchResultType QPlaceResultPrivate::type() const
    ritual = 'ritual_ZNK19QPlaceResultPrivate4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QPlaceResultPrivate4typeEv'
    return QPlaceSearchResult.SearchResultType(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @distance.SET
  def _setDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPlaceResultPrivate::distance'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('distance', value, int, float)
    #  writes the data member qreal QPlaceResultPrivate::distance
    self.uglySide.call('ritual_set_19QPlaceResultPrivate8distance', value)

  @place.SET
  def _setPlace(self, value: QPlace) -> None:
    """
    Writes Qt's data member 'QPlace QPlaceResultPrivate::place'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QPlace
    if not isinstance(value, QPlace):
      raise TypeException('place', value, QPlace)
    #  writes the data member QPlace QPlaceResultPrivate::place
    self.uglySide.call(
        'ritual_set_19QPlaceResultPrivate5place', self._valueOf(value),
    )

  @sponsored.SET
  def _setSponsored(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlaceResultPrivate::sponsored'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sponsored', value, bool)
    #  writes the data member bool QPlaceResultPrivate::sponsored
    self.uglySide.call('ritual_set_19QPlaceResultPrivate9sponsored', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceResultPrivate:
    """
    Gives a new QPlaceResultPrivate made by Qt's copy constructor: a C++
    QPlaceResultPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPlaceResultPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceResultPrivate:
    """As '__copy__': C++ copies a QPlaceResultPrivate whole."""
    return QPlaceResultPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceResultPrivate::QPlaceResultPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceresultprivate.html#QPlaceResultPrivate
    """
    #  QPlaceResultPrivate::QPlaceResultPrivate()
    self._noteCreation(QPlaceResultPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN19QPlaceResultPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceResultPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceResultPrivate::QPlaceResultPrivate(const QPlaceResultPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceresultprivate.html#QPlaceResultPrivate

    Parameters
    ----------

    other : QPlaceResultPrivate
      Passed on as a value: Qt reads the C++ QPlaceResultPrivate, which stays
      Python's own.
    """
    #  QPlaceResultPrivate::QPlaceResultPrivate(const QPlaceResultPrivate
    #      &other)
    self._noteCreation(QPlaceResultPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN19QPlaceResultPrivateC1ERKS_',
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
