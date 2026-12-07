"""
QHashSeed binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qhashfunctions.h, Qt 6.12.0. Changes made here are lost, save
#  '__index__', '__int__', written by hand on 2026-12-07 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QHashSeed(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHashSeed: a plain Python object standing in front of
  one C++ QHashSeed.

  C++ hands a QHashSeed around as a copy, so every C++ QHashSeed behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHashSeed that has a ritual and that Python can call
  so far, 5 names in all: 'globalSeed', 'setDeterministicGlobalSeed',
  'resetRandomGlobalSeed', '__int__', '__index__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QHashSeed that
  Python can read are attributes, 1 in all: 'data'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHashSeed::~QHashSeed()': the destructor: Python removes its C++
    QHashSeed by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QHashSeed is created at the first use, not by 'QHashSeed(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHashSeed back gives a copy the ritual made for
    Python, in a new cute QHashSeed.
  - Qt's 'operator size_t()', which C++ calls by itself wherever a size_t
    is taken, is written by hand: 'int(seed)', and every use of a whole
    number in Python, as 'hex(seed)', give the seed, a number from 0 to the
    largest a size_t of the machine holds.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def globalSeed() -> QHashSeed:
    """
    Calls Qt's 'QHashSeed QHashSeed::globalSeed()'.

    Qt's own words: https://doc.qt.io/qt-6/qhashseed.html#globalSeed

    Returns
    -------

    QHashSeed
      A new cute QHashSeed around the copy Qt gave back. Python owns it.
    """
    #  QHashSeed QHashSeed::globalSeed()
    address = Rituals.callFrom('QtCore', 'ritual_ZN9QHashSeed10globalSeedEv')
    return QHashSeed._cuteOwning(address)

  @staticmethod
  def setDeterministicGlobalSeed() -> None:
    """
    Calls Qt's 'void QHashSeed::setDeterministicGlobalSeed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhashseed.html#setDeterministicGlobalSeed
    """
    #  void QHashSeed::setDeterministicGlobalSeed()
    Rituals.callFrom(
        'QtCore', 'ritual_ZN9QHashSeed26setDeterministicGlobalSeedEv',
    )

  @staticmethod
  def resetRandomGlobalSeed() -> None:
    """
    Calls Qt's 'void QHashSeed::resetRandomGlobalSeed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhashseed.html#resetRandomGlobalSeed
    """
    #  void QHashSeed::resetRandomGlobalSeed()
    Rituals.callFrom(
        'QtCore', 'ritual_ZN9QHashSeed21resetRandomGlobalSeedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHashSeed'

  #  What C++ makes a QHashSeed of, unasked, where a QHashSeed is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QHashSeed is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QHashSeed()'. Naming it makes this a value class: Python owns
  #  every C++ QHashSeed behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QHashSeedD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHashSeed, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> int:
    """
    Reads Qt's data member 'size_t QHashSeed::data'.
    """
    #  reads the data member size_t QHashSeed::data
    return self.uglySide.call('ritual_get_9QHashSeed4data')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QHashSeed::data'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('data', value, int)
    #  writes the data member size_t QHashSeed::data
    self.uglySide.call('ritual_set_9QHashSeed4data', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHashSeed:
    """
    Gives a new QHashSeed made by Qt's copy constructor: a C++ QHashSeed of
    its own, which Python owns, holding what this one holds.
    """
    return QHashSeed(self)

  def __deepcopy__(self, memo: dict) -> QHashSeed:
    """As '__copy__': C++ copies a QHashSeed whole."""
    return QHashSeed(self)

  def __int__(self) -> int:
    """
    Calls Qt's 'size_t QHashSeed::operator size_t() const', which C++ calls
    by itself wherever a size_t is taken: 'int(seed)'. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qhashseed.html#operator size_t
    """
    #  size_t QHashSeed::operator unsigned long() const
    return self.uglySide.call('ritual_ZNK9QHashSeedcvmEv')

  def __index__(self) -> int:
    """
    As '__int__', Qt's 'size_t QHashSeed::operator size_t() const': a
    QHashSeed is taken wherever Python takes a whole number, as
    'hex(seed)'. Written by hand.
    """
    #  size_t QHashSeed::operator unsigned long() const
    return self.uglySide.call('ritual_ZNK9QHashSeedcvmEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, d: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QHashSeed::QHashSeed(size_t d)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhashseed.html#QHashSeed

    Parameters
    ----------

    d : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QHashSeed::QHashSeed(size_t d)
    self._noteCreation(QHashSeed, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QHashSeedC1Em', d,
    ))

  @overload(THIS)
  def __init__(self, other: QHashSeed) -> None:
    """
    Notes what was given, for Qt's 'QHashSeed::QHashSeed(const QHashSeed
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhashseed.html#QHashSeed

    Parameters
    ----------

    other : QHashSeed
      Passed on as a value: Qt reads the C++ QHashSeed, which stays Python's
      own.
    """
    #  QHashSeed::QHashSeed(const QHashSeed &other)
    self._noteCreation(QHashSeed, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QHashSeedC1ERKS_', self._valueOf(other),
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
