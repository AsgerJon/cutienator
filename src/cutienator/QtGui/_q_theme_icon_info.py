"""
QThemeIconInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QThemeIconInfo to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QThemeIconInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QThemeIconInfo: a plain Python object standing in
  front of one C++ QThemeIconInfo.

  C++ hands a QThemeIconInfo around as a copy, so every C++ QThemeIconInfo
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QThemeIconInfo yet. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QThemeIconInfo that Python can read are attributes, 1 in
  all: 'iconName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QThemeIconInfo::~QThemeIconInfo()': the destructor: Python removes
    its C++ QThemeIconInfo by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 3 functions Qt declares: 2 the compiler refuses code it writes
  itself for the class, where the file stands, and names no line of the
  ritual.

  What to expect
  --------------

  - The C++ QThemeIconInfo is created at the first use, not by
    'QThemeIconInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QThemeIconInfo back gives a copy the ritual made for
    Python, in a new cute QThemeIconInfo.
  - Each name of Qt's QThemeIconInfo that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QThemeIconInfo'

  #  Qt's '~QThemeIconInfo()'. Naming it makes this a value class: Python
  #  owns every C++ QThemeIconInfo behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QThemeIconInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QThemeIconInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  iconName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iconName.GET
  def _getIconName(self) -> str:
    """
    Reads Qt's data member 'QString QThemeIconInfo::iconName'.
    """
    #  reads the data member QString QThemeIconInfo::iconName
    return self.uglySide.call('ritual_get_14QThemeIconInfo8iconName')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iconName.SET
  def _setIconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QThemeIconInfo::iconName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('iconName', value, str)
    #  writes the data member QString QThemeIconInfo::iconName
    self.uglySide.call('ritual_set_14QThemeIconInfo8iconName', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QThemeIconInfo::QThemeIconInfo(const QThemeIconInfo &other)': the
      compiler refuses code it writes itself for the class, where the file
      stands, and names no line of the ritual: call to deleted constructor of
      'std::unique_ptr<QIconLoaderEngineEntry>'.
    - Qt's 'QThemeIconInfo::QThemeIconInfo()': the compiler refuses code it
      writes itself for the class, where the file stands, and names no line
      of the ritual: call to deleted constructor of
      'std::unique_ptr<QIconLoaderEngineEntry>'.
    """
    raise NotImplementedError(
        "'QThemeIconInfo.__init__' has no cute function yet. Qt's "
        "'QThemeIconInfo::QThemeIconInfo(const QThemeIconInfo &other)': the "
        "compiler refuses code it writes itself for the class, where the "
        "file stands, and names no line of the ritual: call to deleted "
        "constructor of 'std::unique_ptr<QIconLoaderEngineEntry>'. Qt's "
        "'QThemeIconInfo::QThemeIconInfo()': the compiler refuses code it "
        "writes itself for the class, where the file stands, and names no "
        "line of the ritual: call to deleted constructor of "
        "'std::unique_ptr<QIconLoaderEngineEntry>'.")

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
