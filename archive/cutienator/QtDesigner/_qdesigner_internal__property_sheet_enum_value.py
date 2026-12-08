"""
qdesigner_internal::PropertySheetEnumValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::PropertySheetEnumValue to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import qdesigner_internal


class PropertySheetEnumValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::PropertySheetEnumValue: a plain
  Python object standing in front of one C++
  qdesigner_internal::PropertySheetEnumValue.

  C++ hands a qdesigner_internal::PropertySheetEnumValue around as a copy, so
  every C++ qdesigner_internal::PropertySheetEnumValue behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's qdesigner_internal::PropertySheetEnumValue yet. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::PropertySheetEnumValue that Python can read are
  attributes, 2 in all: 'value', 'metaEnum'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'qdesigner_internal::PropertySheetEnumValue::~PropertySheetEnumValue()':
    the destructor: Python removes its C++
    qdesigner_internal::PropertySheetEnumValue by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::PropertySheetEnumValue is created at the
    first use, not by 'qdesigner_internal::PropertySheetEnumValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::PropertySheetEnumValue back gives
    a copy the ritual made for Python, in a new cute
    qdesigner_internal::PropertySheetEnumValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::PropertySheetEnumValue'

  #  Qt's '~qdesigner_internal::PropertySheetEnumValue()'. Naming it makes
  #  this a value class: Python owns every C++
  #  qdesigner_internal::PropertySheetEnumValue behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN18qdesigner_internal22PropertySheetEnumValueD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::PropertySheetEnumValue,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  value = Field()
  metaEnum = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::PropertySheetEnumValue::value'.
    """
    #  reads the data member int
    #      qdesigner_internal::PropertySheetEnumValue::value
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal22PropertySheetEnumValue5value',
    )

  @metaEnum.GET
  def _getMetaEnum(self) -> qdesigner_internal.DesignerMetaEnum:
    """
    Reads Qt's data member 'qdesigner_internal::DesignerMetaEnum
    qdesigner_internal::PropertySheetEnumValue::metaEnum' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::PropertySheetEnumValue. It keeps this object
    alive while it is held.
    """
    #  reads the data member DesignerMetaEnum
    #      qdesigner_internal::PropertySheetEnumValue::metaEnum
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22PropertySheetEnumValue8metaEnum',
    )
    return qdesigner_internal.DesignerMetaEnum._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::PropertySheetEnumValue::value'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member int
    #      qdesigner_internal::PropertySheetEnumValue::value
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22PropertySheetEnumValue5value',
        value,
    )

  @metaEnum.SET
  def _setMetaEnum(self, value: qdesigner_internal.DesignerMetaEnum) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::DesignerMetaEnum
    qdesigner_internal::PropertySheetEnumValue::metaEnum'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.DesignerMetaEnum):
      raise TypeException(
          'metaEnum', value, qdesigner_internal.DesignerMetaEnum)
    #  writes the data member DesignerMetaEnum
    #      qdesigner_internal::PropertySheetEnumValue::metaEnum
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22PropertySheetEnumValue8metaEnum',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PropertySheetEnumValue:
    """
    Gives a new qdesigner_internal::PropertySheetEnumValue made by Qt's copy
    constructor: a C++ qdesigner_internal::PropertySheetEnumValue of its own,
    which Python owns, holding what this one holds.
    """
    return PropertySheetEnumValue(self)

  def __deepcopy__(self, memo: dict) -> PropertySheetEnumValue:
    """As '__copy__': C++ copies a qdesigner_internal::PropertySheetEnumValue whole."""
    return PropertySheetEnumValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, WAIT['qdesigner_internal.DesignerMetaEnum'])
  def __init__(
      self,
      v: int,
      me: qdesigner_internal.DesignerMetaEnum,
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue(int
    v, const DesignerMetaEnum &me)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-propertysheetenumvalue.html

    Parameters
    ----------

    v : int
      Passed on as it is.

    me : qdesigner_internal.DesignerMetaEnum
      Passed on as a value: Qt reads the C++
      qdesigner_internal::DesignerMetaEnum, which stays Python's own.
    """
    #  qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue(int
    #      v, const DesignerMetaEnum &me)
    self._noteCreation(PropertySheetEnumValue, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22PropertySheetEnumValueC1EiRKNS_16De'
        'signerMetaEnumE',
        v, self._valueOf(me),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-propertysheetenumvalue.html
    """
    #  qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue()
    self._noteCreation(PropertySheetEnumValue, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22PropertySheetEnumValueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PropertySheetEnumValue) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::PropertySheetEnumValue::PropertySheetEnumValue(const
    qdesigner_internal::PropertySheetEnumValue &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-propertysheetenumvalue.html

    Parameters
    ----------

    other : PropertySheetEnumValue
      Passed on as a value: Qt reads the C++
      qdesigner_internal::PropertySheetEnumValue, which stays Python's own.
    """
    #  qdesigner_internal::PropertySheetEnumValue::
    #      PropertySheetEnumValue(const
    #      qdesigner_internal::PropertySheetEnumValue &other)
    self._noteCreation(PropertySheetEnumValue, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22PropertySheetEnumValueC1ERKS0_',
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
