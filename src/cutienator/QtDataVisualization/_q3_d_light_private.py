"""
Q3DLightPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dlight_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Q3DLightPrivate to be private: it declares the class in a header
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

  from . import Q3DLight
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Q3DLight = WAIT['Q3DLight']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Q3DLightPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Q3DLightPrivate: a plain Python object standing in
  front of one C++ Q3DLightPrivate.

  C++ hands a Q3DLightPrivate around as a copy, so every C++ Q3DLightPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Q3DLightPrivate that has a ritual and that Python
  can call so far, 1 name in all: 'sync'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's Q3DLightPrivate that Python
  can read are attributes, 2 in all: 'q_ptr', 'm_automaticLight'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Q3DLightPrivate::~Q3DLightPrivate()': the destructor: Python
    removes its C++ Q3DLightPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Q3DLightPrivate is created at the first use, not by
    'Q3DLightPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Q3DLightPrivate back gives a copy the ritual made for
    Python, in a new cute Q3DLightPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DLightPrivate'

  #  What C++ makes a Q3DLightPrivate of, unasked, where a Q3DLightPrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a Q3DLightPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Q3DLight',)

  #  Qt's '~Q3DLightPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ Q3DLightPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15Q3DLightPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DLightPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_automaticLight = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[Q3DLight]:
    """
    Reads Qt's data member 'Q3DLight * Q3DLightPrivate::q_ptr'.
    """
    #  reads the data member Q3DLight * Q3DLightPrivate::q_ptr
    address = self.uglySide.call('ritual_get_15Q3DLightPrivate5q_ptr')
    from . import Q3DLight
    return Q3DLight._cuteAt(address)

  @m_automaticLight.GET
  def _getM_automaticLight(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DLightPrivate::m_automaticLight'.
    """
    #  reads the data member bool Q3DLightPrivate::m_automaticLight
    return self.uglySide.call(
        'ritual_get_15Q3DLightPrivate16m_automaticLight',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: Q3DLight) -> None:
    """
    Writes Qt's data member 'Q3DLight * Q3DLightPrivate::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import Q3DLight
    if not isinstance(value, (Q3DLight, NoneType)):
      raise TypeException('q_ptr', value, Q3DLight, NoneType)
    #  writes the data member Q3DLight * Q3DLightPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_15Q3DLightPrivate5q_ptr', self._addressOf(value),
    )

  @m_automaticLight.SET
  def _setM_automaticLight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DLightPrivate::m_automaticLight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_automaticLight', value, bool)
    #  writes the data member bool Q3DLightPrivate::m_automaticLight
    self.uglySide.call(
        'ritual_set_15Q3DLightPrivate16m_automaticLight', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Q3DLightPrivate:
    """
    Gives a new Q3DLightPrivate made by Qt's copy constructor: a C++
    Q3DLightPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return Q3DLightPrivate(self)

  def __deepcopy__(self, memo: dict) -> Q3DLightPrivate:
    """As '__copy__': C++ copies a Q3DLightPrivate whole."""
    return Q3DLightPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Q3DLight)
  @overload(NoneType)
  def __init__(self, q: Optional[Q3DLight]) -> None:
    """
    Notes what was given, for Qt's 'Q3DLightPrivate::Q3DLightPrivate(Q3DLight
    *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dlightprivate.html#Q3DLightPrivate

    Parameters
    ----------

    q : Optional[Q3DLight]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Q3DLightPrivate::Q3DLightPrivate(Q3DLight *q)
    self._noteCreation(Q3DLightPrivate, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN15Q3DLightPrivateC1EP8Q3DLight',
        self._addressOf(q),
    ))

  @overload(THIS)
  def __init__(self, other: Q3DLightPrivate) -> None:
    """
    Notes what was given, for Qt's 'Q3DLightPrivate::Q3DLightPrivate(const
    Q3DLightPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dlightprivate.html#Q3DLightPrivate

    Parameters
    ----------

    other : Q3DLightPrivate
      Passed on as a value: Qt reads the C++ Q3DLightPrivate, which stays
      Python's own.
    """
    #  Q3DLightPrivate::Q3DLightPrivate(const Q3DLightPrivate &other)
    self._noteCreation(Q3DLightPrivate, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN15Q3DLightPrivateC1ERKS_',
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

  @overload(Q3DLight)
  def sync(self, other: Q3DLight) -> None:
    """
    Calls Qt's 'void Q3DLightPrivate::sync(Q3DLight &other)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dlightprivate.html#sync

    Parameters
    ----------

    other : Q3DLight
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Q3DLightPrivate::sync(Q3DLight &other)
    self.uglySide.call(
        'ritual_ZN15Q3DLightPrivate4syncER8Q3DLight', self._addressOf(other),
    )
