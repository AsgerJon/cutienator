"""
QPlatformScreenPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformscreen_p.h, Qt 6.12.0. Changes made here
#  are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPlatformScreenPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformScreenPrivate: a plain Python object
  standing in front of one C++ QPlatformScreenPrivate.

  C++ hands a QPlatformScreenPrivate around as a copy, so every C++
  QPlatformScreenPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPlatformScreenPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QPlatformScreenPrivate
  that Python can read are attributes, 1 in all: 'screen'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformScreenPrivate::~QPlatformScreenPrivate()': the destructor:
    Python removes its C++ QPlatformScreenPrivate by it, and has no other use
    for it.
  - Qt's 'writes the data member QPointer<QScreen>
    QPlatformScreenPrivate::screen': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QPlatformScreenPrivate is created at the first use, not by
    'QPlatformScreenPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlatformScreenPrivate back gives a copy the ritual
    made for Python, in a new cute QPlatformScreenPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformScreenPrivate'

  #  Qt's '~QPlatformScreenPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPlatformScreenPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QPlatformScreenPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformScreenPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  screen = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @screen.GET
  def _getScreen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QPointer<QScreen>
    QPlatformScreenPrivate::screen'.
    """
    #  reads the data member QPointer<QScreen> QPlatformScreenPrivate::screen
    address = self.uglySide.call(
        'ritual_get_22QPlatformScreenPrivate6screen',
    )
    from . import QScreen
    return QScreen._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlatformScreenPrivate:
    """
    Gives a new QPlatformScreenPrivate made by Qt's copy constructor: a C++
    QPlatformScreenPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QPlatformScreenPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlatformScreenPrivate:
    """As '__copy__': C++ copies a QPlatformScreenPrivate whole."""
    return QPlatformScreenPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformScreenPrivate::QPlatformScreenPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformscreenprivate.html#QPlatformScreenPrivate
    """
    #  QPlatformScreenPrivate::QPlatformScreenPrivate()
    self._noteCreation(QPlatformScreenPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QPlatformScreenPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlatformScreenPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformScreenPrivate::QPlatformScreenPrivate(const
    QPlatformScreenPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformscreenprivate.html#QPlatformScreenPrivate

    Parameters
    ----------

    other : QPlatformScreenPrivate
      Passed on as a value: Qt reads the C++ QPlatformScreenPrivate, which
      stays Python's own.
    """
    #  QPlatformScreenPrivate::QPlatformScreenPrivate(const
    #      QPlatformScreenPrivate &other)
    self._noteCreation(QPlatformScreenPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QPlatformScreenPrivateC1ERKS_',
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
