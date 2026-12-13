"""
QPropertyBindingSourceLocation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPropertyBindingSourceLocation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPropertyBindingSourceLocation: a plain Python object
  standing in front of one C++ QPropertyBindingSourceLocation.

  C++ hands a QPropertyBindingSourceLocation around as a copy, so every C++
  QPropertyBindingSourceLocation behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QPropertyBindingSourceLocation yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPropertyBindingSourceLocation that Python can read are attributes, 4 in
  all: 'fileName', 'functionName', 'line', 'column'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
    std::experimental::source_location &cppLocation)': names
    'std::experimental::source_location', which has no cute class yet.
  - Qt's 'QPropertyBindingSourceLocation::~QPropertyBindingSourceLocation()':
    the destructor: Python removes its C++ QPropertyBindingSourceLocation by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPropertyBindingSourceLocation is created by
    'QPropertyBindingSourceLocation(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPropertyBindingSourceLocation back gives a copy the
    ritual made for Python, in a new cute QPropertyBindingSourceLocation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyBindingSourceLocation'

  #  Qt's '~QPropertyBindingSourceLocation()'. Naming it makes this a value
  #  class: Python owns every C++ QPropertyBindingSourceLocation behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QPropertyBindingSourceLocationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyBindingSourceLocation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fileName = Field()
  functionName = Field()
  line = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QPropertyBindingSourceLocation::fileName'.
    """
    #  reads the data member const char *
    #      QPropertyBindingSourceLocation::fileName
    chars = self.uglySide.call(
        'ritual_get_30QPropertyBindingSourceLocation8fileName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @functionName.GET
  def _getFunctionName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QPropertyBindingSourceLocation::functionName'.
    """
    #  reads the data member const char *
    #      QPropertyBindingSourceLocation::functionName
    chars = self.uglySide.call(
        'ritual_get_30QPropertyBindingSourceLocation12functionName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'quint32 QPropertyBindingSourceLocation::line'.
    """
    #  reads the data member quint32 QPropertyBindingSourceLocation::line
    return self.uglySide.call(
        'ritual_get_30QPropertyBindingSourceLocation4line',
    )

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'quint32 QPropertyBindingSourceLocation::column'.
    """
    #  reads the data member quint32 QPropertyBindingSourceLocation::column
    return self.uglySide.call(
        'ritual_get_30QPropertyBindingSourceLocation6column',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QPropertyBindingSourceLocation::fileName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member const char *
    #      QPropertyBindingSourceLocation::fileName
    self.uglySide.call(
        'ritual_set_30QPropertyBindingSourceLocation8fileName',
        self._bytesOf(value),
    )

  @functionName.SET
  def _setFunctionName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QPropertyBindingSourceLocation::functionName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('functionName', value, str)
    #  writes the data member const char *
    #      QPropertyBindingSourceLocation::functionName
    self.uglySide.call(
        'ritual_set_30QPropertyBindingSourceLocation12functionName',
        self._bytesOf(value),
    )

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QPropertyBindingSourceLocation::line'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member quint32 QPropertyBindingSourceLocation::line
    self.uglySide.call(
        'ritual_set_30QPropertyBindingSourceLocation4line', value,
    )

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QPropertyBindingSourceLocation::column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member quint32 QPropertyBindingSourceLocation::column
    self.uglySide.call(
        'ritual_set_30QPropertyBindingSourceLocation6column', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPropertyBindingSourceLocation:
    """
    Gives a new QPropertyBindingSourceLocation made by Qt's copy constructor:
    a C++ QPropertyBindingSourceLocation of its own, which Python owns,
    holding what this one holds.
    """
    return QPropertyBindingSourceLocation(self)

  def __deepcopy__(self, memo: dict) -> QPropertyBindingSourceLocation:
    """As '__copy__': C++ copies a QPropertyBindingSourceLocation whole."""
    return QPropertyBindingSourceLocation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingSourceLocation::QPropertyBindingSourceLocation()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingsourcelocation.html
    """
    #  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation()
    self._noteCreation(
        QPropertyBindingSourceLocation, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN30QPropertyBindingSourceLocationC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QPropertyBindingSourceLocation) -> None:
    """
    Calls Qt's
    'QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
    QPropertyBindingSourceLocation &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingsourcelocation.html

    Parameters
    ----------

    other : QPropertyBindingSourceLocation
      Passed on as a value: Qt reads the C++ QPropertyBindingSourceLocation,
      which stays Python's own.
    """
    #  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
    #      QPropertyBindingSourceLocation &other)
    self._noteCreation(
        QPropertyBindingSourceLocation, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN30QPropertyBindingSourceLocationC1ERKS_',
            self._valueOf(other),
        ))
    self._getUglySide()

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
