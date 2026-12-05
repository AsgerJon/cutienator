"""
QQuickLayoutItemProxyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquicklayoutitemproxy_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickLayoutItemProxyPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickLayoutItemProxy

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLayoutItemProxyPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLayoutItemProxyPrivate: a plain Python object
  standing in front of one C++ QQuickLayoutItemProxyPrivate.

  What exists
  -----------

  Every function of Qt's QQuickLayoutItemProxyPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickLayoutItemProxyPrivate that Python can read are attributes, 17 in
  all: 'target', 'm_expectProxyMinimumWidthChange',
  'm_expectProxyMinimumHeightChange', 'm_expectProxyPreferredWidthChange',
  'm_expectProxyPreferredHeightChange', 'm_expectProxyMaximumWidthChange',
  'm_expectProxyMaximumHeightChange', 'm_expectProxyFillWidthChange',
  'm_expectProxyFillHeightChange', 'm_expectProxyAlignmentChange',
  'm_expectProxyHorizontalStretchFactorChange',
  'm_expectProxyVerticalStretchFactorChange', 'm_expectProxyMarginsChange',
  'm_expectProxyLeftMarginChange', 'm_expectProxyTopMarginChange',
  'm_expectProxyRightMarginChange', 'm_expectProxyBottomMarginChange'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickLayoutItemProxy *QQuickLayoutItemProxyPrivate::q_func()
    const': takes in Python what 'QQuickLayoutItemProxy
    *QQuickLayoutItemProxyPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickLayoutItemProxyPrivate is created at the first use, not by
    'QQuickLayoutItemProxyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLayoutItemProxyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLayoutItemProxyPrivate'

  #  A C++ QQuickLayoutItemProxyPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickLayoutItemProxyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLayoutItemProxyPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  target = Field()
  m_expectProxyMinimumWidthChange = Field()
  m_expectProxyMinimumHeightChange = Field()
  m_expectProxyPreferredWidthChange = Field()
  m_expectProxyPreferredHeightChange = Field()
  m_expectProxyMaximumWidthChange = Field()
  m_expectProxyMaximumHeightChange = Field()
  m_expectProxyFillWidthChange = Field()
  m_expectProxyFillHeightChange = Field()
  m_expectProxyAlignmentChange = Field()
  m_expectProxyHorizontalStretchFactorChange = Field()
  m_expectProxyVerticalStretchFactorChange = Field()
  m_expectProxyMarginsChange = Field()
  m_expectProxyLeftMarginChange = Field()
  m_expectProxyTopMarginChange = Field()
  m_expectProxyRightMarginChange = Field()
  m_expectProxyBottomMarginChange = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickLayoutItemProxyPrivate::target'.
    """
    #  reads the data member QQuickItem *
    #      QQuickLayoutItemProxyPrivate::target
    address = self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate6target',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_expectProxyMinimumWidthChange.GET
  def _getM_expectProxyMinimumWidthChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMinimumWidthChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMinimumWidthChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate31m_expectProxyMinimumWid'
        'thChange',
    )

  @m_expectProxyMinimumHeightChange.GET
  def _getM_expectProxyMinimumHeightChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMinimumHeightChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMinimumHeightChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate32m_expectProxyMinimumHei'
        'ghtChange',
    )

  @m_expectProxyPreferredWidthChange.GET
  def _getM_expectProxyPreferredWidthChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyPreferredWidthChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyPreferredWidthChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate33m_expectProxyPreferredW'
        'idthChange',
    )

  @m_expectProxyPreferredHeightChange.GET
  def _getM_expectProxyPreferredHeightChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyPreferredHeightChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyPreferredHeightChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate34m_expectProxyPreferredH'
        'eightChange',
    )

  @m_expectProxyMaximumWidthChange.GET
  def _getM_expectProxyMaximumWidthChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMaximumWidthChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMaximumWidthChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate31m_expectProxyMaximumWid'
        'thChange',
    )

  @m_expectProxyMaximumHeightChange.GET
  def _getM_expectProxyMaximumHeightChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMaximumHeightChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMaximumHeightChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate32m_expectProxyMaximumHei'
        'ghtChange',
    )

  @m_expectProxyFillWidthChange.GET
  def _getM_expectProxyFillWidthChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyFillWidthChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyFillWidthChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate28m_expectProxyFillWidthC'
        'hange',
    )

  @m_expectProxyFillHeightChange.GET
  def _getM_expectProxyFillHeightChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyFillHeightChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyFillHeightChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate29m_expectProxyFillHeight'
        'Change',
    )

  @m_expectProxyAlignmentChange.GET
  def _getM_expectProxyAlignmentChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyAlignmentChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyAlignmentChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate28m_expectProxyAlignmentC'
        'hange',
    )

  @m_expectProxyHorizontalStretchFactorChange.GET
  def _getM_expectProxyHorizontalStretchFactorChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyHorizontalStretchFactorChange'.
    """
    #  reads the data member unsigned int QQuickLayoutItemProxyPrivate::
    #      m_expectProxyHorizontalStretchFactorChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate42m_expectProxyHorizontal'
        'StretchFactorChange',
    )

  @m_expectProxyVerticalStretchFactorChange.GET
  def _getM_expectProxyVerticalStretchFactorChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyVerticalStretchFactorChange'.
    """
    #  reads the data member unsigned int QQuickLayoutItemProxyPrivate::
    #      m_expectProxyVerticalStretchFactorChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate40m_expectProxyVerticalSt'
        'retchFactorChange',
    )

  @m_expectProxyMarginsChange.GET
  def _getM_expectProxyMarginsChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMarginsChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMarginsChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate26m_expectProxyMarginsCha'
        'nge',
    )

  @m_expectProxyLeftMarginChange.GET
  def _getM_expectProxyLeftMarginChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyLeftMarginChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyLeftMarginChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate29m_expectProxyLeftMargin'
        'Change',
    )

  @m_expectProxyTopMarginChange.GET
  def _getM_expectProxyTopMarginChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyTopMarginChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyTopMarginChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate28m_expectProxyTopMarginC'
        'hange',
    )

  @m_expectProxyRightMarginChange.GET
  def _getM_expectProxyRightMarginChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyRightMarginChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyRightMarginChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate30m_expectProxyRightMargi'
        'nChange',
    )

  @m_expectProxyBottomMarginChange.GET
  def _getM_expectProxyBottomMarginChange(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyBottomMarginChange'.
    """
    #  reads the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyBottomMarginChange
    return self.uglySide.call(
        'ritual_get_28QQuickLayoutItemProxyPrivate31m_expectProxyBottomMarg'
        'inChange',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.SET
  def _setTarget(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickLayoutItemProxyPrivate::target'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('target', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickLayoutItemProxyPrivate::target
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate6target',
        self._addressOf(value),
    )

  @m_expectProxyMinimumWidthChange.SET
  def _setM_expectProxyMinimumWidthChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMinimumWidthChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyMinimumWidthChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMinimumWidthChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate31m_expectProxyMinimumWid'
        'thChange',
        value,
    )

  @m_expectProxyMinimumHeightChange.SET
  def _setM_expectProxyMinimumHeightChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMinimumHeightChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyMinimumHeightChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMinimumHeightChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate32m_expectProxyMinimumHei'
        'ghtChange',
        value,
    )

  @m_expectProxyPreferredWidthChange.SET
  def _setM_expectProxyPreferredWidthChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyPreferredWidthChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyPreferredWidthChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyPreferredWidthChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate33m_expectProxyPreferredW'
        'idthChange',
        value,
    )

  @m_expectProxyPreferredHeightChange.SET
  def _setM_expectProxyPreferredHeightChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyPreferredHeightChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyPreferredHeightChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyPreferredHeightChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate34m_expectProxyPreferredH'
        'eightChange',
        value,
    )

  @m_expectProxyMaximumWidthChange.SET
  def _setM_expectProxyMaximumWidthChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMaximumWidthChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyMaximumWidthChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMaximumWidthChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate31m_expectProxyMaximumWid'
        'thChange',
        value,
    )

  @m_expectProxyMaximumHeightChange.SET
  def _setM_expectProxyMaximumHeightChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMaximumHeightChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyMaximumHeightChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMaximumHeightChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate32m_expectProxyMaximumHei'
        'ghtChange',
        value,
    )

  @m_expectProxyFillWidthChange.SET
  def _setM_expectProxyFillWidthChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyFillWidthChange'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyFillWidthChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyFillWidthChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate28m_expectProxyFillWidthC'
        'hange',
        value,
    )

  @m_expectProxyFillHeightChange.SET
  def _setM_expectProxyFillHeightChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyFillHeightChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyFillHeightChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyFillHeightChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate29m_expectProxyFillHeight'
        'Change',
        value,
    )

  @m_expectProxyAlignmentChange.SET
  def _setM_expectProxyAlignmentChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyAlignmentChange'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyAlignmentChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyAlignmentChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate28m_expectProxyAlignmentC'
        'hange',
        value,
    )

  @m_expectProxyHorizontalStretchFactorChange.SET
  def _setM_expectProxyHorizontalStretchFactorChange(
      self,
      value: int,
  ) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyHorizontalStretchFactorChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException(
          'm_expectProxyHorizontalStretchFactorChange', value, int)
    #  writes the data member unsigned int QQuickLayoutItemProxyPrivate::
    #      m_expectProxyHorizontalStretchFactorChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate42m_expectProxyHorizontal'
        'StretchFactorChange',
        value,
    )

  @m_expectProxyVerticalStretchFactorChange.SET
  def _setM_expectProxyVerticalStretchFactorChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyVerticalStretchFactorChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException(
          'm_expectProxyVerticalStretchFactorChange', value, int)
    #  writes the data member unsigned int QQuickLayoutItemProxyPrivate::
    #      m_expectProxyVerticalStretchFactorChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate40m_expectProxyVerticalSt'
        'retchFactorChange',
        value,
    )

  @m_expectProxyMarginsChange.SET
  def _setM_expectProxyMarginsChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyMarginsChange'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyMarginsChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyMarginsChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate26m_expectProxyMarginsCha'
        'nge',
        value,
    )

  @m_expectProxyLeftMarginChange.SET
  def _setM_expectProxyLeftMarginChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyLeftMarginChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyLeftMarginChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyLeftMarginChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate29m_expectProxyLeftMargin'
        'Change',
        value,
    )

  @m_expectProxyTopMarginChange.SET
  def _setM_expectProxyTopMarginChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyTopMarginChange'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyTopMarginChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyTopMarginChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate28m_expectProxyTopMarginC'
        'hange',
        value,
    )

  @m_expectProxyRightMarginChange.SET
  def _setM_expectProxyRightMarginChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyRightMarginChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyRightMarginChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyRightMarginChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate30m_expectProxyRightMargi'
        'nChange',
        value,
    )

  @m_expectProxyBottomMarginChange.SET
  def _setM_expectProxyBottomMarginChange(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickLayoutItemProxyPrivate::m_expectProxyBottomMarginChange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectProxyBottomMarginChange', value, int)
    #  writes the data member unsigned int
    #      QQuickLayoutItemProxyPrivate::m_expectProxyBottomMarginChange
    self.uglySide.call(
        'ritual_set_28QQuickLayoutItemProxyPrivate31m_expectProxyBottomMarg'
        'inChange',
        value,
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
    'QQuickLayoutItemProxyPrivate::QQuickLayoutItemProxyPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklayoutitemproxyprivate.html
    """
    #  QQuickLayoutItemProxyPrivate::QQuickLayoutItemProxyPrivate()
    self._noteCreation(
        QQuickLayoutItemProxyPrivate, lambda: Rituals.callFrom(
            'QtQuickLayouts', 'ritual_ZN28QQuickLayoutItemProxyPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickLayoutItemProxy]:
    """
    Calls Qt's 'QQuickLayoutItemProxy
    *QQuickLayoutItemProxyPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklayoutitemproxyprivate.html#q_func

    Returns
    -------

    Optional[QQuickLayoutItemProxy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLayoutItemProxy *QQuickLayoutItemProxyPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QQuickLayoutItemProxyPrivate6q_funcEv',
    )
    from . import QQuickLayoutItemProxy
    return QQuickLayoutItemProxy._cuteAt(address)
