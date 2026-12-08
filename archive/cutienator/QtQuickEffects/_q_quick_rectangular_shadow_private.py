"""
QQuickRectangularShadowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickEffects/6.12.0/QtQuickEffects/private/qquickrectangularshadow_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickRectangularShadowPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem, QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QVector4D
  from . import QQuickRectangularShadow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRectangularShadowPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickRectangularShadowPrivate: a plain Python object
  standing in front of one C++ QQuickRectangularShadowPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's
  QQuickRectangularShadowPrivate is built on Qt's QQuickItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickRectangularShadowPrivate that has a ritual and
  that Python can call so far, 15 names in all: 'q_func', 'initialize',
  'handleGeometryChange', 'handleItemChange', 'getPadding', 'updateColor',
  'updateShaderSource', 'updateSizeProperties', 'updateCached',
  'clampedRadius', 'clampedRadius4R', 'currentMaterial',
  'maybeSetImplicitAntialiasing', 'useIndividualRadius',
  'updateDefaultShader'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickRectangularShadowPrivate that
  Python can read are attributes, 9 in all: 'm_defaultMaterial',
  'm_material', 'm_color', 'm_offset', 'm_blur', 'm_radius', 'm_spread',
  'm_cached', 'm_initialized'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickRectangularShadow
    *QQuickRectangularShadowPrivate::q_func() const': takes in Python what
    'QQuickRectangularShadow *QQuickRectangularShadowPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQuickRectangularShadowPrivate is created at the first use, not
    by 'QQuickRectangularShadowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRectangularShadowPrivate.
  """

  #  The classes Qt writes inside QQuickRectangularShadowPrivate, each a
  #  class in here as in C++.

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickRectangularShadowPrivate::ExtraData: a plain
    Python object standing in front of one C++
    QQuickRectangularShadowPrivate::ExtraData.

    C++ hands a QQuickRectangularShadowPrivate::ExtraData around as a copy,
    so every C++ QQuickRectangularShadowPrivate::ExtraData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickRectangularShadowPrivate::ExtraData yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickRectangularShadowPrivate::ExtraData that Python can read are
    attributes, 8 in all: 'topLeftRadius', 'topRightRadius',
    'bottomLeftRadius', 'bottomRightRadius', 'isTopLeftRadiusSet',
    'isTopRightRadiusSet', 'isBottomLeftRadiusSet', 'isBottomRightRadiusSet';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickRectangularShadowPrivate::ExtraData::~ExtraData()': the
      destructor: Python removes its C++
      QQuickRectangularShadowPrivate::ExtraData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuickRectangularShadowPrivate::ExtraData is created at the
      first use, not by 'QQuickRectangularShadowPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickRectangularShadowPrivate::ExtraData back
      gives a copy the ritual made for Python, in a new cute
      QQuickRectangularShadowPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickRectangularShadowPrivate::ExtraData'

    #  Qt's '~QQuickRectangularShadowPrivate::ExtraData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickRectangularShadowPrivate::ExtraData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QQuickRectangularShadowPrivate9ExtraDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickRectangularShadowPrivate::ExtraData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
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
      QQuickRectangularShadowPrivate::ExtraData::topLeftRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::topLeftRadius
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData13topLeftRa'
          'dius',
      )

    @topRightRadius.GET
    def _getTopRightRadius(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickRectangularShadowPrivate::ExtraData::topRightRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::topRightRadius
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData14topRightR'
          'adius',
      )

    @bottomLeftRadius.GET
    def _getBottomLeftRadius(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickRectangularShadowPrivate::ExtraData::bottomLeftRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::bottomLeftRadius
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData16bottomLef'
          'tRadius',
      )

    @bottomRightRadius.GET
    def _getBottomRightRadius(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickRectangularShadowPrivate::ExtraData::bottomRightRadius'.
      """
      #  reads the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::bottomRightRadius
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData17bottomRig'
          'htRadius',
      )

    @isTopLeftRadiusSet.GET
    def _getIsTopLeftRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isTopLeftRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::isTopLeftRadiusSet
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData18isTopLeft'
          'RadiusSet',
      )

    @isTopRightRadiusSet.GET
    def _getIsTopRightRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isTopRightRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::isTopRightRadiusSet
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData19isTopRigh'
          'tRadiusSet',
      )

    @isBottomLeftRadiusSet.GET
    def _getIsBottomLeftRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isBottomLeftRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::isBottomLeftRadiusSet
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData21isBottomL'
          'eftRadiusSet',
      )

    @isBottomRightRadiusSet.GET
    def _getIsBottomRightRadiusSet(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isBottomRightRadiusSet'.
      """
      #  reads the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::
      #      isBottomRightRadiusSet
      return self.uglySide.call(
          'ritual_get_30QQuickRectangularShadowPrivate9ExtraData22isBottomR'
          'ightRadiusSet',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @topLeftRadius.SET
    def _setTopLeftRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectangularShadowPrivate::ExtraData::topLeftRadius'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topLeftRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::topLeftRadius
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData13topLeftRa'
          'dius',
          value,
      )

    @topRightRadius.SET
    def _setTopRightRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectangularShadowPrivate::ExtraData::topRightRadius'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topRightRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::topRightRadius
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData14topRightR'
          'adius',
          value,
      )

    @bottomLeftRadius.SET
    def _setBottomLeftRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectangularShadowPrivate::ExtraData::bottomLeftRadius'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomLeftRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::bottomLeftRadius
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData16bottomLef'
          'tRadius',
          value,
      )

    @bottomRightRadius.SET
    def _setBottomRightRadius(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickRectangularShadowPrivate::ExtraData::bottomRightRadius'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomRightRadius', value, int, float)
      #  writes the data member qreal
      #      QQuickRectangularShadowPrivate::ExtraData::bottomRightRadius
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData17bottomRig'
          'htRadius',
          value,
      )

    @isTopLeftRadiusSet.SET
    def _setIsTopLeftRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isTopLeftRadiusSet'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isTopLeftRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::isTopLeftRadiusSet
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData18isTopLeft'
          'RadiusSet',
          value,
      )

    @isTopRightRadiusSet.SET
    def _setIsTopRightRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isTopRightRadiusSet'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isTopRightRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::isTopRightRadiusSet
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData19isTopRigh'
          'tRadiusSet',
          value,
      )

    @isBottomLeftRadiusSet.SET
    def _setIsBottomLeftRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isBottomLeftRadiusSet'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isBottomLeftRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::isBottomLeftRadiusSet
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData21isBottomL'
          'eftRadiusSet',
          value,
      )

    @isBottomRightRadiusSet.SET
    def _setIsBottomRightRadiusSet(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickRectangularShadowPrivate::ExtraData::isBottomRightRadiusSet'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isBottomRightRadiusSet', value, int)
      #  writes the data member unsigned int
      #      QQuickRectangularShadowPrivate::ExtraData::
      #      isBottomRightRadiusSet
      self.uglySide.call(
          'ritual_set_30QQuickRectangularShadowPrivate9ExtraData22isBottomR'
          'ightRadiusSet',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraData:
      """
      Gives a new QQuickRectangularShadowPrivate::ExtraData made by Qt's copy
      constructor: a C++ QQuickRectangularShadowPrivate::ExtraData of its
      own, which Python owns, holding what this one holds.
      """
      return QQuickRectangularShadowPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickRectangularShadowPrivate::ExtraData whole."""
      return QQuickRectangularShadowPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickRectangularShadowPrivate::ExtraData::ExtraData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickrectangularshadowprivate-extradata.html
      """
      #  QQuickRectangularShadowPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickRectangularShadowPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuickEffects',
              'ritual_ZN30QQuickRectangularShadowPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickRectangularShadowPrivate.ExtraData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickRectangularShadowPrivate::ExtraData::ExtraData(const
      QQuickRectangularShadowPrivate::ExtraData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickrectangularshadowprivate-extradata.html

      Parameters
      ----------

      other : QQuickRectangularShadowPrivate.ExtraData
        Passed on as a value: Qt reads the C++
        QQuickRectangularShadowPrivate::ExtraData, which stays Python's own.
      """
      #  QQuickRectangularShadowPrivate::ExtraData::ExtraData(const
      #      QQuickRectangularShadowPrivate::ExtraData &other)
      self._noteCreation(
          QQuickRectangularShadowPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuickEffects',
              'ritual_ZN30QQuickRectangularShadowPrivate9ExtraDataC1ERKS0_',
              self._valueOf(other),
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
  __qt_class__ = 'QQuickRectangularShadowPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRectangularShadowPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_defaultMaterial = Field()
  m_material = Field()
  m_color = Field()
  m_offset = Field()
  m_blur = Field()
  m_radius = Field()
  m_spread = Field()
  m_cached = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_defaultMaterial.GET
  def _getM_defaultMaterial(self) -> Optional[QQuickShaderEffect]:
    """
    Reads Qt's data member 'QQuickShaderEffect *
    QQuickRectangularShadowPrivate::m_defaultMaterial'.
    """
    #  reads the data member QQuickShaderEffect *
    #      QQuickRectangularShadowPrivate::m_defaultMaterial
    address = self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate17m_defaultMaterial',
    )
    from ..QtQuick import QQuickShaderEffect
    return QQuickShaderEffect._cuteAt(address)

  @m_material.GET
  def _getM_material(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickRectangularShadowPrivate::m_material'.
    """
    #  reads the data member QQuickItem *
    #      QQuickRectangularShadowPrivate::m_material
    address = self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate10m_material',
    )
    return QQuickItem._cuteAt(address)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickRectangularShadowPrivate::m_color'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickRectangularShadowPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QColor QQuickRectangularShadowPrivate::m_color
    address = self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_offset.GET
  def _getM_offset(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    QQuickRectangularShadowPrivate::m_offset' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickRectangularShadowPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector2D
    #      QQuickRectangularShadowPrivate::m_offset
    address = self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate8m_offset',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_blur.GET
  def _getM_blur(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickRectangularShadowPrivate::m_blur'.
    """
    #  reads the data member qreal QQuickRectangularShadowPrivate::m_blur
    return self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate6m_blur',
    )

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickRectangularShadowPrivate::m_radius'.
    """
    #  reads the data member qreal QQuickRectangularShadowPrivate::m_radius
    return self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate8m_radius',
    )

  @m_spread.GET
  def _getM_spread(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickRectangularShadowPrivate::m_spread'.
    """
    #  reads the data member qreal QQuickRectangularShadowPrivate::m_spread
    return self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate8m_spread',
    )

  @m_cached.GET
  def _getM_cached(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangularShadowPrivate::m_cached'.
    """
    #  reads the data member bool QQuickRectangularShadowPrivate::m_cached
    return self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate8m_cached',
    )

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangularShadowPrivate::m_initialized'.
    """
    #  reads the data member bool
    #      QQuickRectangularShadowPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_30QQuickRectangularShadowPrivate13m_initialized',
    )

  def getPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickRectangularShadowPrivate::getPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html#getPadding
    """
    #  qreal QQuickRectangularShadowPrivate::getPadding() const
    return self.uglySide.call(
        'ritual_ZNK30QQuickRectangularShadowPrivate10getPaddingEv',
    )

  @overload(float)
  def clampedRadius(self, radius: float) -> float:
    """
    Calls Qt's 'qreal QQuickRectangularShadowPrivate::clampedRadius(qreal
    radius) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html#clampedRadius

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  qreal QQuickRectangularShadowPrivate::clampedRadius(qreal radius)
    #      const
    return self.uglySide.call(
        'ritual_ZNK30QQuickRectangularShadowPrivate13clampedRadiusEd',
        radius,
    )

  def clampedRadius4R(self) -> QVector4D:
    """
    Calls Qt's 'QVector4D QQuickRectangularShadowPrivate::clampedRadius4R()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QQuickRectangularShadowPrivate::clampedRadius4R() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuickRectangularShadowPrivate15clampedRadius4REv',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def currentMaterial(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickRectangularShadowPrivate::currentMaterial()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickRectangularShadowPrivate::currentMaterial() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuickRectangularShadowPrivate15currentMaterialEv',
    )
    return QQuickItem._cuteAt(address)

  def useIndividualRadius(self) -> bool:
    """
    Calls Qt's 'bool QQuickRectangularShadowPrivate::useIndividualRadius()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html
    """
    #  bool QQuickRectangularShadowPrivate::useIndividualRadius() const
    return self.uglySide.call(
        'ritual_ZNK30QQuickRectangularShadowPrivate19useIndividualRadiusEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_defaultMaterial.SET
  def _setM_defaultMaterial(self, value: QQuickShaderEffect) -> None:
    """
    Writes Qt's data member 'QQuickShaderEffect *
    QQuickRectangularShadowPrivate::m_defaultMaterial'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickShaderEffect
    if not isinstance(value, (QQuickShaderEffect, NoneType)):
      raise TypeException(
          'm_defaultMaterial', value, QQuickShaderEffect, NoneType)
    #  writes the data member QQuickShaderEffect *
    #      QQuickRectangularShadowPrivate::m_defaultMaterial
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate17m_defaultMaterial',
        self._addressOf(value),
    )

  @m_material.SET
  def _setM_material(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickRectangularShadowPrivate::m_material'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_material', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickRectangularShadowPrivate::m_material
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate10m_material',
        self._addressOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickRectangularShadowPrivate::m_color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QQuickRectangularShadowPrivate::m_color
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate7m_color',
        self._valueOf(value),
    )

  @m_offset.SET
  def _setM_offset(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QQuickRectangularShadowPrivate::m_offset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_offset', value, QVector2D)
    #  writes the data member QVector2D
    #      QQuickRectangularShadowPrivate::m_offset
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate8m_offset',
        self._valueOf(value),
    )

  @m_blur.SET
  def _setM_blur(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickRectangularShadowPrivate::m_blur'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_blur', value, int, float)
    #  writes the data member qreal QQuickRectangularShadowPrivate::m_blur
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate6m_blur', value,
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickRectangularShadowPrivate::m_radius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member qreal QQuickRectangularShadowPrivate::m_radius
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate8m_radius', value,
    )

  @m_spread.SET
  def _setM_spread(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickRectangularShadowPrivate::m_spread'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_spread', value, int, float)
    #  writes the data member qreal QQuickRectangularShadowPrivate::m_spread
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate8m_spread', value,
    )

  @m_cached.SET
  def _setM_cached(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRectangularShadowPrivate::m_cached'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cached', value, bool)
    #  writes the data member bool QQuickRectangularShadowPrivate::m_cached
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate8m_cached', value,
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangularShadowPrivate::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      QQuickRectangularShadowPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_30QQuickRectangularShadowPrivate13m_initialized', value,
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
    'QQuickRectangularShadowPrivate::QQuickRectangularShadowPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html
    """
    #  QQuickRectangularShadowPrivate::QQuickRectangularShadowPrivate()
    self._noteCreation(
        QQuickRectangularShadowPrivate, lambda: Rituals.callFrom(
            'QtQuickEffects',
            'ritual_ZN30QQuickRectangularShadowPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickRectangularShadow]:
    """
    Calls Qt's 'QQuickRectangularShadow
    *QQuickRectangularShadowPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html#q_func

    Returns
    -------

    Optional[QQuickRectangularShadow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRectangularShadow *QQuickRectangularShadowPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate6q_funcEv',
    )
    from . import QQuickRectangularShadow
    return QQuickRectangularShadow._cuteAt(address)

  def initialize(self) -> None:
    """
    Calls Qt's 'void QQuickRectangularShadowPrivate::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html#initialize
    """
    #  void QQuickRectangularShadowPrivate::initialize()
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate10initializeEv',
    )

  @overload(QRectF, QRectF)
  def handleGeometryChange(
      self,
      newGeometry: QRectF,
      oldGeometry: QRectF,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickRectangularShadowPrivate::handleGeometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickRectangularShadowPrivate::handleGeometryChange(const QRectF
    #      &newGeometry, const QRectF &oldGeometry)
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate20handleGeometryChangeERK'
        '6QRectFS2_',
        self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def handleItemChange(
      self,
      change: QQuickItem.ItemChange,
      value: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickRectangularShadowPrivate::handleItemChange(QQuickItem::ItemChange
    change, const QQuickItem::ItemChangeData &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    value : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickRectangularShadowPrivate::handleItemChange(QQuickItem::
    #      ItemChange change, const QQuickItem::ItemChangeData &value)
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate16handleItemChangeEN10QQu'
        'ickItem10ItemChangeERKNS0_14ItemChangeDataE',
        change.value, self._valueOf(value),
    )

  def updateColor(self) -> None:
    """
    Calls Qt's 'void QQuickRectangularShadowPrivate::updateColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html#updateColor
    """
    #  void QQuickRectangularShadowPrivate::updateColor()
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate11updateColorEv',
    )

  def updateShaderSource(self) -> None:
    """
    Calls Qt's 'void QQuickRectangularShadowPrivate::updateShaderSource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html
    """
    #  void QQuickRectangularShadowPrivate::updateShaderSource()
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate18updateShaderSourceEv',
    )

  def updateSizeProperties(self) -> None:
    """
    Calls Qt's 'void QQuickRectangularShadowPrivate::updateSizeProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html
    """
    #  void QQuickRectangularShadowPrivate::updateSizeProperties()
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate20updateSizePropertiesEv',
    )

  def updateCached(self) -> None:
    """
    Calls Qt's 'void QQuickRectangularShadowPrivate::updateCached()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html#updateCached
    """
    #  void QQuickRectangularShadowPrivate::updateCached()
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate12updateCachedEv',
    )

  def maybeSetImplicitAntialiasing(self) -> None:
    """
    Calls Qt's 'void
    QQuickRectangularShadowPrivate::maybeSetImplicitAntialiasing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html
    """
    #  void QQuickRectangularShadowPrivate::maybeSetImplicitAntialiasing()
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate28maybeSetImplicitAntiali'
        'asingEv',
    )

  def updateDefaultShader(self) -> None:
    """
    Calls Qt's 'void QQuickRectangularShadowPrivate::updateDefaultShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangularshadowprivate.html
    """
    #  void QQuickRectangularShadowPrivate::updateDefaultShader()
    self.uglySide.call(
        'ritual_ZN30QQuickRectangularShadowPrivate19updateDefaultShaderEv',
    )
