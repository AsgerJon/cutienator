"""
DeferredQPropertyBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DeferredQPropertyBinding to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DeferredQPropertyBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DeferredQPropertyBinding: a plain Python object
  standing in front of one C++ DeferredQPropertyBinding.

  C++ hands a DeferredQPropertyBinding around as a copy, so every C++
  DeferredQPropertyBinding behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's DeferredQPropertyBinding yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  DeferredQPropertyBinding that Python can read are attributes, 3 in all:
  'target', 'properyIndex', 'binding'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DeferredQPropertyBinding::~DeferredQPropertyBinding()': the
    destructor: Python removes its C++ DeferredQPropertyBinding by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ DeferredQPropertyBinding is created at the first use, not by
    'DeferredQPropertyBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DeferredQPropertyBinding back gives a copy the ritual
    made for Python, in a new cute DeferredQPropertyBinding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DeferredQPropertyBinding'

  #  Qt's '~DeferredQPropertyBinding()'. Naming it makes this a value class:
  #  Python owns every C++ DeferredQPropertyBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24DeferredQPropertyBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DeferredQPropertyBinding, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  target = Field()
  properyIndex = Field()
  binding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * DeferredQPropertyBinding::target'.
    """
    #  reads the data member QObject * DeferredQPropertyBinding::target
    address = self.uglySide.call(
        'ritual_get_24DeferredQPropertyBinding6target',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @properyIndex.GET
  def _getProperyIndex(self) -> int:
    """
    Reads Qt's data member 'int DeferredQPropertyBinding::properyIndex'.
    """
    #  reads the data member int DeferredQPropertyBinding::properyIndex
    return self.uglySide.call(
        'ritual_get_24DeferredQPropertyBinding12properyIndex',
    )

  @binding.GET
  def _getBinding(self) -> QUntypedPropertyBinding:
    """
    Reads Qt's data member 'QUntypedPropertyBinding
    DeferredQPropertyBinding::binding' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DeferredQPropertyBinding. It keeps this object alive while it is held.
    """
    #  reads the data member QUntypedPropertyBinding
    #      DeferredQPropertyBinding::binding
    address = self.uglySide.call(
        'ritual_get_24DeferredQPropertyBinding7binding',
    )
    from ..QtCore import QUntypedPropertyBinding
    return QUntypedPropertyBinding._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.SET
  def _setTarget(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * DeferredQPropertyBinding::target'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('target', value, QObject, NoneType)
    #  writes the data member QObject * DeferredQPropertyBinding::target
    self.uglySide.call(
        'ritual_set_24DeferredQPropertyBinding6target',
        self._addressOf(value, 'QObject'),
    )

  @properyIndex.SET
  def _setProperyIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int DeferredQPropertyBinding::properyIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('properyIndex', value, int)
    #  writes the data member int DeferredQPropertyBinding::properyIndex
    self.uglySide.call(
        'ritual_set_24DeferredQPropertyBinding12properyIndex', value,
    )

  @binding.SET
  def _setBinding(self, value: QUntypedPropertyBinding) -> None:
    """
    Writes Qt's data member 'QUntypedPropertyBinding
    DeferredQPropertyBinding::binding'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QUntypedPropertyBinding
    if not isinstance(value, QUntypedPropertyBinding):
      raise TypeException('binding', value, QUntypedPropertyBinding)
    #  writes the data member QUntypedPropertyBinding
    #      DeferredQPropertyBinding::binding
    self.uglySide.call(
        'ritual_set_24DeferredQPropertyBinding7binding',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DeferredQPropertyBinding:
    """
    Gives a new DeferredQPropertyBinding made by Qt's copy constructor: a C++
    DeferredQPropertyBinding of its own, which Python owns, holding what this
    one holds.
    """
    return DeferredQPropertyBinding(self)

  def __deepcopy__(self, memo: dict) -> DeferredQPropertyBinding:
    """As '__copy__': C++ copies a DeferredQPropertyBinding whole."""
    return DeferredQPropertyBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'DeferredQPropertyBinding::DeferredQPropertyBinding()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/deferredqpropertybinding.html
    """
    #  DeferredQPropertyBinding::DeferredQPropertyBinding()
    self._noteCreation(DeferredQPropertyBinding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN24DeferredQPropertyBindingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DeferredQPropertyBinding) -> None:
    """
    Notes what was given, for Qt's
    'DeferredQPropertyBinding::DeferredQPropertyBinding(const
    DeferredQPropertyBinding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/deferredqpropertybinding.html

    Parameters
    ----------

    other : DeferredQPropertyBinding
      Passed on as a value: Qt reads the C++ DeferredQPropertyBinding, which
      stays Python's own.
    """
    #  DeferredQPropertyBinding::DeferredQPropertyBinding(const
    #      DeferredQPropertyBinding &other)
    self._noteCreation(DeferredQPropertyBinding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN24DeferredQPropertyBindingC1ERKS_',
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


#  Qt's 'QList<DeferredQPropertyBinding>': the list of
#  DeferredQPropertyBinding, which 'QList[DeferredQPropertyBinding]' gives.
#  It is made here, so that there is one as soon as there can be a
#  DeferredQPropertyBinding.
QList.createSpecialization(
    DeferredQPropertyBinding, 'value',
    make='ritual_list_make_DeferredQPropertyBinding',
    add='ritual_list_add_DeferredQPropertyBinding',
    size='ritual_list_size_DeferredQPropertyBinding',
    at='ritual_list_at_DeferredQPropertyBinding',
    drop='ritual_list_drop_DeferredQPropertyBinding',
)
