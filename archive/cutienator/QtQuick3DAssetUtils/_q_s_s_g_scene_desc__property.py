"""
QSSGSceneDesc::Property binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Property to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Property(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::Property: a plain Python object
  standing in front of one C++ QSSGSceneDesc::Property.

  C++ hands a QSSGSceneDesc::Property around as a copy, so every C++
  QSSGSceneDesc::Property behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Property yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::Property that Python can read are attributes, 4 in all:
  'value', 'name', 'call', 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Property::~Property()': the destructor: Python
    removes its C++ QSSGSceneDesc::Property by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Property is created at the first use, not by
    'QSSGSceneDesc::Property(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Property back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Property.
  """

  #  The enums Qt writes inside QSSGSceneDesc::Property, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QSSGSceneDesc::Property::Type' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Static = Kee[int](0)
    Dynamic = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Property'

  #  Qt's '~QSSGSceneDesc::Property()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Property behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc8PropertyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::Property, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  value = Field()
  name = Field()
  call = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QSSGSceneDesc::Property::value' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGSceneDesc::Property. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QSSGSceneDesc::Property::value
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc8Property5value')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGSceneDesc::Property::name' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGSceneDesc::Property. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGSceneDesc::Property::name
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc8Property4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @call.GET
  def _getCall(self) -> Optional[QSSGSceneDesc.PropertyCall]:
    """
    Reads Qt's data member 'QSSGSceneDesc::PropertyCall *
    QSSGSceneDesc::Property::call'.
    """
    #  reads the data member QSSGSceneDesc::PropertyCall *
    #      QSSGSceneDesc::Property::call
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc8Property4call')
    return QSSGSceneDesc.PropertyCall._cuteAt(address)

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QSSGSceneDesc::Property::Type
    QSSGSceneDesc::Property::type'.
    """
    #  reads the data member Type QSSGSceneDesc::Property::type
    return Property.Type(self.uglySide.call(
        'ritual_get_13QSSGSceneDesc8Property4type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QSSGSceneDesc::Property::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('value', value, QVariant)
    #  writes the data member QVariant QSSGSceneDesc::Property::value
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc8Property5value', self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGSceneDesc::Property::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QSSGSceneDesc::Property::name
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc8Property4name', self._valueOf(value),
    )

  @call.SET
  def _setCall(self, value: QSSGSceneDesc.PropertyCall) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::PropertyCall *
    QSSGSceneDesc::Property::call'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGSceneDesc.PropertyCall, NoneType)):
      raise TypeException(
          'call', value, QSSGSceneDesc.PropertyCall, NoneType)
    #  writes the data member QSSGSceneDesc::PropertyCall *
    #      QSSGSceneDesc::Property::call
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc8Property4call', self._addressOf(value),
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Property::Type
    QSSGSceneDesc::Property::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Property.Type):
      raise TypeException('type', value, Property.Type)
    #  writes the data member Type QSSGSceneDesc::Property::type
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc8Property4type', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Property:
    """
    Gives a new QSSGSceneDesc::Property made by Qt's copy constructor: a C++
    QSSGSceneDesc::Property of its own, which Python owns, holding what this
    one holds.
    """
    return Property(self)

  def __deepcopy__(self, memo: dict) -> Property:
    """As '__copy__': C++ copies a QSSGSceneDesc::Property whole."""
    return Property(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Property::Property()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-property.html#Property
    """
    #  QSSGSceneDesc::Property::Property()
    self._noteCreation(Property, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8PropertyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Property) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Property::Property(const
    QSSGSceneDesc::Property &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-property.html#Property

    Parameters
    ----------

    other : Property
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Property, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Property::Property(const QSSGSceneDesc::Property
    #      &other)
    self._noteCreation(Property, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8PropertyC1ERKS0_',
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
