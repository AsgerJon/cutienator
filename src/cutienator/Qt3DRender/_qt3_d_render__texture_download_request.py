"""
Qt3DRender::TextureDownloadRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtexture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::TextureDownloadRequest to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TextureDownloadRequest(Qt3DCore.QDownloadRequest):
  """
  The cute side of Qt's Qt3DRender::TextureDownloadRequest: a plain Python
  object standing in front of one C++ Qt3DRender::TextureDownloadRequest.

  It is built on the cute 'Qt3DCore::QDownloadRequest', as Qt's
  Qt3DRender::TextureDownloadRequest is built on Qt's
  Qt3DCore::QDownloadRequest, and has everything that class has.

  C++ hands a Qt3DRender::TextureDownloadRequest around as a copy, so every
  C++ Qt3DRender::TextureDownloadRequest behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::TextureDownloadRequest that has a ritual
  and that Python can call so far, 1 name in all: 'onCompleted'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::TextureDownloadRequest that Python can read are attributes, 3
  in all: 'm_functor', 'm_engine', 'm_texNodeId'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::TextureDownloadRequest::TextureDownloadRequest(const
    QTextureFromSourceGeneratorPtr &functor, const QUrl &url,
    Qt3DCore::QAspectEngine *engine, Qt3DCore::QNodeId texNodeId)': names
    'Qt3DRender::QTextureFromSourceGeneratorPtr', which has no cute class
    yet.
  - Qt's 'Qt3DRender::TextureDownloadRequest::~TextureDownloadRequest()': the
    destructor: Python removes its C++ Qt3DRender::TextureDownloadRequest by
    it, and has no other use for it.
  - Qt's 'writes the data member QTextureFromSourceGeneratorPtr
    Qt3DRender::TextureDownloadRequest::m_functor': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::TextureDownloadRequest is created at the first use,
    not by 'Qt3DRender::TextureDownloadRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::TextureDownloadRequest back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::TextureDownloadRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::TextureDownloadRequest'

  #  Qt's '~Qt3DRender::TextureDownloadRequest()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::TextureDownloadRequest
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender22TextureDownloadRequestD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::TextureDownloadRequest, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_functor = Field()
  m_engine = Field()
  m_texNodeId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_functor.GET
  def _getM_functor(
      self,
  ) -> Optional[Qt3DRender.QTextureFromSourceGenerator]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureFromSourceGeneratorPtr
    Qt3DRender::TextureDownloadRequest::m_functor'.
    """
    #  reads the data member QTextureFromSourceGeneratorPtr
    #      Qt3DRender::TextureDownloadRequest::m_functor
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender22TextureDownloadRequest9m_functor',
    )
    return Qt3DRender.QTextureFromSourceGenerator._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_TextureDownloadRequest__qsp_Qt3DRender_QTextureFro'
            'mSourceGenerator'))

  @m_engine.GET
  def _getM_engine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::TextureDownloadRequest::m_engine'.
    """
    #  reads the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::TextureDownloadRequest::m_engine
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender22TextureDownloadRequest8m_engine',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_texNodeId.GET
  def _getM_texNodeId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::TextureDownloadRequest::m_texNodeId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::TextureDownloadRequest. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::TextureDownloadRequest::m_texNodeId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender22TextureDownloadRequest11m_texNodeId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.SET
  def _setM_engine(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::TextureDownloadRequest::m_engine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_engine', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::TextureDownloadRequest::m_engine
    self.uglySide.call(
        'ritual_set_10Qt3DRender22TextureDownloadRequest8m_engine',
        self._addressOf(value),
    )

  @m_texNodeId.SET
  def _setM_texNodeId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::TextureDownloadRequest::m_texNodeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_texNodeId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::TextureDownloadRequest::m_texNodeId
    self.uglySide.call(
        'ritual_set_10Qt3DRender22TextureDownloadRequest11m_texNodeId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TextureDownloadRequest:
    """
    Gives a new Qt3DRender::TextureDownloadRequest made by Qt's copy
    constructor: a C++ Qt3DRender::TextureDownloadRequest of its own, which
    Python owns, holding what this one holds.
    """
    return TextureDownloadRequest(self)

  def __deepcopy__(self, memo: dict) -> TextureDownloadRequest:
    """As '__copy__': C++ copies a Qt3DRender::TextureDownloadRequest whole."""
    return TextureDownloadRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: TextureDownloadRequest) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::TextureDownloadRequest::TextureDownloadRequest(const
    Qt3DRender::TextureDownloadRequest &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-texturedownloadrequest.html

    Parameters
    ----------

    other : TextureDownloadRequest
      Passed on as a value: Qt reads the C++
      Qt3DRender::TextureDownloadRequest, which stays Python's own.
    """
    #  Qt3DRender::TextureDownloadRequest::TextureDownloadRequest(const
    #      Qt3DRender::TextureDownloadRequest &other)
    self._noteCreation(TextureDownloadRequest, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender22TextureDownloadRequestC1ERKS0_',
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

  def onCompleted(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::TextureDownloadRequest::onCompleted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-texturedownloadrequest.html#onCompleted
    """
    #  void Qt3DRender::TextureDownloadRequest::onCompleted()
    ritual = 'ritual_ZN10Qt3DRender22TextureDownloadRequest11onCompletedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender22TextureDownloadRequest11onCompletedEv')
    self.uglySide.call(ritual)
