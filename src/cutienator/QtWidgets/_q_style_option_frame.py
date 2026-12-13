"""
QStyleOptionFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum
from ..occult import Rituals
from . import QFrame, QStyleOption


class QStyleOptionFrame(QStyleOption):
  """
  The cute side of Qt's QStyleOptionFrame: a plain Python object standing in
  front of one C++ QStyleOptionFrame.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionFrame is built
  on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionFrame around as a copy, so every C++
  QStyleOptionFrame behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionFrame yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QStyleOptionFrame that
  Python can read are attributes, 4 in all: 'lineWidth', 'midLineWidth',
  'features', 'frameShape'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionFrame &QStyleOptionFrame::operator=(const
    QStyleOptionFrame &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionFrame::~QStyleOptionFrame()': the destructor: Python
    removes its C++ QStyleOptionFrame by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStyleOptionFrame is created by 'QStyleOptionFrame(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionFrame back gives a copy the ritual made
    for Python, in a new cute QStyleOptionFrame.
  """

  #  The enums Qt writes inside QStyleOptionFrame, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class FrameFeature(CuteFlags):
    """
    The flags enum 'QStyleOptionFrame::FrameFeature' of Qt, with the 3 names
    Qt gives in it. Qt names the type of its combinations
    'QStyleOptionFrame::FrameFeatures'.
    """

    NULL = 0x0
    Flat = 0x1
    Rounded = 0x2

  FrameFeatures = FrameFeature

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionFrame::StyleOptionType' of Qt, with the 1 names Qt
    gives in it.
    """

    Type = Kee[int](5)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionFrame::StyleOptionVersion' of Qt, with the 1 names
    Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionFrame'

  #  What C++ makes a QStyleOptionFrame of, unasked, where a
  #  QStyleOptionFrame is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QStyleOptionFrame is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionFrame()'. Naming it makes this a value class: Python
  #  owns every C++ QStyleOptionFrame behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QStyleOptionFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionFrame, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lineWidth = Field()
  midLineWidth = Field()
  features = Field()
  frameShape = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lineWidth.GET
  def _getLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionFrame::lineWidth'.
    """
    #  reads the data member int QStyleOptionFrame::lineWidth
    return self.uglySide.call('ritual_get_17QStyleOptionFrame9lineWidth')

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionFrame::midLineWidth'.
    """
    #  reads the data member int QStyleOptionFrame::midLineWidth
    return self.uglySide.call('ritual_get_17QStyleOptionFrame12midLineWidth')

  @features.GET
  def _getFeatures(self) -> FrameFeatures:
    """
    Reads Qt's data member 'QStyleOptionFrame::FrameFeatures
    QStyleOptionFrame::features'.
    """
    #  reads the data member FrameFeatures QStyleOptionFrame::features
    return QStyleOptionFrame.FrameFeatures(self.uglySide.call(
        'ritual_get_17QStyleOptionFrame8features',
    ))

  @frameShape.GET
  def _getFrameShape(self) -> QFrame.Shape:
    """
    Reads Qt's data member 'QFrame::Shape QStyleOptionFrame::frameShape'.
    """
    #  reads the data member QFrame::Shape QStyleOptionFrame::frameShape
    return QFrame.Shape(self.uglySide.call(
        'ritual_get_17QStyleOptionFrame10frameShape',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionFrame::lineWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member int QStyleOptionFrame::lineWidth
    self.uglySide.call('ritual_set_17QStyleOptionFrame9lineWidth', value)

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionFrame::midLineWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member int QStyleOptionFrame::midLineWidth
    self.uglySide.call('ritual_set_17QStyleOptionFrame12midLineWidth', value)

  @features.SET
  def _setFeatures(self, value: FrameFeatures) -> None:
    """
    Writes Qt's data member 'QStyleOptionFrame::FrameFeatures
    QStyleOptionFrame::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionFrame.FrameFeatures):
      raise TypeException('features', value, QStyleOptionFrame.FrameFeatures)
    #  writes the data member FrameFeatures QStyleOptionFrame::features
    self.uglySide.call(
        'ritual_set_17QStyleOptionFrame8features', value.value,
    )

  @frameShape.SET
  def _setFrameShape(self, value: QFrame.Shape) -> None:
    """
    Writes Qt's data member 'QFrame::Shape QStyleOptionFrame::frameShape'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFrame.Shape):
      raise TypeException('frameShape', value, QFrame.Shape)
    #  writes the data member QFrame::Shape QStyleOptionFrame::frameShape
    self.uglySide.call(
        'ritual_set_17QStyleOptionFrame10frameShape', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionFrame:
    """
    Gives a new QStyleOptionFrame made by Qt's copy constructor: a C++
    QStyleOptionFrame of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionFrame(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionFrame:
    """As '__copy__': C++ copies a QStyleOptionFrame whole."""
    return QStyleOptionFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStyleOptionFrame::QStyleOptionFrame()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionframe.html#QStyleOptionFrame
    """
    #  QStyleOptionFrame::QStyleOptionFrame()
    self._noteCreation(QStyleOptionFrame, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QStyleOptionFrameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionFrame) -> None:
    """
    Calls Qt's 'QStyleOptionFrame::QStyleOptionFrame(const QStyleOptionFrame
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionframe.html#QStyleOptionFrame

    Parameters
    ----------

    other : QStyleOptionFrame
      Passed on as a value: Qt reads the C++ QStyleOptionFrame, which stays
      Python's own.
    """
    #  QStyleOptionFrame::QStyleOptionFrame(const QStyleOptionFrame &other)
    self._noteCreation(QStyleOptionFrame, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QStyleOptionFrameC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's 'QStyleOptionFrame::QStyleOptionFrame(int
    version)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionframe.html#QStyleOptionFrame

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionFrame::QStyleOptionFrame(int version)
    self._noteCreation(QStyleOptionFrame, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QStyleOptionFrameC1Ei', version,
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
