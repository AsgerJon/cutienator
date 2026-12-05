"""
QtMetaContainerPrivate::QMetaAssociationInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QtMetaContainerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaAssociationInterface(QtMetaContainerPrivate.QMetaContainerInterface):
  """
  The cute side of Qt's QtMetaContainerPrivate::QMetaAssociationInterface: a
  plain Python object standing in front of one C++
  QtMetaContainerPrivate::QMetaAssociationInterface.

  It is built on the cute 'QtMetaContainerPrivate::QMetaContainerInterface',
  as Qt's QtMetaContainerPrivate::QMetaAssociationInterface is built on Qt's
  QtMetaContainerPrivate::QMetaContainerInterface, and has everything that
  class has.

  C++ hands a QtMetaContainerPrivate::QMetaAssociationInterface around as a
  copy, so every C++ QtMetaContainerPrivate::QMetaAssociationInterface behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMetaContainerPrivate::QMetaAssociationInterface yet.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QtMetaContainerPrivate::QMetaAssociationInterface that Python can read
  are attributes, 15 in all: 'keyMetaType', 'mappedMetaType', 'insertKeyFn',
  'removeKeyFn', 'containsKeyFn', 'mappedAtKeyFn', 'setMappedAtKeyFn',
  'createIteratorAtKeyFn', 'createConstIteratorAtKeyFn', 'keyAtIteratorFn',
  'keyAtConstIteratorFn', 'mappedAtIteratorFn', 'mappedAtConstIteratorFn',
  'setMappedAtIteratorFn', 'eraseKeyAtIteratorFn'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::QMetaAssociationInterface::
    ~QMetaAssociationInterface()': the destructor: Python removes its C++
    QtMetaContainerPrivate::QMetaAssociationInterface by it, and has no other
    use for it.
  - Qt's 'writes the data member InsertKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::insertKeyFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member RemoveKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::removeKeyFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ContainsKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::containsKeyFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member MappedAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtKeyFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SetMappedAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::setMappedAtKeyFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CreateIteratorAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::
    createIteratorAtKeyFn': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member CreateConstIteratorAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::
    createConstIteratorAtKeyFn': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member KeyAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::keyAtIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member KeyAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::keyAtConstIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member MappedAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member MappedAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::
    mappedAtConstIteratorFn': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member SetMappedAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::
    setMappedAtIteratorFn': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member EraseKeyAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::eraseKeyAtIteratorFn':
    a data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::QMetaAssociationInterface is created at
    the first use, not by
    'QtMetaContainerPrivate::QMetaAssociationInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::QMetaAssociationInterface
    back gives a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::QMetaAssociationInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::QMetaAssociationInterface'

  #  Qt's '~QtMetaContainerPrivate::QMetaAssociationInterface()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMetaContainerPrivate::QMetaAssociationInterface behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtMetaContainerPrivate25QMetaAssociationInterfaceD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QtMetaContainerPrivate::QMetaAssociationInterface, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  keyMetaType = Field()
  mappedMetaType = Field()
  insertKeyFn = Field()
  removeKeyFn = Field()
  containsKeyFn = Field()
  mappedAtKeyFn = Field()
  setMappedAtKeyFn = Field()
  createIteratorAtKeyFn = Field()
  createConstIteratorAtKeyFn = Field()
  keyAtIteratorFn = Field()
  keyAtConstIteratorFn = Field()
  mappedAtIteratorFn = Field()
  mappedAtConstIteratorFn = Field()
  setMappedAtIteratorFn = Field()
  eraseKeyAtIteratorFn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @keyMetaType.GET
  def _getKeyMetaType(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QtMetaContainerPrivate::QMetaAssociationInterface::keyMetaType'.
    """
    #  reads the data member const QtPrivate::QMetaTypeInterface *
    #      QtMetaContainerPrivate::QMetaAssociationInterface::keyMetaType
    address = self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface11ke'
        'yMetaType',
    )
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  @mappedMetaType.GET
  def _getMappedMetaType(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QtMetaContainerPrivate::QMetaAssociationInterface::mappedMetaType'.
    """
    #  reads the data member const QtPrivate::QMetaTypeInterface *
    #      QtMetaContainerPrivate::QMetaAssociationInterface::mappedMetaType
    address = self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface14ma'
        'ppedMetaType',
    )
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  @insertKeyFn.GET
  def _getInsertKeyFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::InsertKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::insertKeyFn'.
    """
    #  reads the data member InsertKeyFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::insertKeyFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface11in'
        'sertKeyFn',
    )

  @removeKeyFn.GET
  def _getRemoveKeyFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::RemoveKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::removeKeyFn'.
    """
    #  reads the data member RemoveKeyFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::removeKeyFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface11re'
        'moveKeyFn',
    )

  @containsKeyFn.GET
  def _getContainsKeyFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::ContainsKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::containsKeyFn'.
    """
    #  reads the data member ContainsKeyFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::containsKeyFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface13co'
        'ntainsKeyFn',
    )

  @mappedAtKeyFn.GET
  def _getMappedAtKeyFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::MappedAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtKeyFn'.
    """
    #  reads the data member MappedAtKeyFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtKeyFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface13ma'
        'ppedAtKeyFn',
    )

  @setMappedAtKeyFn.GET
  def _getSetMappedAtKeyFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::SetMappedAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::setMappedAtKeyFn'.
    """
    #  reads the data member SetMappedAtKeyFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      setMappedAtKeyFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface16se'
        'tMappedAtKeyFn',
    )

  @createIteratorAtKeyFn.GET
  def _getCreateIteratorAtKeyFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::CreateIteratorAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::createIteratorAtKeyFn'.
    """
    #  reads the data member CreateIteratorAtKeyFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      createIteratorAtKeyFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface21cr'
        'eateIteratorAtKeyFn',
    )

  @createConstIteratorAtKeyFn.GET
  def _getCreateConstIteratorAtKeyFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::CreateConstIteratorAtKeyFn
    QtMetaContainerPrivate::QMetaAssociationInterface::createConstIteratorAtKeyFn'.
    """
    #  reads the data member CreateConstIteratorAtKeyFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      createConstIteratorAtKeyFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface26cr'
        'eateConstIteratorAtKeyFn',
    )

  @keyAtIteratorFn.GET
  def _getKeyAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::KeyAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::keyAtIteratorFn'.
    """
    #  reads the data member KeyAtIteratorFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::keyAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface15ke'
        'yAtIteratorFn',
    )

  @keyAtConstIteratorFn.GET
  def _getKeyAtConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::KeyAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::keyAtConstIteratorFn'.
    """
    #  reads the data member KeyAtIteratorFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      keyAtConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface20ke'
        'yAtConstIteratorFn',
    )

  @mappedAtIteratorFn.GET
  def _getMappedAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::MappedAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtIteratorFn'.
    """
    #  reads the data member MappedAtIteratorFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      mappedAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface18ma'
        'ppedAtIteratorFn',
    )

  @mappedAtConstIteratorFn.GET
  def _getMappedAtConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::MappedAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::mappedAtConstIteratorFn'.
    """
    #  reads the data member MappedAtIteratorFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      mappedAtConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface23ma'
        'ppedAtConstIteratorFn',
    )

  @setMappedAtIteratorFn.GET
  def _getSetMappedAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::SetMappedAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::setMappedAtIteratorFn'.
    """
    #  reads the data member SetMappedAtIteratorFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      setMappedAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface21se'
        'tMappedAtIteratorFn',
    )

  @eraseKeyAtIteratorFn.GET
  def _getEraseKeyAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaAssociationInterface::EraseKeyAtIteratorFn
    QtMetaContainerPrivate::QMetaAssociationInterface::eraseKeyAtIteratorFn'.
    """
    #  reads the data member EraseKeyAtIteratorFn
    #      QtMetaContainerPrivate::QMetaAssociationInterface::
    #      eraseKeyAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate25QMetaAssociationInterface20er'
        'aseKeyAtIteratorFn',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @keyMetaType.SET
  def _setKeyMetaType(self, value: QtPrivate.QMetaTypeInterface) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QtMetaContainerPrivate::QMetaAssociationInterface::keyMetaType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QMetaTypeInterface, NoneType)):
      raise TypeException(
          'keyMetaType', value, QtPrivate.QMetaTypeInterface, NoneType)
    #  writes the data member const QtPrivate::QMetaTypeInterface *
    #      QtMetaContainerPrivate::QMetaAssociationInterface::keyMetaType
    self.uglySide.call(
        'ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface11ke'
        'yMetaType',
        self._addressOf(value),
    )

  @mappedMetaType.SET
  def _setMappedMetaType(self, value: QtPrivate.QMetaTypeInterface) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QtMetaContainerPrivate::QMetaAssociationInterface::mappedMetaType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QMetaTypeInterface, NoneType)):
      raise TypeException(
          'mappedMetaType', value, QtPrivate.QMetaTypeInterface, NoneType)
    #  writes the data member const QtPrivate::QMetaTypeInterface *
    #      QtMetaContainerPrivate::QMetaAssociationInterface::mappedMetaType
    self.uglySide.call(
        'ritual_set_22QtMetaContainerPrivate25QMetaAssociationInterface14ma'
        'ppedMetaType',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaAssociationInterface:
    """
    Gives a new QtMetaContainerPrivate::QMetaAssociationInterface made by
    Qt's copy constructor: a C++
    QtMetaContainerPrivate::QMetaAssociationInterface of its own, which
    Python owns, holding what this one holds.
    """
    return QMetaAssociationInterface(self)

  def __deepcopy__(self, memo: dict) -> QMetaAssociationInterface:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::QMetaAssociationInterface whole."""
    return QMetaAssociationInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::QMetaAssociationInterface::
    QMetaAssociationInterface()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-qmetaassociationinterface.html
    """
    #  QtMetaContainerPrivate::QMetaAssociationInterface::
    #      QMetaAssociationInterface()
    self._noteCreation(QMetaAssociationInterface, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate25QMetaAssociationInterfaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaAssociationInterface) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::QMetaAssociationInterface::
    QMetaAssociationInterface(const
    QtMetaContainerPrivate::QMetaAssociationInterface &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-qmetaassociationinterface.html

    Parameters
    ----------

    other : QMetaAssociationInterface
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::QMetaAssociationInterface, which stays Python's
      own.
    """
    #  QtMetaContainerPrivate::QMetaAssociationInterface::
    #      QMetaAssociationInterface(const
    #      QtMetaContainerPrivate::QMetaAssociationInterface &other)
    self._noteCreation(QMetaAssociationInterface, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate25QMetaAssociationInterfaceC1ERKS'
        '0_',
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
