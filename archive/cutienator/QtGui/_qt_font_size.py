"""
QtFontSize binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtFontSize to be private: it declares the class in a header it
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QtFontSize(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtFontSize: a plain Python object standing in front
  of one C++ QtFontSize.

  C++ hands a QtFontSize around as a copy, so every C++ QtFontSize behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtFontSize yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QtFontSize that Python can read
  are attributes, 2 in all: 'handle', 'pixelSize'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtFontSize::~QtFontSize()': the destructor: Python removes its C++
    QtFontSize by it, and has no other use for it.
  - Qt's 'writes the data member void * QtFontSize::handle': a data member of
    a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtFontSize is created at the first use, not by 'QtFontSize(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtFontSize back gives a copy the ritual made for
    Python, in a new cute QtFontSize.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtFontSize'

  #  Qt's '~QtFontSize()'. Naming it makes this a value class: Python owns
  #  every C++ QtFontSize behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtFontSizeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtFontSize, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  handle = Field()
  pixelSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @handle.GET
  def _getHandle(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QtFontSize::handle'.
    """
    #  reads the data member void * QtFontSize::handle
    return self.uglySide.call('ritual_get_10QtFontSize6handle')

  @pixelSize.GET
  def _getPixelSize(self) -> int:
    """
    Reads Qt's data member 'unsigned short QtFontSize::pixelSize'.
    """
    #  reads the data member unsigned short QtFontSize::pixelSize
    return self.uglySide.call('ritual_get_10QtFontSize9pixelSize')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixelSize.SET
  def _setPixelSize(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short QtFontSize::pixelSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pixelSize', value, int)
    #  writes the data member unsigned short QtFontSize::pixelSize
    self.uglySide.call('ritual_set_10QtFontSize9pixelSize', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtFontSize:
    """
    Gives a new QtFontSize made by Qt's copy constructor: a C++ QtFontSize of
    its own, which Python owns, holding what this one holds.
    """
    return QtFontSize(self)

  def __deepcopy__(self, memo: dict) -> QtFontSize:
    """As '__copy__': C++ copies a QtFontSize whole."""
    return QtFontSize(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtFontSize::QtFontSize()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontsize.html#QtFontSize
    """
    #  QtFontSize::QtFontSize()
    self._noteCreation(QtFontSize, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QtFontSizeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QtFontSize) -> None:
    """
    Notes what was given, for Qt's 'QtFontSize::QtFontSize(const QtFontSize
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontsize.html#QtFontSize

    Parameters
    ----------

    other : QtFontSize
      Passed on as a value: Qt reads the C++ QtFontSize, which stays Python's
      own.
    """
    #  QtFontSize::QtFontSize(const QtFontSize &other)
    self._noteCreation(QtFontSize, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QtFontSizeC1ERKS_', self._valueOf(other),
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
