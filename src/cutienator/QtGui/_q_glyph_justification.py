"""
QGlyphJustification binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QGlyphJustification to be private: it declares the class in a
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


class QGlyphJustification(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGlyphJustification: a plain Python object standing
  in front of one C++ QGlyphJustification.

  C++ hands a QGlyphJustification around as a copy, so every C++
  QGlyphJustification behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGlyphJustification yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QGlyphJustification that
  Python can read are attributes, 3 in all: 'type', 'nKashidas',
  'space_18d6'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGlyphJustification::~QGlyphJustification()': the destructor:
    Python removes its C++ QGlyphJustification by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGlyphJustification is created at the first use, not by
    'QGlyphJustification(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGlyphJustification back gives a copy the ritual made
    for Python, in a new cute QGlyphJustification.
  """

  #  The enums Qt writes inside QGlyphJustification, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class JustificationType(CuteNum):
    """
    The enum 'QGlyphJustification::JustificationType' of Qt, with the 3 names
    Qt gives in it.
    """

    JustifyNone = Kee[int](0)
    JustifySpace = Kee[int](1)
    JustifyKashida = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGlyphJustification'

  #  Qt's '~QGlyphJustification()'. Naming it makes this a value class:
  #  Python owns every C++ QGlyphJustification behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QGlyphJustificationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGlyphJustification, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  type = Field()
  nKashidas = Field()
  space_18d6 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'uint QGlyphJustification::type'.
    """
    #  reads the data member uint QGlyphJustification::type
    return self.uglySide.call('ritual_get_19QGlyphJustification4type')

  @nKashidas.GET
  def _getNKashidas(self) -> int:
    """
    Reads Qt's data member 'uint QGlyphJustification::nKashidas'.
    """
    #  reads the data member uint QGlyphJustification::nKashidas
    return self.uglySide.call('ritual_get_19QGlyphJustification9nKashidas')

  @space_18d6.GET
  def _getSpace_18d6(self) -> int:
    """
    Reads Qt's data member 'uint QGlyphJustification::space_18d6'.
    """
    #  reads the data member uint QGlyphJustification::space_18d6
    return self.uglySide.call('ritual_get_19QGlyphJustification10space_18d6')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGlyphJustification::type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member uint QGlyphJustification::type
    self.uglySide.call('ritual_set_19QGlyphJustification4type', value)

  @nKashidas.SET
  def _setNKashidas(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGlyphJustification::nKashidas'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nKashidas', value, int)
    #  writes the data member uint QGlyphJustification::nKashidas
    self.uglySide.call('ritual_set_19QGlyphJustification9nKashidas', value)

  @space_18d6.SET
  def _setSpace_18d6(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGlyphJustification::space_18d6'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('space_18d6', value, int)
    #  writes the data member uint QGlyphJustification::space_18d6
    self.uglySide.call('ritual_set_19QGlyphJustification10space_18d6', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGlyphJustification:
    """
    Gives a new QGlyphJustification made by Qt's copy constructor: a C++
    QGlyphJustification of its own, which Python owns, holding what this one
    holds.
    """
    return QGlyphJustification(self)

  def __deepcopy__(self, memo: dict) -> QGlyphJustification:
    """As '__copy__': C++ copies a QGlyphJustification whole."""
    return QGlyphJustification(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGlyphJustification::QGlyphJustification()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qglyphjustification.html#QGlyphJustification
    """
    #  QGlyphJustification::QGlyphJustification()
    self._noteCreation(QGlyphJustification, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QGlyphJustificationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGlyphJustification) -> None:
    """
    Notes what was given, for Qt's
    'QGlyphJustification::QGlyphJustification(const QGlyphJustification
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qglyphjustification.html#QGlyphJustification

    Parameters
    ----------

    other : QGlyphJustification
      Passed on as a value: Qt reads the C++ QGlyphJustification, which stays
      Python's own.
    """
    #  QGlyphJustification::QGlyphJustification(const QGlyphJustification
    #      &other)
    self._noteCreation(QGlyphJustification, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QGlyphJustificationC1ERKS_',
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
