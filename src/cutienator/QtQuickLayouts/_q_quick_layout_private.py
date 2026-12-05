"""
QQuickLayoutPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquicklayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickLayoutPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickLayout


class QQuickLayoutPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLayoutPrivate: a plain Python object standing
  in front of one C++ QQuickLayoutPrivate.

  What exists
  -----------

  Every function of Qt's QQuickLayoutPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'applySizeHints'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickLayoutPrivate that Python can read are attributes, 5 in all:
  'm_dirty', 'm_dirtyArrangement', 'm_isReady', 'm_disableRearrange',
  'm_hasItemChangeListeners'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickLayout *QQuickLayoutPrivate::q_func() const': takes in
    Python what 'QQuickLayout *QQuickLayoutPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickLayoutPrivate is created at the first use, not by
    'QQuickLayoutPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLayoutPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLayoutPrivate'

  #  A C++ QQuickLayoutPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickLayoutPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLayoutPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dirty = Field()
  m_dirtyArrangement = Field()
  m_isReady = Field()
  m_disableRearrange = Field()
  m_hasItemChangeListeners = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirty.GET
  def _getM_dirty(self) -> int:
    """
    Reads Qt's data member 'unsigned int QQuickLayoutPrivate::m_dirty'.
    """
    #  reads the data member unsigned int QQuickLayoutPrivate::m_dirty
    return self.uglySide.call('ritual_get_19QQuickLayoutPrivate7m_dirty')

  @m_dirtyArrangement.GET
  def _getM_dirtyArrangement(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutPrivate::m_dirtyArrangement'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutPrivate::m_dirtyArrangement
    return self.uglySide.call(
        'ritual_get_19QQuickLayoutPrivate18m_dirtyArrangement',
    )

  @m_isReady.GET
  def _getM_isReady(self) -> int:
    """
    Reads Qt's data member 'unsigned int QQuickLayoutPrivate::m_isReady'.
    """
    #  reads the data member unsigned int QQuickLayoutPrivate::m_isReady
    return self.uglySide.call('ritual_get_19QQuickLayoutPrivate9m_isReady')

  @m_disableRearrange.GET
  def _getM_disableRearrange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutPrivate::m_disableRearrange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutPrivate::m_disableRearrange
    return self.uglySide.call(
        'ritual_get_19QQuickLayoutPrivate18m_disableRearrange',
    )

  @m_hasItemChangeListeners.GET
  def _getM_hasItemChangeListeners(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutPrivate::m_hasItemChangeListeners'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutPrivate::m_hasItemChangeListeners
    return self.uglySide.call(
        'ritual_get_19QQuickLayoutPrivate24m_hasItemChangeListeners',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirty.SET
  def _setM_dirty(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int QQuickLayoutPrivate::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirty', value, int)
    #  writes the data member unsigned int QQuickLayoutPrivate::m_dirty
    self.uglySide.call('ritual_set_19QQuickLayoutPrivate7m_dirty', value)

  @m_dirtyArrangement.SET
  def _setM_dirtyArrangement(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutPrivate::m_dirtyArrangement'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyArrangement', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutPrivate::m_dirtyArrangement
    self.uglySide.call(
        'ritual_set_19QQuickLayoutPrivate18m_dirtyArrangement', value,
    )

  @m_isReady.SET
  def _setM_isReady(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int QQuickLayoutPrivate::m_isReady'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isReady', value, int)
    #  writes the data member unsigned int QQuickLayoutPrivate::m_isReady
    self.uglySide.call('ritual_set_19QQuickLayoutPrivate9m_isReady', value)

  @m_disableRearrange.SET
  def _setM_disableRearrange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutPrivate::m_disableRearrange'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_disableRearrange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutPrivate::m_disableRearrange
    self.uglySide.call(
        'ritual_set_19QQuickLayoutPrivate18m_disableRearrange', value,
    )

  @m_hasItemChangeListeners.SET
  def _setM_hasItemChangeListeners(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutPrivate::m_hasItemChangeListeners'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hasItemChangeListeners', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutPrivate::m_hasItemChangeListeners
    self.uglySide.call(
        'ritual_set_19QQuickLayoutPrivate24m_hasItemChangeListeners', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickLayoutPrivate::QQuickLayoutPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklayoutprivate.html#QQuickLayoutPrivate
    """
    #  QQuickLayoutPrivate::QQuickLayoutPrivate()
    self._noteCreation(QQuickLayoutPrivate, lambda: Rituals.callFrom(
        'QtQuickLayouts', 'ritual_ZN19QQuickLayoutPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickLayout]:
    """
    Calls Qt's 'QQuickLayout *QQuickLayoutPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklayoutprivate.html#q_func

    Returns
    -------

    Optional[QQuickLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLayout *QQuickLayoutPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QQuickLayoutPrivate6q_funcEv')
    from . import QQuickLayout
    return QQuickLayout._cuteAt(address)

  def applySizeHints(self) -> None:
    """
    Calls Qt's 'void QQuickLayoutPrivate::applySizeHints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklayoutprivate.html#applySizeHints
    """
    #  void QQuickLayoutPrivate::applySizeHints() const
    self.uglySide.call('ritual_ZNK19QQuickLayoutPrivate14applySizeHintsEv')
