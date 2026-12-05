"""
QPlatformThemePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformtheme_p.h, Qt 6.12.0. Changes made here
#  are lost.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformThemePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformThemePrivate: a plain Python object standing
  in front of one C++ QPlatformThemePrivate.

  C++ hands a QPlatformThemePrivate around as a copy, so every C++
  QPlatformThemePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlatformThemePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'initializeSystemPalette',
  'currentKeyPlatforms'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QPlatformThemePrivate that Python can
  read are attributes, 2 in all: 'systemPalette', 'name'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformThemePrivate::~QPlatformThemePrivate()': the destructor:
    Python removes its C++ QPlatformThemePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPlatformThemePrivate is created at the first use, not by
    'QPlatformThemePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlatformThemePrivate back gives a copy the ritual
    made for Python, in a new cute QPlatformThemePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def currentKeyPlatforms() -> int:
    """
    Calls Qt's 'unsigned int QPlatformThemePrivate::currentKeyPlatforms()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformthemeprivate.html#currentKeyPlatforms
    """
    #  unsigned int QPlatformThemePrivate::currentKeyPlatforms()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN21QPlatformThemePrivate19currentKeyPlatformsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformThemePrivate'

  #  Qt's '~QPlatformThemePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPlatformThemePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPlatformThemePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformThemePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  systemPalette = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @systemPalette.GET
  def _getSystemPalette(self) -> Optional[QPalette]:
    """
    Reads Qt's data member 'QPalette * QPlatformThemePrivate::systemPalette'.
    """
    #  reads the data member QPalette * QPlatformThemePrivate::systemPalette
    address = self.uglySide.call(
        'ritual_get_21QPlatformThemePrivate13systemPalette',
    )
    from . import QPalette
    return QPalette._cuteAt(address)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QPlatformThemePrivate::name'.
    """
    #  reads the data member QString QPlatformThemePrivate::name
    return self.uglySide.call('ritual_get_21QPlatformThemePrivate4name')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @systemPalette.SET
  def _setSystemPalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette *
    QPlatformThemePrivate::systemPalette'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPalette
    if not isinstance(value, (QPalette, NoneType)):
      raise TypeException('systemPalette', value, QPalette, NoneType)
    #  writes the data member QPalette * QPlatformThemePrivate::systemPalette
    self.uglySide.call(
        'ritual_set_21QPlatformThemePrivate13systemPalette',
        self._addressOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlatformThemePrivate::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QPlatformThemePrivate::name
    self.uglySide.call('ritual_set_21QPlatformThemePrivate4name', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlatformThemePrivate:
    """
    Gives a new QPlatformThemePrivate made by Qt's copy constructor: a C++
    QPlatformThemePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QPlatformThemePrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlatformThemePrivate:
    """As '__copy__': C++ copies a QPlatformThemePrivate whole."""
    return QPlatformThemePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformThemePrivate::QPlatformThemePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformthemeprivate.html#QPlatformThemePrivate
    """
    #  QPlatformThemePrivate::QPlatformThemePrivate()
    self._noteCreation(QPlatformThemePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QPlatformThemePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlatformThemePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformThemePrivate::QPlatformThemePrivate(const QPlatformThemePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformthemeprivate.html#QPlatformThemePrivate

    Parameters
    ----------

    other : QPlatformThemePrivate
      Passed on as a value: Qt reads the C++ QPlatformThemePrivate, which
      stays Python's own.
    """
    #  QPlatformThemePrivate::QPlatformThemePrivate(const
    #      QPlatformThemePrivate &other)
    self._noteCreation(QPlatformThemePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QPlatformThemePrivateC1ERKS_',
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

  def initializeSystemPalette(self) -> None:
    """
    Calls Qt's 'void QPlatformThemePrivate::initializeSystemPalette()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformthemeprivate.html#initializeSystemPalette
    """
    #  void QPlatformThemePrivate::initializeSystemPalette()
    self.uglySide.call(
        'ritual_ZN21QPlatformThemePrivate23initializeSystemPaletteEv',
    )
