"""
QQmlPrivate::AOTLookupValidation::Type binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QQmlPrivate


class Type(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::AOTLookupValidation::Type: a plain
  Python object standing in front of one C++
  QQmlPrivate::AOTLookupValidation::Type.

  C++ hands a QQmlPrivate::AOTLookupValidation::Type around as a copy, so
  every C++ QQmlPrivate::AOTLookupValidation::Type behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlPrivate::AOTLookupValidation::Type that has a
  ritual and that Python can call so far, 2 names in all: '__eq__', '__ne__'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQmlPrivate::AOTLookupValidation::Type that Python can read are
  attributes, 5 in all: 'module', 'name', 'icNameOrExtensionTypeName',
  'isComposite', 'isInlineComponent'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::AOTLookupValidation::Type::~Type()': the destructor:
    Python removes its C++ QQmlPrivate::AOTLookupValidation::Type by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlPrivate::AOTLookupValidation::Type is created at the first
    use, not by 'QQmlPrivate::AOTLookupValidation::Type(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::AOTLookupValidation::Type back gives a
    copy the ritual made for Python, in a new cute
    QQmlPrivate::AOTLookupValidation::Type.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::AOTLookupValidation::Type'

  #  Qt's '~QQmlPrivate::AOTLookupValidation::Type()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QQmlPrivate::AOTLookupValidation::Type behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate19AOTLookupValidation4TypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::AOTLookupValidation::Type, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  module = Field()
  name = Field()
  icNameOrExtensionTypeName = Field()
  isComposite = Field()
  isInlineComponent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @module.GET
  def _getModule(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlPrivate::AOTLookupValidation::Type::module'.
    """
    #  reads the data member QString
    #      QQmlPrivate::AOTLookupValidation::Type::module
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation4Type6module',
    )

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlPrivate::AOTLookupValidation::Type::name'.
    """
    #  reads the data member QString
    #      QQmlPrivate::AOTLookupValidation::Type::name
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation4Type4name',
    )

  @icNameOrExtensionTypeName.GET
  def _getIcNameOrExtensionTypeName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlPrivate::AOTLookupValidation::Type::icNameOrExtensionTypeName'.
    """
    #  reads the data member QString
    #      QQmlPrivate::AOTLookupValidation::Type::icNameOrExtensionTypeName
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation4Type25icNameOrExtens'
        'ionTypeName',
    )

  @isComposite.GET
  def _getIsComposite(self) -> QQmlPrivate.AOTLookupValidation.IsComposite:
    """
    Reads Qt's data member 'QQmlPrivate::AOTLookupValidation::IsComposite
    QQmlPrivate::AOTLookupValidation::Type::isComposite'.
    """
    #  reads the data member IsComposite
    #      QQmlPrivate::AOTLookupValidation::Type::isComposite
    return QQmlPrivate.AOTLookupValidation.IsComposite(self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation4Type11isComposite',
    ))

  @isInlineComponent.GET
  def _getIsInlineComponent(self) -> QQmlPrivate.AOTLookupValidation.IsIC:
    """
    Reads Qt's data member 'QQmlPrivate::AOTLookupValidation::IsIC
    QQmlPrivate::AOTLookupValidation::Type::isInlineComponent'.
    """
    #  reads the data member IsIC
    #      QQmlPrivate::AOTLookupValidation::Type::isInlineComponent
    return QQmlPrivate.AOTLookupValidation.IsIC(self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation4Type17isInlineCompon'
        'ent',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @module.SET
  def _setModule(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlPrivate::AOTLookupValidation::Type::module'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('module', value, str)
    #  writes the data member QString
    #      QQmlPrivate::AOTLookupValidation::Type::module
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation4Type6module', value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlPrivate::AOTLookupValidation::Type::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString
    #      QQmlPrivate::AOTLookupValidation::Type::name
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation4Type4name', value,
    )

  @icNameOrExtensionTypeName.SET
  def _setIcNameOrExtensionTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlPrivate::AOTLookupValidation::Type::icNameOrExtensionTypeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('icNameOrExtensionTypeName', value, str)
    #  writes the data member QString
    #      QQmlPrivate::AOTLookupValidation::Type::icNameOrExtensionTypeName
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation4Type25icNameOrExtens'
        'ionTypeName',
        value,
    )

  @isComposite.SET
  def _setIsComposite(
      self,
      value: QQmlPrivate.AOTLookupValidation.IsComposite,
  ) -> None:
    """
    Writes Qt's data member 'QQmlPrivate::AOTLookupValidation::IsComposite
    QQmlPrivate::AOTLookupValidation::Type::isComposite'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPrivate.AOTLookupValidation.IsComposite):
      raise TypeException(
          'isComposite', value, QQmlPrivate.AOTLookupValidation.IsComposite)
    #  writes the data member IsComposite
    #      QQmlPrivate::AOTLookupValidation::Type::isComposite
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation4Type11isComposite',
        value.value,
    )

  @isInlineComponent.SET
  def _setIsInlineComponent(
      self,
      value: QQmlPrivate.AOTLookupValidation.IsIC,
  ) -> None:
    """
    Writes Qt's data member 'QQmlPrivate::AOTLookupValidation::IsIC
    QQmlPrivate::AOTLookupValidation::Type::isInlineComponent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPrivate.AOTLookupValidation.IsIC):
      raise TypeException(
          'isInlineComponent', value, QQmlPrivate.AOTLookupValidation.IsIC)
    #  writes the data member IsIC
    #      QQmlPrivate::AOTLookupValidation::Type::isInlineComponent
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation4Type17isInlineCompon'
        'ent',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Type:
    """
    Gives a new QQmlPrivate::AOTLookupValidation::Type made by Qt's copy
    constructor: a C++ QQmlPrivate::AOTLookupValidation::Type of its own,
    which Python owns, holding what this one holds.
    """
    return Type(self)

  def __deepcopy__(self, memo: dict) -> Type:
    """As '__copy__': C++ copies a QQmlPrivate::AOTLookupValidation::Type whole."""
    return Type(self)

  @overload(THIS)
  def __eq__(self, rhs: Type) -> bool:
    """
    Calls Qt's 'bool operator==(const Type &lhs, const Type &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-type.html

    Parameters
    ----------

    rhs : Type
      Passed on as a value: Qt reads the C++
      QQmlPrivate::AOTLookupValidation::Type, which stays Python's own.
    """
    #  bool operator==(const Type &lhs, const Type &rhs)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidationeqERKNS0_4TypeES3_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: Type) -> bool:
    """
    Calls Qt's 'bool operator!=(const Type &lhs, const Type &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-type.html

    Parameters
    ----------

    rhs : Type
      Passed on as a value: Qt reads the C++
      QQmlPrivate::AOTLookupValidation::Type, which stays Python's own.
    """
    #  bool operator!=(const Type &lhs, const Type &rhs)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidationneERKNS0_4TypeES3_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::Type::Type()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-type.html#Type
    """
    #  QQmlPrivate::AOTLookupValidation::Type::Type()
    self._noteCreation(Type, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate19AOTLookupValidation4TypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Type) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::Type::Type(const
    QQmlPrivate::AOTLookupValidation::Type &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-type.html#Type

    Parameters
    ----------

    other : Type
      Passed on as a value: Qt reads the C++
      QQmlPrivate::AOTLookupValidation::Type, which stays Python's own.
    """
    #  QQmlPrivate::AOTLookupValidation::Type::Type(const
    #      QQmlPrivate::AOTLookupValidation::Type &other)
    self._noteCreation(Type, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate19AOTLookupValidation4TypeC1ERKS1_',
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
