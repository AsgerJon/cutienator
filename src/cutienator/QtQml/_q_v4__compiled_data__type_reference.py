"""
QV4::CompiledData::TypeReference binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::TypeReference to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4


class TypeReference(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::TypeReference: a plain Python
  object standing in front of one C++ QV4::CompiledData::TypeReference.

  C++ hands a QV4::CompiledData::TypeReference around as a copy, so every C++
  QV4::CompiledData::TypeReference behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::CompiledData::TypeReference yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompiledData::TypeReference that Python can read are attributes, 3 in
  all: 'location', 'needsCreation', 'errorWhenNotFound'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::TypeReference::~TypeReference()': the
    destructor: Python removes its C++ QV4::CompiledData::TypeReference by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::TypeReference is created at the first use, not
    by 'QV4::CompiledData::TypeReference(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::TypeReference back gives a copy
    the ritual made for Python, in a new cute
    QV4::CompiledData::TypeReference.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::TypeReference'

  #  What C++ makes a QV4::CompiledData::TypeReference of, unasked, where a
  #  QV4::CompiledData::TypeReference is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QV4::CompiledData::TypeReference is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QV4.CompiledData.Location',)

  #  Qt's '~QV4::CompiledData::TypeReference()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::CompiledData::TypeReference behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData13TypeReferenceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::TypeReference, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  location = Field()
  needsCreation = Field()
  errorWhenNotFound = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::TypeReference::location' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::CompiledData::TypeReference. It keeps this object alive while it is
    held.
    """
    #  reads the data member Location
    #      QV4::CompiledData::TypeReference::location
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData13TypeReference8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @needsCreation.GET
  def _getNeedsCreation(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::CompiledData::TypeReference::needsCreation'.
    """
    #  reads the data member bool
    #      QV4::CompiledData::TypeReference::needsCreation
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData13TypeReference13needsCreation',
    )

  @errorWhenNotFound.GET
  def _getErrorWhenNotFound(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::CompiledData::TypeReference::errorWhenNotFound'.
    """
    #  reads the data member bool
    #      QV4::CompiledData::TypeReference::errorWhenNotFound
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData13TypeReference17errorWhenNotFound',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::TypeReference::location'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member Location
    #      QV4::CompiledData::TypeReference::location
    self.uglySide.call(
        'ritual_set_3QV412CompiledData13TypeReference8location',
        self._valueOf(value),
    )

  @needsCreation.SET
  def _setNeedsCreation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::CompiledData::TypeReference::needsCreation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsCreation', value, bool)
    #  writes the data member bool
    #      QV4::CompiledData::TypeReference::needsCreation
    self.uglySide.call(
        'ritual_set_3QV412CompiledData13TypeReference13needsCreation', value,
    )

  @errorWhenNotFound.SET
  def _setErrorWhenNotFound(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::CompiledData::TypeReference::errorWhenNotFound'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('errorWhenNotFound', value, bool)
    #  writes the data member bool
    #      QV4::CompiledData::TypeReference::errorWhenNotFound
    self.uglySide.call(
        'ritual_set_3QV412CompiledData13TypeReference17errorWhenNotFound',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TypeReference:
    """
    Gives a new QV4::CompiledData::TypeReference made by Qt's copy
    constructor: a C++ QV4::CompiledData::TypeReference of its own, which
    Python owns, holding what this one holds.
    """
    return TypeReference(self)

  def __deepcopy__(self, memo: dict) -> TypeReference:
    """As '__copy__': C++ copies a QV4::CompiledData::TypeReference whole."""
    return TypeReference(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.CompiledData.Location'])
  def __init__(self, loc: QV4.CompiledData.Location) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::TypeReference::TypeReference(const Location &loc)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-typereference.html#TypeReference

    Parameters
    ----------

    loc : QV4.CompiledData.Location
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Location,
      which stays Python's own.
    """
    #  QV4::CompiledData::TypeReference::TypeReference(const Location &loc)
    self._noteCreation(TypeReference, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412CompiledData13TypeReferenceC1ERKNS0_8LocationE',
        self._valueOf(loc),
    ))

  @overload(THIS)
  def __init__(self, other: TypeReference) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::TypeReference::TypeReference(const
    QV4::CompiledData::TypeReference &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-typereference.html#TypeReference

    Parameters
    ----------

    other : TypeReference
      Passed on as a value: Qt reads the C++
      QV4::CompiledData::TypeReference, which stays Python's own.
    """
    #  QV4::CompiledData::TypeReference::TypeReference(const
    #      QV4::CompiledData::TypeReference &other)
    self._noteCreation(TypeReference, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData13TypeReferenceC1ERKS1_',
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
