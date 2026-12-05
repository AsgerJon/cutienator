"""
QCss::BorderData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::BorderData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QCss


class BorderData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::BorderData: a plain Python object standing in
  front of one C++ QCss::BorderData.

  C++ hands a QCss::BorderData around as a copy, so every C++
  QCss::BorderData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::BorderData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::BorderData that Python
  can read are attributes, 3 in all: 'width', 'style', 'color'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::BorderData::~BorderData()': the destructor: Python removes
    its C++ QCss::BorderData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::BorderData is created at the first use, not by
    'QCss::BorderData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::BorderData back gives a copy the ritual made
    for Python, in a new cute QCss::BorderData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::BorderData'

  #  Qt's '~QCss::BorderData()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::BorderData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss10BorderDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::BorderData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  width = Field()
  style = Field()
  color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> QCss.LengthData:
    """
    Reads Qt's data member 'QCss::LengthData QCss::BorderData::width' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCss::BorderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member LengthData QCss::BorderData::width
    address = self.uglySide.call('ritual_get_4QCss10BorderData5width')
    return QCss.LengthData._cuteInside(address, self)

  @style.GET
  def _getStyle(self) -> QCss.BorderStyle:
    """
    Reads Qt's data member 'QCss::BorderStyle QCss::BorderData::style'.
    """
    #  reads the data member BorderStyle QCss::BorderData::style
    return QCss.BorderStyle(self.uglySide.call(
        'ritual_get_4QCss10BorderData5style',
    ))

  @color.GET
  def _getColor(self) -> QCss.BrushData:
    """
    Reads Qt's data member 'QCss::BrushData QCss::BorderData::color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCss::BorderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member BrushData QCss::BorderData::color
    address = self.uglySide.call('ritual_get_4QCss10BorderData5color')
    return QCss.BrushData._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: QCss.LengthData) -> None:
    """
    Writes Qt's data member 'QCss::LengthData QCss::BorderData::width'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCss.LengthData):
      raise TypeException('width', value, QCss.LengthData)
    #  writes the data member LengthData QCss::BorderData::width
    self.uglySide.call(
        'ritual_set_4QCss10BorderData5width', self._valueOf(value),
    )

  @style.SET
  def _setStyle(self, value: QCss.BorderStyle) -> None:
    """
    Writes Qt's data member 'QCss::BorderStyle QCss::BorderData::style'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCss.BorderStyle):
      raise TypeException('style', value, QCss.BorderStyle)
    #  writes the data member BorderStyle QCss::BorderData::style
    self.uglySide.call('ritual_set_4QCss10BorderData5style', value.value)

  @color.SET
  def _setColor(self, value: QCss.BrushData) -> None:
    """
    Writes Qt's data member 'QCss::BrushData QCss::BorderData::color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCss.BrushData):
      raise TypeException('color', value, QCss.BrushData)
    #  writes the data member BrushData QCss::BorderData::color
    self.uglySide.call(
        'ritual_set_4QCss10BorderData5color', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BorderData:
    """
    Gives a new QCss::BorderData made by Qt's copy constructor: a C++
    QCss::BorderData of its own, which Python owns, holding what this one
    holds.
    """
    return BorderData(self)

  def __deepcopy__(self, memo: dict) -> BorderData:
    """As '__copy__': C++ copies a QCss::BorderData whole."""
    return BorderData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::BorderData::BorderData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-borderdata.html#BorderData
    """
    #  QCss::BorderData::BorderData()
    self._noteCreation(BorderData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10BorderDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BorderData) -> None:
    """
    Notes what was given, for Qt's 'QCss::BorderData::BorderData(const
    QCss::BorderData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-borderdata.html#BorderData

    Parameters
    ----------

    other : BorderData
      Passed on as a value: Qt reads the C++ QCss::BorderData, which stays
      Python's own.
    """
    #  QCss::BorderData::BorderData(const QCss::BorderData &other)
    self._noteCreation(BorderData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10BorderDataC1ERKS0_', self._valueOf(other),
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
