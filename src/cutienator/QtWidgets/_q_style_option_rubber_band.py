"""
QStyleOptionRubberBand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QRubberBand, QStyleOption


class QStyleOptionRubberBand(QStyleOption):
  """
  The cute side of Qt's QStyleOptionRubberBand: a plain Python object
  standing in front of one C++ QStyleOptionRubberBand.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionRubberBand is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionRubberBand around as a copy, so every C++
  QStyleOptionRubberBand behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionRubberBand yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionRubberBand
  that Python can read are attributes, 2 in all: 'shape', 'opaque'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionRubberBand &QStyleOptionRubberBand::operator=(const
    QStyleOptionRubberBand &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionRubberBand::~QStyleOptionRubberBand()': the destructor:
    Python removes its C++ QStyleOptionRubberBand by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionRubberBand is created by
    'QStyleOptionRubberBand(...)' at once where it is handed a cute object, a
    list, a map or memory, which Qt reads as it is then, as C++ does; else at
    the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionRubberBand back gives a copy the ritual
    made for Python, in a new cute QStyleOptionRubberBand.
  """

  #  The enums Qt writes inside QStyleOptionRubberBand, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionRubberBand::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](13)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionRubberBand::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionRubberBand'

  #  What C++ makes a QStyleOptionRubberBand of, unasked, where a
  #  QStyleOptionRubberBand is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionRubberBand is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionRubberBand()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionRubberBand behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QStyleOptionRubberBandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionRubberBand, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  shape = Field()
  opaque = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shape.GET
  def _getShape(self) -> QRubberBand.Shape:
    """
    Reads Qt's data member 'QRubberBand::Shape
    QStyleOptionRubberBand::shape'.
    """
    #  reads the data member QRubberBand::Shape QStyleOptionRubberBand::shape
    return QRubberBand.Shape(self.uglySide.call(
        'ritual_get_22QStyleOptionRubberBand5shape',
    ))

  @opaque.GET
  def _getOpaque(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionRubberBand::opaque'.
    """
    #  reads the data member bool QStyleOptionRubberBand::opaque
    return self.uglySide.call('ritual_get_22QStyleOptionRubberBand6opaque')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shape.SET
  def _setShape(self, value: QRubberBand.Shape) -> None:
    """
    Writes Qt's data member 'QRubberBand::Shape
    QStyleOptionRubberBand::shape'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRubberBand.Shape):
      raise TypeException('shape', value, QRubberBand.Shape)
    #  writes the data member QRubberBand::Shape
    #      QStyleOptionRubberBand::shape
    self.uglySide.call(
        'ritual_set_22QStyleOptionRubberBand5shape', value.value,
    )

  @opaque.SET
  def _setOpaque(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionRubberBand::opaque'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('opaque', value, bool)
    #  writes the data member bool QStyleOptionRubberBand::opaque
    self.uglySide.call('ritual_set_22QStyleOptionRubberBand6opaque', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionRubberBand:
    """
    Gives a new QStyleOptionRubberBand made by Qt's copy constructor: a C++
    QStyleOptionRubberBand of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionRubberBand(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionRubberBand:
    """As '__copy__': C++ copies a QStyleOptionRubberBand whole."""
    return QStyleOptionRubberBand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionRubberBand::QStyleOptionRubberBand()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionrubberband.html#QStyleOptionRubberBand
    """
    #  QStyleOptionRubberBand::QStyleOptionRubberBand()
    self._noteCreation(QStyleOptionRubberBand, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionRubberBandC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionRubberBand) -> None:
    """
    Calls Qt's 'QStyleOptionRubberBand::QStyleOptionRubberBand(const
    QStyleOptionRubberBand &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionrubberband.html#QStyleOptionRubberBand

    Parameters
    ----------

    other : QStyleOptionRubberBand
      Passed on as a value: Qt reads the C++ QStyleOptionRubberBand, which
      stays Python's own.
    """
    #  QStyleOptionRubberBand::QStyleOptionRubberBand(const
    #      QStyleOptionRubberBand &other)
    self._noteCreation(QStyleOptionRubberBand, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionRubberBandC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionRubberBand::QStyleOptionRubberBand(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionrubberband.html#QStyleOptionRubberBand

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionRubberBand::QStyleOptionRubberBand(int version)
    self._noteCreation(QStyleOptionRubberBand, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionRubberBandC1Ei', version,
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
