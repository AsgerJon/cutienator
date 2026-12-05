"""
QHttp1Configuration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qhttp1configuration.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QHttp1Configuration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttp1Configuration: a plain Python object standing
  in front of one C++ QHttp1Configuration.

  C++ hands a QHttp1Configuration around as a copy, so every C++
  QHttp1Configuration behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHttp1Configuration that has a ritual and that
  Python can call so far, 7 names in all: 'setNumberOfConnectionsPerHost',
  'numberOfConnectionsPerHost', 'swap', 'equals', 'hash', '__eq__', '__ne__'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttp1Configuration::QHttp1Configuration(QHttp1Configuration
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QHttp1Configuration &QHttp1Configuration::operator=(const
    QHttp1Configuration &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QHttp1Configuration
    &QHttp1Configuration::operator=(QHttp1Configuration &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QHttp1Configuration::~QHttp1Configuration()': the destructor:
    Python removes its C++ QHttp1Configuration by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QHttp1Configuration is created at the first use, not by
    'QHttp1Configuration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttp1Configuration back gives a copy the ritual made
    for Python, in a new cute QHttp1Configuration.
  """

  #  The classes Qt writes inside QHttp1Configuration, each a class in here
  #  as in C++.

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHttp1Configuration::ShortData: a plain Python
    object standing in front of one C++ QHttp1Configuration::ShortData.

    C++ hands a QHttp1Configuration::ShortData around as a copy, so every C++
    QHttp1Configuration::ShortData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QHttp1Configuration::ShortData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QHttp1Configuration::ShortData that Python can read are attributes, 1 in
    all: 'numConnectionsPerHost'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHttp1Configuration::ShortData::~ShortData()': the destructor:
      Python removes its C++ QHttp1Configuration::ShortData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QHttp1Configuration::ShortData is created at the first use, not
      by 'QHttp1Configuration::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHttp1Configuration::ShortData back gives a copy
      the ritual made for Python, in a new cute
      QHttp1Configuration::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHttp1Configuration::ShortData'

    #  Qt's '~QHttp1Configuration::ShortData()'. Naming it makes this a value
    #  class: Python owns every C++ QHttp1Configuration::ShortData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QHttp1Configuration9ShortDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHttp1Configuration::ShortData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    numConnectionsPerHost = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @numConnectionsPerHost.GET
    def _getNumConnectionsPerHost(self) -> int:
      """
      Reads Qt's data member 'std::uint8_t
      QHttp1Configuration::ShortData::numConnectionsPerHost'.
      """
      #  reads the data member std::uint8_t
      #      QHttp1Configuration::ShortData::numConnectionsPerHost
      return self.uglySide.call(
          'ritual_get_19QHttp1Configuration9ShortData21numConnectionsPerHos'
          't',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @numConnectionsPerHost.SET
    def _setNumConnectionsPerHost(self, value: int) -> None:
      """
      Writes Qt's data member 'std::uint8_t
      QHttp1Configuration::ShortData::numConnectionsPerHost'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('numConnectionsPerHost', value, int)
      #  writes the data member std::uint8_t
      #      QHttp1Configuration::ShortData::numConnectionsPerHost
      self.uglySide.call(
          'ritual_set_19QHttp1Configuration9ShortData21numConnectionsPerHos'
          't',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShortData:
      """
      Gives a new QHttp1Configuration::ShortData made by Qt's copy
      constructor: a C++ QHttp1Configuration::ShortData of its own, which
      Python owns, holding what this one holds.
      """
      return QHttp1Configuration.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QHttp1Configuration::ShortData whole."""
      return QHttp1Configuration.ShortData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHttp1Configuration::ShortData::ShortData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhttp1configuration-shortdata.html#ShortData
      """
      #  QHttp1Configuration::ShortData::ShortData()
      self._noteCreation(
          QHttp1Configuration.ShortData, lambda: Rituals.callFrom(
              'QtNetwork', 'ritual_ZN19QHttp1Configuration9ShortDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QHttp1Configuration.ShortData) -> None:
      """
      Notes what was given, for Qt's
      'QHttp1Configuration::ShortData::ShortData(const
      QHttp1Configuration::ShortData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhttp1configuration-shortdata.html#ShortData

      Parameters
      ----------

      other : QHttp1Configuration.ShortData
        Passed on as a value: Qt reads the C++
        QHttp1Configuration::ShortData, which stays Python's own.
      """
      #  QHttp1Configuration::ShortData::ShortData(const
      #      QHttp1Configuration::ShortData &other)
      self._noteCreation(
          QHttp1Configuration.ShortData, lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN19QHttp1Configuration9ShortDataC1ERKS0_',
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

  class U(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHttp1Configuration::U: a plain Python object
    standing in front of one C++ QHttp1Configuration::U.

    C++ hands a QHttp1Configuration::U around as a copy, so every C++
    QHttp1Configuration::U behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QHttp1Configuration::U yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QHttp1Configuration::U that Python can read are attributes, 1 in all:
    'd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHttp1Configuration::U::U(ShortData _data)': names
      'QHttp1Configuration::ShortData', which stands beside this class inside
      'QHttp1Configuration' and cannot be named from here.
    - Qt's 'QHttp1Configuration::U::~U()': the destructor: Python removes its
      C++ QHttp1Configuration::U by it, and has no other use for it.
    - Qt's 'writes the data member QHttp1ConfigurationPrivate *
      QHttp1Configuration::U::d': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'reads the data member ShortData QHttp1Configuration::U::data':
      names 'QHttp1Configuration::ShortData', which stands beside this class
      inside 'QHttp1Configuration' and cannot be named from here.

    What to expect
    --------------

    - The C++ QHttp1Configuration::U is created at the first use, not by
      'QHttp1Configuration::U(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHttp1Configuration::U back gives a copy the ritual
      made for Python, in a new cute QHttp1Configuration::U.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHttp1Configuration::U'

    #  Qt's '~QHttp1Configuration::U()'. Naming it makes this a value class:
    #  Python owns every C++ QHttp1Configuration::U behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QHttp1Configuration1UD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHttp1Configuration::U, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @d.GET
    def _getD(self) -> Optional[int]:
      """
      Reads Qt's data member 'QHttp1ConfigurationPrivate *
      QHttp1Configuration::U::d'.
      """
      #  reads the data member QHttp1ConfigurationPrivate *
      #      QHttp1Configuration::U::d
      return self.uglySide.call('ritual_get_19QHttp1Configuration1U1d')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> U:
      """
      Gives a new QHttp1Configuration::U made by Qt's copy constructor: a C++
      QHttp1Configuration::U of its own, which Python owns, holding what this
      one holds.
      """
      return QHttp1Configuration.U(self)

    def __deepcopy__(self, memo: dict) -> U:
      """As '__copy__': C++ copies a QHttp1Configuration::U whole."""
      return QHttp1Configuration.U(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QHttp1Configuration.U) -> None:
      """
      Notes what was given, for Qt's 'QHttp1Configuration::U::U(const
      QHttp1Configuration::U &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qhttp1configuration-u.html#U

      Parameters
      ----------

      other : QHttp1Configuration.U
        Passed on as a value: Qt reads the C++ QHttp1Configuration::U, which
        stays Python's own.
      """
      #  QHttp1Configuration::U::U(const QHttp1Configuration::U &other)
      self._noteCreation(QHttp1Configuration.U, lambda: Rituals.callFrom(
          'QtNetwork', 'ritual_ZN19QHttp1Configuration1UC1ERKS0_',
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
  __qt_class__ = 'QHttp1Configuration'

  #  Qt's '~QHttp1Configuration()'. Naming it makes this a value class:
  #  Python owns every C++ QHttp1Configuration behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QHttp1ConfigurationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def numberOfConnectionsPerHost(self) -> int:
    """
    Calls Qt's 'qsizetype QHttp1Configuration::numberOfConnectionsPerHost()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp1configuration.html
    """
    #  qsizetype QHttp1Configuration::numberOfConnectionsPerHost() const
    return self.uglySide.call(
        'ritual_ZNK19QHttp1Configuration26numberOfConnectionsPerHostEv',
    )

  @overload(THIS)
  def equals(self, other: QHttp1Configuration) -> bool:
    """
    Calls Qt's 'bool QHttp1Configuration::equals(const QHttp1Configuration
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttp1configuration.html#equals

    Parameters
    ----------

    other : QHttp1Configuration
      Passed on as a value: Qt reads the C++ QHttp1Configuration, which stays
      Python's own.
    """
    #  bool QHttp1Configuration::equals(const QHttp1Configuration &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QHttp1Configuration6equalsERKS_', self._valueOf(other),
    )

  @overload(int)
  def hash(self, seed: int) -> int:
    """
    Calls Qt's 'size_t QHttp1Configuration::hash(size_t seed) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttp1configuration.html#hash

    Parameters
    ----------

    seed : int
      Passed on as it is.
    """
    #  size_t QHttp1Configuration::hash(size_t seed) const
    return self.uglySide.call('ritual_ZNK19QHttp1Configuration4hashEm', seed)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setNumberOfConnectionsPerHost(self, amount: int) -> None:
    """
    Calls Qt's 'void
    QHttp1Configuration::setNumberOfConnectionsPerHost(qsizetype amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp1configuration.html

    Parameters
    ----------

    amount : int
      Passed on as it is.
    """
    #  void QHttp1Configuration::setNumberOfConnectionsPerHost(qsizetype
    #      amount)
    self.uglySide.call(
        'ritual_ZN19QHttp1Configuration29setNumberOfConnectionsPerHostEx',
        amount,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttp1Configuration:
    """
    Gives a new QHttp1Configuration made by Qt's copy constructor: a C++
    QHttp1Configuration of its own, which Python owns, holding what this one
    holds.
    """
    return QHttp1Configuration(self)

  def __deepcopy__(self, memo: dict) -> QHttp1Configuration:
    """As '__copy__': C++ copies a QHttp1Configuration whole."""
    return QHttp1Configuration(self)

  @overload(THIS)
  def __eq__(self, rhs: QHttp1Configuration) -> bool:
    """
    Calls Qt's 'bool operator==(const QHttp1Configuration &lhs, const
    QHttp1Configuration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp1configuration.html#operator==

    Parameters
    ----------

    rhs : QHttp1Configuration
      Passed on as a value: Qt reads the C++ QHttp1Configuration, which stays
      Python's own.
    """
    #  bool operator==(const QHttp1Configuration &lhs, const
    #      QHttp1Configuration &rhs)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZeqRK19QHttp1ConfigurationS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QHttp1Configuration) -> bool:
    """
    Calls Qt's 'bool operator!=(const QHttp1Configuration &lhs, const
    QHttp1Configuration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp1configuration.html#operator!=

    Parameters
    ----------

    rhs : QHttp1Configuration
      Passed on as a value: Qt reads the C++ QHttp1Configuration, which stays
      Python's own.
    """
    #  bool operator!=(const QHttp1Configuration &lhs, const
    #      QHttp1Configuration &rhs)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZneRK19QHttp1ConfigurationS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttp1Configuration::QHttp1Configuration()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp1configuration.html#QHttp1Configuration
    """
    #  QHttp1Configuration::QHttp1Configuration()
    self._noteCreation(QHttp1Configuration, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN19QHttp1ConfigurationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttp1Configuration) -> None:
    """
    Notes what was given, for Qt's
    'QHttp1Configuration::QHttp1Configuration(const QHttp1Configuration
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp1configuration.html#QHttp1Configuration

    Parameters
    ----------

    other : QHttp1Configuration
      Passed on as a value: Qt reads the C++ QHttp1Configuration, which stays
      Python's own.
    """
    #  QHttp1Configuration::QHttp1Configuration(const QHttp1Configuration
    #      &other)
    self._noteCreation(QHttp1Configuration, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN19QHttp1ConfigurationC1ERKS_',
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

  @overload(THIS)
  def swap(self, other: QHttp1Configuration) -> None:
    """
    Calls Qt's 'void QHttp1Configuration::swap(QHttp1Configuration &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttp1configuration.html#swap

    Parameters
    ----------

    other : QHttp1Configuration
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QHttp1Configuration::swap(QHttp1Configuration &other)
    self.uglySide.call(
        'ritual_ZN19QHttp1Configuration4swapERS_', self._addressOf(other),
    )
