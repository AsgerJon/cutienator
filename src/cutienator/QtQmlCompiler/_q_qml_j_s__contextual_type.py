"""
QQmlJS::ContextualType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscontextualtypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJS::ContextualType to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ContextualType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::ContextualType: a plain Python object
  standing in front of one C++ QQmlJS::ContextualType.

  C++ hands a QQmlJS::ContextualType around as a copy, so every C++
  QQmlJS::ContextualType behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlJS::ContextualType yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQmlJS::ContextualType
  that Python can read are attributes, 1 in all: 'm_precedence'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::ContextualType::ContextualType(const QQmlJSScope::ConstPtr
    &type, QTypeRevision revision, quint8 precedence)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'QQmlJS::ContextualType::~ContextualType()': the destructor: Python
    removes its C++ QQmlJS::ContextualType by it, and has no other use for
    it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QQmlJS::ContextualType is created at the first use, not by
    'QQmlJS::ContextualType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::ContextualType back gives a copy the ritual
    made for Python, in a new cute QQmlJS::ContextualType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::ContextualType'

  #  Qt's '~QQmlJS::ContextualType()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::ContextualType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS14ContextualTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::ContextualType, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_precedence = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_precedence.GET
  def _getM_precedence(self) -> int:
    """
    Reads Qt's data member 'quint8 QQmlJS::ContextualType::m_precedence'.
    """
    #  reads the data member quint8 QQmlJS::ContextualType::m_precedence
    return self.uglySide.call(
        'ritual_get_6QQmlJS14ContextualType12m_precedence',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_precedence.SET
  def _setM_precedence(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QQmlJS::ContextualType::m_precedence'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_precedence', value, int)
    #  writes the data member quint8 QQmlJS::ContextualType::m_precedence
    self.uglySide.call(
        'ritual_set_6QQmlJS14ContextualType12m_precedence', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ContextualType:
    """
    Gives a new QQmlJS::ContextualType made by Qt's copy constructor: a C++
    QQmlJS::ContextualType of its own, which Python owns, holding what this
    one holds.
    """
    return ContextualType(self)

  def __deepcopy__(self, memo: dict) -> ContextualType:
    """As '__copy__': C++ copies a QQmlJS::ContextualType whole."""
    return ContextualType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::ContextualType::ContextualType()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-contextualtype.html#ContextualType
    """
    #  QQmlJS::ContextualType::ContextualType()
    self._noteCreation(ContextualType, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS14ContextualTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ContextualType) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::ContextualType::ContextualType(const QQmlJS::ContextualType
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-contextualtype.html#ContextualType

    Parameters
    ----------

    other : ContextualType
      Passed on as a value: Qt reads the C++ QQmlJS::ContextualType, which
      stays Python's own.
    """
    #  QQmlJS::ContextualType::ContextualType(const QQmlJS::ContextualType
    #      &other)
    self._noteCreation(ContextualType, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS14ContextualTypeC1ERKS0_',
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
