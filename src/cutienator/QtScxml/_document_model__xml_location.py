"""
DocumentModel::XmlLocation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::XmlLocation to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class XmlLocation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DocumentModel::XmlLocation: a plain Python object
  standing in front of one C++ DocumentModel::XmlLocation.

  C++ hands a DocumentModel::XmlLocation around as a copy, so every C++
  DocumentModel::XmlLocation behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's DocumentModel::XmlLocation yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  DocumentModel::XmlLocation that Python can read are attributes, 2 in all:
  'line', 'column'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DocumentModel::XmlLocation::~XmlLocation()': the destructor: Python
    removes its C++ DocumentModel::XmlLocation by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ DocumentModel::XmlLocation is created at the first use, not by
    'DocumentModel::XmlLocation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DocumentModel::XmlLocation back gives a copy the
    ritual made for Python, in a new cute DocumentModel::XmlLocation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::XmlLocation'

  #  Qt's '~DocumentModel::XmlLocation()'. Naming it makes this a value
  #  class: Python owns every C++ DocumentModel::XmlLocation behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13DocumentModel11XmlLocationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::XmlLocation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  line = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'int DocumentModel::XmlLocation::line'.
    """
    #  reads the data member int DocumentModel::XmlLocation::line
    return self.uglySide.call('ritual_get_13DocumentModel11XmlLocation4line')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int DocumentModel::XmlLocation::column'.
    """
    #  reads the data member int DocumentModel::XmlLocation::column
    return self.uglySide.call(
        'ritual_get_13DocumentModel11XmlLocation6column',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int DocumentModel::XmlLocation::line'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member int DocumentModel::XmlLocation::line
    self.uglySide.call('ritual_set_13DocumentModel11XmlLocation4line', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int DocumentModel::XmlLocation::column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int DocumentModel::XmlLocation::column
    self.uglySide.call(
        'ritual_set_13DocumentModel11XmlLocation6column', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> XmlLocation:
    """
    Gives a new DocumentModel::XmlLocation made by Qt's copy constructor: a
    C++ DocumentModel::XmlLocation of its own, which Python owns, holding
    what this one holds.
    """
    return XmlLocation(self)

  def __deepcopy__(self, memo: dict) -> XmlLocation:
    """As '__copy__': C++ copies a DocumentModel::XmlLocation whole."""
    return XmlLocation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int)
  def __init__(self, theLine: int, theColumn: int) -> None:
    """
    Notes what was given, for Qt's
    'DocumentModel::XmlLocation::XmlLocation(int theLine, int theColumn)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-xmllocation.html#XmlLocation

    Parameters
    ----------

    theLine : int
      Passed on as it is.

    theColumn : int
      Passed on as it is.
    """
    #  DocumentModel::XmlLocation::XmlLocation(int theLine, int theColumn)
    self._noteCreation(XmlLocation, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel11XmlLocationC1Eii',
        theLine, theColumn,
    ))

  @overload(THIS)
  def __init__(self, other: XmlLocation) -> None:
    """
    Notes what was given, for Qt's
    'DocumentModel::XmlLocation::XmlLocation(const DocumentModel::XmlLocation
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-xmllocation.html#XmlLocation

    Parameters
    ----------

    other : XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::XmlLocation::XmlLocation(const
    #      DocumentModel::XmlLocation &other)
    self._noteCreation(XmlLocation, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel11XmlLocationC1ERKS0_',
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
