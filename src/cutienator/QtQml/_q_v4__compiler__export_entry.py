"""
QV4::Compiler::ExportEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Compiler::ExportEntry to be private: it declares the class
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


class ExportEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Compiler::ExportEntry: a plain Python object
  standing in front of one C++ QV4::Compiler::ExportEntry.

  C++ hands a QV4::Compiler::ExportEntry around as a copy, so every C++
  QV4::Compiler::ExportEntry behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::ExportEntry that has a ritual and
  that Python can call so far, 1 name in all: 'lessThan'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Compiler::ExportEntry that Python can read are attributes, 5 in all:
  'exportName', 'moduleRequest', 'importName', 'localName', 'location'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::ExportEntry::~ExportEntry()': the destructor: Python
    removes its C++ QV4::Compiler::ExportEntry by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::Compiler::ExportEntry is created at the first use, not by
    'QV4::Compiler::ExportEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::ExportEntry back gives a copy the
    ritual made for Python, in a new cute QV4::Compiler::ExportEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, THIS)
  def lessThan(lhs: ExportEntry, rhs: ExportEntry) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::ExportEntry::lessThan(const ExportEntry
    &lhs, const ExportEntry &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-exportentry.html#lessThan

    Parameters
    ----------

    lhs : ExportEntry
      Passed on as a value: Qt reads the C++ QV4::Compiler::ExportEntry,
      which stays Python's own.

    rhs : ExportEntry
      Passed on as a value: Qt reads the C++ QV4::Compiler::ExportEntry,
      which stays Python's own.
    """
    #  bool QV4::Compiler::ExportEntry::lessThan(const ExportEntry &lhs,
    #      const ExportEntry &rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler11ExportEntry8lessThanERKS1_S3_',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::ExportEntry'

  #  Qt's '~QV4::Compiler::ExportEntry()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Compiler::ExportEntry behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler11ExportEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::ExportEntry, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  exportName = Field()
  moduleRequest = Field()
  importName = Field()
  localName = Field()
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exportName.GET
  def _getExportName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::ExportEntry::exportName'.
    """
    #  reads the data member QString QV4::Compiler::ExportEntry::exportName
    return self.uglySide.call(
        'ritual_get_3QV48Compiler11ExportEntry10exportName',
    )

  @moduleRequest.GET
  def _getModuleRequest(self) -> str:
    """
    Reads Qt's data member 'QString
    QV4::Compiler::ExportEntry::moduleRequest'.
    """
    #  reads the data member QString
    #      QV4::Compiler::ExportEntry::moduleRequest
    return self.uglySide.call(
        'ritual_get_3QV48Compiler11ExportEntry13moduleRequest',
    )

  @importName.GET
  def _getImportName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::ExportEntry::importName'.
    """
    #  reads the data member QString QV4::Compiler::ExportEntry::importName
    return self.uglySide.call(
        'ritual_get_3QV48Compiler11ExportEntry10importName',
    )

  @localName.GET
  def _getLocalName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::ExportEntry::localName'.
    """
    #  reads the data member QString QV4::Compiler::ExportEntry::localName
    return self.uglySide.call(
        'ritual_get_3QV48Compiler11ExportEntry9localName',
    )

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::Compiler::ExportEntry::location' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::ExportEntry. It keeps this object alive while it is held.
    """
    #  reads the data member CompiledData::Location
    #      QV4::Compiler::ExportEntry::location
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler11ExportEntry8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exportName.SET
  def _setExportName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::ExportEntry::exportName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('exportName', value, str)
    #  writes the data member QString QV4::Compiler::ExportEntry::exportName
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ExportEntry10exportName', value,
    )

  @moduleRequest.SET
  def _setModuleRequest(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QV4::Compiler::ExportEntry::moduleRequest'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('moduleRequest', value, str)
    #  writes the data member QString
    #      QV4::Compiler::ExportEntry::moduleRequest
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ExportEntry13moduleRequest', value,
    )

  @importName.SET
  def _setImportName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::ExportEntry::importName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('importName', value, str)
    #  writes the data member QString QV4::Compiler::ExportEntry::importName
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ExportEntry10importName', value,
    )

  @localName.SET
  def _setLocalName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::ExportEntry::localName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('localName', value, str)
    #  writes the data member QString QV4::Compiler::ExportEntry::localName
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ExportEntry9localName', value,
    )

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::Compiler::ExportEntry::location'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member CompiledData::Location
    #      QV4::Compiler::ExportEntry::location
    self.uglySide.call(
        'ritual_set_3QV48Compiler11ExportEntry8location',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ExportEntry:
    """
    Gives a new QV4::Compiler::ExportEntry made by Qt's copy constructor: a
    C++ QV4::Compiler::ExportEntry of its own, which Python owns, holding
    what this one holds.
    """
    return ExportEntry(self)

  def __deepcopy__(self, memo: dict) -> ExportEntry:
    """As '__copy__': C++ copies a QV4::Compiler::ExportEntry whole."""
    return ExportEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::ExportEntry::ExportEntry()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-exportentry.html#ExportEntry
    """
    #  QV4::Compiler::ExportEntry::ExportEntry()
    self._noteCreation(ExportEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler11ExportEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ExportEntry) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::ExportEntry::ExportEntry(const QV4::Compiler::ExportEntry
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-exportentry.html#ExportEntry

    Parameters
    ----------

    other : ExportEntry
      Passed on as a value: Qt reads the C++ QV4::Compiler::ExportEntry,
      which stays Python's own.
    """
    #  QV4::Compiler::ExportEntry::ExportEntry(const
    #      QV4::Compiler::ExportEntry &other)
    self._noteCreation(ExportEntry, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler11ExportEntryC1ERKS1_',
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


#  Qt's 'QList<QV4::Compiler::ExportEntry>': the list of
#  QV4::Compiler::ExportEntry, which 'QList[ExportEntry]' gives. It is made
#  here, so that there is one as soon as there can be a
#  QV4::Compiler::ExportEntry.
QList.createSpecialization(
    ExportEntry, 'value',
    make='ritual_list_make_QV4__Compiler__ExportEntry',
    add='ritual_list_add_QV4__Compiler__ExportEntry',
    size='ritual_list_size_QV4__Compiler__ExportEntry',
    at='ritual_list_at_QV4__Compiler__ExportEntry',
    drop='ritual_list_drop_QV4__Compiler__ExportEntry',
)
