"""
QQuickRectanglePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickrectangle_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickRectanglePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickRectangle

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRectanglePrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickRectanglePrivate: a plain Python object
  standing in front of one C++ QQuickRectanglePrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickRectanglePrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickRectanglePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func',
  'maybeSetImplicitAntialiasing'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickRectanglePrivate that Python can
  read are attributes, 4 in all: 'color', 'gradient', 'pen', 'radius'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickRectangle *QQuickRectanglePrivate::q_func() const':
    takes in Python what 'QQuickRectangle *QQuickRectanglePrivate::q_func()'
    takes.
  - Qt's 'QQuickRectanglePrivate::~QQuickRectanglePrivate()': the destructor:
    Python never removes a C++ QQuickRectanglePrivate.

  What to expect
  --------------

  - The C++ QQuickRectanglePrivate is created at the first use, not by
    'QQuickRectanglePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRectanglePrivate.
  """

  #  The classes Qt writes inside QQuickRectanglePrivate, each a class in
  #  here as in C++.

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickRectanglePrivate::ExtraData: a plain Python
    object standing in front of one C++ QQuickRectanglePrivate::ExtraData.

    What exists
    -----------

    No function of Qt's QQuickRectanglePrivate::ExtraData yet. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QQuickRectanglePrivate::ExtraData that Python can read are attributes, 8
    in all: 'topLeftRadius', 'topRightRadius', 'bottomLeftRadius',
    'bottomRightRadius', 'isTopLeftRadiusSet', 'isTopRightRadiusSet',
    'isBottomLeftRadiusSet', 'isBottomRightRadiusSet'; see the section
    'NAMESPACE'.

    What to expect
    --------------

    - The C++ QQuickRectanglePrivate::ExtraData is created at the first use,
      not by 'QQuickRectanglePrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQuickRectanglePrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickRectanglePrivate::ExtraData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickRectanglePrivate::ExtraData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    topLeftRadius = Field()
    topRightRadius = Field()
    bottomLeftRadius = Field()
    bottomRightRadius = Field()
    isTopLeftRadiusSet = Field()
    isTopRightRadiusSet = Field()
    isBottomLeftRadiusSet = Field()
    isBottomRightRadiusSet = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @topLeftRadius.GET
    def _getTopLeftRadius(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::topLeftRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectanglePrivate::ExtraData::topLeftRadius
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData13topLeftRadius',
      )

    @topRightRadius.GET
    def _getTopRightRadius(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::topRightRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectanglePrivate::ExtraData::topRightRadius
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData14topRightRadius',
      )

    @bottomLeftRadius.GET
    def _getBottomLeftRadius(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::bottomLeftRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectanglePrivate::ExtraData::bottomLeftRadius
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData16bottomLeftRadius',
      )

    @bottomRightRadius.GET
    def _getBottomRightRadius(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::bottomRightRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectanglePrivate::ExtraData::bottomRightRadius
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData17bottomRightRadius',
      )

    @isTopLeftRadiusSet.GET
    def _getIsTopLeftRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isTopLeftRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isTopLeftRadiusSet
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData18isTopLeftRadiusSe'
          't',
      )

    @isTopRightRadiusSet.GET
    def _getIsTopRightRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isTopRightRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isTopRightRadiusSet
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData19isTopRightRadiusS'
          'et',
      )

    @isBottomLeftRadiusSet.GET
    def _getIsBottomLeftRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isBottomLeftRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isBottomLeftRadiusSet
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData21isBottomLeftRadiu'
          'sSet',
      )

    @isBottomRightRadiusSet.GET
    def _getIsBottomRightRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isBottomRightRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isBottomRightRadiusSet
      return self.uglySide.call(
          'ritual_get_22QQuickRectanglePrivate9ExtraData22isBottomRightRadi'
          'usSet',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @topLeftRadius.SET
    def _setTopLeftRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::topLeftRadius'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topLeftRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectanglePrivate::ExtraData::topLeftRadius
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData13topLeftRadius',
          value,
      )

    @topRightRadius.SET
    def _setTopRightRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::topRightRadius'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topRightRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectanglePrivate::ExtraData::topRightRadius
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData14topRightRadius',
          value,
      )

    @bottomLeftRadius.SET
    def _setBottomLeftRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::bottomLeftRadius'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomLeftRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectanglePrivate::ExtraData::bottomLeftRadius
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData16bottomLeftRadius',
          value,
      )

    @bottomRightRadius.SET
    def _setBottomRightRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectanglePrivate::ExtraData::bottomRightRadius'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomRightRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectanglePrivate::ExtraData::bottomRightRadius
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData17bottomRightRadius',
          value,
      )

    @isTopLeftRadiusSet.SET
    def _setIsTopLeftRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isTopLeftRadiusSet'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isTopLeftRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isTopLeftRadiusSet
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData18isTopLeftRadiusSe'
          't',
          value,
      )

    @isTopRightRadiusSet.SET
    def _setIsTopRightRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isTopRightRadiusSet'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isTopRightRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isTopRightRadiusSet
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData19isTopRightRadiusS'
          'et',
          value,
      )

    @isBottomLeftRadiusSet.SET
    def _setIsBottomLeftRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isBottomLeftRadiusSet'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isBottomLeftRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isBottomLeftRadiusSet
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData21isBottomLeftRadiu'
          'sSet',
          value,
      )

    @isBottomRightRadiusSet.SET
    def _setIsBottomRightRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectanglePrivate::ExtraData::isBottomRightRadiusSet'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isBottomRightRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectanglePrivate::ExtraData::isBottomRightRadiusSet
      self.uglySide.call(
          'ritual_set_22QQuickRectanglePrivate9ExtraData22isBottomRightRadi'
          'usSet',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickRectanglePrivate::ExtraData::ExtraData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickrectangleprivate-extradata.html#ExtraData
      """
      #  QQuickRectanglePrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickRectanglePrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN22QQuickRectanglePrivate9ExtraDataC1Ev',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRectanglePrivate'

  #  A C++ QQuickRectanglePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRectanglePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRectanglePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  color = Field()
  gradient = Field()
  pen = Field()
  radius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickRectanglePrivate::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickRectanglePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QQuickRectanglePrivate::color
    address = self.uglySide.call('ritual_get_22QQuickRectanglePrivate5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @gradient.GET
  def _getGradient(self) -> QJSValue:
    """
    Reads Qt's data member 'QJSValue QQuickRectanglePrivate::gradient' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickRectanglePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QJSValue QQuickRectanglePrivate::gradient
    address = self.uglySide.call(
        'ritual_get_22QQuickRectanglePrivate8gradient',
    )
    from ..QtQml import QJSValue
    return QJSValue._cuteInside(address, self)

  @pen.GET
  def _getPen(self) -> Optional[QQuickPen]:
    """
    Reads Qt's data member 'QQuickPen * QQuickRectanglePrivate::pen'.
    """
    #  reads the data member QQuickPen * QQuickRectanglePrivate::pen
    address = self.uglySide.call('ritual_get_22QQuickRectanglePrivate3pen')
    from . import QQuickPen
    return QQuickPen._cuteAt(address)

  @radius.GET
  def _getRadius(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickRectanglePrivate::radius'.
    """
    #  reads the data member qreal QQuickRectanglePrivate::radius
    return self.uglySide.call('ritual_get_22QQuickRectanglePrivate6radius')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickRectanglePrivate::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QQuickRectanglePrivate::color
    self.uglySide.call(
        'ritual_set_22QQuickRectanglePrivate5color', self._valueOf(value),
    )

  @gradient.SET
  def _setGradient(self, value: QJSValue) -> None:
    """
    Writes Qt's data member 'QJSValue QQuickRectanglePrivate::gradient'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QJSValue
    if not isinstance(value, QJSValue):
      raise TypeException('gradient', value, QJSValue)
    #  writes the data member QJSValue QQuickRectanglePrivate::gradient
    self.uglySide.call(
        'ritual_set_22QQuickRectanglePrivate8gradient', self._valueOf(value),
    )

  @pen.SET
  def _setPen(self, value: QQuickPen) -> None:
    """
    Writes Qt's data member 'QQuickPen * QQuickRectanglePrivate::pen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickPen
    if not isinstance(value, (QQuickPen, NoneType)):
      raise TypeException('pen', value, QQuickPen, NoneType)
    #  writes the data member QQuickPen * QQuickRectanglePrivate::pen
    self.uglySide.call(
        'ritual_set_22QQuickRectanglePrivate3pen', self._addressOf(value),
    )

  @radius.SET
  def _setRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickRectanglePrivate::radius'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('radius', value, int, float)
    #  writes the data member qreal QQuickRectanglePrivate::radius
    self.uglySide.call('ritual_set_22QQuickRectanglePrivate6radius', value)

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
    'QQuickRectanglePrivate::QQuickRectanglePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleprivate.html#QQuickRectanglePrivate
    """
    #  QQuickRectanglePrivate::QQuickRectanglePrivate()
    self._noteCreation(QQuickRectanglePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickRectanglePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickRectangle]:
    """
    Calls Qt's 'QQuickRectangle *QQuickRectanglePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrectangleprivate.html#q_func

    Returns
    -------

    Optional[QQuickRectangle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRectangle *QQuickRectanglePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickRectanglePrivate6q_funcEv',
    )
    from . import QQuickRectangle
    return QQuickRectangle._cuteAt(address)

  def maybeSetImplicitAntialiasing(self) -> None:
    """
    Calls Qt's 'void QQuickRectanglePrivate::maybeSetImplicitAntialiasing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleprivate.html
    """
    #  void QQuickRectanglePrivate::maybeSetImplicitAntialiasing()
    self.uglySide.call(
        'ritual_ZN22QQuickRectanglePrivate28maybeSetImplicitAntialiasingEv',
    )
