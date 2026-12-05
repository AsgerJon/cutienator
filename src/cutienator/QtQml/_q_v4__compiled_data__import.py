"""
QV4::CompiledData::Import binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::Import to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals


class Import(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::Import: a plain Python object
  standing in front of one C++ QV4::CompiledData::Import.

  C++ hands a QV4::CompiledData::Import around as a copy, so every C++
  QV4::CompiledData::Import behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::CompiledData::Import yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompiledData::Import that Python can read are attributes, 2 in all:
  'location', 'version'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::Import::~Import()': the destructor: Python
    removes its C++ QV4::CompiledData::Import by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::Import is created at the first use, not by
    'QV4::CompiledData::Import(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::Import back gives a copy the
    ritual made for Python, in a new cute QV4::CompiledData::Import.
  """

  #  The enums Qt writes inside QV4::CompiledData::Import, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ImportType(CuteNum):
    """
    The enum 'QV4::CompiledData::Import::ImportType' of Qt, with the 4 names
    Qt gives in it.
    """

    ImportLibrary = Kee[int](1)
    ImportFile = Kee[int](2)
    ImportScript = Kee[int](3)
    ImportInlineComponent = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::Import'

  #  Qt's '~QV4::CompiledData::Import()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::CompiledData::Import behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData6ImportD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::Import, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  location = Field()
  version = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Import::location' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::CompiledData::Import. It keeps this object alive while it is held.
    """
    #  reads the data member Location QV4::CompiledData::Import::location
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData6Import8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QV4::CompiledData::Import::version'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QV4::CompiledData::Import. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTypeRevision QV4::CompiledData::Import::version
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData6Import7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Import::location'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member Location QV4::CompiledData::Import::location
    self.uglySide.call(
        'ritual_set_3QV412CompiledData6Import8location',
        self._valueOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QV4::CompiledData::Import::version'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QV4::CompiledData::Import::version
    self.uglySide.call(
        'ritual_set_3QV412CompiledData6Import7version', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Import:
    """
    Gives a new QV4::CompiledData::Import made by Qt's copy constructor: a
    C++ QV4::CompiledData::Import of its own, which Python owns, holding what
    this one holds.
    """
    return Import(self)

  def __deepcopy__(self, memo: dict) -> Import:
    """As '__copy__': C++ copies a QV4::CompiledData::Import whole."""
    return Import(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Import::Import()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-import.html#Import
    """
    #  QV4::CompiledData::Import::Import()
    self._noteCreation(Import, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData6ImportC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Import) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Import::Import(const
    QV4::CompiledData::Import &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-import.html#Import

    Parameters
    ----------

    other : Import
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Import, which
      stays Python's own.
    """
    #  QV4::CompiledData::Import::Import(const QV4::CompiledData::Import
    #      &other)
    self._noteCreation(Import, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData6ImportC1ERKS1_',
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
