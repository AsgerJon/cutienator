"""
QQuickImageTextureProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickimage_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickImageTextureProvider to be private: it declares the class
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
from . import QSGTextureProvider

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGTexture = WAIT['QSGTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickImageTextureProvider(QSGTextureProvider):
  """
  The cute side of Qt's QQuickImageTextureProvider: a plain Python object
  standing in front of one C++ QQuickImageTextureProvider.

  It is built on the cute 'QSGTextureProvider', as Qt's
  QQuickImageTextureProvider is built on Qt's QSGTextureProvider, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickImageTextureProvider that has a ritual and
  that Python can call so far, 4 names in all: 'metaObject', 'tr',
  'updateTexture', 'texture'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickImageTextureProvider that Python
  can read are attributes, 3 in all: 'm_texture', 'm_smooth', 'm_mipmap'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickImageTextureProvider::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickImageTextureProvider::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickImageTextureProvider is created at the first use, not by
    'QQuickImageTextureProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickImageTextureProvider.
  - Qt tells when it has removed the C++ QQuickImageTextureProvider. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQuickImageTextureProvider::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimagetextureprovider.html#tr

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
    #  QString QQuickImageTextureProvider::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickImageTextureProvider2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickImageTextureProvider'

  #  A C++ QQuickImageTextureProvider Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickImageTextureProvider'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickImageTextureProvider, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_smooth = Field()
  m_mipmap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGTexture]:
    """
    Reads Qt's data member 'QSGTexture *
    QQuickImageTextureProvider::m_texture'.
    """
    #  reads the data member QSGTexture *
    #      QQuickImageTextureProvider::m_texture
    address = self.uglySide.call(
        'ritual_get_26QQuickImageTextureProvider9m_texture',
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  @m_smooth.GET
  def _getM_smooth(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageTextureProvider::m_smooth'.
    """
    #  reads the data member bool QQuickImageTextureProvider::m_smooth
    return self.uglySide.call(
        'ritual_get_26QQuickImageTextureProvider8m_smooth',
    )

  @m_mipmap.GET
  def _getM_mipmap(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageTextureProvider::m_mipmap'.
    """
    #  reads the data member bool QQuickImageTextureProvider::m_mipmap
    return self.uglySide.call(
        'ritual_get_26QQuickImageTextureProvider8m_mipmap',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickImageTextureProvider::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagetextureprovider.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickImageTextureProvider::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickImageTextureProvider10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def texture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QQuickImageTextureProvider::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagetextureprovider.html#texture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QQuickImageTextureProvider::texture() const
    ritual = 'ritual_ZNK26QQuickImageTextureProvider7textureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK26QQuickImageTextureProvider7textureEv'
    address = self.uglySide.call(ritual)
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QSGTexture) -> None:
    """
    Writes Qt's data member 'QSGTexture *
    QQuickImageTextureProvider::m_texture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGTexture
    if not isinstance(value, (QSGTexture, NoneType)):
      raise TypeException('m_texture', value, QSGTexture, NoneType)
    #  writes the data member QSGTexture *
    #      QQuickImageTextureProvider::m_texture
    self.uglySide.call(
        'ritual_set_26QQuickImageTextureProvider9m_texture',
        self._addressOf(value),
    )

  @m_smooth.SET
  def _setM_smooth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageTextureProvider::m_smooth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_smooth', value, bool)
    #  writes the data member bool QQuickImageTextureProvider::m_smooth
    self.uglySide.call(
        'ritual_set_26QQuickImageTextureProvider8m_smooth', value,
    )

  @m_mipmap.SET
  def _setM_mipmap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageTextureProvider::m_mipmap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mipmap', value, bool)
    #  writes the data member bool QQuickImageTextureProvider::m_mipmap
    self.uglySide.call(
        'ritual_set_26QQuickImageTextureProvider8m_mipmap', value,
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
    'QQuickImageTextureProvider::QQuickImageTextureProvider()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagetextureprovider.html
    """
    #  QQuickImageTextureProvider::QQuickImageTextureProvider()
    self._noteCreation(QQuickImageTextureProvider, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickImageTextureProviderC1Ev',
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

  @overload(QSGTexture)
  @overload(NoneType)
  def updateTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Calls Qt's 'void QQuickImageTextureProvider::updateTexture(QSGTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagetextureprovider.html#updateTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickImageTextureProvider::updateTexture(QSGTexture *texture)
    self.uglySide.call(
        'ritual_ZN26QQuickImageTextureProvider13updateTextureEP10QSGTexture',
        self._addressOf(texture),
    )
