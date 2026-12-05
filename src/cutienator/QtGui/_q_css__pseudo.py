"""
QCss::Pseudo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::Pseudo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class Pseudo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::Pseudo: a plain Python object standing in front
  of one C++ QCss::Pseudo.

  C++ hands a QCss::Pseudo around as a copy, so every C++ QCss::Pseudo behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::Pseudo yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::Pseudo that Python can
  read are attributes, 4 in all: 'type', 'name', 'function', 'negated'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::Pseudo::~Pseudo()': the destructor: Python removes its C++
    QCss::Pseudo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::Pseudo is created at the first use, not by
    'QCss::Pseudo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::Pseudo back gives a copy the ritual made for
    Python, in a new cute QCss::Pseudo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::Pseudo'

  #  Qt's '~QCss::Pseudo()'. Naming it makes this a value class: Python owns
  #  every C++ QCss::Pseudo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss6PseudoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::Pseudo, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  type = Field()
  name = Field()
  function = Field()
  negated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'quint64 QCss::Pseudo::type'.
    """
    #  reads the data member quint64 QCss::Pseudo::type
    return self.uglySide.call('ritual_get_4QCss6Pseudo4type')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QCss::Pseudo::name'.
    """
    #  reads the data member QString QCss::Pseudo::name
    return self.uglySide.call('ritual_get_4QCss6Pseudo4name')

  @function.GET
  def _getFunction(self) -> str:
    """
    Reads Qt's data member 'QString QCss::Pseudo::function'.
    """
    #  reads the data member QString QCss::Pseudo::function
    return self.uglySide.call('ritual_get_4QCss6Pseudo8function')

  @negated.GET
  def _getNegated(self) -> bool:
    """
    Reads Qt's data member 'bool QCss::Pseudo::negated'.
    """
    #  reads the data member bool QCss::Pseudo::negated
    return self.uglySide.call('ritual_get_4QCss6Pseudo7negated')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QCss::Pseudo::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member quint64 QCss::Pseudo::type
    self.uglySide.call('ritual_set_4QCss6Pseudo4type', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::Pseudo::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QCss::Pseudo::name
    self.uglySide.call('ritual_set_4QCss6Pseudo4name', value)

  @function.SET
  def _setFunction(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::Pseudo::function'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('function', value, str)
    #  writes the data member QString QCss::Pseudo::function
    self.uglySide.call('ritual_set_4QCss6Pseudo8function', value)

  @negated.SET
  def _setNegated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCss::Pseudo::negated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('negated', value, bool)
    #  writes the data member bool QCss::Pseudo::negated
    self.uglySide.call('ritual_set_4QCss6Pseudo7negated', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Pseudo:
    """
    Gives a new QCss::Pseudo made by Qt's copy constructor: a C++
    QCss::Pseudo of its own, which Python owns, holding what this one holds.
    """
    return Pseudo(self)

  def __deepcopy__(self, memo: dict) -> Pseudo:
    """As '__copy__': C++ copies a QCss::Pseudo whole."""
    return Pseudo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::Pseudo::Pseudo()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-pseudo.html#Pseudo
    """
    #  QCss::Pseudo::Pseudo()
    self._noteCreation(Pseudo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss6PseudoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Pseudo) -> None:
    """
    Notes what was given, for Qt's 'QCss::Pseudo::Pseudo(const QCss::Pseudo
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-pseudo.html#Pseudo

    Parameters
    ----------

    other : Pseudo
      Passed on as a value: Qt reads the C++ QCss::Pseudo, which stays
      Python's own.
    """
    #  QCss::Pseudo::Pseudo(const QCss::Pseudo &other)
    self._noteCreation(Pseudo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss6PseudoC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::Pseudo>': the list of QCss::Pseudo, which
#  'QList[Pseudo]' gives. It is made here, so that there is one as soon as
#  there can be a QCss::Pseudo.
QList.createSpecialization(
    Pseudo, 'value',
    make='ritual_list_make_QCss__Pseudo',
    add='ritual_list_add_QCss__Pseudo',
    size='ritual_list_size_QCss__Pseudo',
    at='ritual_list_at_QCss__Pseudo',
    drop='ritual_list_drop_QCss__Pseudo',
)
