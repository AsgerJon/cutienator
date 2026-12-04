"""
Qt3DRender::Render::FilterCompatibleTechniqueJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/filtercompatibletechniquejob_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::FilterCompatibleTechniqueJob to be private:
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


class FilterCompatibleTechniqueJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DRender::Render::FilterCompatibleTechniqueJob: a
  plain Python object standing in front of one C++
  Qt3DRender::Render::FilterCompatibleTechniqueJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DRender::Render::FilterCompatibleTechniqueJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::FilterCompatibleTechniqueJob
  that has a ritual and that Python can call so far, 5 names in all:
  'setManager', 'manager', 'setRenderer', 'renderer', 'run'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::FilterCompatibleTechniqueJob that Python can read are
  attributes, 2 in all: 'm_manager', 'm_renderer'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::FilterCompatibleTechniqueJob is created at
    the first use, not by
    'Qt3DRender::Render::FilterCompatibleTechniqueJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::Render::FilterCompatibleTechniqueJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::FilterCompatibleTechniqueJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::FilterCompatibleTechniqueJob, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_manager = Field()
  m_renderer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.TechniqueManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TechniqueManager *
    Qt3DRender::Render::FilterCompatibleTechniqueJob::m_manager'.
    """
    #  reads the data member TechniqueManager *
    #      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render28FilterCompatibleTechniqueJob9m_man'
        'ager',
    )
    return Qt3DRender.Render.TechniqueManager._cuteAt(address)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::FilterCompatibleTechniqueJob::m_renderer'.
    """
    #  reads the data member AbstractRenderer *
    #      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render28FilterCompatibleTechniqueJob10m_re'
        'nderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  def manager(self) -> Optional[Qt3DRender.Render.TechniqueManager]:
    """
    Calls Qt's 'TechniqueManager
    *Qt3DRender::Render::FilterCompatibleTechniqueJob::manager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filtercompatibletechniquejob.html

    Returns
    -------

    Optional[Qt3DRender.Render.TechniqueManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TechniqueManager
    #      *Qt3DRender::Render::FilterCompatibleTechniqueJob::manager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render28FilterCompatibleTechniqueJob7manage'
        'rEv',
    )
    return Qt3DRender.Render.TechniqueManager._cuteAt(address)

  def renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Calls Qt's 'AbstractRenderer
    *Qt3DRender::Render::FilterCompatibleTechniqueJob::renderer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filtercompatibletechniquejob.html

    Returns
    -------

    Optional[Qt3DRender.Render.AbstractRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AbstractRenderer
    #      *Qt3DRender::Render::FilterCompatibleTechniqueJob::renderer()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render28FilterCompatibleTechniqueJob8render'
        'erEv',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.TechniqueManager) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TechniqueManager *
    Qt3DRender::Render::FilterCompatibleTechniqueJob::m_manager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TechniqueManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.TechniqueManager, NoneType)
    #  writes the data member TechniqueManager *
    #      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render28FilterCompatibleTechniqueJob9m_man'
        'ager',
        self._addressOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(
      self,
      value: Qt3DRender.Render.AbstractRenderer,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::FilterCompatibleTechniqueJob::m_renderer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member AbstractRenderer *
    #      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render28FilterCompatibleTechniqueJob10m_re'
        'nderer',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DRender.Render.TechniqueManager'])
  @overload(NoneType)
  def setManager(
      self,
      managers: Optional[Qt3DRender.Render.TechniqueManager],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterCompatibleTechniqueJob::setManager(
    TechniqueManager *managers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filtercompatibletechniquejob.html

    Parameters
    ----------

    managers : Optional[Qt3DRender.Render.TechniqueManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FilterCompatibleTechniqueJob::setManager(
    #      TechniqueManager *managers)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob10setMan'
        'agerEPNS0_16TechniqueManagerE',
        self._addressOf(managers),
    )

  @overload(WAIT['Qt3DRender.Render.AbstractRenderer'])
  @overload(NoneType)
  def setRenderer(
      self,
      renderer: Optional[Qt3DRender.Render.AbstractRenderer],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterCompatibleTechniqueJob::setRenderer(
    AbstractRenderer *renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filtercompatibletechniquejob.html

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.AbstractRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FilterCompatibleTechniqueJob::setRenderer(
    #      AbstractRenderer *renderer)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob11setRen'
        'dererEPNS0_16AbstractRendererE',
        self._addressOf(renderer),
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
    'Qt3DRender::Render::FilterCompatibleTechniqueJob::
    FilterCompatibleTechniqueJob()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filtercompatibletechniquejob.html
    """
    #  Qt3DRender::Render::FilterCompatibleTechniqueJob::
    #      FilterCompatibleTechniqueJob()
    self._noteCreation(
        FilterCompatibleTechniqueJob, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJobC1E'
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
    Qt3DRender::Render::FilterCompatibleTechniqueJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filtercompatibletechniquejob.html
    """
    #  void Qt3DRender::Render::FilterCompatibleTechniqueJob::run()
    ritual = (
        'ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob3runEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob3r'
          'unEv')
    self.uglySide.call(ritual)
