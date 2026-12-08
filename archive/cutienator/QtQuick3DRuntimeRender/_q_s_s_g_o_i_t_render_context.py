"""
QSSGOITRenderContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGOITRenderContext to be private: it declares the class in a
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


class QSSGOITRenderContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGOITRenderContext: a plain Python object standing
  in front of one C++ QSSGOITRenderContext.

  C++ hands a QSSGOITRenderContext around as a copy, so every C++
  QSSGOITRenderContext behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGOITRenderContext that has a ritual and that
  Python can call so far, 1 name in all: 'reset'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGOITRenderContext
  that Python can read are attributes, 6 in all: 'oitRenderTarget',
  'renderPassDescriptor', 'copyTexture', 'aBuffer', 'auxBuffer',
  'counterBuffer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGOITRenderContext::~QSSGOITRenderContext()': the destructor:
    Python removes its C++ QSSGOITRenderContext by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGOITRenderContext is created at the first use, not by
    'QSSGOITRenderContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGOITRenderContext back gives a copy the ritual
    made for Python, in a new cute QSSGOITRenderContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGOITRenderContext'

  #  Qt's '~QSSGOITRenderContext()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGOITRenderContext behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGOITRenderContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGOITRenderContext, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  oitRenderTarget = Field()
  renderPassDescriptor = Field()
  copyTexture = Field()
  aBuffer = Field()
  auxBuffer = Field()
  counterBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @oitRenderTarget.GET
  def _getOitRenderTarget(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    QSSGOITRenderContext::oitRenderTarget'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      QSSGOITRenderContext::oitRenderTarget
    address = self.uglySide.call(
        'ritual_get_20QSSGOITRenderContext15oitRenderTarget',
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @renderPassDescriptor.GET
  def _getRenderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGOITRenderContext::renderPassDescriptor'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGOITRenderContext::renderPassDescriptor
    address = self.uglySide.call(
        'ritual_get_20QSSGOITRenderContext20renderPassDescriptor',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @copyTexture.GET
  def _getCopyTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSSGOITRenderContext::copyTexture'.
    """
    #  reads the data member QRhiTexture * QSSGOITRenderContext::copyTexture
    address = self.uglySide.call(
        'ritual_get_20QSSGOITRenderContext11copyTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @aBuffer.GET
  def _getABuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * QSSGOITRenderContext::aBuffer'.
    """
    #  reads the data member QRhiBuffer * QSSGOITRenderContext::aBuffer
    address = self.uglySide.call('ritual_get_20QSSGOITRenderContext7aBuffer')
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @auxBuffer.GET
  def _getAuxBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * QSSGOITRenderContext::auxBuffer'.
    """
    #  reads the data member QRhiBuffer * QSSGOITRenderContext::auxBuffer
    address = self.uglySide.call(
        'ritual_get_20QSSGOITRenderContext9auxBuffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @counterBuffer.GET
  def _getCounterBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSSGOITRenderContext::counterBuffer'.
    """
    #  reads the data member QRhiBuffer * QSSGOITRenderContext::counterBuffer
    address = self.uglySide.call(
        'ritual_get_20QSSGOITRenderContext13counterBuffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @oitRenderTarget.SET
  def _setOitRenderTarget(self, value: QRhiTextureRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    QSSGOITRenderContext::oitRenderTarget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException(
          'oitRenderTarget', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      QSSGOITRenderContext::oitRenderTarget
    self.uglySide.call(
        'ritual_set_20QSSGOITRenderContext15oitRenderTarget',
        self._addressOf(value),
    )

  @renderPassDescriptor.SET
  def _setRenderPassDescriptor(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGOITRenderContext::renderPassDescriptor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'renderPassDescriptor', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGOITRenderContext::renderPassDescriptor
    self.uglySide.call(
        'ritual_set_20QSSGOITRenderContext20renderPassDescriptor',
        self._addressOf(value),
    )

  @copyTexture.SET
  def _setCopyTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGOITRenderContext::copyTexture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('copyTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSSGOITRenderContext::copyTexture
    self.uglySide.call(
        'ritual_set_20QSSGOITRenderContext11copyTexture',
        self._addressOf(value),
    )

  @aBuffer.SET
  def _setABuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * QSSGOITRenderContext::aBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('aBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * QSSGOITRenderContext::aBuffer
    self.uglySide.call(
        'ritual_set_20QSSGOITRenderContext7aBuffer', self._addressOf(value),
    )

  @auxBuffer.SET
  def _setAuxBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * QSSGOITRenderContext::auxBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('auxBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * QSSGOITRenderContext::auxBuffer
    self.uglySide.call(
        'ritual_set_20QSSGOITRenderContext9auxBuffer',
        self._addressOf(value),
    )

  @counterBuffer.SET
  def _setCounterBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSSGOITRenderContext::counterBuffer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('counterBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSSGOITRenderContext::counterBuffer
    self.uglySide.call(
        'ritual_set_20QSSGOITRenderContext13counterBuffer',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGOITRenderContext:
    """
    Gives a new QSSGOITRenderContext made by Qt's copy constructor: a C++
    QSSGOITRenderContext of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGOITRenderContext(self)

  def __deepcopy__(self, memo: dict) -> QSSGOITRenderContext:
    """As '__copy__': C++ copies a QSSGOITRenderContext whole."""
    return QSSGOITRenderContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGOITRenderContext::QSSGOITRenderContext()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgoitrendercontext.html#QSSGOITRenderContext
    """
    #  QSSGOITRenderContext::QSSGOITRenderContext()
    self._noteCreation(QSSGOITRenderContext, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGOITRenderContextC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGOITRenderContext) -> None:
    """
    Notes what was given, for Qt's
    'QSSGOITRenderContext::QSSGOITRenderContext(const QSSGOITRenderContext
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgoitrendercontext.html#QSSGOITRenderContext

    Parameters
    ----------

    other : QSSGOITRenderContext
      Passed on as a value: Qt reads the C++ QSSGOITRenderContext, which
      stays Python's own.
    """
    #  QSSGOITRenderContext::QSSGOITRenderContext(const QSSGOITRenderContext
    #      &other)
    self._noteCreation(QSSGOITRenderContext, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGOITRenderContextC1ERKS_',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QSSGOITRenderContext::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgoitrendercontext.html#reset
    """
    #  void QSSGOITRenderContext::reset()
    self.uglySide.call('ritual_ZN20QSSGOITRenderContext5resetEv')
