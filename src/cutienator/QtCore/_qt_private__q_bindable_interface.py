"""
QtPrivate::QBindableInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QBindableInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QBindableInterface: a plain Python object
  standing in front of one C++ QtPrivate::QBindableInterface.

  C++ hands a QtPrivate::QBindableInterface around as a copy, so every C++
  QtPrivate::QBindableInterface behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::QBindableInterface yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::QBindableInterface that Python can read are attributes, 7 in
  all: 'getter', 'setter', 'getBinding', 'setBinding', 'makeBinding',
  'setObserver', 'metaType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QBindableInterface::~QBindableInterface()': the
    destructor: Python removes its C++ QtPrivate::QBindableInterface by it,
    and has no other use for it.
  - Qt's 'writes the data member Getter
    QtPrivate::QBindableInterface::getter': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member Setter
    QtPrivate::QBindableInterface::setter': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member BindingGetter
    QtPrivate::QBindableInterface::getBinding': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member BindingSetter
    QtPrivate::QBindableInterface::setBinding': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member MakeBinding
    QtPrivate::QBindableInterface::makeBinding': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member SetObserver
    QtPrivate::QBindableInterface::setObserver': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member GetMetaType
    QtPrivate::QBindableInterface::metaType': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtPrivate::QBindableInterface is created at the first use, not by
    'QtPrivate::QBindableInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QBindableInterface back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QBindableInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QBindableInterface'

  #  Qt's '~QtPrivate::QBindableInterface()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QBindableInterface behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate18QBindableInterfaceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QBindableInterface, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  getter = Field()
  setter = Field()
  getBinding = Field()
  setBinding = Field()
  makeBinding = Field()
  setObserver = Field()
  metaType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @getter.GET
  def _getGetter(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QBindableInterface::Getter
    QtPrivate::QBindableInterface::getter'.
    """
    #  reads the data member Getter QtPrivate::QBindableInterface::getter
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QBindableInterface6getter',
    )

  @setter.GET
  def _getSetter(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QBindableInterface::Setter
    QtPrivate::QBindableInterface::setter'.
    """
    #  reads the data member Setter QtPrivate::QBindableInterface::setter
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QBindableInterface6setter',
    )

  @getBinding.GET
  def _getGetBinding(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QBindableInterface::BindingGetter
    QtPrivate::QBindableInterface::getBinding'.
    """
    #  reads the data member BindingGetter
    #      QtPrivate::QBindableInterface::getBinding
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QBindableInterface10getBinding',
    )

  @setBinding.GET
  def _getSetBinding(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QBindableInterface::BindingSetter
    QtPrivate::QBindableInterface::setBinding'.
    """
    #  reads the data member BindingSetter
    #      QtPrivate::QBindableInterface::setBinding
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QBindableInterface10setBinding',
    )

  @makeBinding.GET
  def _getMakeBinding(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QBindableInterface::MakeBinding
    QtPrivate::QBindableInterface::makeBinding'.
    """
    #  reads the data member MakeBinding
    #      QtPrivate::QBindableInterface::makeBinding
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QBindableInterface11makeBinding',
    )

  @setObserver.GET
  def _getSetObserver(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QBindableInterface::SetObserver
    QtPrivate::QBindableInterface::setObserver'.
    """
    #  reads the data member SetObserver
    #      QtPrivate::QBindableInterface::setObserver
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QBindableInterface11setObserver',
    )

  @metaType.GET
  def _getMetaType(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QBindableInterface::GetMetaType
    QtPrivate::QBindableInterface::metaType'.
    """
    #  reads the data member GetMetaType
    #      QtPrivate::QBindableInterface::metaType
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QBindableInterface8metaType',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBindableInterface:
    """
    Gives a new QtPrivate::QBindableInterface made by Qt's copy constructor:
    a C++ QtPrivate::QBindableInterface of its own, which Python owns,
    holding what this one holds.
    """
    return QBindableInterface(self)

  def __deepcopy__(self, memo: dict) -> QBindableInterface:
    """As '__copy__': C++ copies a QtPrivate::QBindableInterface whole."""
    return QBindableInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QBindableInterface::QBindableInterface()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qbindableinterface.html
    """
    #  QtPrivate::QBindableInterface::QBindableInterface()
    self._noteCreation(QBindableInterface, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18QBindableInterfaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBindableInterface) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QBindableInterface::QBindableInterface(const
    QtPrivate::QBindableInterface &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qbindableinterface.html

    Parameters
    ----------

    other : QBindableInterface
      Passed on as a value: Qt reads the C++ QtPrivate::QBindableInterface,
      which stays Python's own.
    """
    #  QtPrivate::QBindableInterface::QBindableInterface(const
    #      QtPrivate::QBindableInterface &other)
    self._noteCreation(QBindableInterface, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18QBindableInterfaceC1ERKS0_',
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
