"""
QRemoteObjectInternalTypes::ClassProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectInternalTypes::ClassProperty to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class ClassProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectInternalTypes::ClassProperty: a plain
  Python object standing in front of one C++
  QRemoteObjectInternalTypes::ClassProperty.

  C++ hands a QRemoteObjectInternalTypes::ClassProperty around as a copy, so
  every C++ QRemoteObjectInternalTypes::ClassProperty behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectInternalTypes::ClassProperty yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectInternalTypes::ClassProperty that Python can read are
  attributes, 4 in all: 'name', 'typeName', 'signalName', 'isWritable'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectInternalTypes::ClassProperty::~ClassProperty()': the
    destructor: Python removes its C++
    QRemoteObjectInternalTypes::ClassProperty by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QRemoteObjectInternalTypes::ClassProperty is created at the first
    use, not by 'QRemoteObjectInternalTypes::ClassProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectInternalTypes::ClassProperty back gives
    a copy the ritual made for Python, in a new cute
    QRemoteObjectInternalTypes::ClassProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectInternalTypes::ClassProperty'

  #  Qt's '~QRemoteObjectInternalTypes::ClassProperty()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QRemoteObjectInternalTypes::ClassProperty behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN26QRemoteObjectInternalTypes13ClassPropertyD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectInternalTypes::ClassProperty, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  name = Field()
  typeName = Field()
  signalName = Field()
  isWritable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassProperty::name' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::ClassProperty. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassProperty::name
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes13ClassProperty4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @typeName.GET
  def _getTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassProperty::typeName' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRemoteObjectInternalTypes::ClassProperty. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassProperty::typeName
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes13ClassProperty8typeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @signalName.GET
  def _getSignalName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassProperty::signalName' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRemoteObjectInternalTypes::ClassProperty. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassProperty::signalName
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes13ClassProperty10signalName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @isWritable.GET
  def _getIsWritable(self) -> bool:
    """
    Reads Qt's data member 'bool
    QRemoteObjectInternalTypes::ClassProperty::isWritable'.
    """
    #  reads the data member bool
    #      QRemoteObjectInternalTypes::ClassProperty::isWritable
    return self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes13ClassProperty10isWritable',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassProperty::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassProperty::name
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes13ClassProperty4name',
        self._valueOf(value),
    )

  @typeName.SET
  def _setTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassProperty::typeName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('typeName', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassProperty::typeName
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes13ClassProperty8typeName',
        self._valueOf(value),
    )

  @signalName.SET
  def _setSignalName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassProperty::signalName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('signalName', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassProperty::signalName
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes13ClassProperty10signalName',
        self._valueOf(value),
    )

  @isWritable.SET
  def _setIsWritable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QRemoteObjectInternalTypes::ClassProperty::isWritable'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isWritable', value, bool)
    #  writes the data member bool
    #      QRemoteObjectInternalTypes::ClassProperty::isWritable
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes13ClassProperty10isWritable',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClassProperty:
    """
    Gives a new QRemoteObjectInternalTypes::ClassProperty made by Qt's copy
    constructor: a C++ QRemoteObjectInternalTypes::ClassProperty of its own,
    which Python owns, holding what this one holds.
    """
    return ClassProperty(self)

  def __deepcopy__(self, memo: dict) -> ClassProperty:
    """As '__copy__': C++ copies a QRemoteObjectInternalTypes::ClassProperty whole."""
    return ClassProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::ClassProperty::ClassProperty()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-classproperty.html
    """
    #  QRemoteObjectInternalTypes::ClassProperty::ClassProperty()
    self._noteCreation(ClassProperty, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes13ClassPropertyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ClassProperty) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::ClassProperty::ClassProperty(const
    QRemoteObjectInternalTypes::ClassProperty &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-classproperty.html

    Parameters
    ----------

    other : ClassProperty
      Passed on as a value: Qt reads the C++
      QRemoteObjectInternalTypes::ClassProperty, which stays Python's own.
    """
    #  QRemoteObjectInternalTypes::ClassProperty::ClassProperty(const
    #      QRemoteObjectInternalTypes::ClassProperty &other)
    self._noteCreation(ClassProperty, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes13ClassPropertyC1ERKS0_',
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


#  Qt's 'QList<QRemoteObjectInternalTypes::ClassProperty>': the list of
#  QRemoteObjectInternalTypes::ClassProperty, which 'QList[ClassProperty]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QRemoteObjectInternalTypes::ClassProperty.
QList.createSpecialization(
    ClassProperty, 'value',
    make='ritual_list_make_QRemoteObjectInternalTypes__ClassProperty',
    add='ritual_list_add_QRemoteObjectInternalTypes__ClassProperty',
    size='ritual_list_size_QRemoteObjectInternalTypes__ClassProperty',
    at='ritual_list_at_QRemoteObjectInternalTypes__ClassProperty',
    drop='ritual_list_drop_QRemoteObjectInternalTypes__ClassProperty',
)
