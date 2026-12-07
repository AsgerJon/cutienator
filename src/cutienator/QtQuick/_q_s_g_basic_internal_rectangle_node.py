"""
QSGBasicInternalRectangleNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbasicinternalrectanglenode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSGBasicInternalRectangleNode to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSGInternalRectangleNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from ..QtGui import QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGBasicInternalRectangleNode(QSGInternalRectangleNode):
  """
  The cute side of Qt's QSGBasicInternalRectangleNode: a plain Python object
  standing in front of one C++ QSGBasicInternalRectangleNode.

  It is built on the cute 'QSGInternalRectangleNode', as Qt's
  QSGBasicInternalRectangleNode is built on Qt's QSGInternalRectangleNode,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGBasicInternalRectangleNode that has a ritual and
  that Python can call so far, 21 names in all: 'setRect', 'setColor',
  'setPenColor', 'setPenWidth', 'setGradientVertical', 'setRadius',
  'setTopLeftRadius', 'setTopRightRadius', 'setBottomLeftRadius',
  'setBottomRightRadius', 'resetTopLeftRadius', 'resetTopRightRadius',
  'resetBottomLeftRadius', 'resetBottomRightRadius', 'setAntialiasing',
  'setAligned', 'update', 'supportsAntialiasing',
  'updateMaterialAntialiasing', 'updateMaterialBlending', 'updateGeometry'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QSGBasicInternalRectangleNode that Python can read are attributes, 18
  in all: 'm_rect', 'm_color', 'm_border_color', 'm_radius',
  'm_topLeftRadius', 'm_topRightRadius', 'm_bottomLeftRadius',
  'm_bottomRightRadius', 'm_pen_width', 'm_aligned', 'm_antialiasing',
  'm_gradient_is_opaque', 'm_dirty_geometry', 'm_gradient_is_vertical',
  'm_isTopLeftRadiusSet', 'm_isTopRightRadiusSet', 'm_isBottomLeftRadiusSet',
  'm_isBottomRightRadiusSet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QSGBasicInternalRectangleNode::setGradientStops(const
    QGradientStops &stops)': names 'QGradientStops', which has no cute class
    yet.

  What has no ritual
  ------------------

  1 of the 24 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSGBasicInternalRectangleNode is created at the first use, not by
    'QSGBasicInternalRectangleNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGBasicInternalRectangleNode.
  - Each name of Qt's QSGBasicInternalRectangleNode that has no cute function
    yet, 'updateGradientTexture', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - A class of a program built on QSGBasicInternalRectangleNode writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBasicInternalRectangleNode'

  #  A C++ QSGBasicInternalRectangleNode Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGBasicInternalRectangleNode'

  #  The functions Qt calls itself that QSGBasicInternalRectangleNode is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'supportsAntialiasing': (
          ('_ZNK29QSGBasicInternalRectangleNode20supportsAntialiasingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'updateMaterialAntialiasing': (
          ('_ZN29QSGBasicInternalRectangleNode26updateMaterialAntialiasingE'
           'v',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateMaterialBlending': (
          ('_ZN29QSGBasicInternalRectangleNode22updateMaterialBlendingEP6QF'
           'lagsIN7QSGNode13DirtyStateBitEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'memory', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBasicInternalRectangleNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rect = Field()
  m_color = Field()
  m_border_color = Field()
  m_radius = Field()
  m_topLeftRadius = Field()
  m_topRightRadius = Field()
  m_bottomLeftRadius = Field()
  m_bottomRightRadius = Field()
  m_pen_width = Field()
  m_aligned = Field()
  m_antialiasing = Field()
  m_gradient_is_opaque = Field()
  m_dirty_geometry = Field()
  m_gradient_is_vertical = Field()
  m_isTopLeftRadiusSet = Field()
  m_isTopRightRadiusSet = Field()
  m_isBottomLeftRadiusSet = Field()
  m_isBottomRightRadiusSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGBasicInternalRectangleNode::m_rect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGBasicInternalRectangleNode. It keeps this
    object alive while it is held.
    """
    #  reads the data member QRectF QSGBasicInternalRectangleNode::m_rect
    address = self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode6m_rect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGBasicInternalRectangleNode::m_color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGBasicInternalRectangleNode. It keeps this
    object alive while it is held.
    """
    #  reads the data member QColor QSGBasicInternalRectangleNode::m_color
    address = self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_border_color.GET
  def _getM_border_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QSGBasicInternalRectangleNode::m_border_color' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBasicInternalRectangleNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor
    #      QSGBasicInternalRectangleNode::m_border_color
    address = self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode14m_border_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'float QSGBasicInternalRectangleNode::m_radius'.
    """
    #  reads the data member float QSGBasicInternalRectangleNode::m_radius
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode8m_radius',
    )

  @m_topLeftRadius.GET
  def _getM_topLeftRadius(self) -> float:
    """
    Reads Qt's data member 'float
    QSGBasicInternalRectangleNode::m_topLeftRadius'.
    """
    #  reads the data member float
    #      QSGBasicInternalRectangleNode::m_topLeftRadius
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode15m_topLeftRadius',
    )

  @m_topRightRadius.GET
  def _getM_topRightRadius(self) -> float:
    """
    Reads Qt's data member 'float
    QSGBasicInternalRectangleNode::m_topRightRadius'.
    """
    #  reads the data member float
    #      QSGBasicInternalRectangleNode::m_topRightRadius
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode16m_topRightRadius',
    )

  @m_bottomLeftRadius.GET
  def _getM_bottomLeftRadius(self) -> float:
    """
    Reads Qt's data member 'float
    QSGBasicInternalRectangleNode::m_bottomLeftRadius'.
    """
    #  reads the data member float
    #      QSGBasicInternalRectangleNode::m_bottomLeftRadius
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode18m_bottomLeftRadius',
    )

  @m_bottomRightRadius.GET
  def _getM_bottomRightRadius(self) -> float:
    """
    Reads Qt's data member 'float
    QSGBasicInternalRectangleNode::m_bottomRightRadius'.
    """
    #  reads the data member float
    #      QSGBasicInternalRectangleNode::m_bottomRightRadius
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode19m_bottomRightRadius',
    )

  @m_pen_width.GET
  def _getM_pen_width(self) -> float:
    """
    Reads Qt's data member 'float
    QSGBasicInternalRectangleNode::m_pen_width'.
    """
    #  reads the data member float QSGBasicInternalRectangleNode::m_pen_width
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode11m_pen_width',
    )

  @m_aligned.GET
  def _getM_aligned(self) -> int:
    """
    Reads Qt's data member 'uint QSGBasicInternalRectangleNode::m_aligned'.
    """
    #  reads the data member uint QSGBasicInternalRectangleNode::m_aligned
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode9m_aligned',
    )

  @m_antialiasing.GET
  def _getM_antialiasing(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_antialiasing'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_antialiasing
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode14m_antialiasing',
    )

  @m_gradient_is_opaque.GET
  def _getM_gradient_is_opaque(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_gradient_is_opaque'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_gradient_is_opaque
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode20m_gradient_is_opaque',
    )

  @m_dirty_geometry.GET
  def _getM_dirty_geometry(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_dirty_geometry'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_dirty_geometry
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode16m_dirty_geometry',
    )

  @m_gradient_is_vertical.GET
  def _getM_gradient_is_vertical(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_gradient_is_vertical'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_gradient_is_vertical
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode22m_gradient_is_vertical',
    )

  @m_isTopLeftRadiusSet.GET
  def _getM_isTopLeftRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isTopLeftRadiusSet'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_isTopLeftRadiusSet
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode20m_isTopLeftRadiusSet',
    )

  @m_isTopRightRadiusSet.GET
  def _getM_isTopRightRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isTopRightRadiusSet'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_isTopRightRadiusSet
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode21m_isTopRightRadiusSet',
    )

  @m_isBottomLeftRadiusSet.GET
  def _getM_isBottomLeftRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isBottomLeftRadiusSet'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_isBottomLeftRadiusSet
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode23m_isBottomLeftRadiusSe'
        't',
    )

  @m_isBottomRightRadiusSet.GET
  def _getM_isBottomRightRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isBottomRightRadiusSet'.
    """
    #  reads the data member uint
    #      QSGBasicInternalRectangleNode::m_isBottomRightRadiusSet
    return self.uglySide.call(
        'ritual_get_29QSGBasicInternalRectangleNode24m_isBottomRightRadiusS'
        'et',
    )

  def supportsAntialiasing(self) -> bool:
    """
    Calls Qt's 'bool QSGBasicInternalRectangleNode::supportsAntialiasing()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html
    """
    #  bool QSGBasicInternalRectangleNode::supportsAntialiasing() const
    ritual = (
        'ritual_ZNK29QSGBasicInternalRectangleNode20supportsAntialiasingEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QSGBasicInternalRectangleNode20supportsAntialias'
          'ingEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGBasicInternalRectangleNode::m_rect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF QSGBasicInternalRectangleNode::m_rect
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode6m_rect',
        self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGBasicInternalRectangleNode::m_color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QSGBasicInternalRectangleNode::m_color
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode7m_color',
        self._valueOf(value),
    )

  @m_border_color.SET
  def _setM_border_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QSGBasicInternalRectangleNode::m_border_color'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_border_color', value, QColor)
    #  writes the data member QColor
    #      QSGBasicInternalRectangleNode::m_border_color
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode14m_border_color',
        self._valueOf(value),
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSGBasicInternalRectangleNode::m_radius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member float QSGBasicInternalRectangleNode::m_radius
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode8m_radius', value,
    )

  @m_topLeftRadius.SET
  def _setM_topLeftRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSGBasicInternalRectangleNode::m_topLeftRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_topLeftRadius', value, int, float)
    #  writes the data member float
    #      QSGBasicInternalRectangleNode::m_topLeftRadius
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode15m_topLeftRadius', value,
    )

  @m_topRightRadius.SET
  def _setM_topRightRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSGBasicInternalRectangleNode::m_topRightRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_topRightRadius', value, int, float)
    #  writes the data member float
    #      QSGBasicInternalRectangleNode::m_topRightRadius
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode16m_topRightRadius',
        value,
    )

  @m_bottomLeftRadius.SET
  def _setM_bottomLeftRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSGBasicInternalRectangleNode::m_bottomLeftRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottomLeftRadius', value, int, float)
    #  writes the data member float
    #      QSGBasicInternalRectangleNode::m_bottomLeftRadius
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode18m_bottomLeftRadius',
        value,
    )

  @m_bottomRightRadius.SET
  def _setM_bottomRightRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSGBasicInternalRectangleNode::m_bottomRightRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottomRightRadius', value, int, float)
    #  writes the data member float
    #      QSGBasicInternalRectangleNode::m_bottomRightRadius
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode19m_bottomRightRadius',
        value,
    )

  @m_pen_width.SET
  def _setM_pen_width(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSGBasicInternalRectangleNode::m_pen_width'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pen_width', value, int, float)
    #  writes the data member float
    #      QSGBasicInternalRectangleNode::m_pen_width
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode11m_pen_width', value,
    )

  @m_aligned.SET
  def _setM_aligned(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBasicInternalRectangleNode::m_aligned'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_aligned', value, int)
    #  writes the data member uint QSGBasicInternalRectangleNode::m_aligned
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode9m_aligned', value,
    )

  @m_antialiasing.SET
  def _setM_antialiasing(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_antialiasing'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_antialiasing', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_antialiasing
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode14m_antialiasing', value,
    )

  @m_gradient_is_opaque.SET
  def _setM_gradient_is_opaque(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_gradient_is_opaque'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gradient_is_opaque', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_gradient_is_opaque
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode20m_gradient_is_opaque',
        value,
    )

  @m_dirty_geometry.SET
  def _setM_dirty_geometry(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_dirty_geometry'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirty_geometry', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_dirty_geometry
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode16m_dirty_geometry',
        value,
    )

  @m_gradient_is_vertical.SET
  def _setM_gradient_is_vertical(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_gradient_is_vertical'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gradient_is_vertical', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_gradient_is_vertical
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode22m_gradient_is_vertical',
        value,
    )

  @m_isTopLeftRadiusSet.SET
  def _setM_isTopLeftRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isTopLeftRadiusSet'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isTopLeftRadiusSet', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_isTopLeftRadiusSet
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode20m_isTopLeftRadiusSet',
        value,
    )

  @m_isTopRightRadiusSet.SET
  def _setM_isTopRightRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isTopRightRadiusSet'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isTopRightRadiusSet', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_isTopRightRadiusSet
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode21m_isTopRightRadiusSet',
        value,
    )

  @m_isBottomLeftRadiusSet.SET
  def _setM_isBottomLeftRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isBottomLeftRadiusSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isBottomLeftRadiusSet', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_isBottomLeftRadiusSet
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode23m_isBottomLeftRadiusSe'
        't',
        value,
    )

  @m_isBottomRightRadiusSet.SET
  def _setM_isBottomRightRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalRectangleNode::m_isBottomRightRadiusSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isBottomRightRadiusSet', value, int)
    #  writes the data member uint
    #      QSGBasicInternalRectangleNode::m_isBottomRightRadiusSet
    self.uglySide.call(
        'ritual_set_29QSGBasicInternalRectangleNode24m_isBottomRightRadiusS'
        'et',
        value,
    )

  @overload(QRectF)
  def setRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#setRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGBasicInternalRectangleNode::setRect(const QRectF &rect)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode7setRectERK6QRectF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode7setRectERK6QRectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGBasicInternalRectangleNode::setColor(const QColor &color)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode8setColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode8setColorERK6QColor')
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QColor)
  def setPenColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setPenColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#setPenColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGBasicInternalRectangleNode::setPenColor(const QColor &color)
    ritual = (
        'ritual_ZN29QSGBasicInternalRectangleNode11setPenColorERK6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode11setPenColorERK6QCo'
          'lor')
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(float)
  def setPenWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setPenWidth(qreal
    width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#setPenWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setPenWidth(qreal width)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode11setPenWidthEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN29QSGBasicInternalRectangleNode11setPenWidthEd'
    self.uglySide.call(ritual, width)

  @overload(bool)
  def setGradientVertical(self, vertical: bool) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setGradientVertical(bool
    vertical)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html

    Parameters
    ----------

    vertical : bool
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setGradientVertical(bool vertical)
    ritual = (
        'ritual_ZN29QSGBasicInternalRectangleNode19setGradientVerticalEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode19setGradientVertica'
          'lEb')
    self.uglySide.call(ritual, vertical)

  @overload(float)
  def setRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setRadius(qreal radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#setRadius

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setRadius(qreal radius)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode9setRadiusEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN29QSGBasicInternalRectangleNode9setRadiusEd'
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setTopLeftRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setTopLeftRadius(qreal
    radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setTopLeftRadius(qreal radius)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode16setTopLeftRadiusEd'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode16setTopLeftRadiusEd')
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setTopRightRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setTopRightRadius(qreal
    radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setTopRightRadius(qreal radius)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode17setTopRightRadiusEd'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode17setTopRightRadiusE'
          'd')
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setBottomLeftRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setBottomLeftRadius(qreal
    radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setBottomLeftRadius(qreal radius)
    ritual = (
        'ritual_ZN29QSGBasicInternalRectangleNode19setBottomLeftRadiusEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode19setBottomLeftRadiu'
          'sEd')
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setBottomRightRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void
    QSGBasicInternalRectangleNode::setBottomRightRadius(qreal radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setBottomRightRadius(qreal radius)
    ritual = (
        'ritual_ZN29QSGBasicInternalRectangleNode20setBottomRightRadiusEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode20setBottomRightRadi'
          'usEd')
    self.uglySide.call(ritual, radius)

  @overload(bool)
  def setAntialiasing(self, antialiasing: bool) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setAntialiasing(bool
    antialiasing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#setAntialiasing

    Parameters
    ----------

    antialiasing : bool
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setAntialiasing(bool antialiasing)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode15setAntialiasingEb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode15setAntialiasingEb')
    self.uglySide.call(ritual, antialiasing)

  @overload(bool)
  def setAligned(self, aligned: bool) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::setAligned(bool
    aligned)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#setAligned

    Parameters
    ----------

    aligned : bool
      Passed on as it is.
    """
    #  void QSGBasicInternalRectangleNode::setAligned(bool aligned)
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode10setAlignedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN29QSGBasicInternalRectangleNode10setAlignedEb'
    self.uglySide.call(ritual, aligned)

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
    'QSGBasicInternalRectangleNode::QSGBasicInternalRectangleNode()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html
    """
    #  QSGBasicInternalRectangleNode::QSGBasicInternalRectangleNode()
    self._noteCreation(
        QSGBasicInternalRectangleNode, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN29QSGBasicInternalRectangleNodeC1Ev',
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

  def resetTopLeftRadius(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::resetTopLeftRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html
    """
    #  void QSGBasicInternalRectangleNode::resetTopLeftRadius()
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode18resetTopLeftRadiusEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode18resetTopLeftRadius'
          'Ev')
    self.uglySide.call(ritual)

  def resetTopRightRadius(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::resetTopRightRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html
    """
    #  void QSGBasicInternalRectangleNode::resetTopRightRadius()
    ritual = (
        'ritual_ZN29QSGBasicInternalRectangleNode19resetTopRightRadiusEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode19resetTopRightRadiu'
          'sEv')
    self.uglySide.call(ritual)

  def resetBottomLeftRadius(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::resetBottomLeftRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html
    """
    #  void QSGBasicInternalRectangleNode::resetBottomLeftRadius()
    ritual = (
        'ritual_ZN29QSGBasicInternalRectangleNode21resetBottomLeftRadiusEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode21resetBottomLeftRad'
          'iusEv')
    self.uglySide.call(ritual)

  def resetBottomRightRadius(self) -> None:
    """
    Calls Qt's 'void
    QSGBasicInternalRectangleNode::resetBottomRightRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html
    """
    #  void QSGBasicInternalRectangleNode::resetBottomRightRadius()
    ritual = (
        'ritual_ZN29QSGBasicInternalRectangleNode22resetBottomRightRadiusEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGBasicInternalRectangleNode22resetBottomRightRa'
          'diusEv')
    self.uglySide.call(ritual)

  def update(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#update
    """
    #  void QSGBasicInternalRectangleNode::update()
    ritual = 'ritual_ZN29QSGBasicInternalRectangleNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN29QSGBasicInternalRectangleNode6updateEv'
    self.uglySide.call(ritual)

  @abstract
  def updateMaterialAntialiasing(self) -> None:
    """
    Qt's 'void QSGBasicInternalRectangleNode::updateMaterialAntialiasing()',
    an abstract method: a class built on QSGBasicInternalRectangleNode writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html
    """

  @overload(int)
  @overload(NoneType)
  @abstract
  def updateMaterialBlending(self, state: Optional[int]) -> None:
    """
    Qt's 'void
    QSGBasicInternalRectangleNode::updateMaterialBlending(QSGNode::DirtyState
    *state)', an abstract method: a class built on
    QSGBasicInternalRectangleNode writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html

    Parameters
    ----------

    state : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.
    """

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalRectangleNode::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalrectanglenode.html#updateGeometry
    """
    #  void QSGBasicInternalRectangleNode::updateGeometry()
    self.uglySide.call(
        'ritual_ZN29QSGBasicInternalRectangleNode14updateGeometryEv',
    )

  @staticmethod
  def updateGradientTexture(*__, **_) -> Never:
    """
    Qt's 'void QSGBasicInternalRectangleNode::updateGradientTexture()':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QSGBasicInternalRectangleNode.updateGradientTexture' has no cute "
        "function yet. Qt's 'void "
        "QSGBasicInternalRectangleNode::updateGradientTexture()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
