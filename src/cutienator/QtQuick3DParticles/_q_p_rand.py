"""
QPRand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlerandomizer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QPRand to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QRandomGenerator


class QPRand(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPRand: a plain Python object standing in front of
  one C++ QPRand.

  C++ hands a QPRand around as a copy, so every C++ QPRand behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPRand that has a ritual and that Python can call so
  far, 4 names in all: 'init', 'setDeterministic', 'get', 'generator'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPRand that Python can read are attributes, 5 in all: 'm_generator',
  'm_size', 'm_index', 'm_deterministic', 'm_randomList'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPRand::~QPRand()': the destructor: Python removes its C++ QPRand
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPRand is created at the first use, not by 'QPRand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPRand back gives a copy the ritual made for Python,
    in a new cute QPRand.
  """

  #  The enums Qt writes inside QPRand, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class UserType(CuteNum):
    """
    The enum 'QPRand::UserType' of Qt, with the 41 names Qt gives in it.
    """

    Default = Kee[int](0)
    WanderXPS = Kee[int](1)
    WanderYPS = Kee[int](2)
    WanderZPS = Kee[int](3)
    WanderXPV = Kee[int](4)
    WanderYPV = Kee[int](5)
    WanderZPV = Kee[int](6)
    WanderXAV = Kee[int](7)
    WanderYAV = Kee[int](8)
    WanderZAV = Kee[int](9)
    AttractorDurationV = Kee[int](10)
    AttractorPosVX = Kee[int](11)
    AttractorPosVY = Kee[int](12)
    AttractorPosVZ = Kee[int](13)
    Shape1 = Kee[int](14)
    Shape2 = Kee[int](15)
    Shape3 = Kee[int](16)
    Shape4 = Kee[int](17)
    SpriteAnimationI = Kee[int](18)
    DeterministicSeparator = Kee[int](19)
    LifeSpanV = Kee[int](20)
    ScaleV = Kee[int](21)
    ScaleEV = Kee[int](22)
    RotXV = Kee[int](23)
    RotYV = Kee[int](24)
    RotZV = Kee[int](25)
    RotXVV = Kee[int](26)
    RotYVV = Kee[int](27)
    RotZVV = Kee[int](28)
    ColorRV = Kee[int](29)
    ColorGV = Kee[int](30)
    ColorBV = Kee[int](31)
    ColorAV = Kee[int](32)
    TDirPosXV = Kee[int](33)
    TDirPosYV = Kee[int](34)
    TDirPosZV = Kee[int](35)
    TDirMagV = Kee[int](36)
    VDirXV = Kee[int](37)
    VDirYV = Kee[int](38)
    VDirZV = Kee[int](39)
    SpriteAnimationV = Kee[int](40)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPRand'

  #  Qt's '~QPRand()'. Naming it makes this a value class: Python owns every
  #  C++ QPRand behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QPRandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPRand, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_generator = Field()
  m_size = Field()
  m_index = Field()
  m_deterministic = Field()
  m_randomList = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_generator.GET
  def _getM_generator(self) -> QRandomGenerator:
    """
    Reads Qt's data member 'QRandomGenerator QPRand::m_generator' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPRand. It keeps this object alive while it is held.
    """
    #  reads the data member QRandomGenerator QPRand::m_generator
    address = self.uglySide.call('ritual_get_6QPRand11m_generator')
    from ..QtCore import QRandomGenerator
    return QRandomGenerator._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'int QPRand::m_size'.
    """
    #  reads the data member int QPRand::m_size
    return self.uglySide.call('ritual_get_6QPRand6m_size')

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int QPRand::m_index'.
    """
    #  reads the data member int QPRand::m_index
    return self.uglySide.call('ritual_get_6QPRand7m_index')

  @m_deterministic.GET
  def _getM_deterministic(self) -> bool:
    """
    Reads Qt's data member 'bool QPRand::m_deterministic'.
    """
    #  reads the data member bool QPRand::m_deterministic
    return self.uglySide.call('ritual_get_6QPRand15m_deterministic')

  @m_randomList.GET
  def _getM_randomList(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float> QPRand::m_randomList' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPRand. It keeps this object alive while it is held.
    """
    #  reads the data member QList<float> QPRand::m_randomList
    address = self.uglySide.call('ritual_get_6QPRand12m_randomList')
    return QList['float']._cuteInside(address, self)

  def generator(self) -> QRandomGenerator:
    """
    Calls Qt's 'QRandomGenerator QPRand::generator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprand.html#generator

    Returns
    -------

    QRandomGenerator
      A new cute QRandomGenerator around the copy Qt gave back. Python owns
      it.
    """
    #  QRandomGenerator QPRand::generator() const
    address = self.uglySide.call('ritual_ZNK6QPRand9generatorEv')
    from ..QtCore import QRandomGenerator
    return QRandomGenerator._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_generator.SET
  def _setM_generator(self, value: QRandomGenerator) -> None:
    """
    Writes Qt's data member 'QRandomGenerator QPRand::m_generator'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRandomGenerator
    if not isinstance(value, QRandomGenerator):
      raise TypeException('m_generator', value, QRandomGenerator)
    #  writes the data member QRandomGenerator QPRand::m_generator
    self.uglySide.call(
        'ritual_set_6QPRand11m_generator', self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPRand::m_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member int QPRand::m_size
    self.uglySide.call('ritual_set_6QPRand6m_size', value)

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPRand::m_index'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int QPRand::m_index
    self.uglySide.call('ritual_set_6QPRand7m_index', value)

  @m_deterministic.SET
  def _setM_deterministic(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPRand::m_deterministic'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_deterministic', value, bool)
    #  writes the data member bool QPRand::m_deterministic
    self.uglySide.call('ritual_set_6QPRand15m_deterministic', value)

  @m_randomList.SET
  def _setM_randomList(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float> QPRand::m_randomList'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_randomList', value, QList['float'])
    #  writes the data member QList<float> QPRand::m_randomList
    self.uglySide.call(
        'ritual_set_6QPRand12m_randomList', self._valueOf(value),
    )

  @overload(bool)
  def setDeterministic(self, deterministic: bool) -> None:
    """
    Calls Qt's 'void QPRand::setDeterministic(bool deterministic)'.

    Qt's own words: https://doc.qt.io/qt-6/qprand.html#setDeterministic

    Parameters
    ----------

    deterministic : bool
      Passed on as it is.
    """
    #  void QPRand::setDeterministic(bool deterministic)
    self.uglySide.call('ritual_ZN6QPRand16setDeterministicEb', deterministic)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPRand:
    """
    Gives a new QPRand made by Qt's copy constructor: a C++ QPRand of its
    own, which Python owns, holding what this one holds.
    """
    return QPRand(self)

  def __deepcopy__(self, memo: dict) -> QPRand:
    """As '__copy__': C++ copies a QPRand whole."""
    return QPRand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPRand::QPRand()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qprand.html#QPRand
    """
    #  QPRand::QPRand()
    self._noteCreation(QPRand, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN6QPRandC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPRand) -> None:
    """
    Notes what was given, for Qt's 'QPRand::QPRand(const QPRand &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qprand.html#QPRand

    Parameters
    ----------

    other : QPRand
      Passed on as a value: Qt reads the C++ QPRand, which stays Python's
      own.
    """
    #  QPRand::QPRand(const QPRand &other)
    self._noteCreation(QPRand, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN6QPRandC1ERKS_',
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

  @overload(int)
  @overload(int, int)
  def init(self, seed: int, size: int = 65536) -> None:
    """
    Calls Qt's 'void QPRand::init(quint32 seed, int size)'.

    Qt's own words: https://doc.qt.io/qt-6/qprand.html#init

    Parameters
    ----------

    seed : int
      Passed on as it is.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then 65536.
    """
    #  void QPRand::init(quint32 seed, int size)
    self.uglySide.call('ritual_ZN6QPRand4initEji', seed, size)

  @overload(int)
  @overload(int, UserType)
  def get(
      self,
      particleIndex: int,
      user: UserType = UserType.Default,
  ) -> float:
    """
    Calls Qt's 'float QPRand::get(int particleIndex, UserType user)'.

    Qt's own words: https://doc.qt.io/qt-6/qprand.html#get

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    user : UserType
      Passed on as its number. May be left out, as in Qt: it is then
      UserType.Default.
    """
    #  float QPRand::get(int particleIndex, UserType user)
    return self.uglySide.call(
        'ritual_ZN6QPRand3getEiNS_8UserTypeE', particleIndex, user.value,
    )

  @overload()
  def get(self) -> float:
    """
    Calls Qt's 'float QPRand::get()'.

    Qt's own words: https://doc.qt.io/qt-6/qprand.html#get
    """
    #  float QPRand::get()
    return self.uglySide.call('ritual_ZN6QPRand3getEv')
