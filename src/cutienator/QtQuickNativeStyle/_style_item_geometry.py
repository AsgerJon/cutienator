"""
StyleItemGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means StyleItemGeometry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class StyleItemGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's StyleItemGeometry: a plain Python object standing in
  front of one C++ StyleItemGeometry.

  C++ hands a StyleItemGeometry around as a copy, so every C++
  StyleItemGeometry behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's StyleItemGeometry yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's StyleItemGeometry that
  Python can read are attributes, 6 in all: 'minimumSize', 'implicitSize',
  'contentRect', 'layoutRect', 'ninePatchMargins', 'focusFrameRadius'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'StyleItemGeometry::~StyleItemGeometry()': the destructor: Python
    removes its C++ StyleItemGeometry by it, and has no other use for it.

  What to expect
  --------------

  - The C++ StyleItemGeometry is created at the first use, not by
    'StyleItemGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a StyleItemGeometry back gives a copy the ritual made
    for Python, in a new cute StyleItemGeometry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'StyleItemGeometry'

  #  Qt's '~StyleItemGeometry()'. Naming it makes this a value class: Python
  #  owns every C++ StyleItemGeometry behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17StyleItemGeometryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's StyleItemGeometry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  minimumSize = Field()
  implicitSize = Field()
  contentRect = Field()
  layoutRect = Field()
  ninePatchMargins = Field()
  focusFrameRadius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimumSize.GET
  def _getMinimumSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize StyleItemGeometry::minimumSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this StyleItemGeometry. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize StyleItemGeometry::minimumSize
    address = self.uglySide.call(
        'ritual_get_17StyleItemGeometry11minimumSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @implicitSize.GET
  def _getImplicitSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize StyleItemGeometry::implicitSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this StyleItemGeometry. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize StyleItemGeometry::implicitSize
    address = self.uglySide.call(
        'ritual_get_17StyleItemGeometry12implicitSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @contentRect.GET
  def _getContentRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect StyleItemGeometry::contentRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this StyleItemGeometry. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect StyleItemGeometry::contentRect
    address = self.uglySide.call(
        'ritual_get_17StyleItemGeometry11contentRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @layoutRect.GET
  def _getLayoutRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect StyleItemGeometry::layoutRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this StyleItemGeometry. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect StyleItemGeometry::layoutRect
    address = self.uglySide.call(
        'ritual_get_17StyleItemGeometry10layoutRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @ninePatchMargins.GET
  def _getNinePatchMargins(self) -> QMargins:
    """
    Reads Qt's data member 'QMargins StyleItemGeometry::ninePatchMargins' in
    place: what it gives stands for the member itself, and a change made
    through it changes this StyleItemGeometry. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMargins StyleItemGeometry::ninePatchMargins
    address = self.uglySide.call(
        'ritual_get_17StyleItemGeometry16ninePatchMargins',
    )
    from ..QtCore import QMargins
    return QMargins._cuteInside(address, self)

  @focusFrameRadius.GET
  def _getFocusFrameRadius(self) -> float:
    """
    Reads Qt's data member 'qreal StyleItemGeometry::focusFrameRadius'.
    """
    #  reads the data member qreal StyleItemGeometry::focusFrameRadius
    return self.uglySide.call(
        'ritual_get_17StyleItemGeometry16focusFrameRadius',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimumSize.SET
  def _setMinimumSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize StyleItemGeometry::minimumSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('minimumSize', value, QSize)
    #  writes the data member QSize StyleItemGeometry::minimumSize
    self.uglySide.call(
        'ritual_set_17StyleItemGeometry11minimumSize', self._valueOf(value),
    )

  @implicitSize.SET
  def _setImplicitSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize StyleItemGeometry::implicitSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('implicitSize', value, QSize)
    #  writes the data member QSize StyleItemGeometry::implicitSize
    self.uglySide.call(
        'ritual_set_17StyleItemGeometry12implicitSize', self._valueOf(value),
    )

  @contentRect.SET
  def _setContentRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect StyleItemGeometry::contentRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('contentRect', value, QRect)
    #  writes the data member QRect StyleItemGeometry::contentRect
    self.uglySide.call(
        'ritual_set_17StyleItemGeometry11contentRect', self._valueOf(value),
    )

  @layoutRect.SET
  def _setLayoutRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect StyleItemGeometry::layoutRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('layoutRect', value, QRect)
    #  writes the data member QRect StyleItemGeometry::layoutRect
    self.uglySide.call(
        'ritual_set_17StyleItemGeometry10layoutRect', self._valueOf(value),
    )

  @ninePatchMargins.SET
  def _setNinePatchMargins(self, value: QMargins) -> None:
    """
    Writes Qt's data member 'QMargins StyleItemGeometry::ninePatchMargins'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMargins
    if not isinstance(value, QMargins):
      raise TypeException('ninePatchMargins', value, QMargins)
    #  writes the data member QMargins StyleItemGeometry::ninePatchMargins
    self.uglySide.call(
        'ritual_set_17StyleItemGeometry16ninePatchMargins',
        self._valueOf(value, 'QMargins'),
    )

  @focusFrameRadius.SET
  def _setFocusFrameRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal StyleItemGeometry::focusFrameRadius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('focusFrameRadius', value, int, float)
    #  writes the data member qreal StyleItemGeometry::focusFrameRadius
    self.uglySide.call(
        'ritual_set_17StyleItemGeometry16focusFrameRadius', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StyleItemGeometry:
    """
    Gives a new StyleItemGeometry made by Qt's copy constructor: a C++
    StyleItemGeometry of its own, which Python owns, holding what this one
    holds.
    """
    return StyleItemGeometry(self)

  def __deepcopy__(self, memo: dict) -> StyleItemGeometry:
    """As '__copy__': C++ copies a StyleItemGeometry whole."""
    return StyleItemGeometry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'StyleItemGeometry::StyleItemGeometry()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/styleitemgeometry.html#StyleItemGeometry
    """
    #  StyleItemGeometry::StyleItemGeometry()
    self._noteCreation(StyleItemGeometry, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN17StyleItemGeometryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StyleItemGeometry) -> None:
    """
    Notes what was given, for Qt's
    'StyleItemGeometry::StyleItemGeometry(const StyleItemGeometry &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/styleitemgeometry.html#StyleItemGeometry

    Parameters
    ----------

    other : StyleItemGeometry
      Passed on as a value: Qt reads the C++ StyleItemGeometry, which stays
      Python's own.
    """
    #  StyleItemGeometry::StyleItemGeometry(const StyleItemGeometry &other)
    self._noteCreation(StyleItemGeometry, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN17StyleItemGeometryC1ERKS_',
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
