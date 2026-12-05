"""
QUndoCommandPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qundostack_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QUndoCommandPrivate to be private: it declares the class in a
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
from ..QtCore import QList


class QUndoCommandPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUndoCommandPrivate: a plain Python object standing
  in front of one C++ QUndoCommandPrivate.

  C++ hands a QUndoCommandPrivate around as a copy, so every C++
  QUndoCommandPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QUndoCommandPrivate yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QUndoCommandPrivate that
  Python can read are attributes, 5 in all: 'child_list', 'text',
  'actionText', 'id', 'obsolete'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUndoCommandPrivate::~QUndoCommandPrivate()': the destructor:
    Python removes its C++ QUndoCommandPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QUndoCommandPrivate is created at the first use, not by
    'QUndoCommandPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUndoCommandPrivate back gives a copy the ritual made
    for Python, in a new cute QUndoCommandPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUndoCommandPrivate'

  #  Qt's '~QUndoCommandPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QUndoCommandPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QUndoCommandPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUndoCommandPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  child_list = Field()
  text = Field()
  actionText = Field()
  id = Field()
  obsolete = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @child_list.GET
  def _getChild_list(self) -> QList[QUndoCommand]:
    """
    Reads Qt's data member 'QList<QUndoCommand *>
    QUndoCommandPrivate::child_list' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QUndoCommandPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QUndoCommand *>
    #      QUndoCommandPrivate::child_list
    address = self.uglySide.call(
        'ritual_get_19QUndoCommandPrivate10child_list',
    )
    from . import QUndoCommand
    return QList[QUndoCommand]._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QUndoCommandPrivate::text'.
    """
    #  reads the data member QString QUndoCommandPrivate::text
    return self.uglySide.call('ritual_get_19QUndoCommandPrivate4text')

  @actionText.GET
  def _getActionText(self) -> str:
    """
    Reads Qt's data member 'QString QUndoCommandPrivate::actionText'.
    """
    #  reads the data member QString QUndoCommandPrivate::actionText
    return self.uglySide.call('ritual_get_19QUndoCommandPrivate10actionText')

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QUndoCommandPrivate::id'.
    """
    #  reads the data member int QUndoCommandPrivate::id
    return self.uglySide.call('ritual_get_19QUndoCommandPrivate2id')

  @obsolete.GET
  def _getObsolete(self) -> bool:
    """
    Reads Qt's data member 'bool QUndoCommandPrivate::obsolete'.
    """
    #  reads the data member bool QUndoCommandPrivate::obsolete
    return self.uglySide.call('ritual_get_19QUndoCommandPrivate8obsolete')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @child_list.SET
  def _setChild_list(self, value: QList[QUndoCommand]) -> None:
    """
    Writes Qt's data member 'QList<QUndoCommand *>
    QUndoCommandPrivate::child_list'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QUndoCommand
    if isinstance(value, (list, tuple)):
      value = QList[QUndoCommand](value)
    if not isinstance(value, QList[QUndoCommand]):
      raise TypeException('child_list', value, QList[QUndoCommand])
    #  writes the data member QList<QUndoCommand *>
    #      QUndoCommandPrivate::child_list
    self.uglySide.call(
        'ritual_set_19QUndoCommandPrivate10child_list', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QUndoCommandPrivate::text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QUndoCommandPrivate::text
    self.uglySide.call('ritual_set_19QUndoCommandPrivate4text', value)

  @actionText.SET
  def _setActionText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QUndoCommandPrivate::actionText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('actionText', value, str)
    #  writes the data member QString QUndoCommandPrivate::actionText
    self.uglySide.call('ritual_set_19QUndoCommandPrivate10actionText', value)

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUndoCommandPrivate::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QUndoCommandPrivate::id
    self.uglySide.call('ritual_set_19QUndoCommandPrivate2id', value)

  @obsolete.SET
  def _setObsolete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QUndoCommandPrivate::obsolete'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('obsolete', value, bool)
    #  writes the data member bool QUndoCommandPrivate::obsolete
    self.uglySide.call('ritual_set_19QUndoCommandPrivate8obsolete', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUndoCommandPrivate:
    """
    Gives a new QUndoCommandPrivate made by Qt's copy constructor: a C++
    QUndoCommandPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QUndoCommandPrivate(self)

  def __deepcopy__(self, memo: dict) -> QUndoCommandPrivate:
    """As '__copy__': C++ copies a QUndoCommandPrivate whole."""
    return QUndoCommandPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QUndoCommandPrivate::QUndoCommandPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qundocommandprivate.html#QUndoCommandPrivate
    """
    #  QUndoCommandPrivate::QUndoCommandPrivate()
    self._noteCreation(QUndoCommandPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QUndoCommandPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUndoCommandPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QUndoCommandPrivate::QUndoCommandPrivate(const QUndoCommandPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qundocommandprivate.html#QUndoCommandPrivate

    Parameters
    ----------

    other : QUndoCommandPrivate
      Passed on as a value: Qt reads the C++ QUndoCommandPrivate, which stays
      Python's own.
    """
    #  QUndoCommandPrivate::QUndoCommandPrivate(const QUndoCommandPrivate
    #      &other)
    self._noteCreation(QUndoCommandPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QUndoCommandPrivateC1ERKS_',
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
