"""
QV4::Compiler::ImportEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Compiler::ImportEntry to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class ImportEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Compiler::ImportEntry: a plain Python object
  standing in front of one C++ QV4::Compiler::ImportEntry.

  C++ hands a QV4::Compiler::ImportEntry around as a copy, so every C++
  QV4::Compiler::ImportEntry behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::Compiler::ImportEntry yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Compiler::ImportEntry that Python can read are attributes, 4 in all:
  'moduleRequest', 'importName', 'localName', 'location'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::ImportEntry::~ImportEntry()': the destructor: Python
    removes its C++ QV4::Compiler::ImportEntry by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::Compiler::ImportEntry is created at the first use, not by
    'QV4::Compiler::ImportEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::ImportEntry back gives a copy the
    ritual made for Python, in a new cute QV4::Compiler::ImportEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::ImportEntry'

  #  Qt's '~QV4::Compiler::ImportEntry()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Compiler::ImportEntry behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler11ImportEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::ImportEntry, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  moduleRequest = Field()
  importName = Field()
  localName = Field()
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @moduleRequest.GET
  def _getModuleRequest(self) -> str:
    """
    Reads Qt's data member 'QString
    QV4::Compiler::ImportEntry::moduleRequest'.
    """
    #  reads the data member QString
    #      QV4::Compiler::ImportEntry::moduleRequest
    return self.uglySide.call(
        'ritual_get_3QV48Compiler11ImportEntry13moduleRequest',
    )

  @importName.GET
  def _getImportName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::ImportEntry::importName'.
    """
    #  reads the data member QString QV4::Compiler::ImportEntry::importName
    return self.uglySide.call(
        'ritual_get_3QV48Compiler11ImportEntry10importName',
    )

  @localName.GET
  def _getLocalName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::ImportEntry::localName'.
    """
    #  reads the data member QString QV4::Compiler::ImportEntry::localName
    return self.uglySide.call(
        'ritual_get_3QV48Compiler11ImportEntry9localName',
    )

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::Compiler::ImportEntry::location' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::ImportEntry. It keeps this object alive while it is held.
    """
    #  reads the data member CompiledData::Location
    #      QV4::Compiler::ImportEntry::location
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler11ImportEntry8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @moduleRequest.SET
  def _setModuleRequest(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QV4::Compiler::ImportEntry::moduleRequest'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('moduleRequest', value, str)
    #  writes the data member QString
    #      QV4::Compiler::ImportEntry::moduleRequest
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ImportEntry13moduleRequest', value,
    )

  @importName.SET
  def _setImportName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::ImportEntry::importName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('importName', value, str)
    #  writes the data member QString QV4::Compiler::ImportEntry::importName
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ImportEntry10importName', value,
    )

  @localName.SET
  def _setLocalName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::ImportEntry::localName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('localName', value, str)
    #  writes the data member QString QV4::Compiler::ImportEntry::localName
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ImportEntry9localName', value,
    )

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::Compiler::ImportEntry::location'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member CompiledData::Location
    #      QV4::Compiler::ImportEntry::location
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ImportEntry8location',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ImportEntry:
    """
    Gives a new QV4::Compiler::ImportEntry made by Qt's copy constructor: a
    C++ QV4::Compiler::ImportEntry of its own, which Python owns, holding
    what this one holds.
    """
    return ImportEntry(self)

  def __deepcopy__(self, memo: dict) -> ImportEntry:
    """As '__copy__': C++ copies a QV4::Compiler::ImportEntry whole."""
    return ImportEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::ImportEntry::ImportEntry()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-importentry.html#ImportEntry
    """
    #  QV4::Compiler::ImportEntry::ImportEntry()
    self._noteCreation(ImportEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler11ImportEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ImportEntry) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::ImportEntry::ImportEntry(const QV4::Compiler::ImportEntry
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-importentry.html#ImportEntry

    Parameters
    ----------

    other : ImportEntry
      Passed on as a value: Qt reads the C++ QV4::Compiler::ImportEntry,
      which stays Python's own.
    """
    #  QV4::Compiler::ImportEntry::ImportEntry(const
    #      QV4::Compiler::ImportEntry &other)
    self._noteCreation(ImportEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler11ImportEntryC1ERKS1_',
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


#  Qt's 'QList<QV4::Compiler::ImportEntry>': the list of
#  QV4::Compiler::ImportEntry, which 'QList[ImportEntry]' gives. It is made
#  here, so that there is one as soon as there can be a
#  QV4::Compiler::ImportEntry.
QList.createSpecialization(
    ImportEntry, 'value',
    make='ritual_list_make_QV4__Compiler__ImportEntry',
    add='ritual_list_add_QV4__Compiler__ImportEntry',
    size='ritual_list_size_QV4__Compiler__ImportEntry',
    at='ritual_list_at_QV4__Compiler__ImportEntry',
    drop='ritual_list_drop_QV4__Compiler__ImportEntry',
)
