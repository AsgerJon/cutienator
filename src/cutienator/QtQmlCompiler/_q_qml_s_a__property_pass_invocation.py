"""
QQmlSA::PropertyPassInvocation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlSA::PropertyPassInvocation to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class PropertyPassInvocation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::PropertyPassInvocation: a plain Python object
  standing in front of one C++ QQmlSA::PropertyPassInvocation.

  C++ hands a QQmlSA::PropertyPassInvocation around as a copy, so every C++
  QQmlSA::PropertyPassInvocation behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlSA::PropertyPassInvocation yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlSA::PropertyPassInvocation that Python can read are attributes, 3 in
  all: 'property', 'pass_', 'allowInheritance'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlSA::PropertyPassInvocation::~PropertyPassInvocation()': the
    destructor: Python removes its C++ QQmlSA::PropertyPassInvocation by it,
    and has no other use for it.
  - Qt's 'writes the data member std::shared_ptr<QQmlSA::PropertyPass>
    QQmlSA::PropertyPassInvocation::pass': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlSA::PropertyPassInvocation is created at the first use, not
    by 'QQmlSA::PropertyPassInvocation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSA::PropertyPassInvocation back gives a copy the
    ritual made for Python, in a new cute QQmlSA::PropertyPassInvocation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::PropertyPassInvocation'

  #  Qt's '~QQmlSA::PropertyPassInvocation()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlSA::PropertyPassInvocation behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlSA22PropertyPassInvocationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSA::PropertyPassInvocation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  property = Field()
  pass_ = Field()
  allowInheritance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.GET
  def _getProperty(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlSA::PropertyPassInvocation::property'.
    """
    #  reads the data member QString QQmlSA::PropertyPassInvocation::property
    return self.uglySide.call(
        'ritual_get_6QQmlSA22PropertyPassInvocation8property',
    )

  @pass_.GET
  def _getPass_(self) -> Optional[QQmlSA.PropertyPass]:
    """
    Reads Qt's data member 'std::shared_ptr<QQmlSA::PropertyPass>
    QQmlSA::PropertyPassInvocation::pass'.
    """
    #  reads the data member std::shared_ptr<QQmlSA::PropertyPass>
    #      QQmlSA::PropertyPassInvocation::pass
    address = self.uglySide.call(
        'ritual_get_6QQmlSA22PropertyPassInvocation4pass',
    )
    return QQmlSA.PropertyPass._cuteShared(
        address,
        'QtQmlCompiler',
        'QQmlSA_PropertyPassInvocation__ssp_QQmlSA_PropertyPass')

  @allowInheritance.GET
  def _getAllowInheritance(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlSA::PropertyPassInvocation::allowInheritance'.
    """
    #  reads the data member bool
    #      QQmlSA::PropertyPassInvocation::allowInheritance
    return self.uglySide.call(
        'ritual_get_6QQmlSA22PropertyPassInvocation16allowInheritance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.SET
  def _setProperty(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlSA::PropertyPassInvocation::property'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('property', value, str)
    #  writes the data member QString
    #      QQmlSA::PropertyPassInvocation::property
    self.uglySide.call(
        'ritual_set_6QQmlSA22PropertyPassInvocation8property', value,
    )

  @allowInheritance.SET
  def _setAllowInheritance(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlSA::PropertyPassInvocation::allowInheritance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowInheritance', value, bool)
    #  writes the data member bool
    #      QQmlSA::PropertyPassInvocation::allowInheritance
    self.uglySide.call(
        'ritual_set_6QQmlSA22PropertyPassInvocation16allowInheritance',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PropertyPassInvocation:
    """
    Gives a new QQmlSA::PropertyPassInvocation made by Qt's copy constructor:
    a C++ QQmlSA::PropertyPassInvocation of its own, which Python owns,
    holding what this one holds.
    """
    return PropertyPassInvocation(self)

  def __deepcopy__(self, memo: dict) -> PropertyPassInvocation:
    """As '__copy__': C++ copies a QQmlSA::PropertyPassInvocation whole."""
    return PropertyPassInvocation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::PropertyPassInvocation::PropertyPassInvocation()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassinvocation.html
    """
    #  QQmlSA::PropertyPassInvocation::PropertyPassInvocation()
    self._noteCreation(PropertyPassInvocation, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA22PropertyPassInvocationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PropertyPassInvocation) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::PropertyPassInvocation::PropertyPassInvocation(const
    QQmlSA::PropertyPassInvocation &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassinvocation.html

    Parameters
    ----------

    other : PropertyPassInvocation
      Passed on as a value: Qt reads the C++ QQmlSA::PropertyPassInvocation,
      which stays Python's own.
    """
    #  QQmlSA::PropertyPassInvocation::PropertyPassInvocation(const
    #      QQmlSA::PropertyPassInvocation &other)
    self._noteCreation(PropertyPassInvocation, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA22PropertyPassInvocationC1ERKS0_',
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
