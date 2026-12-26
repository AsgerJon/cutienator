"""
QRandomGenerator64 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrandom.h, Qt 6.12.0. Changes made here are lost, save '__init__',
#  written by hand on 2026-12-18 and 2026-12-26 (the ledger's P352), and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QRandomGenerator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRandomGenerator64(QRandomGenerator):
  """
  The cute side of Qt's QRandomGenerator64: a plain Python object standing in
  front of one C++ QRandomGenerator64.

  It is built on the cute 'QRandomGenerator', as Qt's QRandomGenerator64 is
  built on Qt's QRandomGenerator, and has everything that class has.

  C++ hands a QRandomGenerator64 around as a copy, so every C++
  QRandomGenerator64 behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRandomGenerator64 that has a ritual and that Python
  can call so far, 8 names in all: 'generate', '__call__', 'discard', 'min',
  'max', 'system', 'global_', 'securelySeeded'. It can be made from Python,
  in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRandomGenerator64::QRandomGenerator64(std::seed_seq &sseq)': names
    'std::seed_seq', which has no cute class yet.
  - Qt's 'QRandomGenerator64::~QRandomGenerator64()': the destructor: Python
    removes its C++ QRandomGenerator64 by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 1 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QRandomGenerator64 is created by 'QRandomGenerator64(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRandomGenerator64 back gives a copy the ritual made
    for Python, in a new cute QRandomGenerator64.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def min() -> int:
    """
    Calls Qt's 'result_type QRandomGenerator64::min()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator64.html#min
    """
    #  result_type QRandomGenerator64::min()
    return Rituals.callFrom('QtCore', 'ritual_ZN18QRandomGenerator643minEv')

  @staticmethod
  def max() -> int:
    """
    Calls Qt's 'result_type QRandomGenerator64::max()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator64.html#max
    """
    #  result_type QRandomGenerator64::max()
    return Rituals.callFrom('QtCore', 'ritual_ZN18QRandomGenerator643maxEv')

  @staticmethod
  def system() -> Optional[QRandomGenerator64]:
    """
    Calls Qt's 'QRandomGenerator64 *QRandomGenerator64::system()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator64.html#system

    Returns
    -------

    Optional[QRandomGenerator64]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRandomGenerator64 *QRandomGenerator64::system()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator646systemEv',
    )
    return QRandomGenerator64._cuteAt(address)

  @staticmethod
  def global_() -> Optional[QRandomGenerator64]:
    """
    Calls Qt's 'QRandomGenerator64 *QRandomGenerator64::global()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator64.html#global

    Returns
    -------

    Optional[QRandomGenerator64]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRandomGenerator64 *QRandomGenerator64::global()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator646globalEv',
    )
    return QRandomGenerator64._cuteAt(address)

  @staticmethod
  def securelySeeded() -> QRandomGenerator64:
    """
    Calls Qt's 'QRandomGenerator64 QRandomGenerator64::securelySeeded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator64.html#securelySeeded

    Returns
    -------

    QRandomGenerator64
      A new cute QRandomGenerator64 around the copy Qt gave back. Python owns
      it.
    """
    #  QRandomGenerator64 QRandomGenerator64::securelySeeded()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator6414securelySeededEv',
    )
    return QRandomGenerator64._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRandomGenerator64'

  #  What C++ makes a QRandomGenerator64 of, unasked, where a
  #  QRandomGenerator64 is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QRandomGenerator64 is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int', 'QRandomGenerator',)

  #  Qt's '~QRandomGenerator64()'. Naming it makes this a value class: Python
  #  owns every C++ QRandomGenerator64 behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QRandomGenerator64D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRandomGenerator64:
    """
    Gives a new QRandomGenerator64 made by Qt's copy constructor: a C++
    QRandomGenerator64 of its own, which Python owns, holding what this one
    holds.
    """
    return QRandomGenerator64(self)

  def __deepcopy__(self, memo: dict) -> QRandomGenerator64:
    """As '__copy__': C++ copies a QRandomGenerator64 whole."""
    return QRandomGenerator64(self)

  def __call__(self) -> int:
    """
    Calls Qt's 'result_type QRandomGenerator64::operator()()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator64.html#operator()
    """
    #  result_type QRandomGenerator64::operator()()
    return self.uglySide.call('ritual_ZN18QRandomGenerator64clEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, seedValue: int = 1) -> None:
    """
    Notes what was given, for Qt's
    'QRandomGenerator64::QRandomGenerator64(quint32 seedValue)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator64.html#QRandomGenerator64

    Parameters
    ----------

    seedValue : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  QRandomGenerator64::QRandomGenerator64(quint32 seedValue)
    self._noteCreation(QRandomGenerator64, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator64C1Ej', seedValue,
    ))

  @overload(THIS)
  def __init__(self, other: QRandomGenerator64) -> None:
    """
    Calls Qt's 'QRandomGenerator64::QRandomGenerator64(const
    QRandomGenerator64 &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator64.html#QRandomGenerator64

    Parameters
    ----------

    other : QRandomGenerator64
      Passed on as a value: Qt reads the C++ QRandomGenerator64, which stays
      Python's own.
    """
    #  QRandomGenerator64::QRandomGenerator64(const QRandomGenerator64
    #      &other)
    self._noteCreation(QRandomGenerator64, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator64C1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QRandomGenerator)
  def __init__(self, other: QRandomGenerator) -> None:
    """
    Calls Qt's 'QRandomGenerator64::QRandomGenerator64(const QRandomGenerator
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator64.html#QRandomGenerator64

    Parameters
    ----------

    other : QRandomGenerator
      Passed on as a value: Qt reads the C++ QRandomGenerator, which stays
      Python's own.
    """
    #  QRandomGenerator64::QRandomGenerator64(const QRandomGenerator &other)
    self._noteCreation(QRandomGenerator64, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator64C1ERK16QRandomGenerator',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(object, int)
  def __init__(self, seedBuffer: object, len: int) -> None:
    """
    Calls Qt's 'QRandomGenerator64::QRandomGenerator64(const quint32
    *seedBuffer, qsizetype len)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator64.html#QRandomGenerator64

    Parameters
    ----------

    seedBuffer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'len' numbers of
      four bytes: Qt reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused.

    len : int
      Passed on as it is. Beside an address it may be the address after the
      last number as well, as in the form of C++ with two.

    Raises
    ------

    ValueError
      The length is below 0, or the memory holds fewer numbers than it says,
      or None is given with a length above 0.
    """
    #  QRandomGenerator64::QRandomGenerator64(const quint32 *seedBuffer,
    #      qsizetype len)
    seedBuffer = self._memoryOf(seedBuffer, ctypes.c_uint, False)
    first = seedBuffer[0]
    if seedBuffer[1] is None and first and len >= first:
      #  Two addresses, where the numbers begin and where they end: no
      #  length is as large (2026-12-26, the ledger's P352).
      if (len - first) % 4:
        info = """The two addresses lie no whole count of numbers of four
        bytes apart."""
        raise ValueError(' '.join(info.split()))
      self._noteCreation(QRandomGenerator64, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN18QRandomGenerator64C1EPKjS1_', first, len,
      ))
      self._getUglySide()
      return
    if len < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QRandomGenerator64::QRandomGenerator64' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % len).split()))
    self._memoryHolds(
        seedBuffer, len, 4, 'QRandomGenerator64::QRandomGenerator64')
    self._noteCreation(QRandomGenerator64, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator64C1EPKjx', seedBuffer[0], len,
    ))
    self._getUglySide()

  @overload(object, object)
  def __init__(self, begin: object, end: object) -> None:
    """
    Calls Qt's 'QRandomGenerator64::QRandomGenerator64(const quint32 *begin,
    const quint32 *end)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator64.html#QRandomGenerator64

    Parameters
    ----------

    begin : object
      The address of the first number, an int, as in C++, or None. Memory of
      Python is refused: give it with its length to the form taking one.

    end : object
      The address after the last number, an int, as in C++, or None.

    Raises
    ------

    ValueError
      Memory of Python is given: 'begin' and 'end' are two places in one
      piece of memory, which two objects never are.
    """
    #  QRandomGenerator64::QRandomGenerator64(const quint32 *begin, const
    #      quint32 *end)
    begin = self._memoryOf(begin, ctypes.c_uint, False)
    end = self._memoryOf(end, ctypes.c_uint, False)
    if begin[1] is not None or end[1] is not None:
      info = """Qt reads the numbers from 'begin' up to 'end', two places
      in one piece of memory, and Python hands over two objects: give one
      with its length."""
      raise ValueError(' '.join(info.split()))
    self._noteCreation(QRandomGenerator64, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRandomGenerator64C1EPKjS1_', begin[0], end[0],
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

  def generate(self) -> int:
    """
    Calls Qt's 'quint64 QRandomGenerator64::generate()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator64.html#generate
    """
    #  quint64 QRandomGenerator64::generate()
    return self.uglySide.call('ritual_ZN18QRandomGenerator648generateEv')

  @overload(int)
  def discard(self, z: int) -> None:
    """
    Calls Qt's 'void QRandomGenerator64::discard(unsigned long long z)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator64.html#discard

    Parameters
    ----------

    z : int
      Passed on as it is.
    """
    #  void QRandomGenerator64::discard(unsigned long long z)
    self.uglySide.call('ritual_ZN18QRandomGenerator647discardEy', z)
