"""
Qt3DRender::Render::AttachmentPack binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/attachmentpack_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::AttachmentPack to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AttachmentPack(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::AttachmentPack: a plain Python
  object standing in front of one C++ Qt3DRender::Render::AttachmentPack.

  C++ hands a Qt3DRender::Render::AttachmentPack around as a copy, so every
  C++ Qt3DRender::Render::AttachmentPack behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::AttachmentPack that has a ritual
  and that Python can call so far, 1 name in all: 'getDrawBufferIndex'. It
  can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const std::vector<Attachment>
    &Qt3DRender::Render::AttachmentPack::attachments() const': gives
    'std::vector<Qt3DRender::Render::Attachment>', which has no cute class
    yet.
  - Qt's 'const std::vector<QRenderTargetOutput::AttachmentPoint>
    &Qt3DRender::Render::AttachmentPack::getDrawBuffers() const': gives
    'std::vector<Qt3DRender::QRenderTargetOutput::AttachmentPoint>', which
    has no cute class yet.
  - Qt's 'Qt3DRender::Render::AttachmentPack::~AttachmentPack()': the
    destructor: Python removes its C++ Qt3DRender::Render::AttachmentPack by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::AttachmentPack is created at the first use,
    not by 'Qt3DRender::Render::AttachmentPack(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::AttachmentPack back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::AttachmentPack.
  - Each name of Qt's Qt3DRender::Render::AttachmentPack that has no cute
    function yet, 'attachments', 'getDrawBuffers', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::AttachmentPack'

  #  Qt's '~Qt3DRender::Render::AttachmentPack()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::AttachmentPack
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render14AttachmentPackD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt3DRender.QRenderTargetOutput.AttachmentPoint)
  def getDrawBufferIndex(
      self,
      attachmentPoint: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::AttachmentPack::getDrawBufferIndex(
    QRenderTargetOutput::AttachmentPoint attachmentPoint) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attachmentpack.html

    Parameters
    ----------

    attachmentPoint : Qt3DRender.QRenderTargetOutput.AttachmentPoint
      Passed on as its number.
    """
    #  int Qt3DRender::Render::AttachmentPack::getDrawBufferIndex(
    #      QRenderTargetOutput::AttachmentPoint attachmentPoint) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render14AttachmentPack18getDrawBufferIndexE'
        'NS_19QRenderTargetOutput15AttachmentPointE',
        attachmentPoint.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AttachmentPack:
    """
    Gives a new Qt3DRender::Render::AttachmentPack made by Qt's copy
    constructor: a C++ Qt3DRender::Render::AttachmentPack of its own, which
    Python owns, holding what this one holds.
    """
    return AttachmentPack(self)

  def __deepcopy__(self, memo: dict) -> AttachmentPack:
    """As '__copy__': C++ copies a Qt3DRender::Render::AttachmentPack whole."""
    return AttachmentPack(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::AttachmentPack::AttachmentPack()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attachmentpack.html
    """
    #  Qt3DRender::Render::AttachmentPack::AttachmentPack()
    self._noteCreation(AttachmentPack, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render14AttachmentPackC1Ev',
    ))

  @overload(
      WAIT['Qt3DRender.Render.RenderTarget'],
      WAIT['Qt3DRender.Render.AttachmentManager'],
  )
  @overload(WAIT['Qt3DRender.Render.RenderTarget'], NoneType)
  @overload(NoneType, WAIT['Qt3DRender.Render.AttachmentManager'])
  @overload(NoneType, NoneType)
  @overload(
      WAIT['Qt3DRender.Render.RenderTarget'],
      WAIT['Qt3DRender.Render.AttachmentManager'],
      QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint],
  )
  @overload(
      WAIT['Qt3DRender.Render.RenderTarget'], NoneType,
      QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint],
  )
  @overload(
      NoneType, WAIT['Qt3DRender.Render.AttachmentManager'],
      QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint],
  )
  @overload(
      NoneType, NoneType,
      QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint],
  )
  def __init__(
      self,
      target: Optional[Qt3DRender.Render.RenderTarget],
      attachmentManager: Optional[Qt3DRender.Render.AttachmentManager],
      drawBuffers: Optional[QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint]] = (
          None),
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::AttachmentPack::AttachmentPack(const RenderTarget
    *target, AttachmentManager *attachmentManager, const
    QList<QRenderTargetOutput::AttachmentPoint> &drawBuffers)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attachmentpack.html

    Parameters
    ----------

    target : Optional[Qt3DRender.Render.RenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    attachmentManager : Optional[Qt3DRender.Render.AttachmentManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    drawBuffers : Optional[QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint]()' is then
      passed on.
    """
    #  Qt3DRender::Render::AttachmentPack::AttachmentPack(const RenderTarget
    #      *target, AttachmentManager *attachmentManager, const
    #      QList<QRenderTargetOutput::AttachmentPoint> &drawBuffers)
    if drawBuffers is None:
      drawBuffers = QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint]()
    self._noteCreation(AttachmentPack, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render14AttachmentPackC1EPKNS0_12RenderTarge'
        'tEPNS0_17AttachmentManagerERK5QListINS_19QRenderTargetOutput15Atta'
        'chmentPointEE',
        self._addressOf(target), self._addressOf(attachmentManager),
        self._valueOf(drawBuffers),
    ))

  @overload(THIS)
  def __init__(self, other: AttachmentPack) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::AttachmentPack::AttachmentPack(const
    Qt3DRender::Render::AttachmentPack &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attachmentpack.html

    Parameters
    ----------

    other : AttachmentPack
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::AttachmentPack, which stays Python's own.
    """
    #  Qt3DRender::Render::AttachmentPack::AttachmentPack(const
    #      Qt3DRender::Render::AttachmentPack &other)
    self._noteCreation(AttachmentPack, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render14AttachmentPackC1ERKS1_',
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

  @staticmethod
  def attachments(*__, **_) -> Never:
    """
    Qt's 'const std::vector<Attachment>
    &Qt3DRender::Render::AttachmentPack::attachments() const': gives
    'std::vector<Qt3DRender::Render::Attachment>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.AttachmentPack.attachments' has no cute "
        "function yet. Qt's 'const std::vector<Attachment> "
        "&Qt3DRender::Render::AttachmentPack::attachments() const': gives "
        "'std::vector<Qt3DRender::Render::Attachment>', which has no cute "
        "class yet.")

  @staticmethod
  def getDrawBuffers(*__, **_) -> Never:
    """
    Qt's 'const std::vector<QRenderTargetOutput::AttachmentPoint>
    &Qt3DRender::Render::AttachmentPack::getDrawBuffers() const': gives
    'std::vector<Qt3DRender::QRenderTargetOutput::AttachmentPoint>', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.AttachmentPack.getDrawBuffers' has no cute "
        "function yet. Qt's 'const "
        "std::vector<QRenderTargetOutput::AttachmentPoint> "
        "&Qt3DRender::Render::AttachmentPack::getDrawBuffers() const': "
        "gives "
        "'std::vector<Qt3DRender::QRenderTargetOutput::AttachmentPoint>', "
        "which has no cute class yet.")
