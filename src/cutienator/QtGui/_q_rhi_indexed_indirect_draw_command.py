"""
QRhiIndexedIndirectDrawCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRhiIndexedIndirectDrawCommand(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiIndexedIndirectDrawCommand: a plain Python object
  standing in front of one C++ QRhiIndexedIndirectDrawCommand.

  C++ hands a QRhiIndexedIndirectDrawCommand around as a copy, so every C++
  QRhiIndexedIndirectDrawCommand behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QRhiIndexedIndirectDrawCommand yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiIndexedIndirectDrawCommand that Python can read are attributes, 5 in
  all: 'indexCount', 'instanceCount', 'firstIndex', 'vertexOffset',
  'firstInstance'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiIndexedIndirectDrawCommand::~QRhiIndexedIndirectDrawCommand()':
    the destructor: Python removes its C++ QRhiIndexedIndirectDrawCommand by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRhiIndexedIndirectDrawCommand is created at the first use, not
    by 'QRhiIndexedIndirectDrawCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiIndexedIndirectDrawCommand back gives a copy the
    ritual made for Python, in a new cute QRhiIndexedIndirectDrawCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiIndexedIndirectDrawCommand'

  #  Qt's '~QRhiIndexedIndirectDrawCommand()'. Naming it makes this a value
  #  class: Python owns every C++ QRhiIndexedIndirectDrawCommand behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QRhiIndexedIndirectDrawCommandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiIndexedIndirectDrawCommand, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  indexCount = Field()
  instanceCount = Field()
  firstIndex = Field()
  vertexOffset = Field()
  firstInstance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @indexCount.GET
  def _getIndexCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::indexCount'.
    """
    #  reads the data member quint32
    #      QRhiIndexedIndirectDrawCommand::indexCount
    return self.uglySide.call(
        'ritual_get_30QRhiIndexedIndirectDrawCommand10indexCount',
    )

  @instanceCount.GET
  def _getInstanceCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::instanceCount'.
    """
    #  reads the data member quint32
    #      QRhiIndexedIndirectDrawCommand::instanceCount
    return self.uglySide.call(
        'ritual_get_30QRhiIndexedIndirectDrawCommand13instanceCount',
    )

  @firstIndex.GET
  def _getFirstIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::firstIndex'.
    """
    #  reads the data member quint32
    #      QRhiIndexedIndirectDrawCommand::firstIndex
    return self.uglySide.call(
        'ritual_get_30QRhiIndexedIndirectDrawCommand10firstIndex',
    )

  @vertexOffset.GET
  def _getVertexOffset(self) -> int:
    """
    Reads Qt's data member 'qint32
    QRhiIndexedIndirectDrawCommand::vertexOffset'.
    """
    #  reads the data member qint32
    #      QRhiIndexedIndirectDrawCommand::vertexOffset
    return self.uglySide.call(
        'ritual_get_30QRhiIndexedIndirectDrawCommand12vertexOffset',
    )

  @firstInstance.GET
  def _getFirstInstance(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::firstInstance'.
    """
    #  reads the data member quint32
    #      QRhiIndexedIndirectDrawCommand::firstInstance
    return self.uglySide.call(
        'ritual_get_30QRhiIndexedIndirectDrawCommand13firstInstance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @indexCount.SET
  def _setIndexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::indexCount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexCount', value, int)
    #  writes the data member quint32
    #      QRhiIndexedIndirectDrawCommand::indexCount
    self.uglySide.call(
        'ritual_set_30QRhiIndexedIndirectDrawCommand10indexCount', value,
    )

  @instanceCount.SET
  def _setInstanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::instanceCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('instanceCount', value, int)
    #  writes the data member quint32
    #      QRhiIndexedIndirectDrawCommand::instanceCount
    self.uglySide.call(
        'ritual_set_30QRhiIndexedIndirectDrawCommand13instanceCount', value,
    )

  @firstIndex.SET
  def _setFirstIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::firstIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstIndex', value, int)
    #  writes the data member quint32
    #      QRhiIndexedIndirectDrawCommand::firstIndex
    self.uglySide.call(
        'ritual_set_30QRhiIndexedIndirectDrawCommand10firstIndex', value,
    )

  @vertexOffset.SET
  def _setVertexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QRhiIndexedIndirectDrawCommand::vertexOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vertexOffset', value, int)
    #  writes the data member qint32
    #      QRhiIndexedIndirectDrawCommand::vertexOffset
    self.uglySide.call(
        'ritual_set_30QRhiIndexedIndirectDrawCommand12vertexOffset', value,
    )

  @firstInstance.SET
  def _setFirstInstance(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiIndexedIndirectDrawCommand::firstInstance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstInstance', value, int)
    #  writes the data member quint32
    #      QRhiIndexedIndirectDrawCommand::firstInstance
    self.uglySide.call(
        'ritual_set_30QRhiIndexedIndirectDrawCommand13firstInstance', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiIndexedIndirectDrawCommand:
    """
    Gives a new QRhiIndexedIndirectDrawCommand made by Qt's copy constructor:
    a C++ QRhiIndexedIndirectDrawCommand of its own, which Python owns,
    holding what this one holds.
    """
    return QRhiIndexedIndirectDrawCommand(self)

  def __deepcopy__(self, memo: dict) -> QRhiIndexedIndirectDrawCommand:
    """As '__copy__': C++ copies a QRhiIndexedIndirectDrawCommand whole."""
    return QRhiIndexedIndirectDrawCommand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiIndexedIndirectDrawCommand::QRhiIndexedIndirectDrawCommand()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiindexedindirectdrawcommand.html
    """
    #  QRhiIndexedIndirectDrawCommand::QRhiIndexedIndirectDrawCommand()
    self._noteCreation(
        QRhiIndexedIndirectDrawCommand, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN30QRhiIndexedIndirectDrawCommandC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiIndexedIndirectDrawCommand) -> None:
    """
    Notes what was given, for Qt's
    'QRhiIndexedIndirectDrawCommand::QRhiIndexedIndirectDrawCommand(const
    QRhiIndexedIndirectDrawCommand &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiindexedindirectdrawcommand.html

    Parameters
    ----------

    other : QRhiIndexedIndirectDrawCommand
      Passed on as a value: Qt reads the C++ QRhiIndexedIndirectDrawCommand,
      which stays Python's own.
    """
    #  QRhiIndexedIndirectDrawCommand::QRhiIndexedIndirectDrawCommand(const
    #      QRhiIndexedIndirectDrawCommand &other)
    self._noteCreation(
        QRhiIndexedIndirectDrawCommand, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN30QRhiIndexedIndirectDrawCommandC1ERKS_',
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
