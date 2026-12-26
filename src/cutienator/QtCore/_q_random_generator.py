"""
QRandomGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrandom.h, Qt 6.12.0. Changes made here are lost, save
#  '_findUIntRow', 'fillRange', written by hand on 2026-12-06, and 'bounded',
#  '__doc__', written by hand on 2026-12-16, and '__init__', written by hand
#  on 2026-12-18 and 2026-12-26 (the ledger's P352), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QRandomGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRandomGenerator: a plain Python object standing in
  front of one C++ QRandomGenerator.

  C++ hands a QRandomGenerator around as a copy, so every C++
  QRandomGenerator behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRandomGenerator that has a ritual and that Python
  can call so far, 15 names in all: '__eq__', '__ne__', 'generate',
  'generate64', 'generateDouble', 'bounded', '__call__', 'seed', 'discard',
  'min', 'max', 'system', 'global_', 'securelySeeded', 'fillRange'. It can be
  made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRandomGenerator::QRandomGenerator(std::seed_seq &sseq)': names
    'std::seed_seq', which has no cute class yet.
  - Qt's 'QRandomGenerator &QRandomGenerator::operator=(const
    QRandomGenerator &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QRandomGenerator::~QRandomGenerator()': the destructor: Python
    removes its C++ QRandomGenerator by it, and has no other use for it.
  - Qt's 'int QRandomGenerator::bounded(int highest)': takes in Python what
    'quint32 QRandomGenerator::bounded(quint32 highest)' takes.
  - Qt's 'qint64 QRandomGenerator::bounded(qint64 highest)': takes in Python
    what 'quint32 QRandomGenerator::bounded(quint32 highest)' takes.
  - Qt's 'qint64 QRandomGenerator::bounded(int lowest, qint64 highest)':
    takes in Python what 'qint64 QRandomGenerator::bounded(qint64 lowest,
    qint64 highest)' takes.
  - Qt's 'qint64 QRandomGenerator::bounded(qint64 lowest, int highest)':
    takes in Python what 'qint64 QRandomGenerator::bounded(qint64 lowest,
    qint64 highest)' takes.
  - Qt's 'quint64 QRandomGenerator::bounded(unsigned int lowest, quint64
    highest)': takes in Python what 'quint64
    QRandomGenerator::bounded(quint64 lowest, quint64 highest)' takes.
  - Qt's 'quint64 QRandomGenerator::bounded(quint64 lowest, unsigned int
    highest)': takes in Python what 'quint64
    QRandomGenerator::bounded(quint64 lowest, quint64 highest)' takes.
  - Qt's 'void QRandomGenerator::generate(quint32 *begin, quint32 *end)':
    takes in Python what 'quint32 QRandomGenerator::generate()' takes.
  - Qt's 'void QRandomGenerator::seed(std::seed_seq &sseq)': names
    'std::seed_seq', which has no cute class yet.
  - Qt's 'QRandomGenerator::QRandomGenerator(System a0)': names the enum
    'QRandomGenerator::System', whose class cannot be named here.

  What has no ritual
  ------------------

  2 of the 41 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QRandomGenerator is created at the first use, not by
    'QRandomGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRandomGenerator back gives a copy the ritual made
    for Python, in a new cute QRandomGenerator.
  - Qt's templates taking their type from an argument, 'fillRange' with a
    count and 'fillRange' for an array, are written by hand as one function,
    on the rituals of the first for 'quint32' and 'quint64': the type is
    the one the buffer says its numbers have, as
    'fillRange((ctypes.c_uint64 * 4)())'. A buffer Qt's templates refuse,
    of numbers with a sign or narrower than 32 bits, is refused with
    'TypeError' and never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def min() -> int:
    """
    Calls Qt's 'result_type QRandomGenerator::min()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#min
    """
    #  result_type QRandomGenerator::min()
    return Rituals.callFrom('QtCore', 'ritual_ZN16QRandomGenerator3minEv')

  @staticmethod
  def max() -> int:
    """
    Calls Qt's 'result_type QRandomGenerator::max()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#max
    """
    #  result_type QRandomGenerator::max()
    return Rituals.callFrom('QtCore', 'ritual_ZN16QRandomGenerator3maxEv')

  @staticmethod
  def system() -> Optional[QRandomGenerator]:
    """
    Calls Qt's 'QRandomGenerator *QRandomGenerator::system()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#system

    Returns
    -------

    Optional[QRandomGenerator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRandomGenerator *QRandomGenerator::system()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGenerator6systemEv',
    )
    return QRandomGenerator._cuteAt(address)

  @staticmethod
  def global_() -> Optional[QRandomGenerator]:
    """
    Calls Qt's 'QRandomGenerator *QRandomGenerator::global()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#global

    Returns
    -------

    Optional[QRandomGenerator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRandomGenerator *QRandomGenerator::global()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGenerator6globalEv',
    )
    return QRandomGenerator._cuteAt(address)

  @staticmethod
  def securelySeeded() -> QRandomGenerator:
    """
    Calls Qt's 'QRandomGenerator QRandomGenerator::securelySeeded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#securelySeeded

    Returns
    -------

    QRandomGenerator
      A new cute QRandomGenerator around the copy Qt gave back. Python owns
      it.
    """
    #  QRandomGenerator QRandomGenerator::securelySeeded()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGenerator14securelySeededEv',
    )
    return QRandomGenerator._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRandomGenerator'

  #  What C++ makes a QRandomGenerator of, unasked, where a QRandomGenerator
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QRandomGenerator is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QRandomGenerator()'. Naming it makes this a value class: Python
  #  owns every C++ QRandomGenerator behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QRandomGeneratorD1Ev'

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

  def __copy__(self) -> QRandomGenerator:
    """
    Gives a new QRandomGenerator made by Qt's copy constructor: a C++
    QRandomGenerator of its own, which Python owns, holding what this one
    holds.
    """
    return QRandomGenerator(self)

  def __deepcopy__(self, memo: dict) -> QRandomGenerator:
    """As '__copy__': C++ copies a QRandomGenerator whole."""
    return QRandomGenerator(self)

  @overload(THIS)
  def __eq__(self, rng2: QRandomGenerator) -> bool:
    """
    Calls Qt's 'bool operator==(const QRandomGenerator &rng1, const
    QRandomGenerator &rng2)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#operator==

    Parameters
    ----------

    rng2 : QRandomGenerator
      Passed on as a value: Qt reads the C++ QRandomGenerator, which stays
      Python's own.
    """
    #  bool operator==(const QRandomGenerator &rng1, const QRandomGenerator
    #      &rng2)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK16QRandomGeneratorS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rng2),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rng2: QRandomGenerator) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRandomGenerator &rng1, const
    QRandomGenerator &rng2)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#operator!=

    Parameters
    ----------

    rng2 : QRandomGenerator
      Passed on as a value: Qt reads the C++ QRandomGenerator, which stays
      Python's own.
    """
    #  bool operator!=(const QRandomGenerator &rng1, const QRandomGenerator
    #      &rng2)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK16QRandomGeneratorS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rng2),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __call__(self) -> int:
    """
    Calls Qt's 'result_type QRandomGenerator::operator()()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#operator()
    """
    #  result_type QRandomGenerator::operator()()
    return self.uglySide.call('ritual_ZN16QRandomGeneratorclEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, seedValue: int = 1) -> None:
    """
    Notes what was given, for Qt's
    'QRandomGenerator::QRandomGenerator(quint32 seedValue)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#QRandomGenerator

    Parameters
    ----------

    seedValue : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  QRandomGenerator::QRandomGenerator(quint32 seedValue)
    self._noteCreation(QRandomGenerator, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGeneratorC1Ej', seedValue,
    ))

  @overload(THIS)
  def __init__(self, other: QRandomGenerator) -> None:
    """
    Calls Qt's 'QRandomGenerator::QRandomGenerator(const QRandomGenerator
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#QRandomGenerator

    Parameters
    ----------

    other : QRandomGenerator
      Passed on as a value: Qt reads the C++ QRandomGenerator, which stays
      Python's own.
    """
    #  QRandomGenerator::QRandomGenerator(const QRandomGenerator &other)
    self._noteCreation(QRandomGenerator, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGeneratorC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(object, int)
  def __init__(self, seedBuffer: object, len: int) -> None:
    """
    Calls Qt's 'QRandomGenerator::QRandomGenerator(const quint32 *seedBuffer,
    qsizetype len)' at once, as C++ does: Qt reads what it is handed as it is
    now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#QRandomGenerator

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
    #  QRandomGenerator::QRandomGenerator(const quint32 *seedBuffer,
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
      self._noteCreation(QRandomGenerator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN16QRandomGeneratorC1EPKjS1_', first, len,
      ))
      self._getUglySide()
      return
    if len < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QRandomGenerator::QRandomGenerator' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % len).split()))
    self._memoryHolds(
        seedBuffer, len, 4, 'QRandomGenerator::QRandomGenerator')
    self._noteCreation(QRandomGenerator, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGeneratorC1EPKjx', seedBuffer[0], len,
    ))
    self._getUglySide()

  @overload(object, object)
  def __init__(self, begin: object, end: object) -> None:
    """
    Calls Qt's 'QRandomGenerator::QRandomGenerator(const quint32 *begin,
    const quint32 *end)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#QRandomGenerator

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
    #  QRandomGenerator::QRandomGenerator(const quint32 *begin, const quint32
    #      *end)
    begin = self._memoryOf(begin, ctypes.c_uint, False)
    end = self._memoryOf(end, ctypes.c_uint, False)
    if begin[1] is not None or end[1] is not None:
      info = """Qt reads the numbers from 'begin' up to 'end', two places
      in one piece of memory, and Python hands over two objects: give one
      with its length."""
      raise ValueError(' '.join(info.split()))
    self._noteCreation(QRandomGenerator, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGeneratorC1EPKjS1_', begin[0], end[0],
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
    Calls Qt's 'quint32 QRandomGenerator::generate()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#generate
    """
    #  quint32 QRandomGenerator::generate()
    return self.uglySide.call('ritual_ZN16QRandomGenerator8generateEv')

  def generate64(self) -> int:
    """
    Calls Qt's 'quint64 QRandomGenerator::generate64()'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#generate64
    """
    #  quint64 QRandomGenerator::generate64()
    return self.uglySide.call('ritual_ZN16QRandomGenerator10generate64Ev')

  def generateDouble(self) -> float:
    """
    Calls Qt's 'double QRandomGenerator::generateDouble()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#generateDouble
    """
    #  double QRandomGenerator::generateDouble()
    return self.uglySide.call(
        'ritual_ZN16QRandomGenerator14generateDoubleEv',
    )

  @overload(float)
  def bounded(self, highest: float) -> float:
    """
    Calls Qt's 'double QRandomGenerator::bounded(double highest)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#bounded

    Parameters
    ----------

    highest : float
      Passed on as it is.
    """
    #  double QRandomGenerator::bounded(double highest)
    return self.uglySide.call(
        'ritual_ZN16QRandomGenerator7boundedEd', highest,
    )

  @overload(int)
  def bounded(self, highest: int) -> int:
    """
    Calls Qt's 'quint32 QRandomGenerator::bounded(quint32 highest)', and for
    a number no 'quint32' holds the form for a 'quint64'. Qt's forms for
    numbers with a sign give the same numbers. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#bounded

    Parameters
    ----------

    highest : int
      Passed on as it is.

    Raises
    ------

    OverflowError
      The number is below 0 or above 2 ** 64 - 1.
    """
    #  quint32 QRandomGenerator::bounded(quint32 highest)
    #  quint64 QRandomGenerator::bounded(quint64 highest)
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(highest, {
        'uint': 'ritual_ZN16QRandomGenerator7boundedEj',
        'qulonglong': 'ritual_ZN16QRandomGenerator7boundedEy',
    })
    return self.uglySide.call(ritual, highest)

  @overload(int, int)
  def bounded(self, lowest: int, highest: int) -> int:
    """
    Calls Qt's 'quint32 QRandomGenerator::bounded(quint32 lowest, quint32
    highest)', or the same for two 'int', two 'qint64' or two 'quint64', the
    first of these that holds both numbers: a lowest number below 0 is one Qt
    takes. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#bounded

    Parameters
    ----------

    lowest : int
      Passed on as it is.

    highest : int
      Passed on as it is.

    Raises
    ------

    OverflowError
      No type of C++ holds both numbers.
    """
    #  quint32 QRandomGenerator::bounded(quint32 lowest, quint32 highest)
    #  and the forms for two int, two qint64 and two quint64
    from ..cute import qint32, qint64, quint32, quint64
    for sized, ritual in (
        (quint32, 'ritual_ZN16QRandomGenerator7boundedEjj'),
        (qint32, 'ritual_ZN16QRandomGenerator7boundedEii'),
        (qint64, 'ritual_ZN16QRandomGenerator7boundedExx'),
        (quint64, 'ritual_ZN16QRandomGenerator7boundedEyy')):
      least, most = sized.__least__, sized.__most__
      if least <= lowest <= most and least <= highest <= most:
        return self.uglySide.call(ritual, lowest, highest)
    infoSpec = """No type of C++ holds both %d and %d."""
    raise OverflowError(infoSpec % (lowest, highest))

  @overload()
  @overload(int)
  def seed(self, s: int = 1) -> None:
    """
    Calls Qt's 'void QRandomGenerator::seed(quint32 s)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#seed

    Parameters
    ----------

    s : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QRandomGenerator::seed(quint32 s)
    self.uglySide.call('ritual_ZN16QRandomGenerator4seedEj', s)

  @overload(int)
  def discard(self, z: int) -> None:
    """
    Calls Qt's 'void QRandomGenerator::discard(unsigned long long z)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#discard

    Parameters
    ----------

    z : int
      Passed on as it is.
    """
    #  void QRandomGenerator::discard(unsigned long long z)
    self.uglySide.call('ritual_ZN16QRandomGenerator7discardEy', z)

  @overload(object)
  @overload(object, int)
  def fillRange(self, buffer: object, count: Optional[int] = None) -> None:
    """
    Fills a row of whole numbers with random numbers, as Qt's templates
    'void QRandomGenerator::fillRange<UInt>(UInt *buffer, qsizetype
    count)' and, without 'count', 'void QRandomGenerator::fillRange<UInt,
    N>(UInt (&buffer)[N])'. Written by hand, on the rituals of the first
    template for 'quint32' and for 'quint64': the type is the one the
    buffer says its numbers have, as C++ takes it from the argument.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#fillRange

    Parameters
    ----------

    buffer : object
      Memory Qt writes: a writable object with the buffer protocol holding
      one row of whole numbers without a sign, of 32 or 64 bits each: an
      array of ctypes, as '(ctypes.c_uint32 * 8)()', an array.array of 'I',
      'L' or 'Q', or a memoryview cast to one of the three or to 'N', C's
      'size_t'. Qt is handed where it begins.

    count : Optional[int]
      How many numbers Qt writes, from the first on. May be left out: it is
      then every number of the buffer, as with Qt's template for an array.
      With 0, Qt is not called: it would write nothing, and still read 8
      bytes where the buffer begins, which an empty buffer does not have.

    Raises
    ------

    TypeError
      The buffer is no such row: Qt's templates refuse numbers with a sign
      and numbers narrower than 32 bits. Or it cannot be written.

    ValueError
      'count' is below 0 or more than the buffer has room for, the memory
      of the buffer is not one piece, or it does not begin at a multiple of
      4 bytes, which Qt asks for.
    """
    view = QRandomGenerator._findUIntRow(buffer)
    room = view.nbytes // view.itemsize
    if count is None:
      count = room
    if not 0 <= count <= room:
      infoSpec = """The buffer has room for %d numbers, and
      'QRandomGenerator.fillRange' was asked to write %d."""
      raise ValueError(' '.join((infoSpec % (room, count)).split()))
    if view.itemsize == 4:
      #  void QRandomGenerator::fillRange<quint32>(quint32 *buffer,
      #      qsizetype count)
      ritualName = 'ritual_ZN16QRandomGenerator9fillRangeIjLb1EEvPT_l'
    else:
      #  void QRandomGenerator::fillRange<quint64>(quint64 *buffer,
      #      qsizetype count)
      ritualName = 'ritual_ZN16QRandomGenerator9fillRangeIyLb1EEvPT_l'
    memory = self._memoryOf(buffer, None, True)
    if memory[0] % 4:
      #  Qt writes numbers of 32 bits there and asks for memory that fits
      #  them, checking it only where it is built for debugging.
      infoSpec = """Qt's 'QRandomGenerator::fillRange' takes memory that
      begins at a multiple of 4 bytes, and this buffer begins at the
      address %d."""
      raise ValueError(' '.join((infoSpec % memory[0]).split()))
    if not count:
      #  Asked for no number, Qt's 'QRandomGenerator::_fillRange' writes
      #  nothing and takes nothing from the generator, and still reads the
      #  first 8 bytes of the buffer: it is not called.
      return
    self.uglySide.call(ritualName, memory[0], count)

  @staticmethod
  def _findUIntRow(buffer: object) -> memoryview:
    """Gives the memory of a buffer 'fillRange' fills, having read what
    the buffer says of its numbers: Qt's templates take whole numbers
    without a sign of 32 bits or wider ('std::is_unsigned', and no
    narrower than 'uint'), and C++ takes them in one row. Written by
    hand.

    Raises
    ------

    TypeError
      The buffer is no such row, or has no buffer protocol.
    """
    import sys
    infoSpec = """Qt's 'QRandomGenerator::fillRange' takes one row of
    whole numbers without a sign, of 32 or 64 bits each, as
    '(ctypes.c_uint32 * 8)()' or an array.array of 'I', 'L' or 'Q'. It
    was given an object of the class '%s', %s."""
    name = type(buffer).__name__
    try:
      view = memoryview(buffer)
    except TypeError:
      given = 'which has no buffer protocol'
      raise TypeError(' '.join((infoSpec % (name, given)).split()))
    #  The letter Python's 'struct' has for the numbers, after the sign
    #  for the order of bytes of this machine, which some buffers write:
    #  'I', 'L' and 'Q' for C's 'unsigned int', 'unsigned long' and
    #  'unsigned long long', and 'N' for its 'size_t'.
    order = '<' if sys.byteorder == 'little' else '>'
    letter = view.format.lstrip('@=%s' % order)
    if view.ndim == 1 and letter in ('I', 'L', 'Q', 'N'):
      if view.itemsize in (4, 8):
        return view
    given = "whose numbers have the format '%s' and the shape %s" % (
        view.format, view.shape)
    raise TypeError(' '.join((infoSpec % (name, given)).split()))
