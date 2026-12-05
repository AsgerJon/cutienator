"""
QSSGRhiShaderUniformArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiShaderUniformArray to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGRhiShaderUniformArray(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiShaderUniformArray: a plain Python object
  standing in front of one C++ QSSGRhiShaderUniformArray.

  C++ hands a QSSGRhiShaderUniformArray around as a copy, so every C++
  QSSGRhiShaderUniformArray behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiShaderUniformArray yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRhiShaderUniformArray that Python can read are attributes, 5 in all:
  'typeSize', 'itemCount', 'offset', 'size', 'maybeExists'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiShaderUniformArray::~QSSGRhiShaderUniformArray()': the
    destructor: Python removes its C++ QSSGRhiShaderUniformArray by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiShaderUniformArray is created at the first use, not by
    'QSSGRhiShaderUniformArray(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiShaderUniformArray back gives a copy the
    ritual made for Python, in a new cute QSSGRhiShaderUniformArray.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiShaderUniformArray'

  #  Qt's '~QSSGRhiShaderUniformArray()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiShaderUniformArray behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGRhiShaderUniformArrayD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiShaderUniformArray, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  typeSize = Field()
  itemCount = Field()
  offset = Field()
  size = Field()
  maybeExists = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeSize.GET
  def _getTypeSize(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGRhiShaderUniformArray::typeSize'.
    """
    #  reads the data member size_t QSSGRhiShaderUniformArray::typeSize
    return self.uglySide.call(
        'ritual_get_25QSSGRhiShaderUniformArray8typeSize',
    )

  @itemCount.GET
  def _getItemCount(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGRhiShaderUniformArray::itemCount'.
    """
    #  reads the data member size_t QSSGRhiShaderUniformArray::itemCount
    return self.uglySide.call(
        'ritual_get_25QSSGRhiShaderUniformArray9itemCount',
    )

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGRhiShaderUniformArray::offset'.
    """
    #  reads the data member size_t QSSGRhiShaderUniformArray::offset
    return self.uglySide.call(
        'ritual_get_25QSSGRhiShaderUniformArray6offset',
    )

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGRhiShaderUniformArray::size'.
    """
    #  reads the data member size_t QSSGRhiShaderUniformArray::size
    return self.uglySide.call('ritual_get_25QSSGRhiShaderUniformArray4size')

  @maybeExists.GET
  def _getMaybeExists(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRhiShaderUniformArray::maybeExists'.
    """
    #  reads the data member bool QSSGRhiShaderUniformArray::maybeExists
    return self.uglySide.call(
        'ritual_get_25QSSGRhiShaderUniformArray11maybeExists',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeSize.SET
  def _setTypeSize(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGRhiShaderUniformArray::typeSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('typeSize', value, int)
    #  writes the data member size_t QSSGRhiShaderUniformArray::typeSize
    self.uglySide.call(
        'ritual_set_25QSSGRhiShaderUniformArray8typeSize', value,
    )

  @itemCount.SET
  def _setItemCount(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGRhiShaderUniformArray::itemCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemCount', value, int)
    #  writes the data member size_t QSSGRhiShaderUniformArray::itemCount
    self.uglySide.call(
        'ritual_set_25QSSGRhiShaderUniformArray9itemCount', value,
    )

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGRhiShaderUniformArray::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member size_t QSSGRhiShaderUniformArray::offset
    self.uglySide.call(
        'ritual_set_25QSSGRhiShaderUniformArray6offset', value,
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGRhiShaderUniformArray::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member size_t QSSGRhiShaderUniformArray::size
    self.uglySide.call('ritual_set_25QSSGRhiShaderUniformArray4size', value)

  @maybeExists.SET
  def _setMaybeExists(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRhiShaderUniformArray::maybeExists'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('maybeExists', value, bool)
    #  writes the data member bool QSSGRhiShaderUniformArray::maybeExists
    self.uglySide.call(
        'ritual_set_25QSSGRhiShaderUniformArray11maybeExists', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiShaderUniformArray:
    """
    Gives a new QSSGRhiShaderUniformArray made by Qt's copy constructor: a
    C++ QSSGRhiShaderUniformArray of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGRhiShaderUniformArray(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiShaderUniformArray:
    """As '__copy__': C++ copies a QSSGRhiShaderUniformArray whole."""
    return QSSGRhiShaderUniformArray(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiShaderUniformArray::QSSGRhiShaderUniformArray()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderuniformarray.html
    """
    #  QSSGRhiShaderUniformArray::QSSGRhiShaderUniformArray()
    self._noteCreation(QSSGRhiShaderUniformArray, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN25QSSGRhiShaderUniformArrayC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiShaderUniformArray) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiShaderUniformArray::QSSGRhiShaderUniformArray(const
    QSSGRhiShaderUniformArray &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderuniformarray.html

    Parameters
    ----------

    other : QSSGRhiShaderUniformArray
      Passed on as a value: Qt reads the C++ QSSGRhiShaderUniformArray, which
      stays Python's own.
    """
    #  QSSGRhiShaderUniformArray::QSSGRhiShaderUniformArray(const
    #      QSSGRhiShaderUniformArray &other)
    self._noteCreation(QSSGRhiShaderUniformArray, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGRhiShaderUniformArrayC1ERKS_',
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
