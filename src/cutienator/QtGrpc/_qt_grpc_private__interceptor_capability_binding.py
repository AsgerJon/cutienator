"""
QtGrpcPrivate::InterceptorCapabilityBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class InterceptorCapabilityBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtGrpcPrivate::InterceptorCapabilityBinding: a plain
  Python object standing in front of one C++
  QtGrpcPrivate::InterceptorCapabilityBinding.

  C++ hands a QtGrpcPrivate::InterceptorCapabilityBinding around as a copy,
  so every C++ QtGrpcPrivate::InterceptorCapabilityBinding behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtGrpcPrivate::InterceptorCapabilityBinding yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtGrpcPrivate::InterceptorCapabilityBinding that Python can read are
  attributes, 2 in all: 'capability', 'interface'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtGrpcPrivate::InterceptorCapabilityBinding::
    ~InterceptorCapabilityBinding()': the destructor: Python removes its C++
    QtGrpcPrivate::InterceptorCapabilityBinding by it, and has no other use
    for it.
  - Qt's 'writes the data member void *
    QtGrpcPrivate::InterceptorCapabilityBinding::interface': a data member of
    a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtGrpcPrivate::InterceptorCapabilityBinding is created at the
    first use, not by 'QtGrpcPrivate::InterceptorCapabilityBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtGrpcPrivate::InterceptorCapabilityBinding back
    gives a copy the ritual made for Python, in a new cute
    QtGrpcPrivate::InterceptorCapabilityBinding.
  - Each name of Qt's QtGrpcPrivate::InterceptorCapabilityBinding that has no
    cute function yet, 'extractFrom', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtGrpcPrivate::InterceptorCapabilityBinding'

  #  Qt's '~QtGrpcPrivate::InterceptorCapabilityBinding()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtGrpcPrivate::InterceptorCapabilityBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGrpcPrivate::InterceptorCapabilityBinding,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  capability = Field()
  interface = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @capability.GET
  def _getCapability(self) -> QtGrpc.InterceptorCapability:
    """
    Reads Qt's data member 'QtGrpc::InterceptorCapability
    QtGrpcPrivate::InterceptorCapabilityBinding::capability'.
    """
    #  reads the data member QtGrpc::InterceptorCapability
    #      QtGrpcPrivate::InterceptorCapabilityBinding::capability
    return QtGrpc.InterceptorCapability(self.uglySide.call(
        'ritual_get_13QtGrpcPrivate28InterceptorCapabilityBinding10capabili'
        'ty',
    ))

  @interface.GET
  def _getInterface(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QtGrpcPrivate::InterceptorCapabilityBinding::interface'.
    """
    #  reads the data member void *
    #      QtGrpcPrivate::InterceptorCapabilityBinding::interface
    return self.uglySide.call(
        'ritual_get_13QtGrpcPrivate28InterceptorCapabilityBinding9interface',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @capability.SET
  def _setCapability(self, value: QtGrpc.InterceptorCapability) -> None:
    """
    Writes Qt's data member 'QtGrpc::InterceptorCapability
    QtGrpcPrivate::InterceptorCapabilityBinding::capability'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtGrpc.InterceptorCapability):
      raise TypeException('capability', value, QtGrpc.InterceptorCapability)
    #  writes the data member QtGrpc::InterceptorCapability
    #      QtGrpcPrivate::InterceptorCapabilityBinding::capability
    self.uglySide.call(
        'ritual_set_13QtGrpcPrivate28InterceptorCapabilityBinding10capabili'
        'ty',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InterceptorCapabilityBinding:
    """
    Gives a new QtGrpcPrivate::InterceptorCapabilityBinding made by Qt's copy
    constructor: a C++ QtGrpcPrivate::InterceptorCapabilityBinding of its
    own, which Python owns, holding what this one holds.
    """
    return InterceptorCapabilityBinding(self)

  def __deepcopy__(self, memo: dict) -> InterceptorCapabilityBinding:
    """As '__copy__': C++ copies a QtGrpcPrivate::InterceptorCapabilityBinding whole."""
    return InterceptorCapabilityBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtGrpcPrivate::InterceptorCapabilityBinding::
    InterceptorCapabilityBinding()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpcprivate-interceptorcapabilitybinding.html
    """
    #  QtGrpcPrivate::InterceptorCapabilityBinding::
    #      InterceptorCapabilityBinding()
    self._noteCreation(
        InterceptorCapabilityBinding, lambda: Rituals.callFrom(
            'QtGrpc',
            'ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: InterceptorCapabilityBinding) -> None:
    """
    Notes what was given, for Qt's
    'QtGrpcPrivate::InterceptorCapabilityBinding::
    InterceptorCapabilityBinding(const
    QtGrpcPrivate::InterceptorCapabilityBinding &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpcprivate-interceptorcapabilitybinding.html

    Parameters
    ----------

    other : InterceptorCapabilityBinding
      Passed on as a value: Qt reads the C++
      QtGrpcPrivate::InterceptorCapabilityBinding, which stays Python's own.
    """
    #  QtGrpcPrivate::InterceptorCapabilityBinding::
    #      InterceptorCapabilityBinding(const
    #      QtGrpcPrivate::InterceptorCapabilityBinding &other)
    self._noteCreation(
        InterceptorCapabilityBinding, lambda: Rituals.callFrom(
            'QtGrpc',
            'ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingC1ERKS0_',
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

  @staticmethod
  def extractFrom(*__, **_) -> Never:
    """
    Qt's 'QtGrpcPrivate::InterceptorCapabilityBinding::extractFrom': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtGrpcPrivate.InterceptorCapabilityBinding.extractFrom' has no "
        "cute function yet. Qt's "
        "'QtGrpcPrivate::InterceptorCapabilityBinding::extractFrom': a "
        "template: a pattern and no single function.")
