"""
QGradientData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QGradientData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QGradient

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGradientData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGradientData: a plain Python object standing in
  front of one C++ QGradientData.

  C++ hands a QGradientData around as a copy, so every C++ QGradientData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGradientData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QGradientData that Python
  can read are attributes, 4 in all: 'spread', 'colorTable64',
  'colorTable32', 'alphaColor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGradientData::~QGradientData()': the destructor: Python removes
    its C++ QGradientData by it, and has no other use for it.
  - Qt's 'writes the data member const QRgb * QGradientData::colorTable32': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QGradientData is created at the first use, not by
    'QGradientData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGradientData back gives a copy the ritual made for
    Python, in a new cute QGradientData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGradientData'

  #  Qt's '~QGradientData()'. Naming it makes this a value class: Python owns
  #  every C++ QGradientData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QGradientDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGradientData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  spread = Field()
  colorTable64 = Field()
  colorTable32 = Field()
  alphaColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spread.GET
  def _getSpread(self) -> QGradient.Spread:
    """
    Reads Qt's data member 'QGradient::Spread QGradientData::spread'.
    """
    #  reads the data member QGradient::Spread QGradientData::spread
    return QGradient.Spread(self.uglySide.call(
        'ritual_get_13QGradientData6spread',
    ))

  @colorTable64.GET
  def _getColorTable64(self) -> Optional[QRgba64]:
    """
    Reads Qt's data member 'const QRgba64 * QGradientData::colorTable64'.
    """
    #  reads the data member const QRgba64 * QGradientData::colorTable64
    address = self.uglySide.call('ritual_get_13QGradientData12colorTable64')
    from . import QRgba64
    return QRgba64._cuteAt(address)

  @colorTable32.GET
  def _getColorTable32(self) -> Optional[int]:
    """
    Reads Qt's data member 'const QRgb * QGradientData::colorTable32'.
    """
    #  reads the data member const QRgb * QGradientData::colorTable32
    return self.uglySide.call('ritual_get_13QGradientData12colorTable32')

  @alphaColor.GET
  def _getAlphaColor(self) -> int:
    """
    Reads Qt's data member 'uint QGradientData::alphaColor'.
    """
    #  reads the data member uint QGradientData::alphaColor
    return self.uglySide.call('ritual_get_13QGradientData10alphaColor')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spread.SET
  def _setSpread(self, value: QGradient.Spread) -> None:
    """
    Writes Qt's data member 'QGradient::Spread QGradientData::spread'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGradient.Spread):
      raise TypeException('spread', value, QGradient.Spread)
    #  writes the data member QGradient::Spread QGradientData::spread
    self.uglySide.call('ritual_set_13QGradientData6spread', value.value)

  @colorTable64.SET
  def _setColorTable64(self, value: QRgba64) -> None:
    """
    Writes Qt's data member 'const QRgba64 * QGradientData::colorTable64'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRgba64
    if not isinstance(value, (QRgba64, NoneType)):
      raise TypeException('colorTable64', value, QRgba64, NoneType)
    #  writes the data member const QRgba64 * QGradientData::colorTable64
    self.uglySide.call(
        'ritual_set_13QGradientData12colorTable64', self._addressOf(value),
    )

  @alphaColor.SET
  def _setAlphaColor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGradientData::alphaColor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alphaColor', value, int)
    #  writes the data member uint QGradientData::alphaColor
    self.uglySide.call('ritual_set_13QGradientData10alphaColor', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGradientData:
    """
    Gives a new QGradientData made by Qt's copy constructor: a C++
    QGradientData of its own, which Python owns, holding what this one holds.
    """
    return QGradientData(self)

  def __deepcopy__(self, memo: dict) -> QGradientData:
    """As '__copy__': C++ copies a QGradientData whole."""
    return QGradientData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGradientData::QGradientData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgradientdata.html#QGradientData
    """
    #  QGradientData::QGradientData()
    self._noteCreation(QGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QGradientDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGradientData) -> None:
    """
    Notes what was given, for Qt's 'QGradientData::QGradientData(const
    QGradientData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgradientdata.html#QGradientData

    Parameters
    ----------

    other : QGradientData
      Passed on as a value: Qt reads the C++ QGradientData, which stays
      Python's own.
    """
    #  QGradientData::QGradientData(const QGradientData &other)
    self._noteCreation(QGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QGradientDataC1ERKS_', self._valueOf(other),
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
