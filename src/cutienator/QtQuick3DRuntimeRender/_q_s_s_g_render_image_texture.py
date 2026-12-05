"""
QSSGRenderImageTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderImageTexture to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderImageTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderImageTexture: a plain Python object
  standing in front of one C++ QSSGRenderImageTexture.

  C++ hands a QSSGRenderImageTexture around as a copy, so every C++
  QSSGRenderImageTexture behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRenderImageTexture yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGRenderImageTexture
  that Python can read are attributes, 3 in all: 'm_texture',
  'm_mipmapCount', 'm_flags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderImageTexture::~QSSGRenderImageTexture()': the destructor:
    Python removes its C++ QSSGRenderImageTexture by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRenderImageTexture is created at the first use, not by
    'QSSGRenderImageTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderImageTexture back gives a copy the ritual
    made for Python, in a new cute QSSGRenderImageTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderImageTexture'

  #  Qt's '~QSSGRenderImageTexture()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRenderImageTexture behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGRenderImageTextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderImageTexture, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_mipmapCount = Field()
  m_flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSSGRenderImageTexture::m_texture'.
    """
    #  reads the data member QRhiTexture * QSSGRenderImageTexture::m_texture
    address = self.uglySide.call(
        'ritual_get_22QSSGRenderImageTexture9m_texture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_mipmapCount.GET
  def _getM_mipmapCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderImageTexture::m_mipmapCount'.
    """
    #  reads the data member int QSSGRenderImageTexture::m_mipmapCount
    return self.uglySide.call(
        'ritual_get_22QSSGRenderImageTexture13m_mipmapCount',
    )

  @m_flags.GET
  def _getM_flags(self) -> QSSGRenderImageTextureFlags:
    """
    Reads Qt's data member 'QSSGRenderImageTextureFlags
    QSSGRenderImageTexture::m_flags' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderImageTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderImageTextureFlags
    #      QSSGRenderImageTexture::m_flags
    address = self.uglySide.call(
        'ritual_get_22QSSGRenderImageTexture7m_flags',
    )
    from . import QSSGRenderImageTextureFlags
    return QSSGRenderImageTextureFlags._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRenderImageTexture::m_texture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSSGRenderImageTexture::m_texture
    self.uglySide.call(
        'ritual_set_22QSSGRenderImageTexture9m_texture',
        self._addressOf(value),
    )

  @m_mipmapCount.SET
  def _setM_mipmapCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderImageTexture::m_mipmapCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipmapCount', value, int)
    #  writes the data member int QSSGRenderImageTexture::m_mipmapCount
    self.uglySide.call(
        'ritual_set_22QSSGRenderImageTexture13m_mipmapCount', value,
    )

  @m_flags.SET
  def _setM_flags(self, value: QSSGRenderImageTextureFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderImageTextureFlags
    QSSGRenderImageTexture::m_flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderImageTextureFlags
    if not isinstance(value, QSSGRenderImageTextureFlags):
      raise TypeException('m_flags', value, QSSGRenderImageTextureFlags)
    #  writes the data member QSSGRenderImageTextureFlags
    #      QSSGRenderImageTexture::m_flags
    self.uglySide.call(
        'ritual_set_22QSSGRenderImageTexture7m_flags', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderImageTexture:
    """
    Gives a new QSSGRenderImageTexture made by Qt's copy constructor: a C++
    QSSGRenderImageTexture of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRenderImageTexture(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderImageTexture:
    """As '__copy__': C++ copies a QSSGRenderImageTexture whole."""
    return QSSGRenderImageTexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderImageTexture::QSSGRenderImageTexture()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderimagetexture.html#QSSGRenderImageTexture
    """
    #  QSSGRenderImageTexture::QSSGRenderImageTexture()
    self._noteCreation(QSSGRenderImageTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGRenderImageTextureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderImageTexture) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderImageTexture::QSSGRenderImageTexture(const
    QSSGRenderImageTexture &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderimagetexture.html#QSSGRenderImageTexture

    Parameters
    ----------

    other : QSSGRenderImageTexture
      Passed on as a value: Qt reads the C++ QSSGRenderImageTexture, which
      stays Python's own.
    """
    #  QSSGRenderImageTexture::QSSGRenderImageTexture(const
    #      QSSGRenderImageTexture &other)
    self._noteCreation(QSSGRenderImageTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGRenderImageTextureC1ERKS_',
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
