"""
QStringTokenizerBaseBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringtokenizer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import Qt


class QStringTokenizerBaseBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStringTokenizerBaseBase: a plain Python object
  standing in front of one C++ QStringTokenizerBaseBase.

  What exists
  -----------

  No function of Qt's QStringTokenizerBaseBase yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QStringTokenizerBaseBase that Python can read are attributes, 2 in all:
  'm_sb', 'm_cs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStringTokenizerBaseBase::~QStringTokenizerBaseBase()': the
    destructor: Python never removes a C++ QStringTokenizerBaseBase.

  What to expect
  --------------

  - The C++ QStringTokenizerBaseBase is created at the first use, not by
    'QStringTokenizerBaseBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStringTokenizerBaseBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringTokenizerBaseBase'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStringTokenizerBaseBase, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sb = Field()
  m_cs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sb.GET
  def _getM_sb(self) -> Qt.SplitBehavior:
    """
    Reads Qt's data member 'Qt::SplitBehavior
    QStringTokenizerBaseBase::m_sb'.
    """
    #  reads the data member Qt::SplitBehavior QStringTokenizerBaseBase::m_sb
    return Qt.SplitBehavior(self.uglySide.call(
        'ritual_get_24QStringTokenizerBaseBase4m_sb',
    ))

  @m_cs.GET
  def _getM_cs(self) -> Qt.CaseSensitivity:
    """
    Reads Qt's data member 'Qt::CaseSensitivity
    QStringTokenizerBaseBase::m_cs'.
    """
    #  reads the data member Qt::CaseSensitivity
    #      QStringTokenizerBaseBase::m_cs
    return Qt.CaseSensitivity(self.uglySide.call(
        'ritual_get_24QStringTokenizerBaseBase4m_cs',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sb.SET
  def _setM_sb(self, value: Qt.SplitBehavior) -> None:
    """
    Writes Qt's data member 'Qt::SplitBehavior
    QStringTokenizerBaseBase::m_sb'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.SplitBehavior):
      raise TypeException('m_sb', value, Qt.SplitBehavior)
    #  writes the data member Qt::SplitBehavior
    #      QStringTokenizerBaseBase::m_sb
    self.uglySide.call(
        'ritual_set_24QStringTokenizerBaseBase4m_sb', value.value,
    )

  @m_cs.SET
  def _setM_cs(self, value: Qt.CaseSensitivity) -> None:
    """
    Writes Qt's data member 'Qt::CaseSensitivity
    QStringTokenizerBaseBase::m_cs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CaseSensitivity):
      raise TypeException('m_cs', value, Qt.CaseSensitivity)
    #  writes the data member Qt::CaseSensitivity
    #      QStringTokenizerBaseBase::m_cs
    self.uglySide.call(
        'ritual_set_24QStringTokenizerBaseBase4m_cs', value.value,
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

  @overload(Qt.SplitBehavior, Qt.CaseSensitivity)
  def __init__(self, sb: Qt.SplitBehavior, cs: Qt.CaseSensitivity) -> None:
    """
    Notes what was given, for Qt's
    'QStringTokenizerBaseBase::QStringTokenizerBaseBase(Qt::SplitBehavior sb,
    Qt::CaseSensitivity cs)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringtokenizerbasebase.html

    Parameters
    ----------

    sb : Qt.SplitBehavior
      Passed on as its number.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  QStringTokenizerBaseBase::QStringTokenizerBaseBase(Qt::SplitBehavior
    #      sb, Qt::CaseSensitivity cs)
    self._noteCreation(QStringTokenizerBaseBase, lambda: Rituals.call(
        'ritual_ZN24QStringTokenizerBaseBaseC1E6QFlagsIN2Qt18SplitBehaviorF'
        'lagsEENS1_15CaseSensitivityE',
        sb.value, cs.value,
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
