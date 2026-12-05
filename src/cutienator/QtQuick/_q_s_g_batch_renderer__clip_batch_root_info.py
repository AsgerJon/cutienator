"""
QSGBatchRenderer::ClipBatchRootInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::ClipBatchRootInfo to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSGBatchRenderer


class ClipBatchRootInfo(QSGBatchRenderer.BatchRootInfo):
  """
  The cute side of Qt's QSGBatchRenderer::ClipBatchRootInfo: a plain Python
  object standing in front of one C++ QSGBatchRenderer::ClipBatchRootInfo.

  It is built on the cute 'QSGBatchRenderer::BatchRootInfo', as Qt's
  QSGBatchRenderer::ClipBatchRootInfo is built on Qt's
  QSGBatchRenderer::BatchRootInfo, and has everything that class has.

  C++ hands a QSGBatchRenderer::ClipBatchRootInfo around as a copy, so every
  C++ QSGBatchRenderer::ClipBatchRootInfo behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::ClipBatchRootInfo yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::ClipBatchRootInfo that Python can read are attributes, 1
  in all: 'matrix'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::ClipBatchRootInfo::~ClipBatchRootInfo()': the
    destructor: Python removes its C++ QSGBatchRenderer::ClipBatchRootInfo by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::ClipBatchRootInfo is created at the first use,
    not by 'QSGBatchRenderer::ClipBatchRootInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::ClipBatchRootInfo back gives a copy
    the ritual made for Python, in a new cute
    QSGBatchRenderer::ClipBatchRootInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::ClipBatchRootInfo'

  #  Qt's '~QSGBatchRenderer::ClipBatchRootInfo()'. Naming it makes this a
  #  value class: Python owns every C++ QSGBatchRenderer::ClipBatchRootInfo
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer17ClipBatchRootInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::ClipBatchRootInfo, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  matrix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @matrix.GET
  def _getMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QSGBatchRenderer::ClipBatchRootInfo::matrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBatchRenderer::ClipBatchRootInfo. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMatrix4x4
    #      QSGBatchRenderer::ClipBatchRootInfo::matrix
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer17ClipBatchRootInfo6matrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @matrix.SET
  def _setMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QSGBatchRenderer::ClipBatchRootInfo::matrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('matrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QSGBatchRenderer::ClipBatchRootInfo::matrix
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer17ClipBatchRootInfo6matrix',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClipBatchRootInfo:
    """
    Gives a new QSGBatchRenderer::ClipBatchRootInfo made by Qt's copy
    constructor: a C++ QSGBatchRenderer::ClipBatchRootInfo of its own, which
    Python owns, holding what this one holds.
    """
    return ClipBatchRootInfo(self)

  def __deepcopy__(self, memo: dict) -> ClipBatchRootInfo:
    """As '__copy__': C++ copies a QSGBatchRenderer::ClipBatchRootInfo whole."""
    return ClipBatchRootInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ClipBatchRootInfo::ClipBatchRootInfo()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-clipbatchrootinfo.html
    """
    #  QSGBatchRenderer::ClipBatchRootInfo::ClipBatchRootInfo()
    self._noteCreation(ClipBatchRootInfo, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer17ClipBatchRootInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ClipBatchRootInfo) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ClipBatchRootInfo::ClipBatchRootInfo(const
    QSGBatchRenderer::ClipBatchRootInfo &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-clipbatchrootinfo.html

    Parameters
    ----------

    other : ClipBatchRootInfo
      Passed on as a value: Qt reads the C++
      QSGBatchRenderer::ClipBatchRootInfo, which stays Python's own.
    """
    #  QSGBatchRenderer::ClipBatchRootInfo::ClipBatchRootInfo(const
    #      QSGBatchRenderer::ClipBatchRootInfo &other)
    self._noteCreation(ClipBatchRootInfo, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer17ClipBatchRootInfoC1ERKS0_',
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
