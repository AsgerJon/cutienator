"""
QOperatingSystemVersionBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qoperatingsystemversion.h, Qt 6.12.0. Changes made here are lost,
#  save '_osTypeNumber', 'isAnyOfType', written by hand on 2026-12-06, and
#  'current_impl', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QVersionNumber


class QOperatingSystemVersionBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOperatingSystemVersionBase: a plain Python object
  standing in front of one C++ QOperatingSystemVersionBase.

  C++ hands a QOperatingSystemVersionBase around as a copy, so every C++
  QOperatingSystemVersionBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOperatingSystemVersionBase that has a ritual and
  that Python can call so far, 16 names in all: 'current', 'name',
  'isAnyOfType', 'currentType', 'version', 'majorVersion', 'minorVersion',
  'microVersion', 'segmentCount', 'type', 'compare', '__gt__', '__ge__',
  '__lt__', '__le__', 'current_impl'.
  It can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QOperatingSystemVersionBase that Python can read are attributes, 4 in
  all: 'm_os', 'm_major', 'm_minor', 'm_micro'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool
    QOperatingSystemVersionBase::isAnyOfType(std::initializer_list<OSType>
    types, OSType type)': C++ makes a std::initializer_list only of a list
    in braces written in the code: 'isAnyOfType' calls a ritual written by
    hand in its place.
  - Qt's 'bool
    QOperatingSystemVersionBase::isAnyOfType(std::initializer_list<OSType>
    types) const': the same; 'isAnyOfType' is Qt's own line in Python.
  - Qt's 'QOperatingSystemVersionBase::~QOperatingSystemVersionBase()': the
    destructor: Python removes its C++ QOperatingSystemVersionBase by it, and
    has no other use for it.

  What has no ritual
  ------------------

  0 of the 22 functions Qt declares. The 1 more RitualGenerator leaves out,
  as it cannot be called, 'current_impl', has a ritual written by hand on
  2026-12-07, on a copy of Qt's code.

  What to expect
  --------------

  - The C++ QOperatingSystemVersionBase is created at the first use, not by
    'QOperatingSystemVersionBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOperatingSystemVersionBase back gives a copy the
    ritual made for Python, in a new cute QOperatingSystemVersionBase.
  - Qt's 'current_impl' is written by hand, on a ritual written by hand
    calling a copy of Qt's own code for the system: Qt's library keeps the
    function to itself. Each call asks the system afresh.
  - Qt's 'isAnyOfType', both, are written by hand: the list in braces of
    C++ is any iterable of Python holding members of 'OSType', as
    'isAnyOfType([OSType.MacOS, OSType.IOS], OSType.IOS)' and
    'version.isAnyOfType([OSType.Windows])'. A ritual written by hand asks
    Qt's static function of a list of each member in turn. A member of
    another type is refused with 'TypeException', a number that does not
    fit in C++'s 'int' with 'OverflowError'; neither reaches C++.
  """

  #  The enums Qt writes inside QOperatingSystemVersionBase, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class OSType(CuteNum):
    """
    The enum 'QOperatingSystemVersionBase::OSType' of Qt, with the 9 names Qt
    gives in it.
    """

    Unknown = Kee[int](0)
    Windows = Kee[int](1)
    MacOS = Kee[int](2)
    IOS = Kee[int](3)
    TvOS = Kee[int](4)
    WatchOS = Kee[int](5)
    Android = Kee[int](6)
    VisionOS = Kee[int](7)
    HarmonyOS = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def current() -> QOperatingSystemVersionBase:
    """
    Calls Qt's 'QOperatingSystemVersionBase
    QOperatingSystemVersionBase::current()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#current

    Returns
    -------

    QOperatingSystemVersionBase
      A new cute QOperatingSystemVersionBase around the copy Qt gave back.
      Python owns it.
    """
    #  QOperatingSystemVersionBase QOperatingSystemVersionBase::current()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN27QOperatingSystemVersionBase7currentEv',
    )
    return QOperatingSystemVersionBase._cuteOwning(address)

  @staticmethod
  @overload(THIS)
  def name(osversion: QOperatingSystemVersionBase) -> str:
    """
    Calls Qt's 'QString
    QOperatingSystemVersionBase::name(QOperatingSystemVersionBase
    osversion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#name

    Parameters
    ----------

    osversion : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOperatingSystemVersionBase::name(QOperatingSystemVersionBase
    #      osversion)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN27QOperatingSystemVersionBase4nameES_',
        CuteMixin._valueOf(osversion),
    )

  @overload()
  def name(self) -> str:
    """
    Calls Qt's 'QString QOperatingSystemVersionBase::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOperatingSystemVersionBase::name() const
    return self.uglySide.call(
        'ritual_ZNK27QOperatingSystemVersionBase4nameEv',
    )

  @overload(THIS)
  def name(self, *args: object, **kwargs: object) -> str:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QOperatingSystemVersionBase.name(...)', which calls Qt's 'static QString
    QOperatingSystemVersionBase::name(QOperatingSystemVersionBase
    osversion)'.
    """
    return QOperatingSystemVersionBase.name(*args, **kwargs)

  @staticmethod
  def currentType() -> OSType:
    """
    Calls Qt's 'OSType QOperatingSystemVersionBase::currentType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#currentType

    Returns
    -------

    OSType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'OSType(number)' gives.
    """
    #  OSType QOperatingSystemVersionBase::currentType()
    return QOperatingSystemVersionBase.OSType(Rituals.callFrom(
        'QtCore', 'ritual_ZN27QOperatingSystemVersionBase11currentTypeEv',
    ))

  @staticmethod
  @overload(THIS, THIS)
  def compare(
      v1: QOperatingSystemVersionBase,
      v2: QOperatingSystemVersionBase,
  ) -> int:
    """
    Calls Qt's 'int
    QOperatingSystemVersionBase::compare(QOperatingSystemVersionBase v1,
    QOperatingSystemVersionBase v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#compare

    Parameters
    ----------

    v1 : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.

    v2 : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.
    """
    #  int QOperatingSystemVersionBase::compare(QOperatingSystemVersionBase
    #      v1, QOperatingSystemVersionBase v2)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN27QOperatingSystemVersionBase7compareES_S_',
        CuteMixin._valueOf(v1), CuteMixin._valueOf(v2),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOperatingSystemVersionBase'

  #  Qt's '~QOperatingSystemVersionBase()'. Naming it makes this a value
  #  class: Python owns every C++ QOperatingSystemVersionBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QOperatingSystemVersionBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOperatingSystemVersionBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_os = Field()
  m_major = Field()
  m_minor = Field()
  m_micro = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_os.GET
  def _getM_os(self) -> OSType:
    """
    Reads Qt's data member 'QOperatingSystemVersionBase::OSType
    QOperatingSystemVersionBase::m_os'.
    """
    #  reads the data member OSType QOperatingSystemVersionBase::m_os
    return QOperatingSystemVersionBase.OSType(self.uglySide.call(
        'ritual_get_27QOperatingSystemVersionBase4m_os',
    ))

  @m_major.GET
  def _getM_major(self) -> int:
    """
    Reads Qt's data member 'int QOperatingSystemVersionBase::m_major'.
    """
    #  reads the data member int QOperatingSystemVersionBase::m_major
    return self.uglySide.call(
        'ritual_get_27QOperatingSystemVersionBase7m_major',
    )

  @m_minor.GET
  def _getM_minor(self) -> int:
    """
    Reads Qt's data member 'int QOperatingSystemVersionBase::m_minor'.
    """
    #  reads the data member int QOperatingSystemVersionBase::m_minor
    return self.uglySide.call(
        'ritual_get_27QOperatingSystemVersionBase7m_minor',
    )

  @m_micro.GET
  def _getM_micro(self) -> int:
    """
    Reads Qt's data member 'int QOperatingSystemVersionBase::m_micro'.
    """
    #  reads the data member int QOperatingSystemVersionBase::m_micro
    return self.uglySide.call(
        'ritual_get_27QOperatingSystemVersionBase7m_micro',
    )

  def version(self) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber QOperatingSystemVersionBase::version() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#version

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber QOperatingSystemVersionBase::version() const
    address = self.uglySide.call(
        'ritual_ZNK27QOperatingSystemVersionBase7versionEv',
    )
    from . import QVersionNumber
    return QVersionNumber._cuteOwning(address)

  def majorVersion(self) -> int:
    """
    Calls Qt's 'int QOperatingSystemVersionBase::majorVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#majorVersion
    """
    #  int QOperatingSystemVersionBase::majorVersion() const
    return self.uglySide.call(
        'ritual_ZNK27QOperatingSystemVersionBase12majorVersionEv',
    )

  def minorVersion(self) -> int:
    """
    Calls Qt's 'int QOperatingSystemVersionBase::minorVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#minorVersion
    """
    #  int QOperatingSystemVersionBase::minorVersion() const
    return self.uglySide.call(
        'ritual_ZNK27QOperatingSystemVersionBase12minorVersionEv',
    )

  def microVersion(self) -> int:
    """
    Calls Qt's 'int QOperatingSystemVersionBase::microVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#microVersion
    """
    #  int QOperatingSystemVersionBase::microVersion() const
    return self.uglySide.call(
        'ritual_ZNK27QOperatingSystemVersionBase12microVersionEv',
    )

  def segmentCount(self) -> int:
    """
    Calls Qt's 'int QOperatingSystemVersionBase::segmentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#segmentCount
    """
    #  int QOperatingSystemVersionBase::segmentCount() const
    return self.uglySide.call(
        'ritual_ZNK27QOperatingSystemVersionBase12segmentCountEv',
    )

  def type(self) -> OSType:
    """
    Calls Qt's 'OSType QOperatingSystemVersionBase::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#type

    Returns
    -------

    OSType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'OSType(number)' gives.
    """
    #  OSType QOperatingSystemVersionBase::type() const
    return QOperatingSystemVersionBase.OSType(self.uglySide.call(
        'ritual_ZNK27QOperatingSystemVersionBase4typeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_os.SET
  def _setM_os(self, value: OSType) -> None:
    """
    Writes Qt's data member 'QOperatingSystemVersionBase::OSType
    QOperatingSystemVersionBase::m_os'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOperatingSystemVersionBase.OSType):
      raise TypeException('m_os', value, QOperatingSystemVersionBase.OSType)
    #  writes the data member OSType QOperatingSystemVersionBase::m_os
    self.uglySide.call(
        'ritual_set_27QOperatingSystemVersionBase4m_os', value.value,
    )

  @m_major.SET
  def _setM_major(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOperatingSystemVersionBase::m_major'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_major', value, int)
    #  writes the data member int QOperatingSystemVersionBase::m_major
    self.uglySide.call(
        'ritual_set_27QOperatingSystemVersionBase7m_major', value,
    )

  @m_minor.SET
  def _setM_minor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOperatingSystemVersionBase::m_minor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minor', value, int)
    #  writes the data member int QOperatingSystemVersionBase::m_minor
    self.uglySide.call(
        'ritual_set_27QOperatingSystemVersionBase7m_minor', value,
    )

  @m_micro.SET
  def _setM_micro(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOperatingSystemVersionBase::m_micro'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_micro', value, int)
    #  writes the data member int QOperatingSystemVersionBase::m_micro
    self.uglySide.call(
        'ritual_set_27QOperatingSystemVersionBase7m_micro', value,
    )

  @staticmethod
  def _osTypeNumber(name: str, item: OSType) -> int:
    """
    Gives the number of a member of 'OSType', for 'isAnyOfType', which
    hands Qt its numbers. Written by hand. 'name' names the argument in
    an error.

    Raises
    ------

    TypeException
      'item' is no member of 'OSType', a whole number among them, as C++
      takes none for an OSType.

    OverflowError
      The number of a member without a name, as 'OSType(2 ** 40)', does
      not fit in C++'s 'int', in which C++ keeps an OSType.
    """
    osType = QOperatingSystemVersionBase.OSType
    if not isinstance(item, osType):
      raise TypeException(name, item, osType)
    if not -2 ** 31 <= item.value < 2 ** 31:
      infoSpec = """C++ keeps an OSType in an 'int', which does not hold
      %d."""
      raise OverflowError(' '.join((infoSpec % item.value).split()))
    return item.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOperatingSystemVersionBase:
    """
    Gives a new QOperatingSystemVersionBase made by Qt's copy constructor: a
    C++ QOperatingSystemVersionBase of its own, which Python owns, holding
    what this one holds.
    """
    return QOperatingSystemVersionBase(self)

  def __deepcopy__(self, memo: dict) -> QOperatingSystemVersionBase:
    """As '__copy__': C++ copies a QOperatingSystemVersionBase whole."""
    return QOperatingSystemVersionBase(self)

  @overload(THIS)
  def __gt__(self, rhs: QOperatingSystemVersionBase) -> bool:
    """
    Calls Qt's 'bool operator>(QOperatingSystemVersionBase lhs,
    QOperatingSystemVersionBase rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#operator>

    Parameters
    ----------

    rhs : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.
    """
    #  bool operator>(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_Zgt27QOperatingSystemVersionBaseS_',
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
  def __ge__(self, rhs: QOperatingSystemVersionBase) -> bool:
    """
    Calls Qt's 'bool operator>=(QOperatingSystemVersionBase lhs,
    QOperatingSystemVersionBase rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#operator>=

    Parameters
    ----------

    rhs : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.
    """
    #  bool operator>=(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_Zge27QOperatingSystemVersionBaseS_',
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

  @overload(THIS)
  def __lt__(self, rhs: QOperatingSystemVersionBase) -> bool:
    """
    Calls Qt's 'bool operator<(QOperatingSystemVersionBase lhs,
    QOperatingSystemVersionBase rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#operator<

    Parameters
    ----------

    rhs : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.
    """
    #  bool operator<(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_Zlt27QOperatingSystemVersionBaseS_',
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
  def __le__(self, rhs: QOperatingSystemVersionBase) -> bool:
    """
    Calls Qt's 'bool operator<=(QOperatingSystemVersionBase lhs,
    QOperatingSystemVersionBase rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#operator<=

    Parameters
    ----------

    rhs : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.
    """
    #  bool operator<=(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_Zle27QOperatingSystemVersionBaseS_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(OSType, int)
  @overload(OSType, int, int)
  @overload(OSType, int, int, int)
  def __init__(
      self,
      osType: OSType,
      vmajor: int,
      vminor: int = -1,
      vmicro: int = -1,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QOperatingSystemVersionBase::QOperatingSystemVersionBase(OSType osType,
    int vmajor, int vminor, int vmicro)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html

    Parameters
    ----------

    osType : OSType
      Passed on as its number.

    vmajor : int
      Passed on as it is.

    vminor : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    vmicro : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QOperatingSystemVersionBase::QOperatingSystemVersionBase(OSType
    #      osType, int vmajor, int vminor, int vmicro)
    self._noteCreation(QOperatingSystemVersionBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QOperatingSystemVersionBaseC1ENS_6OSTypeEiii',
        osType.value, vmajor, vminor, vmicro,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOperatingSystemVersionBase::QOperatingSystemVersionBase()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html
    """
    #  QOperatingSystemVersionBase::QOperatingSystemVersionBase()
    self._noteCreation(QOperatingSystemVersionBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QOperatingSystemVersionBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOperatingSystemVersionBase) -> None:
    """
    Notes what was given, for Qt's
    'QOperatingSystemVersionBase::QOperatingSystemVersionBase(const
    QOperatingSystemVersionBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html

    Parameters
    ----------

    other : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.
    """
    #  QOperatingSystemVersionBase::QOperatingSystemVersionBase(const
    #      QOperatingSystemVersionBase &other)
    self._noteCreation(QOperatingSystemVersionBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QOperatingSystemVersionBaseC1ERKS_',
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

  @staticmethod
  def current_impl() -> QOperatingSystemVersionBase:
    """
    Calls Qt's 'QOperatingSystemVersionBase
    QOperatingSystemVersionBase::current_impl()': asks the system for its
    type and version afresh, where 'current' gives the first answer Qt
    kept. Written by hand: Qt's library keeps the function to itself, so a
    ritual written by hand calls a copy of Qt's own code for the system it
    runs on, which reads nothing of the library's own. As in Qt, Linux
    gives no version, each number -1.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html

    Returns
    -------

    QOperatingSystemVersionBase
      A new cute QOperatingSystemVersionBase around the copy the ritual gave
      back. Python owns it.
    """
    #  QOperatingSystemVersionBase
    #      QOperatingSystemVersionBase::current_impl()
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_os_version_current_impl',
    )
    return QOperatingSystemVersionBase._cuteOwning(address)

  @staticmethod
  @overload(object, OSType)
  def isAnyOfType(types: Iterable[OSType], type: OSType) -> bool:
    """
    Says whether 'type' is any of 'types', as Qt's 'bool
    QOperatingSystemVersionBase::isAnyOfType(std::initializer_list<OSType>
    types, OSType type)': the list in braces of C++ is any iterable of
    Python, as 'isAnyOfType([OSType.MacOS, OSType.IOS], OSType.IOS)'.
    Written by hand: C++ makes a std::initializer_list only of a list in
    braces written in the code, so a ritual written by hand asks Qt's
    function of a list of each one in turn.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#isAnyOfType

    Parameters
    ----------

    types : Iterable[OSType]
      A list, a tuple, a set, a generator or any other iterable of Python,
      holding members of 'OSType' and nothing else. An empty one holds
      no type.

    type : OSType
      The type looked for, passed on as its number. A whole number here
      is taken as the member of that number, as worktoy's 'overload'
      casts it, as for every OSType this class takes alone; in 'types'
      it is refused.

    Returns
    -------

    bool
      True if 'type' is among 'types'.

    Raises
    ------

    TypeException
      'types' is no iterable, or holds something that is no member of
      'OSType', a whole number among them, as C++ takes none for an
      OSType. Nothing reaches C++ then.

    OverflowError
      The number of a member, one without a name as 'OSType(2 ** 40)',
      does not fit in C++'s 'int', in which C++ keeps an OSType.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from ctypes.
    import ctypes
    from collections.abc import Iterable
    try:
      iterator = iter(types)
    except TypeError as typeError:
      raise TypeException('types', types, Iterable) from typeError
    numbers = [
        QOperatingSystemVersionBase._osTypeNumber('types[%d]' % index, item)
        for index, item in enumerate(iterator)
    ]
    wanted = QOperatingSystemVersionBase._osTypeNumber('type', type)
    #  The ritual takes the numbers, as an array of C's 'int', and their
    #  count. 'array' holds them until it has run.
    array = (ctypes.c_int * len(numbers))(*numbers)
    #  bool QOperatingSystemVersionBase::isAnyOfType(
    #      std::initializer_list<OSType> types, OSType type)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_os_version_is_any_of_type',
        ctypes.addressof(array), len(numbers), wanted,
    )

  @overload(object)
  def isAnyOfType(self, types: Iterable[OSType]) -> bool:
    """
    Says whether the type of this version is any of 'types', as Qt's
    'bool QOperatingSystemVersionBase::isAnyOfType(
    std::initializer_list<OSType> types) const', as
    'QOperatingSystemVersionBase.current().isAnyOfType([OSType.Windows])'.
    Written by hand, as Qt's own line: the static 'isAnyOfType' with
    'type()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionbase.html#isAnyOfType

    Parameters
    ----------

    types : Iterable[OSType]
      A list, a tuple, a set, a generator or any other iterable of Python,
      holding members of 'OSType' and nothing else. An empty one holds
      no type.

    Returns
    -------

    bool
      True if the type of this version is among 'types'.

    Raises
    ------

    TypeException
      'types' is no iterable, or holds something that is no member of
      'OSType'. Nothing reaches C++ then.

    OverflowError
      The number of a member does not fit in C++'s 'int'.
    """
    #  inline bool QOperatingSystemVersionBase::isAnyOfType(
    #      std::initializer_list<OSType> types) const
    #  { return QOperatingSystemVersionBase::isAnyOfType(types, type()); }
    return QOperatingSystemVersionBase.isAnyOfType(types, self.type())
