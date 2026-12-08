"""
QQuick3DShaderUtilsTextureInput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DShaderUtilsTextureInput to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuick3DTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DTexture = WAIT['QQuick3DTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DShaderUtilsTextureInput(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DShaderUtilsTextureInput: a plain Python
  object standing in front of one C++ QQuick3DShaderUtilsTextureInput.

  It is built on the cute 'QQuick3DObject', as Qt's
  QQuick3DShaderUtilsTextureInput is built on Qt's QQuick3DObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DShaderUtilsTextureInput that has a ritual
  and that Python can call so far, 6 names in all: 'metaObject', 'tr',
  'texture', 'setTexture', 'textureChanged', 'enabledChanged'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DShaderUtilsTextureInput that Python can read are attributes, 3 in
  all: 'm_texture', 'enabled', 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DShaderUtilsTextureInput::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QQuick3DShaderUtilsTextureInput::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QQuick3DShaderUtilsTextureInput::~QQuick3DShaderUtilsTextureInput()':
    the destructor: Python never removes a C++
    QQuick3DShaderUtilsTextureInput.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DShaderUtilsTextureInput is created at the first use, not
    by 'QQuick3DShaderUtilsTextureInput(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DShaderUtilsTextureInput.
  - Qt tells when it has removed the C++ QQuick3DShaderUtilsTextureInput.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QQuick3DShaderUtilsTextureInput::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilstextureinput.html#tr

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
    #  QString QQuick3DShaderUtilsTextureInput::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN31QQuick3DShaderUtilsTextureInput2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DShaderUtilsTextureInput'
  #  The signals Qt declares in QQuick3DShaderUtilsTextureInput, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('textureChanged', 'enabledChanged')

  #  A C++ QQuick3DShaderUtilsTextureInput Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DShaderUtilsTextureInput'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DShaderUtilsTextureInput, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_texture = Field()
  enabled = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QQuick3DTexture]:
    """
    Reads Qt's data member 'QQuick3DTexture *
    QQuick3DShaderUtilsTextureInput::m_texture'.
    """
    #  reads the data member QQuick3DTexture *
    #      QQuick3DShaderUtilsTextureInput::m_texture
    address = self.uglySide.call(
        'ritual_get_31QQuick3DShaderUtilsTextureInput9m_texture',
    )
    from . import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DShaderUtilsTextureInput::enabled'.
    """
    #  reads the data member bool QQuick3DShaderUtilsTextureInput::enabled
    return self.uglySide.call(
        'ritual_get_31QQuick3DShaderUtilsTextureInput7enabled',
    )

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QQuick3DShaderUtilsTextureInput::name'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DShaderUtilsTextureInput. It keeps this
    object alive while it is held.
    """
    #  reads the data member QByteArray QQuick3DShaderUtilsTextureInput::name
    address = self.uglySide.call(
        'ritual_get_31QQuick3DShaderUtilsTextureInput4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuick3DShaderUtilsTextureInput::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilstextureinput.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DShaderUtilsTextureInput::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QQuick3DShaderUtilsTextureInput10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def texture(self) -> Optional[QQuick3DTexture]:
    """
    Calls Qt's 'QQuick3DTexture *QQuick3DShaderUtilsTextureInput::texture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilstextureinput.html#texture

    Returns
    -------

    Optional[QQuick3DTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTexture *QQuick3DShaderUtilsTextureInput::texture() const
    address = self.uglySide.call(
        'ritual_ZNK31QQuick3DShaderUtilsTextureInput7textureEv',
    )
    from . import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QQuick3DTexture) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture *
    QQuick3DShaderUtilsTextureInput::m_texture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DTexture
    if not isinstance(value, (QQuick3DTexture, NoneType)):
      raise TypeException('m_texture', value, QQuick3DTexture, NoneType)
    #  writes the data member QQuick3DTexture *
    #      QQuick3DShaderUtilsTextureInput::m_texture
    self.uglySide.call(
        'ritual_set_31QQuick3DShaderUtilsTextureInput9m_texture',
        self._addressOf(value),
    )

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DShaderUtilsTextureInput::enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QQuick3DShaderUtilsTextureInput::enabled
    self.uglySide.call(
        'ritual_set_31QQuick3DShaderUtilsTextureInput7enabled', value,
    )

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DShaderUtilsTextureInput::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuick3DShaderUtilsTextureInput::name
    self.uglySide.call(
        'ritual_set_31QQuick3DShaderUtilsTextureInput4name',
        self._valueOf(value),
    )

  @overload(QQuick3DTexture)
  @overload(NoneType)
  def setTexture(self, texture: Optional[QQuick3DTexture]) -> None:
    """
    Calls Qt's 'void
    QQuick3DShaderUtilsTextureInput::setTexture(QQuick3DTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilstextureinput.html#setTexture

    Parameters
    ----------

    texture : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DShaderUtilsTextureInput::setTexture(QQuick3DTexture
    #      *texture)
    self.uglySide.call(
        'ritual_ZN31QQuick3DShaderUtilsTextureInput10setTextureEP15QQuick3D'
        'Texture',
        self._addressOf(texture),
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
  def __init__(self, p: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DShaderUtilsTextureInput::QQuick3DShaderUtilsTextureInput(
    QQuick3DObject *p)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilstextureinput.html

    Parameters
    ----------

    p : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DShaderUtilsTextureInput::QQuick3DShaderUtilsTextureInput(
    #      QQuick3DObject *p)
    self._noteCreation(
        QQuick3DShaderUtilsTextureInput, lambda: Rituals.callFrom(
            'QtQuick3D',
            'ritual_ZN31QQuick3DShaderUtilsTextureInputC1EP14QQuick3DObject',
            self._addressOf(p),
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

  def textureChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsTextureInput::textureChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilstextureinput.html
    """
    #  void QQuick3DShaderUtilsTextureInput::textureChanged()
    self.uglySide.call(
        'ritual_ZN31QQuick3DShaderUtilsTextureInput14textureChangedEv',
    )

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsTextureInput::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilstextureinput.html
    """
    #  void QQuick3DShaderUtilsTextureInput::enabledChanged()
    self.uglySide.call(
        'ritual_ZN31QQuick3DShaderUtilsTextureInput14enabledChangedEv',
    )


#  Qt's 'QSet<QQuick3DShaderUtilsTextureInput *>': the set of
#  QQuick3DShaderUtilsTextureInput, which
#  'QSet[QQuick3DShaderUtilsTextureInput]' gives. It is made here, so that
#  there is one as soon as there can be a QQuick3DShaderUtilsTextureInput.
QSet.createSpecialization(
    QQuick3DShaderUtilsTextureInput, 'address',
    make='ritual_qset_make_QQuick3DShaderUtilsTextureInput_ptr',
    add='ritual_qset_add_QQuick3DShaderUtilsTextureInput_ptr',
    size='ritual_qset_size_QQuick3DShaderUtilsTextureInput_ptr',
    at='ritual_qset_at_QQuick3DShaderUtilsTextureInput_ptr',
    drop='ritual_qset_drop_QQuick3DShaderUtilsTextureInput_ptr',
)
