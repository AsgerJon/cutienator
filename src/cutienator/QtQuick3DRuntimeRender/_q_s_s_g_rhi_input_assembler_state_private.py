"""
QSSGRhiInputAssemblerStatePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiInputAssemblerStatePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QSSGRhiGraphicsPipelineState

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSSGRhiInputAssemblerStatePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiInputAssemblerStatePrivate: a plain Python
  object standing in front of one C++ QSSGRhiInputAssemblerStatePrivate.

  C++ hands a QSSGRhiInputAssemblerStatePrivate around as a copy, so every
  C++ QSSGRhiInputAssemblerStatePrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QSSGRhiInputAssemblerStatePrivate that has a ritual
  and that Python can call so far, 1 name in all: 'get'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'InputAssemblerState
    &QSSGRhiInputAssemblerStatePrivate::get(QSSGRhiGraphicsPipelineState
    &ps)': takes in Python what 'const InputAssemblerState
    &QSSGRhiInputAssemblerStatePrivate::get(const
    QSSGRhiGraphicsPipelineState &ps)' takes.
  - Qt's
    'QSSGRhiInputAssemblerStatePrivate::~QSSGRhiInputAssemblerStatePrivate(
    )': the destructor: Python removes its C++
    QSSGRhiInputAssemblerStatePrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiInputAssemblerStatePrivate is created at the first use,
    not by 'QSSGRhiInputAssemblerStatePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiInputAssemblerStatePrivate back gives a copy
    the ritual made for Python, in a new cute
    QSSGRhiInputAssemblerStatePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGRhiGraphicsPipelineState)
  def get(
      ps: QSSGRhiGraphicsPipelineState,
  ) -> QSSGRhiGraphicsPipelineState.InputAssemblerState:
    """
    Calls Qt's 'const InputAssemblerState
    &QSSGRhiInputAssemblerStatePrivate::get(const
    QSSGRhiGraphicsPipelineState &ps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhiinputassemblerstateprivate.html#get

    Parameters
    ----------

    ps : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.

    Returns
    -------

    QSSGRhiGraphicsPipelineState.InputAssemblerState
      A new cute QSSGRhiGraphicsPipelineState::InputAssemblerState around the
      copy Qt gave back. Python owns it.
    """
    #  const InputAssemblerState
    #      &QSSGRhiInputAssemblerStatePrivate::get(const
    #      QSSGRhiGraphicsPipelineState &ps)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN33QSSGRhiInputAssemblerStatePrivate3getERK28QSSGRhiGraphi'
        'csPipelineState',
        CuteMixin._valueOf(ps),
    )
    return QSSGRhiGraphicsPipelineState.InputAssemblerState._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiInputAssemblerStatePrivate'

  #  Qt's '~QSSGRhiInputAssemblerStatePrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QSSGRhiInputAssemblerStatePrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QSSGRhiInputAssemblerStatePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiInputAssemblerStatePrivate:
    """
    Gives a new QSSGRhiInputAssemblerStatePrivate made by Qt's copy
    constructor: a C++ QSSGRhiInputAssemblerStatePrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QSSGRhiInputAssemblerStatePrivate(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiInputAssemblerStatePrivate:
    """As '__copy__': C++ copies a QSSGRhiInputAssemblerStatePrivate whole."""
    return QSSGRhiInputAssemblerStatePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiInputAssemblerStatePrivate::QSSGRhiInputAssemblerStatePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhiinputassemblerstateprivate.html
    """
    #  QSSGRhiInputAssemblerStatePrivate::QSSGRhiInputAssemblerStatePrivate()
    self._noteCreation(
        QSSGRhiInputAssemblerStatePrivate, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN33QSSGRhiInputAssemblerStatePrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiInputAssemblerStatePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiInputAssemblerStatePrivate::QSSGRhiInputAssemblerStatePrivate(
    const QSSGRhiInputAssemblerStatePrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhiinputassemblerstateprivate.html

    Parameters
    ----------

    other : QSSGRhiInputAssemblerStatePrivate
      Passed on as a value: Qt reads the C++
      QSSGRhiInputAssemblerStatePrivate, which stays Python's own.
    """
    #  QSSGRhiInputAssemblerStatePrivate::
    #      QSSGRhiInputAssemblerStatePrivate(const
    #      QSSGRhiInputAssemblerStatePrivate &other)
    self._noteCreation(
        QSSGRhiInputAssemblerStatePrivate, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN33QSSGRhiInputAssemblerStatePrivateC1ERKS_',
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
