"""
QQC2::QStyleOptionProgressBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionProgressBar to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QQC2


class QStyleOptionProgressBar(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionProgressBar: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionProgressBar.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionProgressBar is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionProgressBar around as a copy, so every C++
  QQC2::QStyleOptionProgressBar behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionProgressBar yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionProgressBar that Python can read are attributes, 8 in
  all: 'minimum', 'maximum', 'progress', 'text', 'textAlignment',
  'textVisible', 'invertedAppearance', 'bottomToTop'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionProgressBar
    &QQC2::QStyleOptionProgressBar::operator=(const QStyleOptionProgressBar
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QQC2::QStyleOptionProgressBar::~QStyleOptionProgressBar()': the
    destructor: Python removes its C++ QQC2::QStyleOptionProgressBar by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionProgressBar is created at the first use, not by
    'QQC2::QStyleOptionProgressBar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionProgressBar back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionProgressBar.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionProgressBar, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionProgressBar::StyleOptionType' of Qt, with the
    1 names Qt gives in it.
    """

    Type = Kee[int](6)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionProgressBar::StyleOptionVersion' of Qt, with
    the 1 names Qt gives in it.
    """

    Version = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionProgressBar'

  #  What C++ makes a QQC2::QStyleOptionProgressBar of, unasked, where a
  #  QQC2::QStyleOptionProgressBar is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionProgressBar is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionProgressBar()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionProgressBar behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC223QStyleOptionProgressBarD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionProgressBar, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  minimum = Field()
  maximum = Field()
  progress = Field()
  text = Field()
  textAlignment = Field()
  textVisible = Field()
  invertedAppearance = Field()
  bottomToTop = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimum.GET
  def _getMinimum(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionProgressBar::minimum'.
    """
    #  reads the data member int QQC2::QStyleOptionProgressBar::minimum
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar7minimum',
    )

  @maximum.GET
  def _getMaximum(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionProgressBar::maximum'.
    """
    #  reads the data member int QQC2::QStyleOptionProgressBar::maximum
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar7maximum',
    )

  @progress.GET
  def _getProgress(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionProgressBar::progress'.
    """
    #  reads the data member int QQC2::QStyleOptionProgressBar::progress
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar8progress',
    )

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionProgressBar::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionProgressBar::text
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar4text',
    )

  @textAlignment.GET
  def _getTextAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionProgressBar::textAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QQC2::QStyleOptionProgressBar::textAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar13textAlignment',
    ))

  @textVisible.GET
  def _getTextVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionProgressBar::textVisible'.
    """
    #  reads the data member bool QQC2::QStyleOptionProgressBar::textVisible
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar11textVisible',
    )

  @invertedAppearance.GET
  def _getInvertedAppearance(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQC2::QStyleOptionProgressBar::invertedAppearance'.
    """
    #  reads the data member bool
    #      QQC2::QStyleOptionProgressBar::invertedAppearance
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar18invertedAppearance',
    )

  @bottomToTop.GET
  def _getBottomToTop(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionProgressBar::bottomToTop'.
    """
    #  reads the data member bool QQC2::QStyleOptionProgressBar::bottomToTop
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionProgressBar11bottomToTop',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimum.SET
  def _setMinimum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionProgressBar::minimum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimum', value, int)
    #  writes the data member int QQC2::QStyleOptionProgressBar::minimum
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar7minimum', value,
    )

  @maximum.SET
  def _setMaximum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionProgressBar::maximum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximum', value, int)
    #  writes the data member int QQC2::QStyleOptionProgressBar::maximum
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar7maximum', value,
    )

  @progress.SET
  def _setProgress(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionProgressBar::progress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('progress', value, int)
    #  writes the data member int QQC2::QStyleOptionProgressBar::progress
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar8progress', value,
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionProgressBar::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionProgressBar::text
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar4text', value,
    )

  @textAlignment.SET
  def _setTextAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionProgressBar::textAlignment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('textAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QQC2::QStyleOptionProgressBar::textAlignment
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar13textAlignment',
        value.value,
    )

  @textVisible.SET
  def _setTextVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQC2::QStyleOptionProgressBar::textVisible'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textVisible', value, bool)
    #  writes the data member bool QQC2::QStyleOptionProgressBar::textVisible
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar11textVisible', value,
    )

  @invertedAppearance.SET
  def _setInvertedAppearance(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQC2::QStyleOptionProgressBar::invertedAppearance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('invertedAppearance', value, bool)
    #  writes the data member bool
    #      QQC2::QStyleOptionProgressBar::invertedAppearance
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar18invertedAppearance',
        value,
    )

  @bottomToTop.SET
  def _setBottomToTop(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQC2::QStyleOptionProgressBar::bottomToTop'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bottomToTop', value, bool)
    #  writes the data member bool QQC2::QStyleOptionProgressBar::bottomToTop
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionProgressBar11bottomToTop', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionProgressBar:
    """
    Gives a new QQC2::QStyleOptionProgressBar made by Qt's copy constructor:
    a C++ QQC2::QStyleOptionProgressBar of its own, which Python owns,
    holding what this one holds.
    """
    return QStyleOptionProgressBar(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionProgressBar:
    """As '__copy__': C++ copies a QQC2::QStyleOptionProgressBar whole."""
    return QStyleOptionProgressBar(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionprogressbar.html
    """
    #  QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar()
    self._noteCreation(QStyleOptionProgressBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC223QStyleOptionProgressBarC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionProgressBar) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar(const
    QStyleOptionProgressBar &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionprogressbar.html

    Parameters
    ----------

    other : QStyleOptionProgressBar
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionProgressBar,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar(const
    #      QStyleOptionProgressBar &other)
    self._noteCreation(QStyleOptionProgressBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC223QStyleOptionProgressBarC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar(int version)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionprogressbar.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar(int version)
    self._noteCreation(QStyleOptionProgressBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC223QStyleOptionProgressBarC1Ei',
        version,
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
