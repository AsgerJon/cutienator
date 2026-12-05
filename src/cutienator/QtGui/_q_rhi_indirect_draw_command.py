"""
QRhiIndirectDrawCommand binding of the Qt C++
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


class QRhiIndirectDrawCommand(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiIndirectDrawCommand: a plain Python object
  standing in front of one C++ QRhiIndirectDrawCommand.

  C++ hands a QRhiIndirectDrawCommand around as a copy, so every C++
  QRhiIndirectDrawCommand behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiIndirectDrawCommand yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiIndirectDrawCommand that Python can read are attributes, 4 in all:
  'vertexCount', 'instanceCount', 'firstVertex', 'firstInstance'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiIndirectDrawCommand::~QRhiIndirectDrawCommand()': the
    destructor: Python removes its C++ QRhiIndirectDrawCommand by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QRhiIndirectDrawCommand is created at the first use, not by
    'QRhiIndirectDrawCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiIndirectDrawCommand back gives a copy the ritual
    made for Python, in a new cute QRhiIndirectDrawCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiIndirectDrawCommand'

  #  Qt's '~QRhiIndirectDrawCommand()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiIndirectDrawCommand behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QRhiIndirectDrawCommandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiIndirectDrawCommand, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  vertexCount = Field()
  instanceCount = Field()
  firstVertex = Field()
  firstInstance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vertexCount.GET
  def _getVertexCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiIndirectDrawCommand::vertexCount'.
    """
    #  reads the data member quint32 QRhiIndirectDrawCommand::vertexCount
    return self.uglySide.call(
        'ritual_get_23QRhiIndirectDrawCommand11vertexCount',
    )

  @instanceCount.GET
  def _getInstanceCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiIndirectDrawCommand::instanceCount'.
    """
    #  reads the data member quint32 QRhiIndirectDrawCommand::instanceCount
    return self.uglySide.call(
        'ritual_get_23QRhiIndirectDrawCommand13instanceCount',
    )

  @firstVertex.GET
  def _getFirstVertex(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiIndirectDrawCommand::firstVertex'.
    """
    #  reads the data member quint32 QRhiIndirectDrawCommand::firstVertex
    return self.uglySide.call(
        'ritual_get_23QRhiIndirectDrawCommand11firstVertex',
    )

  @firstInstance.GET
  def _getFirstInstance(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiIndirectDrawCommand::firstInstance'.
    """
    #  reads the data member quint32 QRhiIndirectDrawCommand::firstInstance
    return self.uglySide.call(
        'ritual_get_23QRhiIndirectDrawCommand13firstInstance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vertexCount.SET
  def _setVertexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiIndirectDrawCommand::vertexCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vertexCount', value, int)
    #  writes the data member quint32 QRhiIndirectDrawCommand::vertexCount
    self.uglySide.call(
        'ritual_set_23QRhiIndirectDrawCommand11vertexCount', value,
    )

  @instanceCount.SET
  def _setInstanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiIndirectDrawCommand::instanceCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('instanceCount', value, int)
    #  writes the data member quint32 QRhiIndirectDrawCommand::instanceCount
    self.uglySide.call(
        'ritual_set_23QRhiIndirectDrawCommand13instanceCount', value,
    )

  @firstVertex.SET
  def _setFirstVertex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiIndirectDrawCommand::firstVertex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstVertex', value, int)
    #  writes the data member quint32 QRhiIndirectDrawCommand::firstVertex
    self.uglySide.call(
        'ritual_set_23QRhiIndirectDrawCommand11firstVertex', value,
    )

  @firstInstance.SET
  def _setFirstInstance(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiIndirectDrawCommand::firstInstance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstInstance', value, int)
    #  writes the data member quint32 QRhiIndirectDrawCommand::firstInstance
    self.uglySide.call(
        'ritual_set_23QRhiIndirectDrawCommand13firstInstance', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiIndirectDrawCommand:
    """
    Gives a new QRhiIndirectDrawCommand made by Qt's copy constructor: a C++
    QRhiIndirectDrawCommand of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiIndirectDrawCommand(self)

  def __deepcopy__(self, memo: dict) -> QRhiIndirectDrawCommand:
    """As '__copy__': C++ copies a QRhiIndirectDrawCommand whole."""
    return QRhiIndirectDrawCommand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiIndirectDrawCommand::QRhiIndirectDrawCommand()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiindirectdrawcommand.html
    """
    #  QRhiIndirectDrawCommand::QRhiIndirectDrawCommand()
    self._noteCreation(QRhiIndirectDrawCommand, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiIndirectDrawCommandC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiIndirectDrawCommand) -> None:
    """
    Notes what was given, for Qt's
    'QRhiIndirectDrawCommand::QRhiIndirectDrawCommand(const
    QRhiIndirectDrawCommand &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiindirectdrawcommand.html

    Parameters
    ----------

    other : QRhiIndirectDrawCommand
      Passed on as a value: Qt reads the C++ QRhiIndirectDrawCommand, which
      stays Python's own.
    """
    #  QRhiIndirectDrawCommand::QRhiIndirectDrawCommand(const
    #      QRhiIndirectDrawCommand &other)
    self._noteCreation(QRhiIndirectDrawCommand, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiIndirectDrawCommandC1ERKS_',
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
