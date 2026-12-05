"""
SeriesRenderCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/seriesrendercache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SeriesRenderCache to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QHash
from . import Q3DTheme, QAbstract3DSeries

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QImage, QQuaternion, QVector4D
  from . import ObjectHelper, TextureHelper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuaternion = WAIT['QQuaternion']
  TextureHelper = WAIT['TextureHelper']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SeriesRenderCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SeriesRenderCache: a plain Python object standing in
  front of one C++ SeriesRenderCache.

  C++ hands a SeriesRenderCache around as a copy, so every C++
  SeriesRenderCache behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's SeriesRenderCache that has a ritual and that Python
  can call so far, 23 names in all: 'populate', 'cleanup', 'series',
  'meshRotation', 'setMeshRotation', 'object', 'baseColor',
  'baseUniformTexture', 'baseGradientTexture', 'gradientImage',
  'singleHighlightColor', 'singleHighlightGradientTexture',
  'multiHighlightColor', 'multiHighlightGradientTexture', 'name',
  'itemLabel', 'setValid', 'isValid', 'isVisible', 'setDataDirty',
  'dataDirty', 'setStaticObjectUVDirty', 'staticObjectUVDirty'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's SeriesRenderCache that Python can read
  are attributes, 20 in all: 'm_series', 'm_object', 'm_mesh',
  'm_meshRotation', 'm_colorStyle', 'm_baseColor', 'm_baseUniformTexture',
  'm_baseGradientTexture', 'm_gradientImage', 'm_singleHighlightColor',
  'm_singleHighlightGradientTexture', 'm_multiHighlightColor',
  'm_multiHighlightGradientTexture', 'm_name', 'm_itemLabel', 'm_valid',
  'm_visible', 'm_renderer', 'm_objectDirty', 'm_staticObjectUVDirty'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SeriesRenderCache::~SeriesRenderCache()': the destructor: Python
    removes its C++ SeriesRenderCache by it, and has no other use for it.
  - Qt's 'const QAbstract3DSeries::Mesh &SeriesRenderCache::mesh() const':
    gives 'QAbstract3DSeries::Mesh', which has no cute class yet.
  - Qt's 'const Q3DTheme::ColorStyle &SeriesRenderCache::colorStyle() const':
    gives 'Q3DTheme::ColorStyle', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 leans on 'SeriesRenderCache.

  What to expect
  --------------

  - The C++ SeriesRenderCache is created at the first use, not by
    'SeriesRenderCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SeriesRenderCache back gives a copy the ritual made
    for Python, in a new cute SeriesRenderCache.
  - Each name of Qt's SeriesRenderCache that has no cute function yet,
    '__init__', 'colorStyle', 'mesh', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SeriesRenderCache'

  #  A C++ SeriesRenderCache Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SeriesRenderCache'

  #  The functions Qt calls itself that SeriesRenderCache is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'populate': (
          ('_ZN17SeriesRenderCache8populateEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'cleanup': (
          ('_ZN17SeriesRenderCache7cleanupEP13TextureHelper',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:TextureHelper'),
           )),
      ),
  }

  #  Qt's '~SeriesRenderCache()'. Naming it makes this a value class: Python
  #  owns every C++ SeriesRenderCache behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17SeriesRenderCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SeriesRenderCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_series = Field()
  m_object = Field()
  m_mesh = Field()
  m_meshRotation = Field()
  m_colorStyle = Field()
  m_baseColor = Field()
  m_baseUniformTexture = Field()
  m_baseGradientTexture = Field()
  m_gradientImage = Field()
  m_singleHighlightColor = Field()
  m_singleHighlightGradientTexture = Field()
  m_multiHighlightColor = Field()
  m_multiHighlightGradientTexture = Field()
  m_name = Field()
  m_itemLabel = Field()
  m_valid = Field()
  m_visible = Field()
  m_renderer = Field()
  m_objectDirty = Field()
  m_staticObjectUVDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.GET
  def _getM_series(self) -> Optional[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QAbstract3DSeries * SeriesRenderCache::m_series'.
    """
    #  reads the data member QAbstract3DSeries * SeriesRenderCache::m_series
    address = self.uglySide.call('ritual_get_17SeriesRenderCache8m_series')
    return QAbstract3DSeries._cuteAt(address)

  @m_object.GET
  def _getM_object(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper * SeriesRenderCache::m_object'.
    """
    #  reads the data member ObjectHelper * SeriesRenderCache::m_object
    address = self.uglySide.call('ritual_get_17SeriesRenderCache8m_object')
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_mesh.GET
  def _getM_mesh(self) -> QAbstract3DSeries.Mesh:
    """
    Reads Qt's data member 'QAbstract3DSeries::Mesh
    SeriesRenderCache::m_mesh'.
    """
    #  reads the data member QAbstract3DSeries::Mesh
    #      SeriesRenderCache::m_mesh
    return QAbstract3DSeries.Mesh(self.uglySide.call(
        'ritual_get_17SeriesRenderCache6m_mesh',
    ))

  @m_meshRotation.GET
  def _getM_meshRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion SeriesRenderCache::m_meshRotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SeriesRenderCache. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuaternion SeriesRenderCache::m_meshRotation
    address = self.uglySide.call(
        'ritual_get_17SeriesRenderCache14m_meshRotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_colorStyle.GET
  def _getM_colorStyle(self) -> Q3DTheme.ColorStyle:
    """
    Reads Qt's data member 'Q3DTheme::ColorStyle
    SeriesRenderCache::m_colorStyle'.
    """
    #  reads the data member Q3DTheme::ColorStyle
    #      SeriesRenderCache::m_colorStyle
    return Q3DTheme.ColorStyle(self.uglySide.call(
        'ritual_get_17SeriesRenderCache12m_colorStyle',
    ))

  @m_baseColor.GET
  def _getM_baseColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D SeriesRenderCache::m_baseColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SeriesRenderCache. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector4D SeriesRenderCache::m_baseColor
    address = self.uglySide.call(
        'ritual_get_17SeriesRenderCache11m_baseColor',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_baseUniformTexture.GET
  def _getM_baseUniformTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint SeriesRenderCache::m_baseUniformTexture'.
    """
    #  reads the data member GLuint SeriesRenderCache::m_baseUniformTexture
    return self.uglySide.call(
        'ritual_get_17SeriesRenderCache20m_baseUniformTexture',
    )

  @m_baseGradientTexture.GET
  def _getM_baseGradientTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint SeriesRenderCache::m_baseGradientTexture'.
    """
    #  reads the data member GLuint SeriesRenderCache::m_baseGradientTexture
    return self.uglySide.call(
        'ritual_get_17SeriesRenderCache21m_baseGradientTexture',
    )

  @m_gradientImage.GET
  def _getM_gradientImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage SeriesRenderCache::m_gradientImage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SeriesRenderCache. It keeps this object alive
    while it is held.
    """
    #  reads the data member QImage SeriesRenderCache::m_gradientImage
    address = self.uglySide.call(
        'ritual_get_17SeriesRenderCache15m_gradientImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_singleHighlightColor.GET
  def _getM_singleHighlightColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D
    SeriesRenderCache::m_singleHighlightColor' in place: what it gives stands
    for the member itself, and a change made through it changes this
    SeriesRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QVector4D
    #      SeriesRenderCache::m_singleHighlightColor
    address = self.uglySide.call(
        'ritual_get_17SeriesRenderCache22m_singleHighlightColor',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_singleHighlightGradientTexture.GET
  def _getM_singleHighlightGradientTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint
    SeriesRenderCache::m_singleHighlightGradientTexture'.
    """
    #  reads the data member GLuint
    #      SeriesRenderCache::m_singleHighlightGradientTexture
    return self.uglySide.call(
        'ritual_get_17SeriesRenderCache32m_singleHighlightGradientTexture',
    )

  @m_multiHighlightColor.GET
  def _getM_multiHighlightColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D
    SeriesRenderCache::m_multiHighlightColor' in place: what it gives stands
    for the member itself, and a change made through it changes this
    SeriesRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QVector4D
    #      SeriesRenderCache::m_multiHighlightColor
    address = self.uglySide.call(
        'ritual_get_17SeriesRenderCache21m_multiHighlightColor',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_multiHighlightGradientTexture.GET
  def _getM_multiHighlightGradientTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint
    SeriesRenderCache::m_multiHighlightGradientTexture'.
    """
    #  reads the data member GLuint
    #      SeriesRenderCache::m_multiHighlightGradientTexture
    return self.uglySide.call(
        'ritual_get_17SeriesRenderCache31m_multiHighlightGradientTexture',
    )

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString SeriesRenderCache::m_name'.
    """
    #  reads the data member QString SeriesRenderCache::m_name
    return self.uglySide.call('ritual_get_17SeriesRenderCache6m_name')

  @m_itemLabel.GET
  def _getM_itemLabel(self) -> str:
    """
    Reads Qt's data member 'QString SeriesRenderCache::m_itemLabel'.
    """
    #  reads the data member QString SeriesRenderCache::m_itemLabel
    return self.uglySide.call('ritual_get_17SeriesRenderCache11m_itemLabel')

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool SeriesRenderCache::m_valid'.
    """
    #  reads the data member bool SeriesRenderCache::m_valid
    return self.uglySide.call('ritual_get_17SeriesRenderCache7m_valid')

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool SeriesRenderCache::m_visible'.
    """
    #  reads the data member bool SeriesRenderCache::m_visible
    return self.uglySide.call('ritual_get_17SeriesRenderCache9m_visible')

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Abstract3DRenderer]:
    """
    Reads Qt's data member 'Abstract3DRenderer *
    SeriesRenderCache::m_renderer'.
    """
    #  reads the data member Abstract3DRenderer *
    #      SeriesRenderCache::m_renderer
    address = self.uglySide.call(
        'ritual_get_17SeriesRenderCache10m_renderer',
    )
    from . import Abstract3DRenderer
    return Abstract3DRenderer._cuteAt(address)

  @m_objectDirty.GET
  def _getM_objectDirty(self) -> bool:
    """
    Reads Qt's data member 'bool SeriesRenderCache::m_objectDirty'.
    """
    #  reads the data member bool SeriesRenderCache::m_objectDirty
    return self.uglySide.call(
        'ritual_get_17SeriesRenderCache13m_objectDirty',
    )

  @m_staticObjectUVDirty.GET
  def _getM_staticObjectUVDirty(self) -> bool:
    """
    Reads Qt's data member 'bool SeriesRenderCache::m_staticObjectUVDirty'.
    """
    #  reads the data member bool SeriesRenderCache::m_staticObjectUVDirty
    return self.uglySide.call(
        'ritual_get_17SeriesRenderCache21m_staticObjectUVDirty',
    )

  def series(self) -> Optional[QAbstract3DSeries]:
    """
    Calls Qt's 'QAbstract3DSeries *SeriesRenderCache::series() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#series

    Returns
    -------

    Optional[QAbstract3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DSeries *SeriesRenderCache::series() const
    address = self.uglySide.call('ritual_ZNK17SeriesRenderCache6seriesEv')
    return QAbstract3DSeries._cuteAt(address)

  def meshRotation(self) -> QQuaternion:
    """
    Calls Qt's 'const QQuaternion &SeriesRenderCache::meshRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#meshRotation

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  const QQuaternion &SeriesRenderCache::meshRotation() const
    address = self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache12meshRotationEv',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteOwning(address)

  def object(self) -> Optional[ObjectHelper]:
    """
    Calls Qt's 'ObjectHelper *SeriesRenderCache::object() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#object

    Returns
    -------

    Optional[ObjectHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ObjectHelper *SeriesRenderCache::object() const
    address = self.uglySide.call('ritual_ZNK17SeriesRenderCache6objectEv')
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  def baseColor(self) -> QVector4D:
    """
    Calls Qt's 'const QVector4D &SeriesRenderCache::baseColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#baseColor

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  const QVector4D &SeriesRenderCache::baseColor() const
    address = self.uglySide.call('ritual_ZNK17SeriesRenderCache9baseColorEv')
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def baseUniformTexture(self) -> int:
    """
    Calls Qt's 'const GLuint &SeriesRenderCache::baseUniformTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#baseUniformTexture
    """
    #  const GLuint &SeriesRenderCache::baseUniformTexture() const
    return self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache18baseUniformTextureEv',
    )

  def baseGradientTexture(self) -> int:
    """
    Calls Qt's 'const GLuint &SeriesRenderCache::baseGradientTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#baseGradientTexture
    """
    #  const GLuint &SeriesRenderCache::baseGradientTexture() const
    return self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache19baseGradientTextureEv',
    )

  def gradientImage(self) -> QImage:
    """
    Calls Qt's 'const QImage &SeriesRenderCache::gradientImage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#gradientImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  const QImage &SeriesRenderCache::gradientImage() const
    address = self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache13gradientImageEv',
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def singleHighlightColor(self) -> QVector4D:
    """
    Calls Qt's 'const QVector4D &SeriesRenderCache::singleHighlightColor()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#singleHighlightColor

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  const QVector4D &SeriesRenderCache::singleHighlightColor() const
    address = self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache20singleHighlightColorEv',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def singleHighlightGradientTexture(self) -> int:
    """
    Calls Qt's 'const GLuint
    &SeriesRenderCache::singleHighlightGradientTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html
    """
    #  const GLuint &SeriesRenderCache::singleHighlightGradientTexture()
    #      const
    return self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache30singleHighlightGradientTextureEv',
    )

  def multiHighlightColor(self) -> QVector4D:
    """
    Calls Qt's 'const QVector4D &SeriesRenderCache::multiHighlightColor()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#multiHighlightColor

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  const QVector4D &SeriesRenderCache::multiHighlightColor() const
    address = self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache19multiHighlightColorEv',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def multiHighlightGradientTexture(self) -> int:
    """
    Calls Qt's 'const GLuint
    &SeriesRenderCache::multiHighlightGradientTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html
    """
    #  const GLuint &SeriesRenderCache::multiHighlightGradientTexture() const
    return self.uglySide.call(
        'ritual_ZNK17SeriesRenderCache29multiHighlightGradientTextureEv',
    )

  def name(self) -> str:
    """
    Calls Qt's 'const QString &SeriesRenderCache::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &SeriesRenderCache::name() const
    return self.uglySide.call('ritual_ZNK17SeriesRenderCache4nameEv')

  def itemLabel(self) -> str:
    """
    Calls Qt's 'const QString &SeriesRenderCache::itemLabel() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#itemLabel

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &SeriesRenderCache::itemLabel() const
    return self.uglySide.call('ritual_ZNK17SeriesRenderCache9itemLabelEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool SeriesRenderCache::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#isValid
    """
    #  bool SeriesRenderCache::isValid() const
    return self.uglySide.call('ritual_ZNK17SeriesRenderCache7isValidEv')

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool SeriesRenderCache::isVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#isVisible
    """
    #  bool SeriesRenderCache::isVisible() const
    return self.uglySide.call('ritual_ZNK17SeriesRenderCache9isVisibleEv')

  def dataDirty(self) -> bool:
    """
    Calls Qt's 'bool SeriesRenderCache::dataDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#dataDirty
    """
    #  bool SeriesRenderCache::dataDirty() const
    return self.uglySide.call('ritual_ZNK17SeriesRenderCache9dataDirtyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.SET
  def _setM_series(self, value: QAbstract3DSeries) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries *
    SeriesRenderCache::m_series'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DSeries, NoneType)):
      raise TypeException('m_series', value, QAbstract3DSeries, NoneType)
    #  writes the data member QAbstract3DSeries * SeriesRenderCache::m_series
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache8m_series', self._addressOf(value),
    )

  @m_object.SET
  def _setM_object(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper * SeriesRenderCache::m_object'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException('m_object', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper * SeriesRenderCache::m_object
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache8m_object', self._addressOf(value),
    )

  @m_mesh.SET
  def _setM_mesh(self, value: QAbstract3DSeries.Mesh) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries::Mesh
    SeriesRenderCache::m_mesh'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DSeries.Mesh):
      raise TypeException('m_mesh', value, QAbstract3DSeries.Mesh)
    #  writes the data member QAbstract3DSeries::Mesh
    #      SeriesRenderCache::m_mesh
    self.uglySide.call('ritual_set_17SeriesRenderCache6m_mesh', value.value)

  @m_meshRotation.SET
  def _setM_meshRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion SeriesRenderCache::m_meshRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_meshRotation', value, QQuaternion)
    #  writes the data member QQuaternion SeriesRenderCache::m_meshRotation
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache14m_meshRotation',
        self._valueOf(value),
    )

  @m_colorStyle.SET
  def _setM_colorStyle(self, value: Q3DTheme.ColorStyle) -> None:
    """
    Writes Qt's data member 'Q3DTheme::ColorStyle
    SeriesRenderCache::m_colorStyle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Q3DTheme.ColorStyle):
      raise TypeException('m_colorStyle', value, Q3DTheme.ColorStyle)
    #  writes the data member Q3DTheme::ColorStyle
    #      SeriesRenderCache::m_colorStyle
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache12m_colorStyle', value.value,
    )

  @m_baseColor.SET
  def _setM_baseColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D SeriesRenderCache::m_baseColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_baseColor', value, QVector4D)
    #  writes the data member QVector4D SeriesRenderCache::m_baseColor
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache11m_baseColor', self._valueOf(value),
    )

  @m_baseUniformTexture.SET
  def _setM_baseUniformTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint SeriesRenderCache::m_baseUniformTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_baseUniformTexture', value, int)
    #  writes the data member GLuint SeriesRenderCache::m_baseUniformTexture
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache20m_baseUniformTexture', value,
    )

  @m_baseGradientTexture.SET
  def _setM_baseGradientTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    SeriesRenderCache::m_baseGradientTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_baseGradientTexture', value, int)
    #  writes the data member GLuint SeriesRenderCache::m_baseGradientTexture
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache21m_baseGradientTexture', value,
    )

  @m_gradientImage.SET
  def _setM_gradientImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage SeriesRenderCache::m_gradientImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_gradientImage', value, QImage)
    #  writes the data member QImage SeriesRenderCache::m_gradientImage
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache15m_gradientImage',
        self._valueOf(value),
    )

  @m_singleHighlightColor.SET
  def _setM_singleHighlightColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    SeriesRenderCache::m_singleHighlightColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_singleHighlightColor', value, QVector4D)
    #  writes the data member QVector4D
    #      SeriesRenderCache::m_singleHighlightColor
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache22m_singleHighlightColor',
        self._valueOf(value),
    )

  @m_singleHighlightGradientTexture.SET
  def _setM_singleHighlightGradientTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    SeriesRenderCache::m_singleHighlightGradientTexture'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_singleHighlightGradientTexture', value, int)
    #  writes the data member GLuint
    #      SeriesRenderCache::m_singleHighlightGradientTexture
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache32m_singleHighlightGradientTexture',
        value,
    )

  @m_multiHighlightColor.SET
  def _setM_multiHighlightColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    SeriesRenderCache::m_multiHighlightColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_multiHighlightColor', value, QVector4D)
    #  writes the data member QVector4D
    #      SeriesRenderCache::m_multiHighlightColor
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache21m_multiHighlightColor',
        self._valueOf(value),
    )

  @m_multiHighlightGradientTexture.SET
  def _setM_multiHighlightGradientTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    SeriesRenderCache::m_multiHighlightGradientTexture'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_multiHighlightGradientTexture', value, int)
    #  writes the data member GLuint
    #      SeriesRenderCache::m_multiHighlightGradientTexture
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache31m_multiHighlightGradientTexture',
        value,
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString SeriesRenderCache::m_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString SeriesRenderCache::m_name
    self.uglySide.call('ritual_set_17SeriesRenderCache6m_name', value)

  @m_itemLabel.SET
  def _setM_itemLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString SeriesRenderCache::m_itemLabel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_itemLabel', value, str)
    #  writes the data member QString SeriesRenderCache::m_itemLabel
    self.uglySide.call('ritual_set_17SeriesRenderCache11m_itemLabel', value)

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SeriesRenderCache::m_valid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool SeriesRenderCache::m_valid
    self.uglySide.call('ritual_set_17SeriesRenderCache7m_valid', value)

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SeriesRenderCache::m_visible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool SeriesRenderCache::m_visible
    self.uglySide.call('ritual_set_17SeriesRenderCache9m_visible', value)

  @m_renderer.SET
  def _setM_renderer(self, value: Abstract3DRenderer) -> None:
    """
    Writes Qt's data member 'Abstract3DRenderer *
    SeriesRenderCache::m_renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Abstract3DRenderer
    if not isinstance(value, (Abstract3DRenderer, NoneType)):
      raise TypeException('m_renderer', value, Abstract3DRenderer, NoneType)
    #  writes the data member Abstract3DRenderer *
    #      SeriesRenderCache::m_renderer
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache10m_renderer', self._addressOf(value),
    )

  @m_objectDirty.SET
  def _setM_objectDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SeriesRenderCache::m_objectDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_objectDirty', value, bool)
    #  writes the data member bool SeriesRenderCache::m_objectDirty
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache13m_objectDirty', value,
    )

  @m_staticObjectUVDirty.SET
  def _setM_staticObjectUVDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SeriesRenderCache::m_staticObjectUVDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_staticObjectUVDirty', value, bool)
    #  writes the data member bool SeriesRenderCache::m_staticObjectUVDirty
    self.uglySide.call(
        'ritual_set_17SeriesRenderCache21m_staticObjectUVDirty', value,
    )

  @overload(QQuaternion)
  def setMeshRotation(self, rotation: QQuaternion) -> None:
    """
    Calls Qt's 'void SeriesRenderCache::setMeshRotation(const QQuaternion
    &rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#setMeshRotation

    Parameters
    ----------

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void SeriesRenderCache::setMeshRotation(const QQuaternion &rotation)
    self.uglySide.call(
        'ritual_ZN17SeriesRenderCache15setMeshRotationERK11QQuaternion',
        self._valueOf(rotation),
    )

  @overload(bool)
  def setValid(self, valid: bool) -> None:
    """
    Calls Qt's 'void SeriesRenderCache::setValid(bool valid)'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#setValid

    Parameters
    ----------

    valid : bool
      Passed on as it is.
    """
    #  void SeriesRenderCache::setValid(bool valid)
    self.uglySide.call('ritual_ZN17SeriesRenderCache8setValidEb', valid)

  @overload(bool)
  def setDataDirty(self, state: bool) -> None:
    """
    Calls Qt's 'void SeriesRenderCache::setDataDirty(bool state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#setDataDirty

    Parameters
    ----------

    state : bool
      Passed on as it is.
    """
    #  void SeriesRenderCache::setDataDirty(bool state)
    self.uglySide.call('ritual_ZN17SeriesRenderCache12setDataDirtyEb', state)

  @overload(bool)
  def setStaticObjectUVDirty(self, state: bool) -> None:
    """
    Calls Qt's 'void SeriesRenderCache::setStaticObjectUVDirty(bool state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#setStaticObjectUVDirty

    Parameters
    ----------

    state : bool
      Passed on as it is.
    """
    #  void SeriesRenderCache::setStaticObjectUVDirty(bool state)
    self.uglySide.call(
        'ritual_ZN17SeriesRenderCache22setStaticObjectUVDirtyEb', state,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'SeriesRenderCache::SeriesRenderCache(QAbstract3DSeries *series,
      Abstract3DRenderer *renderer)': leans on
      'SeriesRenderCache::populate(bool)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'SeriesRenderCache::SeriesRenderCache(const SeriesRenderCache
      &other)': leans on 'SeriesRenderCache::populate(bool)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'SeriesRenderCache.__init__' has no cute function yet. Qt's "
        "'SeriesRenderCache::SeriesRenderCache(QAbstract3DSeries *series, "
        "Abstract3DRenderer *renderer)': leans on "
        "'SeriesRenderCache::populate(bool)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'SeriesRenderCache::SeriesRenderCache(const "
        "SeriesRenderCache &other)': leans on "
        "'SeriesRenderCache::populate(bool)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(bool)
  def populate(self, newSeries: bool) -> None:
    """
    Calls Qt's 'void SeriesRenderCache::populate(bool newSeries)'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#populate

    Parameters
    ----------

    newSeries : bool
      Passed on as it is.
    """
    #  void SeriesRenderCache::populate(bool newSeries)
    self.uglySide.call('ritual_ZN17SeriesRenderCache8populateEb', newSeries)

  @overload(TextureHelper)
  @overload(NoneType)
  def cleanup(self, texHelper: Optional[TextureHelper]) -> None:
    """
    Calls Qt's 'void SeriesRenderCache::cleanup(TextureHelper *texHelper)'.

    Qt's own words: https://doc.qt.io/qt-6/seriesrendercache.html#cleanup

    Parameters
    ----------

    texHelper : Optional[TextureHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SeriesRenderCache::cleanup(TextureHelper *texHelper)
    ritual = 'ritual_ZN17SeriesRenderCache7cleanupEP13TextureHelper'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17SeriesRenderCache7cleanupEP13TextureHelper'
    self.uglySide.call(ritual, self._addressOf(texHelper))

  def staticObjectUVDirty(self) -> bool:
    """
    Calls Qt's 'bool SeriesRenderCache::staticObjectUVDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/seriesrendercache.html#staticObjectUVDirty
    """
    #  bool SeriesRenderCache::staticObjectUVDirty()
    return self.uglySide.call(
        'ritual_ZN17SeriesRenderCache19staticObjectUVDirtyEv',
    )

  @staticmethod
  def colorStyle(*__, **_) -> Never:
    """
    Qt's 'const Q3DTheme::ColorStyle &SeriesRenderCache::colorStyle() const':
    gives 'Q3DTheme::ColorStyle', which has no cute class yet.
    """
    raise NotImplementedError(
        "'SeriesRenderCache.colorStyle' has no cute function yet. Qt's "
        "'const Q3DTheme::ColorStyle &SeriesRenderCache::colorStyle() "
        "const': gives 'Q3DTheme::ColorStyle', which has no cute class yet.")

  @staticmethod
  def mesh(*__, **_) -> Never:
    """
    Qt's 'const QAbstract3DSeries::Mesh &SeriesRenderCache::mesh() const':
    gives 'QAbstract3DSeries::Mesh', which has no cute class yet.
    """
    raise NotImplementedError(
        "'SeriesRenderCache.mesh' has no cute function yet. Qt's 'const "
        "QAbstract3DSeries::Mesh &SeriesRenderCache::mesh() const': gives "
        "'QAbstract3DSeries::Mesh', which has no cute class yet.")


#  Qt's 'QHash<QAbstract3DSeries *, SeriesRenderCache *>', which
#  'QHash[QAbstract3DSeries, SeriesRenderCache]' gives. It is completed here,
#  in the file of the class whose rituals it has.
from . import QAbstract3DSeries
QHash.createSpecialization(
    QAbstract3DSeries, SeriesRenderCache, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
    put='ritual_map_put_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
    size='ritual_map_size_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
    key='ritual_map_key_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
    value='ritual_map_value_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
    has='ritual_map_has_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
    get='ritual_map_get_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
    drop='ritual_map_drop_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr',
)
