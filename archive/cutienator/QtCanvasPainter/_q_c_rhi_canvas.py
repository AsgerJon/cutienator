"""
QCRhiCanvas binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCRhiCanvas to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QCanvasOffscreenCanvas

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCRhiCanvas(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCRhiCanvas: a plain Python object standing in front
  of one C++ QCRhiCanvas.

  C++ hands a QCRhiCanvas around as a copy, so every C++ QCRhiCanvas behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCRhiCanvas that has a ritual and that Python can
  call so far, 2 names in all: 'isNull', 'destroy'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QCRhiCanvas
  that Python can read are attributes, 6 in all: 'tex', 'msaaColorBuffer',
  'ds', 'rt', 'rp', 'flags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCRhiCanvas::~QCRhiCanvas()': the destructor: Python removes its
    C++ QCRhiCanvas by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCRhiCanvas is created at the first use, not by
    'QCRhiCanvas(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCRhiCanvas back gives a copy the ritual made for
    Python, in a new cute QCRhiCanvas.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCRhiCanvas'

  #  Qt's '~QCRhiCanvas()'. Naming it makes this a value class: Python owns
  #  every C++ QCRhiCanvas behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QCRhiCanvasD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCRhiCanvas, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  tex = Field()
  msaaColorBuffer = Field()
  ds = Field()
  rt = Field()
  rp = Field()
  flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tex.GET
  def _getTex(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QCRhiCanvas::tex'.
    """
    #  reads the data member QRhiTexture * QCRhiCanvas::tex
    address = self.uglySide.call('ritual_get_11QCRhiCanvas3tex')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @msaaColorBuffer.GET
  def _getMsaaColorBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer * QCRhiCanvas::msaaColorBuffer'.
    """
    #  reads the data member QRhiRenderBuffer * QCRhiCanvas::msaaColorBuffer
    address = self.uglySide.call('ritual_get_11QCRhiCanvas15msaaColorBuffer')
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @ds.GET
  def _getDs(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer * QCRhiCanvas::ds'.
    """
    #  reads the data member QRhiRenderBuffer * QCRhiCanvas::ds
    address = self.uglySide.call('ritual_get_11QCRhiCanvas2ds')
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @rt.GET
  def _getRt(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget * QCRhiCanvas::rt'.
    """
    #  reads the data member QRhiTextureRenderTarget * QCRhiCanvas::rt
    address = self.uglySide.call('ritual_get_11QCRhiCanvas2rt')
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @rp.GET
  def _getRp(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor * QCRhiCanvas::rp'.
    """
    #  reads the data member QRhiRenderPassDescriptor * QCRhiCanvas::rp
    address = self.uglySide.call('ritual_get_11QCRhiCanvas2rp')
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @flags.GET
  def _getFlags(self) -> QCanvasOffscreenCanvas.Flags:
    """
    Reads Qt's data member 'QCanvasOffscreenCanvas::Flags
    QCRhiCanvas::flags'.
    """
    #  reads the data member QCanvasOffscreenCanvas::Flags QCRhiCanvas::flags
    return QCanvasOffscreenCanvas.Flags(self.uglySide.call(
        'ritual_get_11QCRhiCanvas5flags',
    ))

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QCRhiCanvas::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcrhicanvas.html#isNull
    """
    #  bool QCRhiCanvas::isNull() const
    return self.uglySide.call('ritual_ZNK11QCRhiCanvas6isNullEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tex.SET
  def _setTex(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QCRhiCanvas::tex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('tex', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QCRhiCanvas::tex
    self.uglySide.call(
        'ritual_set_11QCRhiCanvas3tex', self._addressOf(value),
    )

  @msaaColorBuffer.SET
  def _setMsaaColorBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QCRhiCanvas::msaaColorBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'msaaColorBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer * QCRhiCanvas::msaaColorBuffer
    self.uglySide.call(
        'ritual_set_11QCRhiCanvas15msaaColorBuffer', self._addressOf(value),
    )

  @ds.SET
  def _setDs(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer * QCRhiCanvas::ds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException('ds', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer * QCRhiCanvas::ds
    self.uglySide.call('ritual_set_11QCRhiCanvas2ds', self._addressOf(value))

  @rt.SET
  def _setRt(self, value: QRhiTextureRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget * QCRhiCanvas::rt'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException('rt', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget * QCRhiCanvas::rt
    self.uglySide.call('ritual_set_11QCRhiCanvas2rt', self._addressOf(value))

  @rp.SET
  def _setRp(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor * QCRhiCanvas::rp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException('rp', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor * QCRhiCanvas::rp
    self.uglySide.call('ritual_set_11QCRhiCanvas2rp', self._addressOf(value))

  @flags.SET
  def _setFlags(self, value: QCanvasOffscreenCanvas.Flags) -> None:
    """
    Writes Qt's data member 'QCanvasOffscreenCanvas::Flags
    QCRhiCanvas::flags'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, QCanvasOffscreenCanvas.Flags):
      raise TypeException('flags', value, QCanvasOffscreenCanvas.Flags)
    #  writes the data member QCanvasOffscreenCanvas::Flags
    #      QCRhiCanvas::flags
    self.uglySide.call('ritual_set_11QCRhiCanvas5flags', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCRhiCanvas:
    """
    Gives a new QCRhiCanvas made by Qt's copy constructor: a C++ QCRhiCanvas
    of its own, which Python owns, holding what this one holds.
    """
    return QCRhiCanvas(self)

  def __deepcopy__(self, memo: dict) -> QCRhiCanvas:
    """As '__copy__': C++ copies a QCRhiCanvas whole."""
    return QCRhiCanvas(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCRhiCanvas::QCRhiCanvas()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcrhicanvas.html#QCRhiCanvas
    """
    #  QCRhiCanvas::QCRhiCanvas()
    self._noteCreation(QCRhiCanvas, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN11QCRhiCanvasC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCRhiCanvas) -> None:
    """
    Notes what was given, for Qt's 'QCRhiCanvas::QCRhiCanvas(const
    QCRhiCanvas &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcrhicanvas.html#QCRhiCanvas

    Parameters
    ----------

    other : QCRhiCanvas
      Passed on as a value: Qt reads the C++ QCRhiCanvas, which stays
      Python's own.
    """
    #  QCRhiCanvas::QCRhiCanvas(const QCRhiCanvas &other)
    self._noteCreation(QCRhiCanvas, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN11QCRhiCanvasC1ERKS_',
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QCRhiCanvas::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qcrhicanvas.html#destroy
    """
    #  void QCRhiCanvas::destroy()
    self.uglySide.call('ritual_ZN11QCRhiCanvas7destroyEv')


#  Qt's 'QList<QCRhiCanvas>': the list of QCRhiCanvas, which
#  'QList[QCRhiCanvas]' gives. It is made here, so that there is one as soon
#  as there can be a QCRhiCanvas.
QList.createSpecialization(
    QCRhiCanvas, 'value',
    make='ritual_list_make_QCRhiCanvas',
    add='ritual_list_add_QCRhiCanvas',
    size='ritual_list_size_QCRhiCanvas',
    at='ritual_list_at_QCRhiCanvas',
    drop='ritual_list_drop_QCRhiCanvas',
)
