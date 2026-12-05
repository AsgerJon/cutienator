"""
QRandomGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrandom.h, Qt 6.12.0. Changes made here are lost.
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
  'min', 'max', 'system', 'global_', 'securelySeeded', '_fillRange'. It can
  be made from Python, in 4 ways; see '__init__'. The data members of Qt's
  QRandomGenerator that Python can read are attributes, 2 in all: 'type',
  'storage'; see the section 'NAMESPACE'.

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
  - Qt's 'int QRandomGenerator::bounded(int lowest, int highest)': takes in
    Python what 'quint32 QRandomGenerator::bounded(quint32 lowest, quint32
    highest)' takes.
  - Qt's 'quint64 QRandomGenerator::bounded(quint64 highest)': takes in
    Python what 'quint32 QRandomGenerator::bounded(quint32 highest)' takes.
  - Qt's 'quint64 QRandomGenerator::bounded(quint64 lowest, quint64
    highest)': takes in Python what 'quint32
    QRandomGenerator::bounded(quint32 lowest, quint32 highest)' takes.
  - Qt's 'qint64 QRandomGenerator::bounded(qint64 highest)': takes in Python
    what 'quint32 QRandomGenerator::bounded(quint32 highest)' takes.
  - Qt's 'qint64 QRandomGenerator::bounded(qint64 lowest, qint64 highest)':
    takes in Python what 'quint32 QRandomGenerator::bounded(quint32 lowest,
    quint32 highest)' takes.
  - Qt's 'qint64 QRandomGenerator::bounded(int lowest, qint64 highest)':
    takes in Python what 'quint32 QRandomGenerator::bounded(quint32 lowest,
    quint32 highest)' takes.
  - Qt's 'qint64 QRandomGenerator::bounded(qint64 lowest, int highest)':
    takes in Python what 'quint32 QRandomGenerator::bounded(quint32 lowest,
    quint32 highest)' takes.
  - Qt's 'quint64 QRandomGenerator::bounded(unsigned int lowest, quint64
    highest)': takes in Python what 'quint32
    QRandomGenerator::bounded(quint32 lowest, quint32 highest)' takes.
  - Qt's 'quint64 QRandomGenerator::bounded(quint64 lowest, unsigned int
    highest)': takes in Python what 'quint32
    QRandomGenerator::bounded(quint32 lowest, quint32 highest)' takes.
  - Qt's 'void QRandomGenerator::generate(quint32 *begin, quint32 *end)':
    takes in Python what 'quint32 QRandomGenerator::generate()' takes.
  - Qt's 'void QRandomGenerator::seed(std::seed_seq &sseq)': names
    'std::seed_seq', which has no cute class yet.
  - Qt's 'QRandomGenerator::QRandomGenerator(System a0)': names the enum
    'QRandomGenerator::System', whose class cannot be named here.

  What has no ritual
  ------------------

  4 of the 41 functions Qt declares: 4 a template.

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
  - Each name of Qt's QRandomGenerator that has no cute function yet,
    'fillRange', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QRandomGenerator, each a class in here as
  #  in C++.

  class InitialRandomData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRandomGenerator::InitialRandomData: a plain Python
    object standing in front of one C++ QRandomGenerator::InitialRandomData.

    C++ hands a QRandomGenerator::InitialRandomData around as a copy, so
    every C++ QRandomGenerator::InitialRandomData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QRandomGenerator::InitialRandomData yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRandomGenerator::InitialRandomData::~InitialRandomData()': the
      destructor: Python removes its C++ QRandomGenerator::InitialRandomData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRandomGenerator::InitialRandomData is created at the first
      use, not by 'QRandomGenerator::InitialRandomData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRandomGenerator::InitialRandomData back gives a
      copy the ritual made for Python, in a new cute
      QRandomGenerator::InitialRandomData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRandomGenerator::InitialRandomData'

    #  Qt's '~QRandomGenerator::InitialRandomData()'. Naming it makes this a
    #  value class: Python owns every C++ QRandomGenerator::InitialRandomData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QRandomGenerator17InitialRandomDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InitialRandomData:
      """
      Gives a new QRandomGenerator::InitialRandomData made by Qt's copy
      constructor: a C++ QRandomGenerator::InitialRandomData of its own,
      which Python owns, holding what this one holds.
      """
      return QRandomGenerator.InitialRandomData(self)

    def __deepcopy__(self, memo: dict) -> InitialRandomData:
      """As '__copy__': C++ copies a QRandomGenerator::InitialRandomData whole."""
      return QRandomGenerator.InitialRandomData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRandomGenerator::InitialRandomData::InitialRandomData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrandomgenerator-initialrandomdata.html
      """
      #  QRandomGenerator::InitialRandomData::InitialRandomData()
      self._noteCreation(
          QRandomGenerator.InitialRandomData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QRandomGenerator17InitialRandomDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRandomGenerator.InitialRandomData) -> None:
      """
      Notes what was given, for Qt's
      'QRandomGenerator::InitialRandomData::InitialRandomData(const
      QRandomGenerator::InitialRandomData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrandomgenerator-initialrandomdata.html

      Parameters
      ----------

      other : QRandomGenerator.InitialRandomData
        Passed on as a value: Qt reads the C++
        QRandomGenerator::InitialRandomData, which stays Python's own.
      """
      #  QRandomGenerator::InitialRandomData::InitialRandomData(const
      #      QRandomGenerator::InitialRandomData &other)
      self._noteCreation(
          QRandomGenerator.InitialRandomData, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN16QRandomGenerator17InitialRandomDataC1ERKS0_',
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

  class Storage(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRandomGenerator::Storage: a plain Python object
    standing in front of one C++ QRandomGenerator::Storage.

    C++ hands a QRandomGenerator::Storage around as a copy, so every C++
    QRandomGenerator::Storage behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRandomGenerator::Storage yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QRandomGenerator::Storage that Python can read are attributes, 1 in all:
    'dummy'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'RandomEngine &QRandomGenerator::Storage::engine()': gives
      'std::mersenne_twister_engine<unsigned int, 32, 624, 397, 31,
      2567483615, 11, 4294967295, 7, 2636928640, 15, 4022730752, 18,
      1812433253>', which has no cute class yet.
    - Qt's 'const RandomEngine &QRandomGenerator::Storage::engine() const':
      gives 'std::mersenne_twister_engine<unsigned int, 32, 624, 397, 31,
      2567483615, 11, 4294967295, 7, 2636928640, 15, 4022730752, 18,
      1812433253>', which has no cute class yet.
    - Qt's 'QRandomGenerator::Storage::~Storage()': the destructor: Python
      removes its C++ QRandomGenerator::Storage by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QRandomGenerator::Storage is created at the first use, not by
      'QRandomGenerator::Storage(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRandomGenerator::Storage back gives a copy the
      ritual made for Python, in a new cute QRandomGenerator::Storage.
    - Each name of Qt's QRandomGenerator::Storage that has no cute function
      yet, 'engine', holds a function that raises 'NotImplementedError', and
      its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRandomGenerator::Storage'

    #  Qt's '~QRandomGenerator::Storage()'. Naming it makes this a value
    #  class: Python owns every C++ QRandomGenerator::Storage behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QRandomGenerator7StorageD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRandomGenerator::Storage, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    dummy = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dummy.GET
    def _getDummy(self) -> int:
      """
      Reads Qt's data member 'uint QRandomGenerator::Storage::dummy'.
      """
      #  reads the data member uint QRandomGenerator::Storage::dummy
      return self.uglySide.call(
          'ritual_get_16QRandomGenerator7Storage5dummy',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dummy.SET
    def _setDummy(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRandomGenerator::Storage::dummy'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('dummy', value, int)
      #  writes the data member uint QRandomGenerator::Storage::dummy
      self.uglySide.call(
          'ritual_set_16QRandomGenerator7Storage5dummy', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Storage:
      """
      Gives a new QRandomGenerator::Storage made by Qt's copy constructor: a
      C++ QRandomGenerator::Storage of its own, which Python owns, holding
      what this one holds.
      """
      return QRandomGenerator.Storage(self)

    def __deepcopy__(self, memo: dict) -> Storage:
      """As '__copy__': C++ copies a QRandomGenerator::Storage whole."""
      return QRandomGenerator.Storage(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QRandomGenerator::Storage::Storage()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrandomgenerator-storage.html#Storage
      """
      #  QRandomGenerator::Storage::Storage()
      self._noteCreation(QRandomGenerator.Storage, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN16QRandomGenerator7StorageC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QRandomGenerator.Storage) -> None:
      """
      Notes what was given, for Qt's
      'QRandomGenerator::Storage::Storage(const QRandomGenerator::Storage
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrandomgenerator-storage.html#Storage

      Parameters
      ----------

      other : QRandomGenerator.Storage
        Passed on as a value: Qt reads the C++ QRandomGenerator::Storage,
        which stays Python's own.
      """
      #  QRandomGenerator::Storage::Storage(const QRandomGenerator::Storage
      #      &other)
      self._noteCreation(QRandomGenerator.Storage, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN16QRandomGenerator7StorageC1ERKS0_',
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

    @staticmethod
    def engine(*__, **_) -> Never:
      """
      - Qt's 'RandomEngine &QRandomGenerator::Storage::engine()': gives
        'std::mersenne_twister_engine<unsigned int, 32, 624, 397, 31,
        2567483615, 11, 4294967295, 7, 2636928640, 15, 4022730752, 18,
        1812433253>', which has no cute class yet.
      - Qt's 'const RandomEngine &QRandomGenerator::Storage::engine() const':
        gives 'std::mersenne_twister_engine<unsigned int, 32, 624, 397, 31,
        2567483615, 11, 4294967295, 7, 2636928640, 15, 4022730752, 18,
        1812433253>', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QRandomGenerator.Storage.engine' has no cute function yet. Qt's "
          "'RandomEngine &QRandomGenerator::Storage::engine()': gives "
          "'std::mersenne_twister_engine<unsigned int, 32, 624, 397, 31, "
          "2567483615, 11, 4294967295, 7, 2636928640, 15, 4022730752, 18, "
          "1812433253>', which has no cute class yet. Qt's 'const "
          "RandomEngine &QRandomGenerator::Storage::engine() const': gives "
          "'std::mersenne_twister_engine<unsigned int, 32, 624, 397, 31, "
          "2567483615, 11, 4294967295, 7, 2636928640, 15, 4022730752, 18, "
          "1812433253>', which has no cute class yet.")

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
  #  The data members of Qt's QRandomGenerator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  type = Field()
  storage = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'uint QRandomGenerator::type'.
    """
    #  reads the data member uint QRandomGenerator::type
    return self.uglySide.call('ritual_get_16QRandomGenerator4type')

  @storage.GET
  def _getStorage(self) -> Storage:
    """
    Reads Qt's data member 'QRandomGenerator::Storage
    QRandomGenerator::storage' in place: what it gives stands for the member
    itself, and a change made through it changes this QRandomGenerator. It
    keeps this object alive while it is held.
    """
    #  reads the data member Storage QRandomGenerator::storage
    address = self.uglySide.call('ritual_get_16QRandomGenerator7storage')
    return QRandomGenerator.Storage._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRandomGenerator::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member uint QRandomGenerator::type
    self.uglySide.call('ritual_set_16QRandomGenerator4type', value)

  @storage.SET
  def _setStorage(self, value: Storage) -> None:
    """
    Writes Qt's data member 'QRandomGenerator::Storage
    QRandomGenerator::storage'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QRandomGenerator.Storage):
      raise TypeException('storage', value, QRandomGenerator.Storage)
    #  writes the data member Storage QRandomGenerator::storage
    self.uglySide.call(
        'ritual_set_16QRandomGenerator7storage', self._valueOf(value),
    )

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
    Notes what was given, for Qt's 'QRandomGenerator::QRandomGenerator(const
    QRandomGenerator &other)', which is called at the first use.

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

  @overload(object, int)
  def __init__(self, seedBuffer: object, len: int) -> None:
    """
    Notes what was given, for Qt's 'QRandomGenerator::QRandomGenerator(const
    quint32 *seedBuffer, qsizetype len)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#QRandomGenerator

    Parameters
    ----------

    seedBuffer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    len : int
      Passed on as it is.
    """
    #  QRandomGenerator::QRandomGenerator(const quint32 *seedBuffer,
    #      qsizetype len)
    seedBuffer = self._memoryOf(seedBuffer, ctypes.c_uint, False)
    self._noteCreation(QRandomGenerator, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGeneratorC1EPKjx', seedBuffer[0], len,
    ))

  @overload(object, object)
  def __init__(self, begin: object, end: object) -> None:
    """
    Notes what was given, for Qt's 'QRandomGenerator::QRandomGenerator(const
    quint32 *begin, const quint32 *end)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrandomgenerator.html#QRandomGenerator

    Parameters
    ----------

    begin : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    end : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  QRandomGenerator::QRandomGenerator(const quint32 *begin, const quint32
    #      *end)
    begin = self._memoryOf(begin, ctypes.c_uint, False)
    end = self._memoryOf(end, ctypes.c_uint, False)
    self._noteCreation(QRandomGenerator, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QRandomGeneratorC1EPKjS1_', begin[0], end[0],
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
    Calls Qt's 'quint32 QRandomGenerator::bounded(quint32 highest)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#bounded

    Parameters
    ----------

    highest : int
      Passed on as it is.
    """
    #  quint32 QRandomGenerator::bounded(quint32 highest)
    return self.uglySide.call(
        'ritual_ZN16QRandomGenerator7boundedEj', highest,
    )

  @overload(int, int)
  def bounded(self, lowest: int, highest: int) -> int:
    """
    Calls Qt's 'quint32 QRandomGenerator::bounded(quint32 lowest, quint32
    highest)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#bounded

    Parameters
    ----------

    lowest : int
      Passed on as it is.

    highest : int
      Passed on as it is.
    """
    #  quint32 QRandomGenerator::bounded(quint32 lowest, quint32 highest)
    return self.uglySide.call(
        'ritual_ZN16QRandomGenerator7boundedEjj', lowest, highest,
    )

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

  @overload(object, int)
  def _fillRange(self, buffer: object, count: int) -> int:
    """
    Calls Qt's 'quint64 QRandomGenerator::_fillRange(void *buffer, qptrdiff
    count)'.

    Qt's own words: https://doc.qt.io/qt-6/qrandomgenerator.html#_fillRange

    Parameters
    ----------

    buffer : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    count : int
      Passed on as it is.
    """
    #  quint64 QRandomGenerator::_fillRange(void *buffer, qptrdiff count)
    buffer = self._memoryOf(buffer, None, True)
    return self.uglySide.call(
        'ritual_ZN16QRandomGenerator10_fillRangeEPvx', buffer[0], count,
    )

  @staticmethod
  def fillRange(*__, **_) -> Never:
    """
    Qt's 'QRandomGenerator::fillRange': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QRandomGenerator.fillRange' has no cute function yet. Qt's "
        "'QRandomGenerator::fillRange': a template: a pattern and no single "
        "function.")
