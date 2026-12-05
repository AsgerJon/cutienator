"""
QQuick3DShaderUtilsShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DShaderUtilsShader to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DShaderUtilsShader(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DShaderUtilsShader: a plain Python object
  standing in front of one C++ QQuick3DShaderUtilsShader.

  It is built on the cute 'QQuick3DObject', as Qt's QQuick3DShaderUtilsShader
  is built on Qt's QQuick3DObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DShaderUtilsShader that has a ritual and that
  Python can call so far, 4 names in all: 'metaObject', 'tr',
  'shaderChanged', 'stageChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuick3DShaderUtilsShader that Python
  can read are attributes, 2 in all: 'shader', 'stage'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DShaderUtilsShader::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DShaderUtilsShader::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DShaderUtilsShader::~QQuick3DShaderUtilsShader()': the
    destructor: Python never removes a C++ QQuick3DShaderUtilsShader.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DShaderUtilsShader is created at the first use, not by
    'QQuick3DShaderUtilsShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DShaderUtilsShader.
  - Qt tells when it has removed the C++ QQuick3DShaderUtilsShader. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DShaderUtilsShader, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Stage(CuteNum, scoped=True):
    """
    The enum 'QQuick3DShaderUtilsShader::Stage' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Vertex = Kee[int](0)
    Fragment = Kee[int](1)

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
    Calls Qt's 'QString QQuick3DShaderUtilsShader::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dshaderutilsshader.html#tr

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
    #  QString QQuick3DShaderUtilsShader::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN25QQuick3DShaderUtilsShader2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DShaderUtilsShader'
  #  The signals Qt declares in QQuick3DShaderUtilsShader, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('shaderChanged', 'stageChanged')

  #  A C++ QQuick3DShaderUtilsShader Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DShaderUtilsShader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DShaderUtilsShader, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  shader = Field()
  stage = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shader.GET
  def _getShader(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuick3DShaderUtilsShader::shader' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DShaderUtilsShader. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl QQuick3DShaderUtilsShader::shader
    address = self.uglySide.call(
        'ritual_get_25QQuick3DShaderUtilsShader6shader',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @stage.GET
  def _getStage(self) -> Stage:
    """
    Reads Qt's data member 'QQuick3DShaderUtilsShader::Stage
    QQuick3DShaderUtilsShader::stage'.
    """
    #  reads the data member Stage QQuick3DShaderUtilsShader::stage
    return QQuick3DShaderUtilsShader.Stage(self.uglySide.call(
        'ritual_get_25QQuick3DShaderUtilsShader5stage',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DShaderUtilsShader::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsshader.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DShaderUtilsShader::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuick3DShaderUtilsShader10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shader.SET
  def _setShader(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuick3DShaderUtilsShader::shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('shader', value, QUrl)
    #  writes the data member QUrl QQuick3DShaderUtilsShader::shader
    self.uglySide.call(
        'ritual_set_25QQuick3DShaderUtilsShader6shader',
        self._valueOf(value),
    )

  @stage.SET
  def _setStage(self, value: Stage) -> None:
    """
    Writes Qt's data member 'QQuick3DShaderUtilsShader::Stage
    QQuick3DShaderUtilsShader::stage'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DShaderUtilsShader.Stage):
      raise TypeException('stage', value, QQuick3DShaderUtilsShader.Stage)
    #  writes the data member Stage QQuick3DShaderUtilsShader::stage
    self.uglySide.call(
        'ritual_set_25QQuick3DShaderUtilsShader5stage', value.value,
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
    'QQuick3DShaderUtilsShader::QQuick3DShaderUtilsShader()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsshader.html
    """
    #  QQuick3DShaderUtilsShader::QQuick3DShaderUtilsShader()
    self._noteCreation(QQuick3DShaderUtilsShader, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN25QQuick3DShaderUtilsShaderC1Ev',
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

  def shaderChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsShader::shaderChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsshader.html#shaderChanged
    """
    #  void QQuick3DShaderUtilsShader::shaderChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DShaderUtilsShader13shaderChangedEv',
    )

  def stageChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsShader::stageChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsshader.html#stageChanged
    """
    #  void QQuick3DShaderUtilsShader::stageChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DShaderUtilsShader12stageChangedEv',
    )
