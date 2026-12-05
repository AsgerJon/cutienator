"""
QQC2::QWindowsStylePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickwindowsstyle_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QWindowsStylePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QQC2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowsStylePrivate(QQC2.QCommonStylePrivate):
  """
  The cute side of Qt's QQC2::QWindowsStylePrivate: a plain Python object
  standing in front of one C++ QQC2::QWindowsStylePrivate.

  It is built on the cute 'QQC2::QCommonStylePrivate', as Qt's
  QQC2::QWindowsStylePrivate is built on Qt's QQC2::QCommonStylePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQC2::QWindowsStylePrivate that has a ritual and
  that Python can call so far, 7 names in all: 'q_func',
  'pixelMetricFromSystemDp', 'fixedPixelMetric', 'devicePixelRatio',
  'nativeMetricScaleFactor', 'isDarkMode', 'appDevicePixelRatio'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQC2::QWindowsStylePrivate that Python can read are attributes, 6 in all:
  'menuBarTimer', 'inactiveCaptionText', 'activeCaptionColor',
  'activeGradientCaptionColor', 'inactiveCaptionColor',
  'inactiveGradientCaptionColor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWindowsStyle *QQC2::QWindowsStylePrivate::q_func() const':
    takes in Python what 'QWindowsStyle
    *QQC2::QWindowsStylePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQC2::QWindowsStylePrivate is created at the first use, not by
    'QQC2::QWindowsStylePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQC2::QWindowsStylePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQC2.QStyle.PixelMetric)
  @overload(QQC2.QStyle.PixelMetric, WAIT['QQC2.QStyleOption'])
  @overload(QQC2.QStyle.PixelMetric, NoneType)
  def pixelMetricFromSystemDp(
      pm: QQC2.QStyle.PixelMetric,
      option: Optional[QQC2.QStyleOption] = None,
  ) -> int:
    """
    Calls Qt's 'int
    QQC2::QWindowsStylePrivate::pixelMetricFromSystemDp(QStyle::PixelMetric
    pm, const QStyleOption *option)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html

    Parameters
    ----------

    pm : QQC2.QStyle.PixelMetric
      Passed on as its number.

    option : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  int QQC2::QWindowsStylePrivate::pixelMetricFromSystemDp(QStyle::
    #      PixelMetric pm, const QStyleOption *option)
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate23pixelMetricFromSystemDpENS_6'
        'QStyle11PixelMetricEPKNS_12QStyleOptionE',
        pm.value, CuteMixin._addressOf(option),
    )

  @staticmethod
  @overload(QQC2.QStyle.PixelMetric)
  def fixedPixelMetric(pm: QQC2.QStyle.PixelMetric) -> int:
    """
    Calls Qt's 'int
    QQC2::QWindowsStylePrivate::fixedPixelMetric(QStyle::PixelMetric pm)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html#fixedPixelMetric

    Parameters
    ----------

    pm : QQC2.QStyle.PixelMetric
      Passed on as its number.
    """
    #  int QQC2::QWindowsStylePrivate::fixedPixelMetric(QStyle::PixelMetric
    #      pm)
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate16fixedPixelMetricENS_6QStyle1'
        '1PixelMetricE',
        pm.value,
    )

  @staticmethod
  @overload()
  @overload(WAIT['QQC2.QStyleOption'])
  @overload(NoneType)
  def devicePixelRatio(option: Optional[QQC2.QStyleOption] = None) -> float:
    """
    Calls Qt's 'qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const
    QStyleOption *option)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html#devicePixelRatio

    Parameters
    ----------

    option : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const QStyleOption
    #      *option)
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate16devicePixelRatioEPKNS_12QSty'
        'leOptionE',
        CuteMixin._addressOf(option),
    )

  @staticmethod
  @overload(QWindow)
  def devicePixelRatio(win: Optional[QWindow]) -> float:
    """
    Calls Qt's 'qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const
    QWindow *win)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html#devicePixelRatio

    Parameters
    ----------

    win : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const QWindow *win)
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate16devicePixelRatioEPK7QWindow',
        CuteMixin._addressOf(win),
    )

  @staticmethod
  @overload()
  @overload(WAIT['QQC2.QStyleOption'])
  @overload(NoneType)
  def nativeMetricScaleFactor(
      option: Optional[QQC2.QStyleOption] = None,
  ) -> float:
    """
    Calls Qt's 'qreal
    QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(const QStyleOption
    *option)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html

    Parameters
    ----------

    option : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qreal QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(const
    #      QStyleOption *option)
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate23nativeMetricScaleFactorEPKNS'
        '_12QStyleOptionE',
        CuteMixin._addressOf(option),
    )

  @staticmethod
  @overload(QWindow)
  def nativeMetricScaleFactor(win: Optional[QWindow]) -> float:
    """
    Calls Qt's 'qreal
    QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(const QWindow *win)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html

    Parameters
    ----------

    win : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qreal QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(const
    #      QWindow *win)
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate23nativeMetricScaleFactorEPK7Q'
        'Window',
        CuteMixin._addressOf(win),
    )

  @staticmethod
  def isDarkMode() -> bool:
    """
    Calls Qt's 'bool QQC2::QWindowsStylePrivate::isDarkMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html#isDarkMode
    """
    #  bool QQC2::QWindowsStylePrivate::isDarkMode()
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate10isDarkModeEv',
    )

  @staticmethod
  def appDevicePixelRatio() -> float:
    """
    Calls Qt's 'qreal QQC2::QWindowsStylePrivate::appDevicePixelRatio()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html#appDevicePixelRatio
    """
    #  qreal QQC2::QWindowsStylePrivate::appDevicePixelRatio()
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC220QWindowsStylePrivate19appDevicePixelRatioEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QWindowsStylePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QWindowsStylePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  menuBarTimer = Field()
  inactiveCaptionText = Field()
  activeCaptionColor = Field()
  activeGradientCaptionColor = Field()
  inactiveCaptionColor = Field()
  inactiveGradientCaptionColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @menuBarTimer.GET
  def _getMenuBarTimer(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QWindowsStylePrivate::menuBarTimer'.
    """
    #  reads the data member int QQC2::QWindowsStylePrivate::menuBarTimer
    return self.uglySide.call(
        'ritual_get_4QQC220QWindowsStylePrivate12menuBarTimer',
    )

  @inactiveCaptionText.GET
  def _getInactiveCaptionText(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::inactiveCaptionText' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QWindowsStylePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQC2::QWindowsStylePrivate::inactiveCaptionText
    address = self.uglySide.call(
        'ritual_get_4QQC220QWindowsStylePrivate19inactiveCaptionText',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @activeCaptionColor.GET
  def _getActiveCaptionColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::activeCaptionColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QWindowsStylePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQC2::QWindowsStylePrivate::activeCaptionColor
    address = self.uglySide.call(
        'ritual_get_4QQC220QWindowsStylePrivate18activeCaptionColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @activeGradientCaptionColor.GET
  def _getActiveGradientCaptionColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::activeGradientCaptionColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQC2::QWindowsStylePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor
    #      QQC2::QWindowsStylePrivate::activeGradientCaptionColor
    address = self.uglySide.call(
        'ritual_get_4QQC220QWindowsStylePrivate26activeGradientCaptionColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @inactiveCaptionColor.GET
  def _getInactiveCaptionColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::inactiveCaptionColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QWindowsStylePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQC2::QWindowsStylePrivate::inactiveCaptionColor
    address = self.uglySide.call(
        'ritual_get_4QQC220QWindowsStylePrivate20inactiveCaptionColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @inactiveGradientCaptionColor.GET
  def _getInactiveGradientCaptionColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQC2::QWindowsStylePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor
    address = self.uglySide.call(
        'ritual_get_4QQC220QWindowsStylePrivate28inactiveGradientCaptionCol'
        'or',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @menuBarTimer.SET
  def _setMenuBarTimer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QWindowsStylePrivate::menuBarTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('menuBarTimer', value, int)
    #  writes the data member int QQC2::QWindowsStylePrivate::menuBarTimer
    self.uglySide.call(
        'ritual_set_4QQC220QWindowsStylePrivate12menuBarTimer', value,
    )

  @inactiveCaptionText.SET
  def _setInactiveCaptionText(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::inactiveCaptionText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('inactiveCaptionText', value, QColor)
    #  writes the data member QColor
    #      QQC2::QWindowsStylePrivate::inactiveCaptionText
    self.uglySide.call(
        'ritual_set_4QQC220QWindowsStylePrivate19inactiveCaptionText',
        self._valueOf(value),
    )

  @activeCaptionColor.SET
  def _setActiveCaptionColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::activeCaptionColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('activeCaptionColor', value, QColor)
    #  writes the data member QColor
    #      QQC2::QWindowsStylePrivate::activeCaptionColor
    self.uglySide.call(
        'ritual_set_4QQC220QWindowsStylePrivate18activeCaptionColor',
        self._valueOf(value),
    )

  @activeGradientCaptionColor.SET
  def _setActiveGradientCaptionColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::activeGradientCaptionColor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('activeGradientCaptionColor', value, QColor)
    #  writes the data member QColor
    #      QQC2::QWindowsStylePrivate::activeGradientCaptionColor
    self.uglySide.call(
        'ritual_set_4QQC220QWindowsStylePrivate26activeGradientCaptionColor',
        self._valueOf(value),
    )

  @inactiveCaptionColor.SET
  def _setInactiveCaptionColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::inactiveCaptionColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('inactiveCaptionColor', value, QColor)
    #  writes the data member QColor
    #      QQC2::QWindowsStylePrivate::inactiveCaptionColor
    self.uglySide.call(
        'ritual_set_4QQC220QWindowsStylePrivate20inactiveCaptionColor',
        self._valueOf(value),
    )

  @inactiveGradientCaptionColor.SET
  def _setInactiveGradientCaptionColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('inactiveGradientCaptionColor', value, QColor)
    #  writes the data member QColor
    #      QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor
    self.uglySide.call(
        'ritual_set_4QQC220QWindowsStylePrivate28inactiveGradientCaptionCol'
        'or',
        self._valueOf(value),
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
    'QQC2::QWindowsStylePrivate::QWindowsStylePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html
    """
    #  QQC2::QWindowsStylePrivate::QWindowsStylePrivate()
    self._noteCreation(QWindowsStylePrivate, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QWindowsStylePrivateC1Ev',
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

  def q_func(self) -> Optional[QQC2.QWindowsStyle]:
    """
    Calls Qt's 'QWindowsStyle *QQC2::QWindowsStylePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qwindowsstyleprivate.html#q_func

    Returns
    -------

    Optional[QQC2.QWindowsStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindowsStyle *QQC2::QWindowsStylePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN4QQC220QWindowsStylePrivate6q_funcEv',
    )
    return QQC2.QWindowsStyle._cuteAt(address)
