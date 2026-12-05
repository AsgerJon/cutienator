"""
Qt3DCore::JobId binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DCore::JobId to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class JobId(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::JobId: a plain Python object standing in
  front of one C++ Qt3DCore::JobId.

  C++ hands a Qt3DCore::JobId around as a copy, so every C++ Qt3DCore::JobId
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::JobId yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's Qt3DCore::JobId that Python
  can read are attributes, 1 in all: 'id'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::JobId::~JobId()': the destructor: Python removes its C++
    Qt3DCore::JobId by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::JobId is created at the first use, not by
    'Qt3DCore::JobId(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::JobId back gives a copy the ritual made for
    Python, in a new cute Qt3DCore::JobId.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::JobId'

  #  Qt's '~Qt3DCore::JobId()'. Naming it makes this a value class: Python
  #  owns every C++ Qt3DCore::JobId behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore5JobIdD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::JobId, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'quint64 Qt3DCore::JobId::id'.
    """
    #  reads the data member quint64 Qt3DCore::JobId::id
    return self.uglySide.call('ritual_get_8Qt3DCore5JobId2id')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 Qt3DCore::JobId::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member quint64 Qt3DCore::JobId::id
    self.uglySide.call('ritual_set_8Qt3DCore5JobId2id', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> JobId:
    """
    Gives a new Qt3DCore::JobId made by Qt's copy constructor: a C++
    Qt3DCore::JobId of its own, which Python owns, holding what this one
    holds.
    """
    return JobId(self)

  def __deepcopy__(self, memo: dict) -> JobId:
    """As '__copy__': C++ copies a Qt3DCore::JobId whole."""
    return JobId(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::JobId::JobId()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-jobid.html#JobId
    """
    #  Qt3DCore::JobId::JobId()
    self._noteCreation(JobId, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore5JobIdC1Ev',
    ))

  @overload(int, int)
  def __init__(self, t: int, i: int) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::JobId::JobId(quint32 t, quint32
    i)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-jobid.html#JobId

    Parameters
    ----------

    t : int
      Passed on as it is.

    i : int
      Passed on as it is.
    """
    #  Qt3DCore::JobId::JobId(quint32 t, quint32 i)
    self._noteCreation(JobId, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore5JobIdC1Ejj', t, i,
    ))

  @overload(THIS)
  def __init__(self, other: JobId) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::JobId::JobId(const
    Qt3DCore::JobId &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-jobid.html#JobId

    Parameters
    ----------

    other : JobId
      Passed on as a value: Qt reads the C++ Qt3DCore::JobId, which stays
      Python's own.
    """
    #  Qt3DCore::JobId::JobId(const Qt3DCore::JobId &other)
    self._noteCreation(JobId, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore5JobIdC1ERKS0_', self._valueOf(other),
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
