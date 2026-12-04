"""
Qt3DRender::Render::UpdateShaderDataTransformJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/updateshaderdatatransformjob_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::UpdateShaderDataTransformJob to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class UpdateShaderDataTransformJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DRender::Render::UpdateShaderDataTransformJob: a
  plain Python object standing in front of one C++
  Qt3DRender::Render::UpdateShaderDataTransformJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DRender::Render::UpdateShaderDataTransformJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::UpdateShaderDataTransformJob
  that has a ritual and that Python can call so far, 3 names in all:
  'setManagers', 'managers', 'run'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's
  Qt3DRender::Render::UpdateShaderDataTransformJob that Python can read are
  attributes, 1 in all: 'm_manager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::UpdateShaderDataTransformJob::
    ~UpdateShaderDataTransformJob()': the destructor: Python never removes a
    C++ Qt3DRender::Render::UpdateShaderDataTransformJob.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::UpdateShaderDataTransformJob is created at
    the first use, not by
    'Qt3DRender::Render::UpdateShaderDataTransformJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::Render::UpdateShaderDataTransformJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::UpdateShaderDataTransformJob'

  #  A C++ Qt3DRender::Render::UpdateShaderDataTransformJob Python makes is
  #  of a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_UpdateShaderDataTransformJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::UpdateShaderDataTransformJob, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::UpdateShaderDataTransformJob::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::UpdateShaderDataTransformJob::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render28UpdateShaderDataTransformJob9m_man'
        'ager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  def managers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Calls Qt's 'NodeManagers
    *Qt3DRender::Render::UpdateShaderDataTransformJob::managers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-updateshaderdatatransformjob.html

    Returns
    -------

    Optional[Qt3DRender.Render.NodeManagers]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  NodeManagers
    #      *Qt3DRender::Render::UpdateShaderDataTransformJob::managers()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render28UpdateShaderDataTransformJob8manage'
        'rsEv',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::UpdateShaderDataTransformJob::m_manager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::UpdateShaderDataTransformJob::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render28UpdateShaderDataTransformJob9m_man'
        'ager',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setManagers(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::UpdateShaderDataTransformJob::setManagers(
    NodeManagers *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-updateshaderdatatransformjob.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::UpdateShaderDataTransformJob::setManagers(
    #      NodeManagers *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render28UpdateShaderDataTransformJob11setMan'
        'agersEPNS0_12NodeManagersE',
        self._addressOf(manager),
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
    'Qt3DRender::Render::UpdateShaderDataTransformJob::
    UpdateShaderDataTransformJob()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-updateshaderdatatransformjob.html
    """
    #  Qt3DRender::Render::UpdateShaderDataTransformJob::
    #      UpdateShaderDataTransformJob()
    self._noteCreation(
        UpdateShaderDataTransformJob, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render28UpdateShaderDataTransformJobC1E'
            'v'))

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

  def run(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::UpdateShaderDataTransformJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-updateshaderdatatransformjob.html
    """
    #  void Qt3DRender::Render::UpdateShaderDataTransformJob::run()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render28UpdateShaderDataTransformJob3runEv',
    )
