"""
QSSGRhiRenderableTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiRenderableTexture to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class QSSGRhiRenderableTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiRenderableTexture: a plain Python object
  standing in front of one C++ QSSGRhiRenderableTexture.

  C++ hands a QSSGRhiRenderableTexture around as a copy, so every C++
  QSSGRhiRenderableTexture behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRhiRenderableTexture that has a ritual and that
  Python can call so far, 3 names in all: 'isValid', 'resetRenderTarget',
  'reset'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QSSGRhiRenderableTexture that Python can read are
  attributes, 5 in all: 'texture', 'depthStencil', 'depthTexture', 'rpDesc',
  'rt'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiRenderableTexture::~QSSGRhiRenderableTexture()': the
    destructor: Python removes its C++ QSSGRhiRenderableTexture by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiRenderableTexture is created at the first use, not by
    'QSSGRhiRenderableTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiRenderableTexture back gives a copy the ritual
    made for Python, in a new cute QSSGRhiRenderableTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiRenderableTexture'

  #  Qt's '~QSSGRhiRenderableTexture()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiRenderableTexture behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSSGRhiRenderableTextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiRenderableTexture, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  texture = Field()
  depthStencil = Field()
  depthTexture = Field()
  rpDesc = Field()
  rt = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @texture.GET
  def _getTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSSGRhiRenderableTexture::texture'.
    """
    #  reads the data member QRhiTexture * QSSGRhiRenderableTexture::texture
    address = self.uglySide.call(
        'ritual_get_24QSSGRhiRenderableTexture7texture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @depthStencil.GET
  def _getDepthStencil(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QSSGRhiRenderableTexture::depthStencil'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QSSGRhiRenderableTexture::depthStencil
    address = self.uglySide.call(
        'ritual_get_24QSSGRhiRenderableTexture12depthStencil',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @depthTexture.GET
  def _getDepthTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiRenderableTexture::depthTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiRenderableTexture::depthTexture
    address = self.uglySide.call(
        'ritual_get_24QSSGRhiRenderableTexture12depthTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @rpDesc.GET
  def _getRpDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGRhiRenderableTexture::rpDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGRhiRenderableTexture::rpDesc
    address = self.uglySide.call(
        'ritual_get_24QSSGRhiRenderableTexture6rpDesc',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @rt.GET
  def _getRt(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    QSSGRhiRenderableTexture::rt'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      QSSGRhiRenderableTexture::rt
    address = self.uglySide.call('ritual_get_24QSSGRhiRenderableTexture2rt')
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSSGRhiRenderableTexture::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexture.html#isValid
    """
    #  bool QSSGRhiRenderableTexture::isValid() const
    return self.uglySide.call(
        'ritual_ZNK24QSSGRhiRenderableTexture7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @texture.SET
  def _setTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiRenderableTexture::texture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSSGRhiRenderableTexture::texture
    self.uglySide.call(
        'ritual_set_24QSSGRhiRenderableTexture7texture',
        self._addressOf(value),
    )

  @depthStencil.SET
  def _setDepthStencil(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QSSGRhiRenderableTexture::depthStencil'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException('depthStencil', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QSSGRhiRenderableTexture::depthStencil
    self.uglySide.call(
        'ritual_set_24QSSGRhiRenderableTexture12depthStencil',
        self._addressOf(value),
    )

  @depthTexture.SET
  def _setDepthTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiRenderableTexture::depthTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('depthTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiRenderableTexture::depthTexture
    self.uglySide.call(
        'ritual_set_24QSSGRhiRenderableTexture12depthTexture',
        self._addressOf(value),
    )

  @rpDesc.SET
  def _setRpDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGRhiRenderableTexture::rpDesc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'rpDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGRhiRenderableTexture::rpDesc
    self.uglySide.call(
        'ritual_set_24QSSGRhiRenderableTexture6rpDesc',
        self._addressOf(value),
    )

  @rt.SET
  def _setRt(self, value: QRhiTextureRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    QSSGRhiRenderableTexture::rt'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException('rt', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      QSSGRhiRenderableTexture::rt
    self.uglySide.call(
        'ritual_set_24QSSGRhiRenderableTexture2rt', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiRenderableTexture:
    """
    Gives a new QSSGRhiRenderableTexture made by Qt's copy constructor: a C++
    QSSGRhiRenderableTexture of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRhiRenderableTexture(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiRenderableTexture:
    """As '__copy__': C++ copies a QSSGRhiRenderableTexture whole."""
    return QSSGRhiRenderableTexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiRenderableTexture::QSSGRhiRenderableTexture()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexture.html
    """
    #  QSSGRhiRenderableTexture::QSSGRhiRenderableTexture()
    self._noteCreation(QSSGRhiRenderableTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN24QSSGRhiRenderableTextureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiRenderableTexture) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiRenderableTexture::QSSGRhiRenderableTexture(const
    QSSGRhiRenderableTexture &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexture.html

    Parameters
    ----------

    other : QSSGRhiRenderableTexture
      Passed on as a value: Qt reads the C++ QSSGRhiRenderableTexture, which
      stays Python's own.
    """
    #  QSSGRhiRenderableTexture::QSSGRhiRenderableTexture(const
    #      QSSGRhiRenderableTexture &other)
    self._noteCreation(QSSGRhiRenderableTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRhiRenderableTextureC1ERKS_',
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

  def resetRenderTarget(self) -> None:
    """
    Calls Qt's 'void QSSGRhiRenderableTexture::resetRenderTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexture.html#resetRenderTarget
    """
    #  void QSSGRhiRenderableTexture::resetRenderTarget()
    self.uglySide.call(
        'ritual_ZN24QSSGRhiRenderableTexture17resetRenderTargetEv',
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QSSGRhiRenderableTexture::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexture.html#reset
    """
    #  void QSSGRhiRenderableTexture::reset()
    self.uglySide.call('ritual_ZN24QSSGRhiRenderableTexture5resetEv')
