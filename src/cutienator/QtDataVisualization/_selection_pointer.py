"""
SelectionPointer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/selectionpointer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SelectionPointer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from ..QtGui import QOpenGLFunctions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRect
  from ..QtGui import QQuaternion, QVector3D, QVector4D
  from . import ObjectHelper, Q3DScene
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  ObjectHelper = WAIT['ObjectHelper']
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']
  QQuaternion = WAIT['QQuaternion']
  QRect = WAIT['QRect']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SelectionPointer(QObject, QOpenGLFunctions):
  """
  The cute side of Qt's SelectionPointer: a plain Python object standing in
  front of one C++ SelectionPointer.

  It is built on the cute 'QObject', as Qt's SelectionPointer is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QOpenGLFunctions' as well, as Qt's SelectionPointer is built on Qt's
  QOpenGLFunctions too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's SelectionPointer that has a ritual and that Python
  can call so far, 9 names in all: 'metaObject', 'setPosition',
  'setPointerObject', 'setLabelObject', 'updateBoundingRect', 'updateScene',
  'updateSliceData', 'setHighlightColor', 'setRotation'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's SelectionPointer that Python can read are
  attributes, 16 in all: 'm_labelShader', 'm_pointShader', 'm_labelObj',
  'm_pointObj', 'm_textureHelper', 'm_cachedTheme', 'm_labelBackground',
  'm_drawer', 'm_mainViewPort', 'm_position', 'm_cachedScene', 'm_label',
  'm_cachedIsSlicingActivated', 'm_autoScaleAdjustment', 'm_highlightColor',
  'm_rotation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *SelectionPointer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int SelectionPointer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'SelectionPointer::~SelectionPointer()': the destructor: Python
    never removes a C++ SelectionPointer.

  What has no ritual
  ------------------

  10 of the 22 functions Qt declares: 3 leans on 'TextureHelper; 2 not a gap;
  2 leans on 'SelectionPointer; 1 Qt's library has no name for it, and its
  code in Qt's source does not compile apart from its file; 1 leans on
  'ShaderHelper; 1 leans on 'Utils.

  What to expect
  --------------

  - The C++ SelectionPointer is created at the first use, not by
    'SelectionPointer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SelectionPointer.
  - Qt tells when it has removed the C++ SelectionPointer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's SelectionPointer that has no cute function yet,
    '__init__', 'handleDrawerChange', 'initShaders', 'initializeOpenGL',
    'renderSelectionLabel', 'renderSelectionPointer', 'setLabel', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SelectionPointer'

  #  Qt's SelectionPointer is built on more than one class. The part of a C++
  #  SelectionPointer that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QOpenGLFunctions': 'ritual_cast_SelectionPointer_QOpenGLFunctions',
  }

  #  A C++ SelectionPointer Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SelectionPointer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SelectionPointer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_labelShader = Field()
  m_pointShader = Field()
  m_labelObj = Field()
  m_pointObj = Field()
  m_textureHelper = Field()
  m_cachedTheme = Field()
  m_labelBackground = Field()
  m_drawer = Field()
  m_mainViewPort = Field()
  m_position = Field()
  m_cachedScene = Field()
  m_label = Field()
  m_cachedIsSlicingActivated = Field()
  m_autoScaleAdjustment = Field()
  m_highlightColor = Field()
  m_rotation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_labelShader.GET
  def _getM_labelShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper * SelectionPointer::m_labelShader'.
    """
    #  reads the data member ShaderHelper * SelectionPointer::m_labelShader
    address = self.uglySide.call(
        'ritual_get_16SelectionPointer13m_labelShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_pointShader.GET
  def _getM_pointShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper * SelectionPointer::m_pointShader'.
    """
    #  reads the data member ShaderHelper * SelectionPointer::m_pointShader
    address = self.uglySide.call(
        'ritual_get_16SelectionPointer13m_pointShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_labelObj.GET
  def _getM_labelObj(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper * SelectionPointer::m_labelObj'.
    """
    #  reads the data member ObjectHelper * SelectionPointer::m_labelObj
    address = self.uglySide.call('ritual_get_16SelectionPointer10m_labelObj')
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_pointObj.GET
  def _getM_pointObj(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper * SelectionPointer::m_pointObj'.
    """
    #  reads the data member ObjectHelper * SelectionPointer::m_pointObj
    address = self.uglySide.call('ritual_get_16SelectionPointer10m_pointObj')
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_textureHelper.GET
  def _getM_textureHelper(self) -> Optional[TextureHelper]:
    """
    Reads Qt's data member 'TextureHelper *
    SelectionPointer::m_textureHelper'.
    """
    #  reads the data member TextureHelper *
    #      SelectionPointer::m_textureHelper
    address = self.uglySide.call(
        'ritual_get_16SelectionPointer15m_textureHelper',
    )
    from . import TextureHelper
    return TextureHelper._cuteAt(address)

  @m_cachedTheme.GET
  def _getM_cachedTheme(self) -> Optional[Q3DTheme]:
    """
    Reads Qt's data member 'Q3DTheme * SelectionPointer::m_cachedTheme'.
    """
    #  reads the data member Q3DTheme * SelectionPointer::m_cachedTheme
    address = self.uglySide.call(
        'ritual_get_16SelectionPointer13m_cachedTheme',
    )
    from . import Q3DTheme
    return Q3DTheme._cuteAt(address)

  @m_labelBackground.GET
  def _getM_labelBackground(self) -> bool:
    """
    Reads Qt's data member 'bool SelectionPointer::m_labelBackground'.
    """
    #  reads the data member bool SelectionPointer::m_labelBackground
    return self.uglySide.call(
        'ritual_get_16SelectionPointer17m_labelBackground',
    )

  @m_drawer.GET
  def _getM_drawer(self) -> Optional[Drawer]:
    """
    Reads Qt's data member 'Drawer * SelectionPointer::m_drawer'.
    """
    #  reads the data member Drawer * SelectionPointer::m_drawer
    address = self.uglySide.call('ritual_get_16SelectionPointer8m_drawer')
    from . import Drawer
    return Drawer._cuteAt(address)

  @m_mainViewPort.GET
  def _getM_mainViewPort(self) -> QRect:
    """
    Reads Qt's data member 'QRect SelectionPointer::m_mainViewPort' in place:
    what it gives stands for the member itself, and a change made through it
    changes this SelectionPointer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect SelectionPointer::m_mainViewPort
    address = self.uglySide.call(
        'ritual_get_16SelectionPointer14m_mainViewPort',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D SelectionPointer::m_position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this SelectionPointer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D SelectionPointer::m_position
    address = self.uglySide.call('ritual_get_16SelectionPointer10m_position')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_cachedScene.GET
  def _getM_cachedScene(self) -> Optional[Q3DScene]:
    """
    Reads Qt's data member 'Q3DScene * SelectionPointer::m_cachedScene'.
    """
    #  reads the data member Q3DScene * SelectionPointer::m_cachedScene
    address = self.uglySide.call(
        'ritual_get_16SelectionPointer13m_cachedScene',
    )
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  @m_label.GET
  def _getM_label(self) -> str:
    """
    Reads Qt's data member 'QString SelectionPointer::m_label'.
    """
    #  reads the data member QString SelectionPointer::m_label
    return self.uglySide.call('ritual_get_16SelectionPointer7m_label')

  @m_cachedIsSlicingActivated.GET
  def _getM_cachedIsSlicingActivated(self) -> bool:
    """
    Reads Qt's data member 'bool
    SelectionPointer::m_cachedIsSlicingActivated'.
    """
    #  reads the data member bool
    #      SelectionPointer::m_cachedIsSlicingActivated
    return self.uglySide.call(
        'ritual_get_16SelectionPointer26m_cachedIsSlicingActivated',
    )

  @m_autoScaleAdjustment.GET
  def _getM_autoScaleAdjustment(self) -> float:
    """
    Reads Qt's data member 'GLfloat SelectionPointer::m_autoScaleAdjustment'.
    """
    #  reads the data member GLfloat SelectionPointer::m_autoScaleAdjustment
    return self.uglySide.call(
        'ritual_get_16SelectionPointer21m_autoScaleAdjustment',
    )

  @m_highlightColor.GET
  def _getM_highlightColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D SelectionPointer::m_highlightColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SelectionPointer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector4D SelectionPointer::m_highlightColor
    address = self.uglySide.call(
        'ritual_get_16SelectionPointer16m_highlightColor',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_rotation.GET
  def _getM_rotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion SelectionPointer::m_rotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SelectionPointer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuaternion SelectionPointer::m_rotation
    address = self.uglySide.call('ritual_get_16SelectionPointer10m_rotation')
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *SelectionPointer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/selectionpointer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *SelectionPointer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16SelectionPointer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_labelShader.SET
  def _setM_labelShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper * SelectionPointer::m_labelShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_labelShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper * SelectionPointer::m_labelShader
    self.uglySide.call(
        'ritual_set_16SelectionPointer13m_labelShader',
        self._addressOf(value),
    )

  @m_pointShader.SET
  def _setM_pointShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper * SelectionPointer::m_pointShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_pointShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper * SelectionPointer::m_pointShader
    self.uglySide.call(
        'ritual_set_16SelectionPointer13m_pointShader',
        self._addressOf(value),
    )

  @m_labelObj.SET
  def _setM_labelObj(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper * SelectionPointer::m_labelObj'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException('m_labelObj', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper * SelectionPointer::m_labelObj
    self.uglySide.call(
        'ritual_set_16SelectionPointer10m_labelObj', self._addressOf(value),
    )

  @m_pointObj.SET
  def _setM_pointObj(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper * SelectionPointer::m_pointObj'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException('m_pointObj', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper * SelectionPointer::m_pointObj
    self.uglySide.call(
        'ritual_set_16SelectionPointer10m_pointObj', self._addressOf(value),
    )

  @m_textureHelper.SET
  def _setM_textureHelper(self, value: TextureHelper) -> None:
    """
    Writes Qt's data member 'TextureHelper *
    SelectionPointer::m_textureHelper'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import TextureHelper
    if not isinstance(value, (TextureHelper, NoneType)):
      raise TypeException('m_textureHelper', value, TextureHelper, NoneType)
    #  writes the data member TextureHelper *
    #      SelectionPointer::m_textureHelper
    self.uglySide.call(
        'ritual_set_16SelectionPointer15m_textureHelper',
        self._addressOf(value),
    )

  @m_cachedTheme.SET
  def _setM_cachedTheme(self, value: Q3DTheme) -> None:
    """
    Writes Qt's data member 'Q3DTheme * SelectionPointer::m_cachedTheme'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Q3DTheme
    if not isinstance(value, (Q3DTheme, NoneType)):
      raise TypeException('m_cachedTheme', value, Q3DTheme, NoneType)
    #  writes the data member Q3DTheme * SelectionPointer::m_cachedTheme
    self.uglySide.call(
        'ritual_set_16SelectionPointer13m_cachedTheme',
        self._addressOf(value),
    )

  @m_labelBackground.SET
  def _setM_labelBackground(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SelectionPointer::m_labelBackground'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelBackground', value, bool)
    #  writes the data member bool SelectionPointer::m_labelBackground
    self.uglySide.call(
        'ritual_set_16SelectionPointer17m_labelBackground', value,
    )

  @m_drawer.SET
  def _setM_drawer(self, value: Drawer) -> None:
    """
    Writes Qt's data member 'Drawer * SelectionPointer::m_drawer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Drawer
    if not isinstance(value, (Drawer, NoneType)):
      raise TypeException('m_drawer', value, Drawer, NoneType)
    #  writes the data member Drawer * SelectionPointer::m_drawer
    self.uglySide.call(
        'ritual_set_16SelectionPointer8m_drawer', self._addressOf(value),
    )

  @m_mainViewPort.SET
  def _setM_mainViewPort(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect SelectionPointer::m_mainViewPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_mainViewPort', value, QRect)
    #  writes the data member QRect SelectionPointer::m_mainViewPort
    self.uglySide.call(
        'ritual_set_16SelectionPointer14m_mainViewPort',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D SelectionPointer::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D SelectionPointer::m_position
    self.uglySide.call(
        'ritual_set_16SelectionPointer10m_position', self._valueOf(value),
    )

  @m_cachedScene.SET
  def _setM_cachedScene(self, value: Q3DScene) -> None:
    """
    Writes Qt's data member 'Q3DScene * SelectionPointer::m_cachedScene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Q3DScene
    if not isinstance(value, (Q3DScene, NoneType)):
      raise TypeException('m_cachedScene', value, Q3DScene, NoneType)
    #  writes the data member Q3DScene * SelectionPointer::m_cachedScene
    self.uglySide.call(
        'ritual_set_16SelectionPointer13m_cachedScene',
        self._addressOf(value),
    )

  @m_label.SET
  def _setM_label(self, value: str) -> None:
    """
    Writes Qt's data member 'QString SelectionPointer::m_label'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_label', value, str)
    #  writes the data member QString SelectionPointer::m_label
    self.uglySide.call('ritual_set_16SelectionPointer7m_label', value)

  @m_cachedIsSlicingActivated.SET
  def _setM_cachedIsSlicingActivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    SelectionPointer::m_cachedIsSlicingActivated'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cachedIsSlicingActivated', value, bool)
    #  writes the data member bool
    #      SelectionPointer::m_cachedIsSlicingActivated
    self.uglySide.call(
        'ritual_set_16SelectionPointer26m_cachedIsSlicingActivated', value,
    )

  @m_autoScaleAdjustment.SET
  def _setM_autoScaleAdjustment(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat
    SelectionPointer::m_autoScaleAdjustment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_autoScaleAdjustment', value, int, float)
    #  writes the data member GLfloat SelectionPointer::m_autoScaleAdjustment
    self.uglySide.call(
        'ritual_set_16SelectionPointer21m_autoScaleAdjustment', value,
    )

  @m_highlightColor.SET
  def _setM_highlightColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D SelectionPointer::m_highlightColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_highlightColor', value, QVector4D)
    #  writes the data member QVector4D SelectionPointer::m_highlightColor
    self.uglySide.call(
        'ritual_set_16SelectionPointer16m_highlightColor',
        self._valueOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion SelectionPointer::m_rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_rotation', value, QQuaternion)
    #  writes the data member QQuaternion SelectionPointer::m_rotation
    self.uglySide.call(
        'ritual_set_16SelectionPointer10m_rotation', self._valueOf(value),
    )

  @overload(QVector3D)
  def setPosition(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void SelectionPointer::setPosition(const QVector3D
    &position)'.

    Qt's own words: https://doc.qt.io/qt-6/selectionpointer.html#setPosition

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void SelectionPointer::setPosition(const QVector3D &position)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer11setPositionERK9QVector3D',
        self._valueOf(position),
    )

  @overload(ObjectHelper)
  @overload(NoneType)
  def setPointerObject(self, object: Optional[ObjectHelper]) -> None:
    """
    Calls Qt's 'void SelectionPointer::setPointerObject(ObjectHelper
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/selectionpointer.html#setPointerObject

    Parameters
    ----------

    object : Optional[ObjectHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SelectionPointer::setPointerObject(ObjectHelper *object)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer16setPointerObjectEP12ObjectHelper',
        self._addressOf(object),
    )

  @overload(ObjectHelper)
  @overload(NoneType)
  def setLabelObject(self, object: Optional[ObjectHelper]) -> None:
    """
    Calls Qt's 'void SelectionPointer::setLabelObject(ObjectHelper *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/selectionpointer.html#setLabelObject

    Parameters
    ----------

    object : Optional[ObjectHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SelectionPointer::setLabelObject(ObjectHelper *object)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer14setLabelObjectEP12ObjectHelper',
        self._addressOf(object),
    )

  @overload(QVector4D)
  def setHighlightColor(self, colorVector: QVector4D) -> None:
    """
    Calls Qt's 'void SelectionPointer::setHighlightColor(const QVector4D
    &colorVector)'.

    Qt's own words:
    https://doc.qt.io/qt-6/selectionpointer.html#setHighlightColor

    Parameters
    ----------

    colorVector : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  void SelectionPointer::setHighlightColor(const QVector4D &colorVector)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer17setHighlightColorERK9QVector4D',
        self._valueOf(colorVector),
    )

  @overload(QQuaternion)
  def setRotation(self, rotation: QQuaternion) -> None:
    """
    Calls Qt's 'void SelectionPointer::setRotation(const QQuaternion
    &rotation)'.

    Qt's own words: https://doc.qt.io/qt-6/selectionpointer.html#setRotation

    Parameters
    ----------

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void SelectionPointer::setRotation(const QQuaternion &rotation)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer11setRotationERK11QQuaternion',
        self._valueOf(rotation),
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
    Qt's 'SelectionPointer::SelectionPointer(Drawer *drawer)': leans on
    'SelectionPointer::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'SelectionPointer.__init__' has no cute function yet. Qt's "
        "'SelectionPointer::SelectionPointer(Drawer *drawer)': leans on "
        "'SelectionPointer::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  @overload(QRect)
  def updateBoundingRect(self, rect: QRect) -> None:
    """
    Calls Qt's 'void SelectionPointer::updateBoundingRect(const QRect
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/selectionpointer.html#updateBoundingRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void SelectionPointer::updateBoundingRect(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer18updateBoundingRectERK5QRect',
        self._valueOf(rect),
    )

  @overload(Q3DScene)
  @overload(NoneType)
  def updateScene(self, scene: Optional[Q3DScene]) -> None:
    """
    Calls Qt's 'void SelectionPointer::updateScene(Q3DScene *scene)'.

    Qt's own words: https://doc.qt.io/qt-6/selectionpointer.html#updateScene

    Parameters
    ----------

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SelectionPointer::updateScene(Q3DScene *scene)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer11updateSceneEP8Q3DScene',
        self._addressOf(scene),
    )

  @overload(bool, float)
  def updateSliceData(
      self,
      sliceActivated: bool,
      autoScaleAdjustment: float,
  ) -> None:
    """
    Calls Qt's 'void SelectionPointer::updateSliceData(bool sliceActivated,
    GLfloat autoScaleAdjustment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/selectionpointer.html#updateSliceData

    Parameters
    ----------

    sliceActivated : bool
      Passed on as it is.

    autoScaleAdjustment : float
      Passed on as it is.
    """
    #  void SelectionPointer::updateSliceData(bool sliceActivated, GLfloat
    #      autoScaleAdjustment)
    self.uglySide.call(
        'ritual_ZN16SelectionPointer15updateSliceDataEbf',
        sliceActivated, autoScaleAdjustment,
    )

  @staticmethod
  def handleDrawerChange(*__, **_) -> Never:
    """
    Qt's 'void SelectionPointer::handleDrawerChange()': leans on
    'TextureHelper::TextureHelper()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SelectionPointer.handleDrawerChange' has no cute function yet. "
        "Qt's 'void SelectionPointer::handleDrawerChange()': leans on "
        "'TextureHelper::TextureHelper()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def initShaders(*__, **_) -> Never:
    """
    Qt's 'void SelectionPointer::initShaders()': leans on
    'Utils::isOpenGLES()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SelectionPointer.initShaders' has no cute function yet. Qt's "
        "'void SelectionPointer::initShaders()': leans on "
        "'Utils::isOpenGLES()', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def initializeOpenGL(*__, **_) -> Never:
    """
    Qt's 'void SelectionPointer::initializeOpenGL()': leans on
    'TextureHelper::TextureHelper()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SelectionPointer.initializeOpenGL' has no cute function yet. Qt's "
        "'void SelectionPointer::initializeOpenGL()': leans on "
        "'TextureHelper::TextureHelper()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def renderSelectionLabel(*__, **_) -> Never:
    """
    Qt's 'void SelectionPointer::renderSelectionLabel(GLuint
    defaultFboHandle, bool useOrtho)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'spSliceUnits'.
    """
    raise NotImplementedError(
        "'SelectionPointer.renderSelectionLabel' has no cute function yet. "
        "Qt's 'void SelectionPointer::renderSelectionLabel(GLuint "
        "defaultFboHandle, bool useOrtho)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'spSliceUnits'.")

  @staticmethod
  def renderSelectionPointer(*__, **_) -> Never:
    """
    Qt's 'void SelectionPointer::renderSelectionPointer(GLuint
    defaultFboHandle, bool useOrtho)': leans on
    'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'SelectionPointer.renderSelectionPointer' has no cute function "
        "yet. Qt's 'void SelectionPointer::renderSelectionPointer(GLuint "
        "defaultFboHandle, bool useOrtho)': leans on "
        "'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setLabel(*__, **_) -> Never:
    """
    Qt's 'void SelectionPointer::setLabel(const QString &label, bool
    themeChange)': leans on 'TextureHelper::TextureHelper()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'SelectionPointer.setLabel' has no cute function yet. Qt's 'void "
        "SelectionPointer::setLabel(const QString &label, bool "
        "themeChange)': leans on 'TextureHelper::TextureHelper()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
