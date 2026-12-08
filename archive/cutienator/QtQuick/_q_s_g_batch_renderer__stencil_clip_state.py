"""
QSGBatchRenderer::StencilClipState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::StencilClipState to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiCommandBuffer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class StencilClipState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::StencilClipState: a plain Python
  object standing in front of one C++ QSGBatchRenderer::StencilClipState.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::StencilClipState that has a ritual
  and that Python can call so far, 1 name in all: 'reset'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSGBatchRenderer::StencilClipState that Python can read are attributes, 5
  in all: 'updateStencilBuffer', 'srb', 'vbuf', 'ibuf', 'ubuf'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::StencilClipState is created at the first use,
    not by 'QSGBatchRenderer::StencilClipState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGBatchRenderer::StencilClipState.
  """

  #  The classes Qt writes inside QSGBatchRenderer::StencilClipState, each a
  #  class in here as in C++.

  class StencilDrawCall(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSGBatchRenderer::StencilClipState::StencilDrawCall: a plain Python
    object standing in front of one C++
    QSGBatchRenderer::StencilClipState::StencilDrawCall.

    C++ hands a QSGBatchRenderer::StencilClipState::StencilDrawCall around as
    a copy, so every C++ QSGBatchRenderer::StencilClipState::StencilDrawCall
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGBatchRenderer::StencilClipState::StencilDrawCall
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSGBatchRenderer::StencilClipState::StencilDrawCall that
    Python can read are attributes, 7 in all: 'stencilRef', 'vertexCount',
    'indexCount', 'indexFormat', 'vbufOffset', 'ibufOffset', 'ubufOffset';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSGBatchRenderer::StencilClipState::StencilDrawCall::~StencilDrawCall(
      )': the destructor: Python removes its C++
      QSGBatchRenderer::StencilClipState::StencilDrawCall by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::StencilClipState::StencilDrawCall is created
      at the first use, not by
      'QSGBatchRenderer::StencilClipState::StencilDrawCall(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::StencilClipState::StencilDrawCall
      back gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::StencilClipState::StencilDrawCall.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::StencilClipState::StencilDrawCall'

    #  Qt's '~QSGBatchRenderer::StencilClipState::StencilDrawCall()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QSGBatchRenderer::StencilClipState::StencilDrawCall behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer16StencilClipState15StencilDrawCallD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSGBatchRenderer::StencilClipState::StencilDrawCall, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    stencilRef = Field()
    vertexCount = Field()
    indexCount = Field()
    indexFormat = Field()
    vbufOffset = Field()
    ibufOffset = Field()
    ubufOffset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stencilRef.GET
    def _getStencilRef(self) -> int:
      """
      Reads Qt's data member 'int
      QSGBatchRenderer::StencilClipState::StencilDrawCall::stencilRef'.
      """
      #  reads the data member int
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::stencilRef
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10stencilRef',
      )

    @vertexCount.GET
    def _getVertexCount(self) -> int:
      """
      Reads Qt's data member 'int
      QSGBatchRenderer::StencilClipState::StencilDrawCall::vertexCount'.
      """
      #  reads the data member int
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::vertexCount
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '11vertexCount',
      )

    @indexCount.GET
    def _getIndexCount(self) -> int:
      """
      Reads Qt's data member 'int
      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexCount'.
      """
      #  reads the data member int
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexCount
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10indexCount',
      )

    @indexFormat.GET
    def _getIndexFormat(self) -> QRhiCommandBuffer.IndexFormat:
      """
      Reads Qt's data member 'QRhiCommandBuffer::IndexFormat
      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexFormat'.
      """
      #  reads the data member QRhiCommandBuffer::IndexFormat
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexFormat
      return QRhiCommandBuffer.IndexFormat(self.uglySide.call(
          'ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '11indexFormat',
      ))

    @vbufOffset.GET
    def _getVbufOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSGBatchRenderer::StencilClipState::StencilDrawCall::vbufOffset'.
      """
      #  reads the data member quint32
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::vbufOffset
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10vbufOffset',
      )

    @ibufOffset.GET
    def _getIbufOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSGBatchRenderer::StencilClipState::StencilDrawCall::ibufOffset'.
      """
      #  reads the data member quint32
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::ibufOffset
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10ibufOffset',
      )

    @ubufOffset.GET
    def _getUbufOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSGBatchRenderer::StencilClipState::StencilDrawCall::ubufOffset'.
      """
      #  reads the data member quint32
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::ubufOffset
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10ubufOffset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stencilRef.SET
    def _setStencilRef(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGBatchRenderer::StencilClipState::StencilDrawCall::stencilRef'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stencilRef', value, int)
      #  writes the data member int
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::stencilRef
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10stencilRef',
          value,
      )

    @vertexCount.SET
    def _setVertexCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGBatchRenderer::StencilClipState::StencilDrawCall::vertexCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vertexCount', value, int)
      #  writes the data member int
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::vertexCount
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '11vertexCount',
          value,
      )

    @indexCount.SET
    def _setIndexCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('indexCount', value, int)
      #  writes the data member int
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexCount
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10indexCount',
          value,
      )

    @indexFormat.SET
    def _setIndexFormat(self, value: QRhiCommandBuffer.IndexFormat) -> None:
      """
      Writes Qt's data member 'QRhiCommandBuffer::IndexFormat
      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexFormat'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiCommandBuffer.IndexFormat):
        raise TypeException(
            'indexFormat', value, QRhiCommandBuffer.IndexFormat)
      #  writes the data member QRhiCommandBuffer::IndexFormat
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexFormat
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '11indexFormat',
          value.value,
      )

    @vbufOffset.SET
    def _setVbufOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSGBatchRenderer::StencilClipState::StencilDrawCall::vbufOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vbufOffset', value, int)
      #  writes the data member quint32
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::vbufOffset
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10vbufOffset',
          value,
      )

    @ibufOffset.SET
    def _setIbufOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSGBatchRenderer::StencilClipState::StencilDrawCall::ibufOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ibufOffset', value, int)
      #  writes the data member quint32
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::ibufOffset
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10ibufOffset',
          value,
      )

    @ubufOffset.SET
    def _setUbufOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSGBatchRenderer::StencilClipState::StencilDrawCall::ubufOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ubufOffset', value, int)
      #  writes the data member quint32
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall::ubufOffset
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall'
          '10ubufOffset',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StencilDrawCall:
      """
      Gives a new QSGBatchRenderer::StencilClipState::StencilDrawCall made by
      Qt's copy constructor: a C++
      QSGBatchRenderer::StencilClipState::StencilDrawCall of its own, which
      Python owns, holding what this one holds.
      """
      return StencilClipState.StencilDrawCall(self)

    def __deepcopy__(self, memo: dict) -> StencilDrawCall:
      """As '__copy__': C++ copies a QSGBatchRenderer::StencilClipState::StencilDrawCall whole."""
      return StencilClipState.StencilDrawCall(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::StencilClipState::StencilDrawCall::StencilDrawCall(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-stencilclipstate-stencildrawcall.html
      """
      #  QSGBatchRenderer::StencilClipState::StencilDrawCall::
      #      StencilDrawCall()
      self._noteCreation(
          StencilClipState.StencilDrawCall, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer16StencilClipState15StencilDrawCa'
              'llC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: StencilClipState.StencilDrawCall) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::StencilClipState::StencilDrawCall::StencilDrawCall(
      const QSGBatchRenderer::StencilClipState::StencilDrawCall &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-stencilclipstate-stencildrawcall.html

      Parameters
      ----------

      other : StencilClipState.StencilDrawCall
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::StencilClipState::StencilDrawCall, which stays
        Python's own.
      """
      #  QSGBatchRenderer::StencilClipState::StencilDrawCall::
      #      StencilDrawCall(const
      #      QSGBatchRenderer::StencilClipState::StencilDrawCall &other)
      self._noteCreation(
          StencilClipState.StencilDrawCall, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer16StencilClipState15StencilDrawCa'
              'llC1ERKS1_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::StencilClipState'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::StencilClipState, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  updateStencilBuffer = Field()
  srb = Field()
  vbuf = Field()
  ibuf = Field()
  ubuf = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @updateStencilBuffer.GET
  def _getUpdateStencilBuffer(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::StencilClipState::updateStencilBuffer'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::StencilClipState::updateStencilBuffer
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer16StencilClipState19updateStencilBuff'
        'er',
    )

  @srb.GET
  def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSGBatchRenderer::StencilClipState::srb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSGBatchRenderer::StencilClipState::srb
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer16StencilClipState3srb',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @vbuf.GET
  def _getVbuf(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSGBatchRenderer::StencilClipState::vbuf'.
    """
    #  reads the data member QRhiBuffer *
    #      QSGBatchRenderer::StencilClipState::vbuf
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer16StencilClipState4vbuf',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @ibuf.GET
  def _getIbuf(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSGBatchRenderer::StencilClipState::ibuf'.
    """
    #  reads the data member QRhiBuffer *
    #      QSGBatchRenderer::StencilClipState::ibuf
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer16StencilClipState4ibuf',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @ubuf.GET
  def _getUbuf(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSGBatchRenderer::StencilClipState::ubuf'.
    """
    #  reads the data member QRhiBuffer *
    #      QSGBatchRenderer::StencilClipState::ubuf
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer16StencilClipState4ubuf',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @updateStencilBuffer.SET
  def _setUpdateStencilBuffer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::StencilClipState::updateStencilBuffer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updateStencilBuffer', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::StencilClipState::updateStencilBuffer
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer16StencilClipState19updateStencilBuff'
        'er',
        value,
    )

  @srb.SET
  def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSGBatchRenderer::StencilClipState::srb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException('srb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSGBatchRenderer::StencilClipState::srb
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer16StencilClipState3srb',
        self._addressOf(value),
    )

  @vbuf.SET
  def _setVbuf(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSGBatchRenderer::StencilClipState::vbuf'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('vbuf', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSGBatchRenderer::StencilClipState::vbuf
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer16StencilClipState4vbuf',
        self._addressOf(value),
    )

  @ibuf.SET
  def _setIbuf(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSGBatchRenderer::StencilClipState::ibuf'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('ibuf', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSGBatchRenderer::StencilClipState::ibuf
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer16StencilClipState4ibuf',
        self._addressOf(value),
    )

  @ubuf.SET
  def _setUbuf(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSGBatchRenderer::StencilClipState::ubuf'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('ubuf', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSGBatchRenderer::StencilClipState::ubuf
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer16StencilClipState4ubuf',
        self._addressOf(value),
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
    'QSGBatchRenderer::StencilClipState::StencilClipState()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-stencilclipstate.html
    """
    #  QSGBatchRenderer::StencilClipState::StencilClipState()
    self._noteCreation(StencilClipState, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer16StencilClipStateC1Ev',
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
    Calls Qt's 'void QSGBatchRenderer::StencilClipState::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-stencilclipstate.html#reset
    """
    #  void QSGBatchRenderer::StencilClipState::reset()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer16StencilClipState5resetEv',
    )
