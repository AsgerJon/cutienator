"""
Q3DObjectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dobject_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Q3DObjectPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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

  from . import Q3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Q3DObject = WAIT['Q3DObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Q3DObjectPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Q3DObjectPrivate: a plain Python object standing in
  front of one C++ Q3DObjectPrivate.

  C++ hands a Q3DObjectPrivate around as a copy, so every C++
  Q3DObjectPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Q3DObjectPrivate yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's Q3DObjectPrivate that Python
  can read are attributes, 3 in all: 'q_ptr', 'm_position', 'm_isDirty'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Q3DObjectPrivate::~Q3DObjectPrivate()': the destructor: Python
    removes its C++ Q3DObjectPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Q3DObjectPrivate is created at the first use, not by
    'Q3DObjectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Q3DObjectPrivate back gives a copy the ritual made
    for Python, in a new cute Q3DObjectPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DObjectPrivate'

  #  What C++ makes a Q3DObjectPrivate of, unasked, where a Q3DObjectPrivate
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a Q3DObjectPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Q3DObject',)

  #  Qt's '~Q3DObjectPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ Q3DObjectPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16Q3DObjectPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DObjectPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_position = Field()
  m_isDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[Q3DObject]:
    """
    Reads Qt's data member 'Q3DObject * Q3DObjectPrivate::q_ptr'.
    """
    #  reads the data member Q3DObject * Q3DObjectPrivate::q_ptr
    address = self.uglySide.call('ritual_get_16Q3DObjectPrivate5q_ptr')
    from . import Q3DObject
    return Q3DObject._cuteAt(address)

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Q3DObjectPrivate::m_position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Q3DObjectPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D Q3DObjectPrivate::m_position
    address = self.uglySide.call('ritual_get_16Q3DObjectPrivate10m_position')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_isDirty.GET
  def _getM_isDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DObjectPrivate::m_isDirty'.
    """
    #  reads the data member bool Q3DObjectPrivate::m_isDirty
    return self.uglySide.call('ritual_get_16Q3DObjectPrivate9m_isDirty')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: Q3DObject) -> None:
    """
    Writes Qt's data member 'Q3DObject * Q3DObjectPrivate::q_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Q3DObject
    if not isinstance(value, (Q3DObject, NoneType)):
      raise TypeException('q_ptr', value, Q3DObject, NoneType)
    #  writes the data member Q3DObject * Q3DObjectPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_16Q3DObjectPrivate5q_ptr', self._addressOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Q3DObjectPrivate::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D Q3DObjectPrivate::m_position
    self.uglySide.call(
        'ritual_set_16Q3DObjectPrivate10m_position', self._valueOf(value),
    )

  @m_isDirty.SET
  def _setM_isDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DObjectPrivate::m_isDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDirty', value, bool)
    #  writes the data member bool Q3DObjectPrivate::m_isDirty
    self.uglySide.call('ritual_set_16Q3DObjectPrivate9m_isDirty', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Q3DObjectPrivate:
    """
    Gives a new Q3DObjectPrivate made by Qt's copy constructor: a C++
    Q3DObjectPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return Q3DObjectPrivate(self)

  def __deepcopy__(self, memo: dict) -> Q3DObjectPrivate:
    """As '__copy__': C++ copies a Q3DObjectPrivate whole."""
    return Q3DObjectPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Q3DObject)
  @overload(NoneType)
  def __init__(self, q: Optional[Q3DObject]) -> None:
    """
    Notes what was given, for Qt's
    'Q3DObjectPrivate::Q3DObjectPrivate(Q3DObject *q)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dobjectprivate.html#Q3DObjectPrivate

    Parameters
    ----------

    q : Optional[Q3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Q3DObjectPrivate::Q3DObjectPrivate(Q3DObject *q)
    self._noteCreation(Q3DObjectPrivate, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN16Q3DObjectPrivateC1EP9Q3DObject',
        self._addressOf(q),
    ))

  @overload(THIS)
  def __init__(self, other: Q3DObjectPrivate) -> None:
    """
    Notes what was given, for Qt's 'Q3DObjectPrivate::Q3DObjectPrivate(const
    Q3DObjectPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dobjectprivate.html#Q3DObjectPrivate

    Parameters
    ----------

    other : Q3DObjectPrivate
      Passed on as a value: Qt reads the C++ Q3DObjectPrivate, which stays
      Python's own.
    """
    #  Q3DObjectPrivate::Q3DObjectPrivate(const Q3DObjectPrivate &other)
    self._noteCreation(Q3DObjectPrivate, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN16Q3DObjectPrivateC1ERKS_',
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
