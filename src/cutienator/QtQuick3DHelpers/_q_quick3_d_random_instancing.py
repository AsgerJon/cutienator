"""
QQuick3DRandomInstancing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/randominstancing_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DRandomInstancing to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject
  from ..QtGui import QVector3D
  from . import QQuick3DInstanceRange
  from ..QtQuick3D import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DInstanceRange = WAIT['QQuick3DInstanceRange']
  QQuick3DObject = WAIT['QQuick3DObject']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DRandomInstancing(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DRandomInstancing: a plain Python object
  standing in front of one C++ QQuick3DRandomInstancing.

  What exists
  -----------

  Every function of Qt's QQuick3DRandomInstancing that has a ritual and that
  Python can call so far, 32 names in all: 'metaObject', 'tr',
  'getInstanceBuffer', 'instanceCount', 'randomSeed', 'position', 'scale',
  'rotation', 'color', 'customData', 'colorModel', 'gridSpacing',
  'setGridSpacing', 'setInstanceCount', 'setRandomSeed', 'setPosition',
  'setScale', 'setRotation', 'setColor', 'setCustomData', 'setColorModel',
  'instanceCountChanged', 'randomSeedChanged', 'positionChanged',
  'scaleChanged', 'rotationChanged', 'colorChanged', 'customDataChanged',
  'colorModelChanged', 'gridSpacingChanged', 'handleChange',
  'generateInstanceTable'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuick3DRandomInstancing that Python
  can read are attributes, 12 in all: 'm_randomCount', 'm_randomSeed',
  'm_dirty', 'm_gridMode', 'm_instanceData', 'm_position', 'm_scale',
  'm_rotation', 'm_color', 'm_customData', 'm_colorModel', 'm_gridSpacing';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DRandomInstancing::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DRandomInstancing::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DRandomInstancing::~QQuick3DRandomInstancing()': the
    destructor: Python never removes a C++ QQuick3DRandomInstancing.

  What has no ritual
  ------------------

  2 of the 38 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DRandomInstancing is created at the first use, not by
    'QQuick3DRandomInstancing(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DRandomInstancing.
  - Qt tells when it has removed the C++ QQuick3DRandomInstancing. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DRandomInstancing, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ColorModel(CuteNum, scoped=True):
    """
    The enum 'QQuick3DRandomInstancing::ColorModel' of Qt, with the 3 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    RGB = Kee[int](0)
    HSV = Kee[int](1)
    HSL = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DRandomInstancing::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3drandominstancing.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DRandomInstancing::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN24QQuick3DRandomInstancing2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DRandomInstancing'
  #  The signals Qt declares in QQuick3DRandomInstancing, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'instanceCountChanged', 'randomSeedChanged', 'positionChanged',
      'scaleChanged', 'rotationChanged', 'colorChanged', 'customDataChanged',
      'colorModelChanged', 'gridSpacingChanged',
  )

  #  A C++ QQuick3DRandomInstancing Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DRandomInstancing'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DRandomInstancing, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_randomCount = Field()
  m_randomSeed = Field()
  m_dirty = Field()
  m_gridMode = Field()
  m_instanceData = Field()
  m_position = Field()
  m_scale = Field()
  m_rotation = Field()
  m_color = Field()
  m_customData = Field()
  m_colorModel = Field()
  m_gridSpacing = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_randomCount.GET
  def _getM_randomCount(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DRandomInstancing::m_randomCount'.
    """
    #  reads the data member int QQuick3DRandomInstancing::m_randomCount
    return self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing13m_randomCount',
    )

  @m_randomSeed.GET
  def _getM_randomSeed(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DRandomInstancing::m_randomSeed'.
    """
    #  reads the data member int QQuick3DRandomInstancing::m_randomSeed
    return self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing12m_randomSeed',
    )

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DRandomInstancing::m_dirty'.
    """
    #  reads the data member bool QQuick3DRandomInstancing::m_dirty
    return self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing7m_dirty',
    )

  @m_gridMode.GET
  def _getM_gridMode(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DRandomInstancing::m_gridMode'.
    """
    #  reads the data member bool QQuick3DRandomInstancing::m_gridMode
    return self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing10m_gridMode',
    )

  @m_instanceData.GET
  def _getM_instanceData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QQuick3DRandomInstancing::m_instanceData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DRandomInstancing. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QQuick3DRandomInstancing::m_instanceData
    address = self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing14m_instanceData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> Optional[QQuick3DInstanceRange]:
    """
    Reads Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_position'.
    """
    #  reads the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_position
    address = self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing10m_position',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  @m_scale.GET
  def _getM_scale(self) -> Optional[QQuick3DInstanceRange]:
    """
    Reads Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_scale'.
    """
    #  reads the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_scale
    address = self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing7m_scale',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  @m_rotation.GET
  def _getM_rotation(self) -> Optional[QQuick3DInstanceRange]:
    """
    Reads Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_rotation'.
    """
    #  reads the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_rotation
    address = self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing10m_rotation',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  @m_color.GET
  def _getM_color(self) -> Optional[QQuick3DInstanceRange]:
    """
    Reads Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_color'.
    """
    #  reads the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_color
    address = self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing7m_color',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  @m_customData.GET
  def _getM_customData(self) -> Optional[QQuick3DInstanceRange]:
    """
    Reads Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_customData'.
    """
    #  reads the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_customData
    address = self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing12m_customData',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  @m_colorModel.GET
  def _getM_colorModel(self) -> ColorModel:
    """
    Reads Qt's data member 'QQuick3DRandomInstancing::ColorModel
    QQuick3DRandomInstancing::m_colorModel'.
    """
    #  reads the data member ColorModel
    #      QQuick3DRandomInstancing::m_colorModel
    return QQuick3DRandomInstancing.ColorModel(self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing12m_colorModel',
    ))

  @m_gridSpacing.GET
  def _getM_gridSpacing(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DRandomInstancing::m_gridSpacing' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DRandomInstancing. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DRandomInstancing::m_gridSpacing
    address = self.uglySide.call(
        'ritual_get_24QQuick3DRandomInstancing13m_gridSpacing',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DRandomInstancing::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DRandomInstancing::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def instanceCount(self) -> int:
    """
    Calls Qt's 'int QQuick3DRandomInstancing::instanceCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#instanceCount
    """
    #  int QQuick3DRandomInstancing::instanceCount() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing13instanceCountEv',
    )

  def randomSeed(self) -> int:
    """
    Calls Qt's 'int QQuick3DRandomInstancing::randomSeed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#randomSeed
    """
    #  int QQuick3DRandomInstancing::randomSeed() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing10randomSeedEv',
    )

  def position(self) -> Optional[QQuick3DInstanceRange]:
    """
    Calls Qt's 'QQuick3DInstanceRange *QQuick3DRandomInstancing::position()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#position

    Returns
    -------

    Optional[QQuick3DInstanceRange]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstanceRange *QQuick3DRandomInstancing::position() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing8positionEv',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  def scale(self) -> Optional[QQuick3DInstanceRange]:
    """
    Calls Qt's 'QQuick3DInstanceRange *QQuick3DRandomInstancing::scale()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#scale

    Returns
    -------

    Optional[QQuick3DInstanceRange]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstanceRange *QQuick3DRandomInstancing::scale() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing5scaleEv',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  def rotation(self) -> Optional[QQuick3DInstanceRange]:
    """
    Calls Qt's 'QQuick3DInstanceRange *QQuick3DRandomInstancing::rotation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#rotation

    Returns
    -------

    Optional[QQuick3DInstanceRange]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstanceRange *QQuick3DRandomInstancing::rotation() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing8rotationEv',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  def color(self) -> Optional[QQuick3DInstanceRange]:
    """
    Calls Qt's 'QQuick3DInstanceRange *QQuick3DRandomInstancing::color()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#color

    Returns
    -------

    Optional[QQuick3DInstanceRange]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstanceRange *QQuick3DRandomInstancing::color() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing5colorEv',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  def customData(self) -> Optional[QQuick3DInstanceRange]:
    """
    Calls Qt's 'QQuick3DInstanceRange *QQuick3DRandomInstancing::customData()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#customData

    Returns
    -------

    Optional[QQuick3DInstanceRange]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstanceRange *QQuick3DRandomInstancing::customData() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing10customDataEv',
    )
    from . import QQuick3DInstanceRange
    return QQuick3DInstanceRange._cuteAt(address)

  def colorModel(self) -> ColorModel:
    """
    Calls Qt's 'ColorModel QQuick3DRandomInstancing::colorModel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#colorModel

    Returns
    -------

    ColorModel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ColorModel(number)'
      gives.
    """
    #  ColorModel QQuick3DRandomInstancing::colorModel() const
    return QQuick3DRandomInstancing.ColorModel(self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing10colorModelEv',
    ))

  def gridSpacing(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DRandomInstancing::gridSpacing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#gridSpacing

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DRandomInstancing::gridSpacing() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DRandomInstancing11gridSpacingEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_randomCount.SET
  def _setM_randomCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DRandomInstancing::m_randomCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_randomCount', value, int)
    #  writes the data member int QQuick3DRandomInstancing::m_randomCount
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing13m_randomCount', value,
    )

  @m_randomSeed.SET
  def _setM_randomSeed(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DRandomInstancing::m_randomSeed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_randomSeed', value, int)
    #  writes the data member int QQuick3DRandomInstancing::m_randomSeed
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing12m_randomSeed', value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DRandomInstancing::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool QQuick3DRandomInstancing::m_dirty
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing7m_dirty', value,
    )

  @m_gridMode.SET
  def _setM_gridMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DRandomInstancing::m_gridMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridMode', value, bool)
    #  writes the data member bool QQuick3DRandomInstancing::m_gridMode
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing10m_gridMode', value,
    )

  @m_instanceData.SET
  def _setM_instanceData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DRandomInstancing::m_instanceData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_instanceData', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuick3DRandomInstancing::m_instanceData
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing14m_instanceData',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QQuick3DInstanceRange) -> None:
    """
    Writes Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_position'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DInstanceRange
    if not isinstance(value, (QQuick3DInstanceRange, NoneType)):
      raise TypeException(
          'm_position', value, QQuick3DInstanceRange, NoneType)
    #  writes the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_position
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing10m_position',
        self._addressOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: QQuick3DInstanceRange) -> None:
    """
    Writes Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_scale'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DInstanceRange
    if not isinstance(value, (QQuick3DInstanceRange, NoneType)):
      raise TypeException('m_scale', value, QQuick3DInstanceRange, NoneType)
    #  writes the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_scale
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing7m_scale',
        self._addressOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: QQuick3DInstanceRange) -> None:
    """
    Writes Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_rotation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DInstanceRange
    if not isinstance(value, (QQuick3DInstanceRange, NoneType)):
      raise TypeException(
          'm_rotation', value, QQuick3DInstanceRange, NoneType)
    #  writes the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_rotation
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing10m_rotation',
        self._addressOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QQuick3DInstanceRange) -> None:
    """
    Writes Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_color'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DInstanceRange
    if not isinstance(value, (QQuick3DInstanceRange, NoneType)):
      raise TypeException('m_color', value, QQuick3DInstanceRange, NoneType)
    #  writes the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_color
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing7m_color',
        self._addressOf(value),
    )

  @m_customData.SET
  def _setM_customData(self, value: QQuick3DInstanceRange) -> None:
    """
    Writes Qt's data member 'QQuick3DInstanceRange *
    QQuick3DRandomInstancing::m_customData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DInstanceRange
    if not isinstance(value, (QQuick3DInstanceRange, NoneType)):
      raise TypeException(
          'm_customData', value, QQuick3DInstanceRange, NoneType)
    #  writes the data member QQuick3DInstanceRange *
    #      QQuick3DRandomInstancing::m_customData
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing12m_customData',
        self._addressOf(value),
    )

  @m_colorModel.SET
  def _setM_colorModel(self, value: ColorModel) -> None:
    """
    Writes Qt's data member 'QQuick3DRandomInstancing::ColorModel
    QQuick3DRandomInstancing::m_colorModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRandomInstancing.ColorModel):
      raise TypeException(
          'm_colorModel', value, QQuick3DRandomInstancing.ColorModel)
    #  writes the data member ColorModel
    #      QQuick3DRandomInstancing::m_colorModel
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing12m_colorModel', value.value,
    )

  @m_gridSpacing.SET
  def _setM_gridSpacing(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DRandomInstancing::m_gridSpacing'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_gridSpacing', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DRandomInstancing::m_gridSpacing
    self.uglySide.call(
        'ritual_set_24QQuick3DRandomInstancing13m_gridSpacing',
        self._valueOf(value),
    )

  @overload(QVector3D)
  def setGridSpacing(self, newGridSpacing: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::setGridSpacing(const QVector3D
    &newGridSpacing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setGridSpacing

    Parameters
    ----------

    newGridSpacing : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DRandomInstancing::setGridSpacing(const QVector3D
    #      &newGridSpacing)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing14setGridSpacingERK9QVector3D',
        self._valueOf(newGridSpacing),
    )

  @overload(int)
  def setInstanceCount(self, instanceCount: int) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::setInstanceCount(int
    instanceCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setInstanceCount

    Parameters
    ----------

    instanceCount : int
      Passed on as it is.
    """
    #  void QQuick3DRandomInstancing::setInstanceCount(int instanceCount)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing16setInstanceCountEi',
        instanceCount,
    )

  @overload(int)
  def setRandomSeed(self, randomSeed: int) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::setRandomSeed(int
    randomSeed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setRandomSeed

    Parameters
    ----------

    randomSeed : int
      Passed on as it is.
    """
    #  void QQuick3DRandomInstancing::setRandomSeed(int randomSeed)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing13setRandomSeedEi', randomSeed,
    )

  @overload(QQuick3DInstanceRange)
  @overload(NoneType)
  def setPosition(self, position: Optional[QQuick3DInstanceRange]) -> None:
    """
    Calls Qt's 'void
    QQuick3DRandomInstancing::setPosition(QQuick3DInstanceRange *position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setPosition

    Parameters
    ----------

    position : Optional[QQuick3DInstanceRange]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DRandomInstancing::setPosition(QQuick3DInstanceRange
    #      *position)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing11setPositionEP21QQuick3DInstan'
        'ceRange',
        self._addressOf(position),
    )

  @overload(QQuick3DInstanceRange)
  @overload(NoneType)
  def setScale(self, scale: Optional[QQuick3DInstanceRange]) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::setScale(QQuick3DInstanceRange
    *scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setScale

    Parameters
    ----------

    scale : Optional[QQuick3DInstanceRange]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DRandomInstancing::setScale(QQuick3DInstanceRange *scale)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing8setScaleEP21QQuick3DInstanceRa'
        'nge',
        self._addressOf(scale),
    )

  @overload(QQuick3DInstanceRange)
  @overload(NoneType)
  def setRotation(self, rotation: Optional[QQuick3DInstanceRange]) -> None:
    """
    Calls Qt's 'void
    QQuick3DRandomInstancing::setRotation(QQuick3DInstanceRange *rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setRotation

    Parameters
    ----------

    rotation : Optional[QQuick3DInstanceRange]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DRandomInstancing::setRotation(QQuick3DInstanceRange
    #      *rotation)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing11setRotationEP21QQuick3DInstan'
        'ceRange',
        self._addressOf(rotation),
    )

  @overload(QQuick3DInstanceRange)
  @overload(NoneType)
  def setColor(self, color: Optional[QQuick3DInstanceRange]) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::setColor(QQuick3DInstanceRange
    *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setColor

    Parameters
    ----------

    color : Optional[QQuick3DInstanceRange]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DRandomInstancing::setColor(QQuick3DInstanceRange *color)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing8setColorEP21QQuick3DInstanceRa'
        'nge',
        self._addressOf(color),
    )

  @overload(QQuick3DInstanceRange)
  @overload(NoneType)
  def setCustomData(
      self,
      customData: Optional[QQuick3DInstanceRange],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DRandomInstancing::setCustomData(QQuick3DInstanceRange
    *customData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setCustomData

    Parameters
    ----------

    customData : Optional[QQuick3DInstanceRange]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DRandomInstancing::setCustomData(QQuick3DInstanceRange
    #      *customData)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing13setCustomDataEP21QQuick3DInst'
        'anceRange',
        self._addressOf(customData),
    )

  @overload(ColorModel)
  def setColorModel(self, colorModel: ColorModel) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::setColorModel(ColorModel
    colorModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#setColorModel

    Parameters
    ----------

    colorModel : ColorModel
      Passed on as its number.
    """
    #  void QQuick3DRandomInstancing::setColorModel(ColorModel colorModel)
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing13setColorModelENS_10ColorModel'
        'E',
        colorModel.value,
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DRandomInstancing::QQuick3DRandomInstancing(QQuick3DObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DRandomInstancing::QQuick3DRandomInstancing(QQuick3DObject
    #      *parent)
    self._noteCreation(QQuick3DRandomInstancing, lambda: Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN24QQuick3DRandomInstancingC1EP14QQuick3DObject',
        self._addressOf(parent),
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

  def getInstanceBuffer(self) -> Tuple[QByteArray, int]:
    """
    Calls Qt's 'QByteArray QQuick3DRandomInstancing::getInstanceBuffer(int
    *instanceCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#getInstanceBuffer

    Returns
    -------

    Tuple[QByteArray, int]
      A new cute QByteArray around the copy Qt gave back. Python owns it.
      Then what Qt left in 'instanceCount'.
    """
    #  QByteArray QQuick3DRandomInstancing::getInstanceBuffer(int
    #      *instanceCount)
    instanceCount = ctypes.c_int()
    ritual = 'ritual_ZN24QQuick3DRandomInstancing17getInstanceBufferEPi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuick3DRandomInstancing17getInstanceBufferEPi')
    address = self.uglySide.call(ritual, ctypes.addressof(instanceCount))
    from ..QtCore import QByteArray
    given = QByteArray._cuteOwning(address)
    return given, instanceCount.value

  def instanceCountChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::instanceCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#instanceCountChanged
    """
    #  void QQuick3DRandomInstancing::instanceCountChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing20instanceCountChangedEv',
    )

  def randomSeedChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::randomSeedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#randomSeedChanged
    """
    #  void QQuick3DRandomInstancing::randomSeedChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing17randomSeedChangedEv',
    )

  def positionChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::positionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#positionChanged
    """
    #  void QQuick3DRandomInstancing::positionChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing15positionChangedEv',
    )

  def scaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::scaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#scaleChanged
    """
    #  void QQuick3DRandomInstancing::scaleChanged()
    self.uglySide.call('ritual_ZN24QQuick3DRandomInstancing12scaleChangedEv')

  def rotationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::rotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#rotationChanged
    """
    #  void QQuick3DRandomInstancing::rotationChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing15rotationChangedEv',
    )

  def colorChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::colorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#colorChanged
    """
    #  void QQuick3DRandomInstancing::colorChanged()
    self.uglySide.call('ritual_ZN24QQuick3DRandomInstancing12colorChangedEv')

  def customDataChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::customDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#customDataChanged
    """
    #  void QQuick3DRandomInstancing::customDataChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing17customDataChangedEv',
    )

  def colorModelChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::colorModelChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#colorModelChanged
    """
    #  void QQuick3DRandomInstancing::colorModelChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing17colorModelChangedEv',
    )

  def gridSpacingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::gridSpacingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#gridSpacingChanged
    """
    #  void QQuick3DRandomInstancing::gridSpacingChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing18gridSpacingChangedEv',
    )

  def handleChange(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::handleChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html#handleChange
    """
    #  void QQuick3DRandomInstancing::handleChange()
    self.uglySide.call('ritual_ZN24QQuick3DRandomInstancing12handleChangeEv')

  def generateInstanceTable(self) -> None:
    """
    Calls Qt's 'void QQuick3DRandomInstancing::generateInstanceTable()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drandominstancing.html
    """
    #  void QQuick3DRandomInstancing::generateInstanceTable()
    self.uglySide.call(
        'ritual_ZN24QQuick3DRandomInstancing21generateInstanceTableEv',
    )
