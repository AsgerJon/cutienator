"""
QFontDef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfont_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QFontDef to be private: it declares the class in a header it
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
from ..QtCore import QStringList


class QFontDef(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontDef: a plain Python object standing in front of
  one C++ QFontDef.

  C++ hands a QFontDef around as a copy, so every C++ QFontDef behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFontDef that has a ritual and that Python can call
  so far, 4 names in all: 'family', 'exactMatch', '__eq__', '__lt__'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QFontDef that Python can read are attributes, 15 in all: 'families',
  'styleName', 'fallBackFamilies', 'pointSize', 'pixelSize', 'styleStrategy',
  'stretch', 'style', 'hintingPreference', 'styleHint', 'weight',
  'fixedPitch', 'ignorePitch', 'fixedPitchComputed', 'reserved'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontDef::~QFontDef()': the destructor: Python removes its C++
    QFontDef by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QFontDef is created at the first use, not by 'QFontDef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFontDef back gives a copy the ritual made for
    Python, in a new cute QFontDef.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontDef'

  #  Qt's '~QFontDef()'. Naming it makes this a value class: Python owns
  #  every C++ QFontDef behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QFontDefD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontDef, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  families = Field()
  styleName = Field()
  fallBackFamilies = Field()
  pointSize = Field()
  pixelSize = Field()
  styleStrategy = Field()
  stretch = Field()
  style = Field()
  hintingPreference = Field()
  styleHint = Field()
  weight = Field()
  fixedPitch = Field()
  ignorePitch = Field()
  fixedPitchComputed = Field()
  reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @families.GET
  def _getFamilies(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QFontDef::families' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontDef. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QFontDef::families
    address = self.uglySide.call('ritual_get_8QFontDef8families')
    return QStringList._cuteInside(address, self)

  @styleName.GET
  def _getStyleName(self) -> str:
    """
    Reads Qt's data member 'QString QFontDef::styleName'.
    """
    #  reads the data member QString QFontDef::styleName
    return self.uglySide.call('ritual_get_8QFontDef9styleName')

  @fallBackFamilies.GET
  def _getFallBackFamilies(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QFontDef::fallBackFamilies' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFontDef. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QFontDef::fallBackFamilies
    address = self.uglySide.call('ritual_get_8QFontDef16fallBackFamilies')
    return QStringList._cuteInside(address, self)

  @pointSize.GET
  def _getPointSize(self) -> float:
    """
    Reads Qt's data member 'qreal QFontDef::pointSize'.
    """
    #  reads the data member qreal QFontDef::pointSize
    return self.uglySide.call('ritual_get_8QFontDef9pointSize')

  @pixelSize.GET
  def _getPixelSize(self) -> float:
    """
    Reads Qt's data member 'qreal QFontDef::pixelSize'.
    """
    #  reads the data member qreal QFontDef::pixelSize
    return self.uglySide.call('ritual_get_8QFontDef9pixelSize')

  @styleStrategy.GET
  def _getStyleStrategy(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::styleStrategy'.
    """
    #  reads the data member uint QFontDef::styleStrategy
    return self.uglySide.call('ritual_get_8QFontDef13styleStrategy')

  @stretch.GET
  def _getStretch(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::stretch'.
    """
    #  reads the data member uint QFontDef::stretch
    return self.uglySide.call('ritual_get_8QFontDef7stretch')

  @style.GET
  def _getStyle(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::style'.
    """
    #  reads the data member uint QFontDef::style
    return self.uglySide.call('ritual_get_8QFontDef5style')

  @hintingPreference.GET
  def _getHintingPreference(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::hintingPreference'.
    """
    #  reads the data member uint QFontDef::hintingPreference
    return self.uglySide.call('ritual_get_8QFontDef17hintingPreference')

  @styleHint.GET
  def _getStyleHint(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::styleHint'.
    """
    #  reads the data member uint QFontDef::styleHint
    return self.uglySide.call('ritual_get_8QFontDef9styleHint')

  @weight.GET
  def _getWeight(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::weight'.
    """
    #  reads the data member uint QFontDef::weight
    return self.uglySide.call('ritual_get_8QFontDef6weight')

  @fixedPitch.GET
  def _getFixedPitch(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::fixedPitch'.
    """
    #  reads the data member uint QFontDef::fixedPitch
    return self.uglySide.call('ritual_get_8QFontDef10fixedPitch')

  @ignorePitch.GET
  def _getIgnorePitch(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::ignorePitch'.
    """
    #  reads the data member uint QFontDef::ignorePitch
    return self.uglySide.call('ritual_get_8QFontDef11ignorePitch')

  @fixedPitchComputed.GET
  def _getFixedPitchComputed(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::fixedPitchComputed'.
    """
    #  reads the data member uint QFontDef::fixedPitchComputed
    return self.uglySide.call('ritual_get_8QFontDef18fixedPitchComputed')

  @reserved.GET
  def _getReserved(self) -> int:
    """
    Reads Qt's data member 'uint QFontDef::reserved'.
    """
    #  reads the data member uint QFontDef::reserved
    return self.uglySide.call('ritual_get_8QFontDef8reserved')

  def family(self) -> str:
    """
    Calls Qt's 'QString QFontDef::family() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdef.html#family

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontDef::family() const
    return self.uglySide.call('ritual_ZNK8QFontDef6familyEv')

  @overload(THIS)
  def exactMatch(self, other: QFontDef) -> bool:
    """
    Calls Qt's 'bool QFontDef::exactMatch(const QFontDef &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdef.html#exactMatch

    Parameters
    ----------

    other : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.
    """
    #  bool QFontDef::exactMatch(const QFontDef &other) const
    return self.uglySide.call(
        'ritual_ZNK8QFontDef10exactMatchERKS_', self._valueOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @families.SET
  def _setFamilies(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QFontDef::families'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('families', value, QStringList)
    #  writes the data member QStringList QFontDef::families
    self.uglySide.call('ritual_set_8QFontDef8families', self._valueOf(value))

  @styleName.SET
  def _setStyleName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFontDef::styleName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('styleName', value, str)
    #  writes the data member QString QFontDef::styleName
    self.uglySide.call('ritual_set_8QFontDef9styleName', value)

  @fallBackFamilies.SET
  def _setFallBackFamilies(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QFontDef::fallBackFamilies'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('fallBackFamilies', value, QStringList)
    #  writes the data member QStringList QFontDef::fallBackFamilies
    self.uglySide.call(
        'ritual_set_8QFontDef16fallBackFamilies', self._valueOf(value),
    )

  @pointSize.SET
  def _setPointSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QFontDef::pointSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pointSize', value, int, float)
    #  writes the data member qreal QFontDef::pointSize
    self.uglySide.call('ritual_set_8QFontDef9pointSize', value)

  @pixelSize.SET
  def _setPixelSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QFontDef::pixelSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pixelSize', value, int, float)
    #  writes the data member qreal QFontDef::pixelSize
    self.uglySide.call('ritual_set_8QFontDef9pixelSize', value)

  @styleStrategy.SET
  def _setStyleStrategy(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::styleStrategy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('styleStrategy', value, int)
    #  writes the data member uint QFontDef::styleStrategy
    self.uglySide.call('ritual_set_8QFontDef13styleStrategy', value)

  @stretch.SET
  def _setStretch(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::stretch'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stretch', value, int)
    #  writes the data member uint QFontDef::stretch
    self.uglySide.call('ritual_set_8QFontDef7stretch', value)

  @style.SET
  def _setStyle(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::style'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('style', value, int)
    #  writes the data member uint QFontDef::style
    self.uglySide.call('ritual_set_8QFontDef5style', value)

  @hintingPreference.SET
  def _setHintingPreference(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::hintingPreference'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hintingPreference', value, int)
    #  writes the data member uint QFontDef::hintingPreference
    self.uglySide.call('ritual_set_8QFontDef17hintingPreference', value)

  @styleHint.SET
  def _setStyleHint(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::styleHint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('styleHint', value, int)
    #  writes the data member uint QFontDef::styleHint
    self.uglySide.call('ritual_set_8QFontDef9styleHint', value)

  @weight.SET
  def _setWeight(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::weight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('weight', value, int)
    #  writes the data member uint QFontDef::weight
    self.uglySide.call('ritual_set_8QFontDef6weight', value)

  @fixedPitch.SET
  def _setFixedPitch(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::fixedPitch'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fixedPitch', value, int)
    #  writes the data member uint QFontDef::fixedPitch
    self.uglySide.call('ritual_set_8QFontDef10fixedPitch', value)

  @ignorePitch.SET
  def _setIgnorePitch(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::ignorePitch'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ignorePitch', value, int)
    #  writes the data member uint QFontDef::ignorePitch
    self.uglySide.call('ritual_set_8QFontDef11ignorePitch', value)

  @fixedPitchComputed.SET
  def _setFixedPitchComputed(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::fixedPitchComputed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fixedPitchComputed', value, int)
    #  writes the data member uint QFontDef::fixedPitchComputed
    self.uglySide.call('ritual_set_8QFontDef18fixedPitchComputed', value)

  @reserved.SET
  def _setReserved(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontDef::reserved'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reserved', value, int)
    #  writes the data member uint QFontDef::reserved
    self.uglySide.call('ritual_set_8QFontDef8reserved', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFontDef:
    """
    Gives a new QFontDef made by Qt's copy constructor: a C++ QFontDef of its
    own, which Python owns, holding what this one holds.
    """
    return QFontDef(self)

  def __deepcopy__(self, memo: dict) -> QFontDef:
    """As '__copy__': C++ copies a QFontDef whole."""
    return QFontDef(self)

  @overload(THIS)
  def __eq__(self, other: QFontDef) -> bool:
    """
    Calls Qt's 'bool QFontDef::operator==(const QFontDef &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdef.html#operator==

    Parameters
    ----------

    other : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.
    """
    #  bool QFontDef::operator==(const QFontDef &other) const
    return self.uglySide.call(
        'ritual_ZNK8QFontDefeqERKS_', self._valueOf(other),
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
  def __lt__(self, other: QFontDef) -> bool:
    """
    Calls Qt's 'bool QFontDef::operator<(const QFontDef &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdef.html#operator<

    Parameters
    ----------

    other : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.
    """
    #  bool QFontDef::operator<(const QFontDef &other) const
    return self.uglySide.call(
        'ritual_ZNK8QFontDefltERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QFontDef::QFontDef()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontdef.html#QFontDef
    """
    #  QFontDef::QFontDef()
    self._noteCreation(QFontDef, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QFontDefC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFontDef) -> None:
    """
    Notes what was given, for Qt's 'QFontDef::QFontDef(const QFontDef
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontdef.html#QFontDef

    Parameters
    ----------

    other : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.
    """
    #  QFontDef::QFontDef(const QFontDef &other)
    self._noteCreation(QFontDef, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QFontDefC1ERKS_', self._valueOf(other),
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
