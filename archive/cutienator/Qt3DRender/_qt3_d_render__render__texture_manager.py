"""
Qt3DRender::Render::TextureManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/managers_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::TextureManager to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore


class TextureManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::TextureManager: a plain Python
  object standing in front of one C++ Qt3DRender::Render::TextureManager.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::TextureManager that has a ritual
  and that Python can call so far, 3 names in all: 'addTextureIdToCleanup',
  'removeTextureIdToCleanup', 'takeTexturesIdsToCleanup'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::TextureManager that Python can read are attributes, 1
  in all: 'm_textureIdsToCleanup'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::TextureManager is created at the first use,
    not by 'Qt3DRender::Render::TextureManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::TextureManager.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::TextureManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::TextureManager, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_textureIdsToCleanup = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureIdsToCleanup.GET
  def _getM_textureIdsToCleanup(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::TextureManager::m_textureIdsToCleanup' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::TextureManager. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::TextureManager::m_textureIdsToCleanup
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render14TextureManager21m_textureIdsToClea'
        'nup',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureIdsToCleanup.SET
  def _setM_textureIdsToCleanup(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::TextureManager::m_textureIdsToCleanup'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_textureIdsToCleanup', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::TextureManager::m_textureIdsToCleanup
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14TextureManager21m_textureIdsToClea'
        'nup',
        self._valueOf(value),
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
    'Qt3DRender::Render::TextureManager::TextureManager()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-texturemanager.html
    """
    #  Qt3DRender::Render::TextureManager::TextureManager()
    self._noteCreation(TextureManager, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render14TextureManagerC1Ev',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def addTextureIdToCleanup(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::TextureManager::addTextureIdToCleanup(Qt3DCore::
    QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-texturemanager.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::TextureManager::addTextureIdToCleanup(
    #      Qt3DCore::QNodeId id)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render14TextureManager21addTextureIdToCleanu'
        'pEN8Qt3DCore7QNodeIdE',
        self._valueOf(id),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeTextureIdToCleanup(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::TextureManager::removeTextureIdToCleanup(Qt3DCore::
    QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-texturemanager.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::TextureManager::removeTextureIdToCleanup(
    #      Qt3DCore::QNodeId id)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render14TextureManager24removeTextureIdToCle'
        'anupEN8Qt3DCore7QNodeIdE',
        self._valueOf(id),
    )

  def takeTexturesIdsToCleanup(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::TextureManager::takeTexturesIdsToCleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-texturemanager.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::TextureManager::takeTexturesIdsToCleanup()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render14TextureManager24takeTexturesIdsToCle'
        'anupEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)
