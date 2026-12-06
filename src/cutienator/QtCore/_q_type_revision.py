"""
QTypeRevision binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtyperevision.h, Qt 6.12.0. Changes made here are lost, save
#  '_findSegment', '_refuseFraction', '_refuseMember', 'fromEncodedVersion',
#  'fromMajorVersion', 'fromMinorVersion', 'fromVersion', 'isValidSegment',
#  'toEncodedVersion', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never


class QTypeRevision(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTypeRevision: a plain Python object standing in
  front of one C++ QTypeRevision.

  C++ hands a QTypeRevision around as a copy, so every C++ QTypeRevision
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTypeRevision that has a ritual and that Python can
  call so far, 17 names in all: 'zero', 'hasMajorVersion', 'majorVersion',
  'hasMinorVersion', 'minorVersion', 'isValid', '__eq__', '__ne__', '__lt__',
  '__gt__', '__le__', '__ge__', 'fromEncodedVersion', 'fromMajorVersion',
  'fromMinorVersion', 'fromVersion', 'isValidSegment'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QTypeRevision
  that Python can read are attributes, 2 in all: 'm_minorVersion',
  'm_majorVersion'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTypeRevision::~QTypeRevision()': the destructor: Python removes
    its C++ QTypeRevision by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 22 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QTypeRevision is created at the first use, not by
    'QTypeRevision(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTypeRevision back gives a copy the ritual made for
    Python, in a new cute QTypeRevision.
  - Qt's templates choosing a type at the call, 'toEncodedVersion', are
    written by hand: the type is an argument, as
    'toEncodedVersion<quint16>()' is 'toEncodedVersion(quint16)'.
  - Qt's templates taking their type from an argument, 'fromEncodedVersion',
    'fromMajorVersion', 'fromMinorVersion', 'fromVersion', 'isValidSegment',
    are written by hand, on the rituals of the templates for C++'s 'int':
    the type is that of the number given, a bool, an int for C++'s 'int',
    or one of cutienator's sized numbers, as 'fromMajorVersion(quint8(6))'.
    A type Qt's template refuses is refused with 'TypeError', a float among
    them, also a whole one as 6.0, which is C++'s 'double'; and a number Qt
    asks not to be given with 'ValueError'. Neither reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def zero() -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QTypeRevision::zero()'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#zero

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QTypeRevision::zero()
    address = Rituals.callFrom('QtCore', 'ritual_ZN13QTypeRevision4zeroEv')
    return QTypeRevision._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTypeRevision'

  #  Qt's '~QTypeRevision()'. Naming it makes this a value class: Python owns
  #  every C++ QTypeRevision behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QTypeRevisionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTypeRevision, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_minorVersion = Field()
  m_majorVersion = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_minorVersion.GET
  def _getM_minorVersion(self) -> int:
    """
    Reads Qt's data member 'quint8 QTypeRevision::m_minorVersion'.
    """
    #  reads the data member quint8 QTypeRevision::m_minorVersion
    return self.uglySide.call('ritual_get_13QTypeRevision14m_minorVersion')

  @m_majorVersion.GET
  def _getM_majorVersion(self) -> int:
    """
    Reads Qt's data member 'quint8 QTypeRevision::m_majorVersion'.
    """
    #  reads the data member quint8 QTypeRevision::m_majorVersion
    return self.uglySide.call('ritual_get_13QTypeRevision14m_majorVersion')

  def hasMajorVersion(self) -> bool:
    """
    Calls Qt's 'bool QTypeRevision::hasMajorVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#hasMajorVersion
    """
    #  bool QTypeRevision::hasMajorVersion() const
    return self.uglySide.call('ritual_ZNK13QTypeRevision15hasMajorVersionEv')

  def majorVersion(self) -> int:
    """
    Calls Qt's 'quint8 QTypeRevision::majorVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#majorVersion
    """
    #  quint8 QTypeRevision::majorVersion() const
    return self.uglySide.call('ritual_ZNK13QTypeRevision12majorVersionEv')

  def hasMinorVersion(self) -> bool:
    """
    Calls Qt's 'bool QTypeRevision::hasMinorVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#hasMinorVersion
    """
    #  bool QTypeRevision::hasMinorVersion() const
    return self.uglySide.call('ritual_ZNK13QTypeRevision15hasMinorVersionEv')

  def minorVersion(self) -> int:
    """
    Calls Qt's 'quint8 QTypeRevision::minorVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#minorVersion
    """
    #  quint8 QTypeRevision::minorVersion() const
    return self.uglySide.call('ritual_ZNK13QTypeRevision12minorVersionEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTypeRevision::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#isValid
    """
    #  bool QTypeRevision::isValid() const
    return self.uglySide.call('ritual_ZNK13QTypeRevision7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_minorVersion.SET
  def _setM_minorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QTypeRevision::m_minorVersion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minorVersion', value, int)
    #  writes the data member quint8 QTypeRevision::m_minorVersion
    self.uglySide.call('ritual_set_13QTypeRevision14m_minorVersion', value)

  @m_majorVersion.SET
  def _setM_majorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QTypeRevision::m_majorVersion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_majorVersion', value, int)
    #  writes the data member quint8 QTypeRevision::m_majorVersion
    self.uglySide.call('ritual_set_13QTypeRevision14m_majorVersion', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTypeRevision:
    """
    Gives a new QTypeRevision made by Qt's copy constructor: a C++
    QTypeRevision of its own, which Python owns, holding what this one holds.
    """
    return QTypeRevision(self)

  def __deepcopy__(self, memo: dict) -> QTypeRevision:
    """As '__copy__': C++ copies a QTypeRevision whole."""
    return QTypeRevision(self)

  @overload(THIS)
  def __eq__(self, rhs: QTypeRevision) -> bool:
    """
    Calls Qt's 'bool operator==(const QTypeRevision &lhs, const QTypeRevision
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#operator==

    Parameters
    ----------

    rhs : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  bool operator==(const QTypeRevision &lhs, const QTypeRevision &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QTypeRevisionS1_',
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
  def __ne__(self, rhs: QTypeRevision) -> bool:
    """
    Calls Qt's 'bool operator!=(const QTypeRevision &lhs, const QTypeRevision
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#operator!=

    Parameters
    ----------

    rhs : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  bool operator!=(const QTypeRevision &lhs, const QTypeRevision &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QTypeRevisionS1_',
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

  @overload(THIS)
  def __lt__(self, rhs: QTypeRevision) -> bool:
    """
    Calls Qt's 'bool operator<(const QTypeRevision &lhs, const QTypeRevision
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#operator<

    Parameters
    ----------

    rhs : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  bool operator<(const QTypeRevision &lhs, const QTypeRevision &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK13QTypeRevisionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QTypeRevision) -> bool:
    """
    Calls Qt's 'bool operator>(const QTypeRevision &lhs, const QTypeRevision
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#operator>

    Parameters
    ----------

    rhs : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  bool operator>(const QTypeRevision &lhs, const QTypeRevision &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK13QTypeRevisionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QTypeRevision) -> bool:
    """
    Calls Qt's 'bool operator<=(const QTypeRevision &lhs, const QTypeRevision
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#operator<=

    Parameters
    ----------

    rhs : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  bool operator<=(const QTypeRevision &lhs, const QTypeRevision &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK13QTypeRevisionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QTypeRevision) -> bool:
    """
    Calls Qt's 'bool operator>=(const QTypeRevision &lhs, const QTypeRevision
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#operator>=

    Parameters
    ----------

    rhs : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  bool operator>=(const QTypeRevision &lhs, const QTypeRevision &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK13QTypeRevisionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QTypeRevision::QTypeRevision()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#QTypeRevision
    """
    #  QTypeRevision::QTypeRevision()
    self._noteCreation(QTypeRevision, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTypeRevisionC1Ev',
    ))

  @overload(int, int)
  def __init__(self, major: int, minor: int) -> None:
    """
    Notes what was given, for Qt's 'QTypeRevision::QTypeRevision(quint8
    major, quint8 minor)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#QTypeRevision

    Parameters
    ----------

    major : int
      Passed on as it is.

    minor : int
      Passed on as it is.
    """
    #  QTypeRevision::QTypeRevision(quint8 major, quint8 minor)
    self._noteCreation(QTypeRevision, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTypeRevisionC1Ehh', major, minor,
    ))

  @overload(THIS)
  def __init__(self, other: QTypeRevision) -> None:
    """
    Notes what was given, for Qt's 'QTypeRevision::QTypeRevision(const
    QTypeRevision &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#QTypeRevision

    Parameters
    ----------

    other : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  QTypeRevision::QTypeRevision(const QTypeRevision &other)
    self._noteCreation(QTypeRevision, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTypeRevisionC1ERKS_', self._valueOf(other),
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

  @staticmethod
  @overload(int)
  def fromEncodedVersion(value: int) -> QTypeRevision:
    """
    Gives the revision of one whole number, the major version times 256
    and the minor version, as Qt's template 'QTypeRevision
    QTypeRevision::fromEncodedVersion<Integer>(Integer value)'. Written by
    hand, on the ritual of the template for C++'s 'int': the type is that
    of the number given, as C++ takes it from the argument.

    Qt's own words:
    https://doc.qt.io/qt-6/qtyperevision.html#fromEncodedVersion

    Parameters
    ----------

    value : int
      The number: an int, for C++'s 'int', or one of cutienator's sized
      numbers, as 'quint16(258)'. As in C++, an unsigned one of 16 bits or
      one wider.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      The number is of a type Qt refuses: a bool, a sized number narrower
      than 16 bits or of 16 bits with a sign, or a member of an enum.

    ValueError
      The number is not from 0 to 65535, which Qt asks for.
    """
    from ..cute import CuteNumber
    QTypeRevision._refuseMember('fromEncodedVersion', value)
    cls = type(value)
    if cls is bool:
      most = 1
    elif issubclass(cls, CuteNumber):
      most = cls.__most__
    else:
      most = 2 ** 31 - 1
    if most < 2 ** 16 - 1:
      infoSpec = """Qt reads an encoded revision from an unsigned number
      of 16 bits or a wider one, not from a '%s'."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if not 0 <= value <= 0xffff:
      infoSpec = """Qt's 'QTypeRevision::fromEncodedVersion' takes an
      encoded revision from 0 to 65535, not %d."""
      raise ValueError(' '.join((infoSpec % value).split()))
    #  QTypeRevision QTypeRevision::fromEncodedVersion<int>(int value)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTypeRevision18fromEncodedVersionIiLb1EEES_T_',
        int(value))
    return QTypeRevision._cuteOwning(address)

  @staticmethod
  @overload(float)
  @overload(complex)
  def fromEncodedVersion(value: object) -> Never:
    """
    Refuses a number that is no whole number of C++, a whole one as 258.0
    too: Qt's template 'QTypeRevision::fromEncodedVersion' takes whole
    numbers only, and a float is C++'s 'double'. Written by hand; see
    '_refuseFraction'.
    """
    QTypeRevision._refuseFraction('fromEncodedVersion', value)

  @staticmethod
  @overload(int)
  def fromMajorVersion(majorVersion: int) -> QTypeRevision:
    """
    Gives the revision of a major version alone, with no minor version, as
    Qt's template 'QTypeRevision QTypeRevision::fromMajorVersion<Major>(
    Major majorVersion)'. Written by hand, on the ritual of the template
    for C++'s 'int': the type is that of the number given, as C++ takes it
    from the argument.

    Qt's own words:
    https://doc.qt.io/qt-6/qtyperevision.html#fromMajorVersion

    Parameters
    ----------

    majorVersion : int
      The major version: a bool, an int, for C++'s 'int', or one of
      cutienator's sized numbers, as 'quint8(6)'. A valid segment; see
      'isValidSegment'.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      The number is a member of an enum, which Qt's template refuses.

    ValueError
      The number is no valid segment.
    """
    major = QTypeRevision._findSegment('fromMajorVersion', majorVersion)
    #  QTypeRevision QTypeRevision::fromMajorVersion<int>(int majorVersion)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTypeRevision16fromMajorVersionIiLb1EEES_T_',
        major)
    return QTypeRevision._cuteOwning(address)

  @staticmethod
  @overload(float)
  @overload(complex)
  def fromMajorVersion(majorVersion: object) -> Never:
    """
    Refuses a number that is no whole number of C++, a whole one as 6.0
    too: Qt's template 'QTypeRevision::fromMajorVersion' takes whole
    numbers only, and a float is C++'s 'double'. Written by hand; see
    '_refuseFraction'.
    """
    QTypeRevision._refuseFraction('fromMajorVersion', majorVersion)

  @staticmethod
  @overload(int)
  def fromMinorVersion(minorVersion: int) -> QTypeRevision:
    """
    Gives the revision of a minor version alone, with no major version, as
    Qt's template 'QTypeRevision QTypeRevision::fromMinorVersion<Minor>(
    Minor minorVersion)'. Written by hand, on the ritual of the template
    for C++'s 'int': the type is that of the number given, as C++ takes it
    from the argument.

    Qt's own words:
    https://doc.qt.io/qt-6/qtyperevision.html#fromMinorVersion

    Parameters
    ----------

    minorVersion : int
      The minor version: a bool, an int, for C++'s 'int', or one of
      cutienator's sized numbers, as 'quint8(6)'. A valid segment; see
      'isValidSegment'.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      The number is a member of an enum, which Qt's template refuses.

    ValueError
      The number is no valid segment.
    """
    minor = QTypeRevision._findSegment('fromMinorVersion', minorVersion)
    #  QTypeRevision QTypeRevision::fromMinorVersion<int>(int minorVersion)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTypeRevision16fromMinorVersionIiLb1EEES_T_',
        minor)
    return QTypeRevision._cuteOwning(address)

  @staticmethod
  @overload(float)
  @overload(complex)
  def fromMinorVersion(minorVersion: object) -> Never:
    """
    Refuses a number that is no whole number of C++, a whole one as 6.0
    too: Qt's template 'QTypeRevision::fromMinorVersion' takes whole
    numbers only, and a float is C++'s 'double'. Written by hand; see
    '_refuseFraction'.
    """
    QTypeRevision._refuseFraction('fromMinorVersion', minorVersion)

  @staticmethod
  @overload(int, int)
  def fromVersion(majorVersion: int, minorVersion: int) -> QTypeRevision:
    """
    Gives the revision of a major and a minor version, as Qt's template
    'QTypeRevision QTypeRevision::fromVersion<Major, Minor>(Major
    majorVersion, Minor minorVersion)'. Written by hand, on the ritual of
    the template for C++'s 'int': the types are those of the numbers
    given, as C++ takes them from the arguments.

    Qt's own words: https://doc.qt.io/qt-6/qtyperevision.html#fromVersion

    Parameters
    ----------

    majorVersion : int
      The major version: a bool, an int, for C++'s 'int', or one of
      cutienator's sized numbers, as 'quint8(6)'. A valid segment; see
      'isValidSegment'.

    minorVersion : int
      The minor version, as the major one.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      A number is a member of an enum, which Qt's template refuses.

    ValueError
      A number is no valid segment.
    """
    major = QTypeRevision._findSegment('fromVersion', majorVersion)
    minor = QTypeRevision._findSegment('fromVersion', minorVersion)
    #  QTypeRevision QTypeRevision::fromVersion<int, int>(int majorVersion,
    #      int minorVersion)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QTypeRevision11fromVersionIiiLb1ELb1EEES_T_T0_',
        major, minor)
    return QTypeRevision._cuteOwning(address)

  @staticmethod
  @overload(float, float)
  @overload(float, int)
  @overload(int, float)
  @overload(complex, complex)
  @overload(complex, int)
  @overload(int, complex)
  @overload(float, complex)
  @overload(complex, float)
  def fromVersion(majorVersion: object, minorVersion: object) -> Never:
    """
    Refuses a number that is no whole number of C++, a whole one as 6.0
    too, for either version: Qt's template 'QTypeRevision::fromVersion'
    takes whole numbers only, and a float is C++'s 'double'. Written by
    hand; see '_refuseFraction'.
    """
    given = majorVersion
    if isinstance(majorVersion, int):
      given = minorVersion
    QTypeRevision._refuseFraction('fromVersion', given)

  @staticmethod
  @overload(int)
  def isValidSegment(segment: int) -> bool:
    """
    Says whether a whole number is a segment of a version, a major or a
    minor one, that Qt takes: from 0 to 254, as Qt's template 'bool
    QTypeRevision::isValidSegment<Integer>(Integer segment)'. Written by
    hand, on the ritual of the template for C++'s 'int': the type is that
    of the number given, as C++ takes it from the argument, and Qt's test
    of each type gives what its test of 'int' gives for every number an
    'int' holds.

    Qt's own words:
    https://doc.qt.io/qt-6/qtyperevision.html#isValidSegment

    Parameters
    ----------

    segment : int
      The number: a bool, an int, for C++'s 'int', or one of cutienator's
      sized numbers, as 'quint8(255)'.

    Returns
    -------

    bool
      False as well for a number C++'s 'int' cannot hold: it is of a wider
      type of C++, where Qt's test is the same.

    Raises
    ------

    TypeError
      The number is a member of an enum, which Qt's template refuses.
    """
    QTypeRevision._refuseMember('isValidSegment', segment)
    number = int(segment)
    #  What C++'s 'int' cannot hold is of a wider type of C++, as 'qint64',
    #  where Qt's test is the same, 0 to 254: it is no valid segment.
    if not -2 ** 31 <= number <= 2 ** 31 - 1:
      return False
    #  bool QTypeRevision::isValidSegment<int>(int segment)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTypeRevision14isValidSegmentIiLb1EEEbT_',
        number)

  @staticmethod
  @overload(float)
  @overload(complex)
  def isValidSegment(segment: object) -> Never:
    """
    Refuses a number that is no whole number of C++, a whole one as 6.0
    too: Qt's template 'QTypeRevision::isValidSegment' takes whole numbers
    only, and a float is C++'s 'double'. Written by hand; see
    '_refuseFraction'.
    """
    QTypeRevision._refuseFraction('isValidSegment', segment)

  @staticmethod
  def _refuseFraction(taker: str, value: object) -> Never:
    """Refuses, for the function named 'taker', a number of Python that is
    no whole number of C++: a float, C++'s 'double', or a complex. Qt's
    templates of whole numbers take neither, as C++ says with
    'std::is_integral', also where the number has no fraction, as 6.0:
    left to itself, worktoy hands such a float on as the int 6. Written by
    hand.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """Qt's 'QTypeRevision::%s' takes a whole number, an int
    or one of cutienator's sized numbers, not a '%s', also where it has
    no fraction, as 6.0."""
    info = infoSpec % (taker, type(value).__name__)
    raise TypeError(' '.join(info.split()))

  @staticmethod
  def _refuseMember(taker: str, value: int) -> None:
    """Refuses, for the function named 'taker', the number a member of an
    enum was swapped for on its way in: Qt's templates of whole numbers
    take no enum, as C++ says with 'std::is_integral'. A join of members,
    as 'Qt.AlignLeft | Qt.TextWordWrap', comes in the same way and is
    refused with them, though C++ makes a plain 'int' of it: the number
    no longer says which of the two it was. Written by hand."""
    from ..cute import DoorNumber
    if isinstance(value, DoorNumber):
      infoSpec = """Qt's 'QTypeRevision::%s' takes a whole number, not a
      member of an enum or a join of members: give its number, as
      'member.value'."""
      raise TypeError(' '.join((infoSpec % taker).split()))

  @staticmethod
  def _findSegment(taker: str, segment: int) -> int:
    """Gives a segment of a version as the plain number the rituals of
    Qt's templates for C++'s 'int' take, for the function named 'taker'.
    Written by hand: Qt asks for a valid segment and checks it only where
    it is built for debugging, so Python checks it at every call.

    Raises
    ------

    TypeError
      'segment' is a member of an enum.

    ValueError
      'segment' is no valid segment; see 'isValidSegment'.
    """
    QTypeRevision._refuseMember(taker, segment)
    if not QTypeRevision.isValidSegment(segment):
      infoSpec = """Qt's 'QTypeRevision::%s' takes a segment of a version
      from 0 to 254, not %d."""
      raise ValueError(' '.join((infoSpec % (taker, segment)).split()))
    return int(segment)

  @overload(type)
  def toEncodedVersion(self, cls: type) -> Any:
    """
    Gives the revision as one whole number, the major version times 256
    and the minor version, as Qt's template 'Integer
    QTypeRevision::toEncodedVersion<Integer>() const':
    'toEncodedVersion<quint16>()' is 'toEncodedVersion(quint16)'.
    Written by hand, as Qt's.

    Qt's own words:
    https://doc.qt.io/qt-6/qtyperevision.html#toEncodedVersion

    Parameters
    ----------

    cls : type
      The type of the number: one of cutienator's sized numbers, as
      'quint16' or 'qint32', or int for C++'s 'int'. As in C++, an
      unsigned one of 16 bits or one wider.

    Returns
    -------

    Any
      The number, of 'cls'.

    Raises
    ------

    TypeError
      'cls' is a number Qt refuses: narrower than 16 bits, or of 16 bits
      with a sign.
    """
    from ..cute import CuteNumber
    if cls is int:
      most = 2 ** 31 - 1
    elif isinstance(cls, type) and issubclass(cls, CuteNumber):
      most = cls.__most__
    else:
      raise TypeException('cls', cls, CuteNumber, int)
    if most < 2 ** 16 - 1:
      infoSpec = """Qt encodes a revision in an unsigned number of 16
      bits or a wider one, not in a '%s'."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    return cls((self.majorVersion() << 8) | self.minorVersion())
