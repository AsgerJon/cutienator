"""
QSSGRhiShaderUniform binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiShaderUniform to be private: it declares the class in a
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


class QSSGRhiShaderUniform(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiShaderUniform: a plain Python object standing
  in front of one C++ QSSGRhiShaderUniform.

  C++ hands a QSSGRhiShaderUniform around as a copy, so every C++
  QSSGRhiShaderUniform behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiShaderUniform yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGRhiShaderUniform
  that Python can read are attributes, 3 in all: 'size', 'offset',
  'maybeExists'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiShaderUniform::~QSSGRhiShaderUniform()': the destructor:
    Python removes its C++ QSSGRhiShaderUniform by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRhiShaderUniform is created at the first use, not by
    'QSSGRhiShaderUniform(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiShaderUniform back gives a copy the ritual
    made for Python, in a new cute QSSGRhiShaderUniform.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiShaderUniform'

  #  Qt's '~QSSGRhiShaderUniform()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiShaderUniform behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGRhiShaderUniformD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiShaderUniform, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  size = Field()
  offset = Field()
  maybeExists = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGRhiShaderUniform::size'.
    """
    #  reads the data member size_t QSSGRhiShaderUniform::size
    return self.uglySide.call('ritual_get_20QSSGRhiShaderUniform4size')

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGRhiShaderUniform::offset'.
    """
    #  reads the data member size_t QSSGRhiShaderUniform::offset
    return self.uglySide.call('ritual_get_20QSSGRhiShaderUniform6offset')

  @maybeExists.GET
  def _getMaybeExists(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRhiShaderUniform::maybeExists'.
    """
    #  reads the data member bool QSSGRhiShaderUniform::maybeExists
    return self.uglySide.call(
        'ritual_get_20QSSGRhiShaderUniform11maybeExists',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGRhiShaderUniform::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member size_t QSSGRhiShaderUniform::size
    self.uglySide.call('ritual_set_20QSSGRhiShaderUniform4size', value)

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGRhiShaderUniform::offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member size_t QSSGRhiShaderUniform::offset
    self.uglySide.call('ritual_set_20QSSGRhiShaderUniform6offset', value)

  @maybeExists.SET
  def _setMaybeExists(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRhiShaderUniform::maybeExists'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('maybeExists', value, bool)
    #  writes the data member bool QSSGRhiShaderUniform::maybeExists
    self.uglySide.call(
        'ritual_set_20QSSGRhiShaderUniform11maybeExists', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiShaderUniform:
    """
    Gives a new QSSGRhiShaderUniform made by Qt's copy constructor: a C++
    QSSGRhiShaderUniform of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRhiShaderUniform(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiShaderUniform:
    """As '__copy__': C++ copies a QSSGRhiShaderUniform whole."""
    return QSSGRhiShaderUniform(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiShaderUniform::QSSGRhiShaderUniform()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderuniform.html#QSSGRhiShaderUniform
    """
    #  QSSGRhiShaderUniform::QSSGRhiShaderUniform()
    self._noteCreation(QSSGRhiShaderUniform, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGRhiShaderUniformC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiShaderUniform) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiShaderUniform::QSSGRhiShaderUniform(const QSSGRhiShaderUniform
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderuniform.html#QSSGRhiShaderUniform

    Parameters
    ----------

    other : QSSGRhiShaderUniform
      Passed on as a value: Qt reads the C++ QSSGRhiShaderUniform, which
      stays Python's own.
    """
    #  QSSGRhiShaderUniform::QSSGRhiShaderUniform(const QSSGRhiShaderUniform
    #      &other)
    self._noteCreation(QSSGRhiShaderUniform, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGRhiShaderUniformC1ERKS_',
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
