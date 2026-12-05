"""
Qt3DRender::MeshDownloadRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qmesh_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::MeshDownloadRequest to be private: it declares the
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MeshDownloadRequest(Qt3DCore.QDownloadRequest):
  """
  The cute side of Qt's Qt3DRender::MeshDownloadRequest: a plain Python
  object standing in front of one C++ Qt3DRender::MeshDownloadRequest.

  It is built on the cute 'Qt3DCore::QDownloadRequest', as Qt's
  Qt3DRender::MeshDownloadRequest is built on Qt's
  Qt3DCore::QDownloadRequest, and has everything that class has.

  C++ hands a Qt3DRender::MeshDownloadRequest around as a copy, so every C++
  Qt3DRender::MeshDownloadRequest behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::MeshDownloadRequest that has a ritual
  and that Python can call so far, 1 name in all: 'onCompleted'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::MeshDownloadRequest that Python can read are attributes, 2 in
  all: 'm_mesh', 'm_nodeManagers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::MeshDownloadRequest::~MeshDownloadRequest()': the
    destructor: Python removes its C++ Qt3DRender::MeshDownloadRequest by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::MeshDownloadRequest is created at the first use, not
    by 'Qt3DRender::MeshDownloadRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::MeshDownloadRequest back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::MeshDownloadRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::MeshDownloadRequest'

  #  Qt's '~Qt3DRender::MeshDownloadRequest()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::MeshDownloadRequest behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender19MeshDownloadRequestD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::MeshDownloadRequest, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_mesh = Field()
  m_nodeManagers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mesh.GET
  def _getM_mesh(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::MeshDownloadRequest::m_mesh' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::MeshDownloadRequest. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::MeshDownloadRequest::m_mesh
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender19MeshDownloadRequest6m_mesh',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_nodeManagers.GET
  def _getM_nodeManagers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::MeshDownloadRequest::m_nodeManagers'.
    """
    #  reads the data member Render::NodeManagers *
    #      Qt3DRender::MeshDownloadRequest::m_nodeManagers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender19MeshDownloadRequest14m_nodeManagers',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mesh.SET
  def _setM_mesh(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::MeshDownloadRequest::m_mesh'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_mesh', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::MeshDownloadRequest::m_mesh
    self.uglySide.call(
        'ritual_set_10Qt3DRender19MeshDownloadRequest6m_mesh',
        self._valueOf(value),
    )

  @m_nodeManagers.SET
  def _setM_nodeManagers(
      self,
      value: Qt3DRender.Render.NodeManagers,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::MeshDownloadRequest::m_nodeManagers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_nodeManagers', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member Render::NodeManagers *
    #      Qt3DRender::MeshDownloadRequest::m_nodeManagers
    self.uglySide.call(
        'ritual_set_10Qt3DRender19MeshDownloadRequest14m_nodeManagers',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MeshDownloadRequest:
    """
    Gives a new Qt3DRender::MeshDownloadRequest made by Qt's copy
    constructor: a C++ Qt3DRender::MeshDownloadRequest of its own, which
    Python owns, holding what this one holds.
    """
    return MeshDownloadRequest(self)

  def __deepcopy__(self, memo: dict) -> MeshDownloadRequest:
    """As '__copy__': C++ copies a Qt3DRender::MeshDownloadRequest whole."""
    return MeshDownloadRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DCore.QNodeId'], QUrl, WAIT['Qt3DRender.Render.NodeManagers'],
  )
  @overload(WAIT['Qt3DCore.QNodeId'], QUrl, NoneType)
  def __init__(
      self,
      mesh: Qt3DCore.QNodeId,
      source: QUrl,
      managers: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::MeshDownloadRequest::MeshDownloadRequest(Qt3DCore::QNodeId
    mesh, QUrl source, Render::NodeManagers *managers)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-meshdownloadrequest.html

    Parameters
    ----------

    mesh : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    managers : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::MeshDownloadRequest::MeshDownloadRequest(Qt3DCore::QNodeId
    #      mesh, QUrl source, Render::NodeManagers *managers)
    self._noteCreation(MeshDownloadRequest, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender19MeshDownloadRequestC1EN8Qt3DCore7QNodeIdE4Q'
        'UrlPNS_6Render12NodeManagersE',
        self._valueOf(mesh), self._valueOf(source),
        self._addressOf(managers),
    ))

  @overload(THIS)
  def __init__(self, other: MeshDownloadRequest) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::MeshDownloadRequest::MeshDownloadRequest(const
    Qt3DRender::MeshDownloadRequest &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-meshdownloadrequest.html

    Parameters
    ----------

    other : MeshDownloadRequest
      Passed on as a value: Qt reads the C++ Qt3DRender::MeshDownloadRequest,
      which stays Python's own.
    """
    #  Qt3DRender::MeshDownloadRequest::MeshDownloadRequest(const
    #      Qt3DRender::MeshDownloadRequest &other)
    self._noteCreation(MeshDownloadRequest, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19MeshDownloadRequestC1ERKS0_',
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
    Calls Qt's 'void Qt3DRender::MeshDownloadRequest::onCompleted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-meshdownloadrequest.html#onCompleted
    """
    #  void Qt3DRender::MeshDownloadRequest::onCompleted()
    ritual = 'ritual_ZN10Qt3DRender19MeshDownloadRequest11onCompletedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender19MeshDownloadRequest11onCompletedEv')
    self.uglySide.call(ritual)
