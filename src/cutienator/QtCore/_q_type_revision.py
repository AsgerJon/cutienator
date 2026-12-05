"""
QTypeRevision binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtyperevision.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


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
  call so far, 12 names in all: 'zero', 'hasMajorVersion', 'majorVersion',
  'hasMinorVersion', 'minorVersion', 'isValid', '__eq__', '__ne__', '__lt__',
  '__gt__', '__le__', '__ge__'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QTypeRevision that Python can read are
  attributes, 2 in all: 'm_minorVersion', 'm_majorVersion'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTypeRevision::~QTypeRevision()': the destructor: Python removes
    its C++ QTypeRevision by it, and has no other use for it.

  What has no ritual
  ------------------

  6 of the 22 functions Qt declares: 6 a template.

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
  - Each name of Qt's QTypeRevision that has no cute function yet,
    'fromEncodedVersion', 'fromMajorVersion', 'fromMinorVersion',
    'fromVersion', 'isValidSegment', 'toEncodedVersion', holds a function
    that raises 'NotImplementedError', and its docstring says why.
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
  def fromEncodedVersion(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision::fromEncodedVersion': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QTypeRevision.fromEncodedVersion' has no cute function yet. Qt's "
        "'QTypeRevision::fromEncodedVersion': a template: a pattern and no "
        "single function.")

  @staticmethod
  def fromMajorVersion(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision::fromMajorVersion': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QTypeRevision.fromMajorVersion' has no cute function yet. Qt's "
        "'QTypeRevision::fromMajorVersion': a template: a pattern and no "
        "single function.")

  @staticmethod
  def fromMinorVersion(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision::fromMinorVersion': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QTypeRevision.fromMinorVersion' has no cute function yet. Qt's "
        "'QTypeRevision::fromMinorVersion': a template: a pattern and no "
        "single function.")

  @staticmethod
  def fromVersion(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision::fromVersion': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QTypeRevision.fromVersion' has no cute function yet. Qt's "
        "'QTypeRevision::fromVersion': a template: a pattern and no single "
        "function.")

  @staticmethod
  def isValidSegment(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision::isValidSegment': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QTypeRevision.isValidSegment' has no cute function yet. Qt's "
        "'QTypeRevision::isValidSegment': a template: a pattern and no "
        "single function.")

  @staticmethod
  def toEncodedVersion(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision::toEncodedVersion': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QTypeRevision.toEncodedVersion' has no cute function yet. Qt's "
        "'QTypeRevision::toEncodedVersion': a template: a pattern and no "
        "single function.")
