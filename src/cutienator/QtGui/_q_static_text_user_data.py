"""
QStaticTextUserData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qstatictext_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QStaticTextUserData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QStaticTextUserData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStaticTextUserData: a plain Python object standing
  in front of one C++ QStaticTextUserData.

  C++ hands a QStaticTextUserData around as a copy, so every C++
  QStaticTextUserData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStaticTextUserData yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QStaticTextUserData that
  Python can read are attributes, 2 in all: 'ref', 'type'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStaticTextUserData::~QStaticTextUserData()': the destructor:
    Python removes its C++ QStaticTextUserData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStaticTextUserData is created at the first use, not by
    'QStaticTextUserData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStaticTextUserData back gives a copy the ritual made
    for Python, in a new cute QStaticTextUserData.
  """

  #  The enums Qt writes inside QStaticTextUserData, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QStaticTextUserData::Type' of Qt, with the 2 names Qt gives in
    it.
    """

    NoUserData = Kee[int](0)
    OpenGLUserData = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStaticTextUserData'

  #  What C++ makes a QStaticTextUserData of, unasked, where a
  #  QStaticTextUserData is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStaticTextUserData is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QStaticTextUserData.Type',)

  #  Qt's '~QStaticTextUserData()'. Naming it makes this a value class:
  #  Python owns every C++ QStaticTextUserData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QStaticTextUserDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStaticTextUserData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QStaticTextUserData::ref' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStaticTextUserData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAtomicInt QStaticTextUserData::ref
    address = self.uglySide.call('ritual_get_19QStaticTextUserData3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QStaticTextUserData::Type
    QStaticTextUserData::type'.
    """
    #  reads the data member Type QStaticTextUserData::type
    return QStaticTextUserData.Type(self.uglySide.call(
        'ritual_get_19QStaticTextUserData4type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QStaticTextUserData::ref'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QStaticTextUserData::ref
    self.uglySide.call(
        'ritual_set_19QStaticTextUserData3ref', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QStaticTextUserData::Type
    QStaticTextUserData::type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QStaticTextUserData.Type):
      raise TypeException('type', value, QStaticTextUserData.Type)
    #  writes the data member Type QStaticTextUserData::type
    self.uglySide.call('ritual_set_19QStaticTextUserData4type', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStaticTextUserData:
    """
    Gives a new QStaticTextUserData made by Qt's copy constructor: a C++
    QStaticTextUserData of its own, which Python owns, holding what this one
    holds.
    """
    return QStaticTextUserData(self)

  def __deepcopy__(self, memo: dict) -> QStaticTextUserData:
    """As '__copy__': C++ copies a QStaticTextUserData whole."""
    return QStaticTextUserData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type)
  def __init__(self, t: Type) -> None:
    """
    Notes what was given, for Qt's
    'QStaticTextUserData::QStaticTextUserData(Type t)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatictextuserdata.html#QStaticTextUserData

    Parameters
    ----------

    t : Type
      Passed on as its number.
    """
    #  QStaticTextUserData::QStaticTextUserData(Type t)
    self._noteCreation(QStaticTextUserData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QStaticTextUserDataC1ENS_4TypeE', t.value,
    ))

  @overload(THIS)
  def __init__(self, other: QStaticTextUserData) -> None:
    """
    Notes what was given, for Qt's
    'QStaticTextUserData::QStaticTextUserData(const QStaticTextUserData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatictextuserdata.html#QStaticTextUserData

    Parameters
    ----------

    other : QStaticTextUserData
      Passed on as a value: Qt reads the C++ QStaticTextUserData, which stays
      Python's own.
    """
    #  QStaticTextUserData::QStaticTextUserData(const QStaticTextUserData
    #      &other)
    self._noteCreation(QStaticTextUserData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QStaticTextUserDataC1ERKS_',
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
