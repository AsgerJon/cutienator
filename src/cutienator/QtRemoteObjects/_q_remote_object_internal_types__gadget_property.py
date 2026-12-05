"""
QRemoteObjectInternalTypes::GadgetProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectInternalTypes::GadgetProperty to be private: it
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


class GadgetProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectInternalTypes::GadgetProperty: a plain
  Python object standing in front of one C++
  QRemoteObjectInternalTypes::GadgetProperty.

  C++ hands a QRemoteObjectInternalTypes::GadgetProperty around as a copy, so
  every C++ QRemoteObjectInternalTypes::GadgetProperty behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectInternalTypes::GadgetProperty yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectInternalTypes::GadgetProperty that Python can read are
  attributes, 2 in all: 'name', 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectInternalTypes::GadgetProperty::~GadgetProperty()': the
    destructor: Python removes its C++
    QRemoteObjectInternalTypes::GadgetProperty by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRemoteObjectInternalTypes::GadgetProperty is created at the
    first use, not by 'QRemoteObjectInternalTypes::GadgetProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectInternalTypes::GadgetProperty back gives
    a copy the ritual made for Python, in a new cute
    QRemoteObjectInternalTypes::GadgetProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectInternalTypes::GadgetProperty'

  #  Qt's '~QRemoteObjectInternalTypes::GadgetProperty()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QRemoteObjectInternalTypes::GadgetProperty behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN26QRemoteObjectInternalTypes14GadgetPropertyD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectInternalTypes::GadgetProperty,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  name = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::GadgetProperty::name' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::GadgetProperty. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::GadgetProperty::name
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes14GadgetProperty4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @type.GET
  def _getType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::GadgetProperty::type' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::GadgetProperty. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::GadgetProperty::type
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes14GadgetProperty4type',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::GadgetProperty::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::GadgetProperty::name
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes14GadgetProperty4name',
        self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::GadgetProperty::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('type', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::GadgetProperty::type
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes14GadgetProperty4type',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GadgetProperty:
    """
    Gives a new QRemoteObjectInternalTypes::GadgetProperty made by Qt's copy
    constructor: a C++ QRemoteObjectInternalTypes::GadgetProperty of its own,
    which Python owns, holding what this one holds.
    """
    return GadgetProperty(self)

  def __deepcopy__(self, memo: dict) -> GadgetProperty:
    """As '__copy__': C++ copies a QRemoteObjectInternalTypes::GadgetProperty whole."""
    return GadgetProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::GadgetProperty::GadgetProperty()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-gadgetproperty.html
    """
    #  QRemoteObjectInternalTypes::GadgetProperty::GadgetProperty()
    self._noteCreation(GadgetProperty, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes14GadgetPropertyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GadgetProperty) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::GadgetProperty::GadgetProperty(const
    QRemoteObjectInternalTypes::GadgetProperty &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-gadgetproperty.html

    Parameters
    ----------

    other : GadgetProperty
      Passed on as a value: Qt reads the C++
      QRemoteObjectInternalTypes::GadgetProperty, which stays Python's own.
    """
    #  QRemoteObjectInternalTypes::GadgetProperty::GadgetProperty(const
    #      QRemoteObjectInternalTypes::GadgetProperty &other)
    self._noteCreation(GadgetProperty, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes14GadgetPropertyC1ERKS0_',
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


#  Qt's 'QList<QRemoteObjectInternalTypes::GadgetProperty>': the list of
#  QRemoteObjectInternalTypes::GadgetProperty, which 'QList[GadgetProperty]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QRemoteObjectInternalTypes::GadgetProperty.
QList.createSpecialization(
    GadgetProperty, 'value',
    make='ritual_list_make_QRemoteObjectInternalTypes__GadgetProperty',
    add='ritual_list_add_QRemoteObjectInternalTypes__GadgetProperty',
    size='ritual_list_size_QRemoteObjectInternalTypes__GadgetProperty',
    at='ritual_list_at_QRemoteObjectInternalTypes__GadgetProperty',
    drop='ritual_list_drop_QRemoteObjectInternalTypes__GadgetProperty',
)
