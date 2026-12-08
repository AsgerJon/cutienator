"""
QCss::BackgroundData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::BackgroundData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QCss


class BackgroundData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::BackgroundData: a plain Python object standing
  in front of one C++ QCss::BackgroundData.

  C++ hands a QCss::BackgroundData around as a copy, so every C++
  QCss::BackgroundData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::BackgroundData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCss::BackgroundData
  that Python can read are attributes, 4 in all: 'brush', 'image', 'repeat',
  'alignment'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::BackgroundData::~BackgroundData()': the destructor: Python
    removes its C++ QCss::BackgroundData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::BackgroundData is created at the first use, not by
    'QCss::BackgroundData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::BackgroundData back gives a copy the ritual
    made for Python, in a new cute QCss::BackgroundData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::BackgroundData'

  #  Qt's '~QCss::BackgroundData()'. Naming it makes this a value class:
  #  Python owns every C++ QCss::BackgroundData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss14BackgroundDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::BackgroundData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  brush = Field()
  image = Field()
  repeat = Field()
  alignment = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @brush.GET
  def _getBrush(self) -> QCss.BrushData:
    """
    Reads Qt's data member 'QCss::BrushData QCss::BackgroundData::brush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCss::BackgroundData. It keeps this object alive
    while it is held.
    """
    #  reads the data member BrushData QCss::BackgroundData::brush
    address = self.uglySide.call('ritual_get_4QCss14BackgroundData5brush')
    return QCss.BrushData._cuteInside(address, self)

  @image.GET
  def _getImage(self) -> str:
    """
    Reads Qt's data member 'QString QCss::BackgroundData::image'.
    """
    #  reads the data member QString QCss::BackgroundData::image
    return self.uglySide.call('ritual_get_4QCss14BackgroundData5image')

  @repeat.GET
  def _getRepeat(self) -> QCss.Repeat:
    """
    Reads Qt's data member 'QCss::Repeat QCss::BackgroundData::repeat'.
    """
    #  reads the data member Repeat QCss::BackgroundData::repeat
    return QCss.Repeat(self.uglySide.call(
        'ritual_get_4QCss14BackgroundData6repeat',
    ))

  @alignment.GET
  def _getAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QCss::BackgroundData::alignment'.
    """
    #  reads the data member Qt::Alignment QCss::BackgroundData::alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_4QCss14BackgroundData9alignment',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @brush.SET
  def _setBrush(self, value: QCss.BrushData) -> None:
    """
    Writes Qt's data member 'QCss::BrushData QCss::BackgroundData::brush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCss.BrushData):
      raise TypeException('brush', value, QCss.BrushData)
    #  writes the data member BrushData QCss::BackgroundData::brush
    self.uglySide.call(
        'ritual_set_4QCss14BackgroundData5brush', self._valueOf(value),
    )

  @image.SET
  def _setImage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::BackgroundData::image'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('image', value, str)
    #  writes the data member QString QCss::BackgroundData::image
    self.uglySide.call('ritual_set_4QCss14BackgroundData5image', value)

  @repeat.SET
  def _setRepeat(self, value: QCss.Repeat) -> None:
    """
    Writes Qt's data member 'QCss::Repeat QCss::BackgroundData::repeat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCss.Repeat):
      raise TypeException('repeat', value, QCss.Repeat)
    #  writes the data member Repeat QCss::BackgroundData::repeat
    self.uglySide.call(
        'ritual_set_4QCss14BackgroundData6repeat', value.value,
    )

  @alignment.SET
  def _setAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QCss::BackgroundData::alignment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QCss::BackgroundData::alignment
    self.uglySide.call(
        'ritual_set_4QCss14BackgroundData9alignment', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BackgroundData:
    """
    Gives a new QCss::BackgroundData made by Qt's copy constructor: a C++
    QCss::BackgroundData of its own, which Python owns, holding what this one
    holds.
    """
    return BackgroundData(self)

  def __deepcopy__(self, memo: dict) -> BackgroundData:
    """As '__copy__': C++ copies a QCss::BackgroundData whole."""
    return BackgroundData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::BackgroundData::BackgroundData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-backgrounddata.html#BackgroundData
    """
    #  QCss::BackgroundData::BackgroundData()
    self._noteCreation(BackgroundData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss14BackgroundDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BackgroundData) -> None:
    """
    Notes what was given, for Qt's
    'QCss::BackgroundData::BackgroundData(const QCss::BackgroundData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-backgrounddata.html#BackgroundData

    Parameters
    ----------

    other : BackgroundData
      Passed on as a value: Qt reads the C++ QCss::BackgroundData, which
      stays Python's own.
    """
    #  QCss::BackgroundData::BackgroundData(const QCss::BackgroundData
    #      &other)
    self._noteCreation(BackgroundData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss14BackgroundDataC1ERKS0_',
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
