"""
qdesigner_internal::PropertySheetFlagValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::PropertySheetFlagValue to be private: it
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


class PropertySheetFlagValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::PropertySheetFlagValue: a plain
  Python object standing in front of one C++
  qdesigner_internal::PropertySheetFlagValue.

  C++ hands a qdesigner_internal::PropertySheetFlagValue around as a copy, so
  every C++ qdesigner_internal::PropertySheetFlagValue behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's qdesigner_internal::PropertySheetFlagValue yet. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::PropertySheetFlagValue that Python can read are
  attributes, 2 in all: 'value', 'metaFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'qdesigner_internal::PropertySheetFlagValue::~PropertySheetFlagValue()':
    the destructor: Python removes its C++
    qdesigner_internal::PropertySheetFlagValue by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::PropertySheetFlagValue is created at the
    first use, not by 'qdesigner_internal::PropertySheetFlagValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::PropertySheetFlagValue back gives
    a copy the ritual made for Python, in a new cute
    qdesigner_internal::PropertySheetFlagValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::PropertySheetFlagValue'

  #  Qt's '~qdesigner_internal::PropertySheetFlagValue()'. Naming it makes
  #  this a value class: Python owns every C++
  #  qdesigner_internal::PropertySheetFlagValue behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN18qdesigner_internal22PropertySheetFlagValueD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::PropertySheetFlagValue,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  value = Field()
  metaFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::PropertySheetFlagValue::value'.
    """
    #  reads the data member int
    #      qdesigner_internal::PropertySheetFlagValue::value
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal22PropertySheetFlagValue5value',
    )

  @metaFlags.GET
  def _getMetaFlags(self) -> qdesigner_internal.DesignerMetaFlags:
    """
    Reads Qt's data member 'qdesigner_internal::DesignerMetaFlags
    qdesigner_internal::PropertySheetFlagValue::metaFlags' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::PropertySheetFlagValue. It keeps this object
    alive while it is held.
    """
    #  reads the data member DesignerMetaFlags
    #      qdesigner_internal::PropertySheetFlagValue::metaFlags
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22PropertySheetFlagValue9metaFlags',
    )
    return qdesigner_internal.DesignerMetaFlags._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::PropertySheetFlagValue::value'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member int
    #      qdesigner_internal::PropertySheetFlagValue::value
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22PropertySheetFlagValue5value',
        value,
    )

  @metaFlags.SET
  def _setMetaFlags(
      self,
      value: qdesigner_internal.DesignerMetaFlags,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::DesignerMetaFlags
    qdesigner_internal::PropertySheetFlagValue::metaFlags'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.DesignerMetaFlags):
      raise TypeException(
          'metaFlags', value, qdesigner_internal.DesignerMetaFlags)
    #  writes the data member DesignerMetaFlags
    #      qdesigner_internal::PropertySheetFlagValue::metaFlags
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22PropertySheetFlagValue9metaFlags',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PropertySheetFlagValue:
    """
    Gives a new qdesigner_internal::PropertySheetFlagValue made by Qt's copy
    constructor: a C++ qdesigner_internal::PropertySheetFlagValue of its own,
    which Python owns, holding what this one holds.
    """
    return PropertySheetFlagValue(self)

  def __deepcopy__(self, memo: dict) -> PropertySheetFlagValue:
    """As '__copy__': C++ copies a qdesigner_internal::PropertySheetFlagValue whole."""
    return PropertySheetFlagValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, WAIT['qdesigner_internal.DesignerMetaFlags'])
  def __init__(
      self,
      v: int,
      mf: qdesigner_internal.DesignerMetaFlags,
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue(int
    v, const DesignerMetaFlags &mf)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-propertysheetflagvalue.html

    Parameters
    ----------

    v : int
      Passed on as it is.

    mf : qdesigner_internal.DesignerMetaFlags
      Passed on as a value: Qt reads the C++
      qdesigner_internal::DesignerMetaFlags, which stays Python's own.
    """
    #  qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue(int
    #      v, const DesignerMetaFlags &mf)
    self._noteCreation(PropertySheetFlagValue, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22PropertySheetFlagValueC1EiRKNS_17De'
        'signerMetaFlagsE',
        v, self._valueOf(mf),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-propertysheetflagvalue.html
    """
    #  qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue()
    self._noteCreation(PropertySheetFlagValue, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22PropertySheetFlagValueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PropertySheetFlagValue) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::PropertySheetFlagValue::PropertySheetFlagValue(const
    qdesigner_internal::PropertySheetFlagValue &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-propertysheetflagvalue.html

    Parameters
    ----------

    other : PropertySheetFlagValue
      Passed on as a value: Qt reads the C++
      qdesigner_internal::PropertySheetFlagValue, which stays Python's own.
    """
    #  qdesigner_internal::PropertySheetFlagValue::
    #      PropertySheetFlagValue(const
    #      qdesigner_internal::PropertySheetFlagValue &other)
    self._noteCreation(PropertySheetFlagValue, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22PropertySheetFlagValueC1ERKS0_',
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
