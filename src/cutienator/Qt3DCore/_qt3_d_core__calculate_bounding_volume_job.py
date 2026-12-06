"""
Qt3DCore::CalculateBoundingVolumeJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/calcboundingvolumejob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::CalculateBoundingVolumeJob to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CalculateBoundingVolumeJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DCore::CalculateBoundingVolumeJob: a plain Python
  object standing in front of one C++ Qt3DCore::CalculateBoundingVolumeJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DCore::CalculateBoundingVolumeJob is built on Qt's Qt3DCore::QAspectJob,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::CalculateBoundingVolumeJob that has a
  ritual and that Python can call so far, 6 names in all: 'setRoot',
  'isRequired', 'run', 'postFrame', 'addWatcher', 'removeWatcher'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::CalculateBoundingVolumeJob that Python can read are attributes, 2
  in all: 'm_aspect', 'm_root'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ Qt3DCore::CalculateBoundingVolumeJob is created at the first use,
    not by 'Qt3DCore::CalculateBoundingVolumeJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::CalculateBoundingVolumeJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::CalculateBoundingVolumeJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::CalculateBoundingVolumeJob, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_aspect = Field()
  m_root = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.GET
  def _getM_aspect(self) -> Optional[Qt3DCore.QCoreAspect]:
    """
    Reads Qt's data member 'Qt3DCore::QCoreAspect *
    Qt3DCore::CalculateBoundingVolumeJob::m_aspect'.
    """
    #  reads the data member QCoreAspect *
    #      Qt3DCore::CalculateBoundingVolumeJob::m_aspect
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore26CalculateBoundingVolumeJob8m_aspect',
    )
    return Qt3DCore.QCoreAspect._cuteAt(address)

  @m_root.GET
  def _getM_root(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::CalculateBoundingVolumeJob::m_root'.
    """
    #  reads the data member QEntity *
    #      Qt3DCore::CalculateBoundingVolumeJob::m_root
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore26CalculateBoundingVolumeJob6m_root',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.SET
  def _setM_aspect(self, value: Qt3DCore.QCoreAspect) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QCoreAspect *
    Qt3DCore::CalculateBoundingVolumeJob::m_aspect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QCoreAspect, NoneType)):
      raise TypeException('m_aspect', value, Qt3DCore.QCoreAspect, NoneType)
    #  writes the data member QCoreAspect *
    #      Qt3DCore::CalculateBoundingVolumeJob::m_aspect
    self.uglySide.call(
        'ritual_set_8Qt3DCore26CalculateBoundingVolumeJob8m_aspect',
        self._addressOf(value),
    )

  @m_root.SET
  def _setM_root(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::CalculateBoundingVolumeJob::m_root'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_root', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member QEntity *
    #      Qt3DCore::CalculateBoundingVolumeJob::m_root
    self.uglySide.call(
        'ritual_set_8Qt3DCore26CalculateBoundingVolumeJob6m_root',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def setRoot(self, root: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DCore::CalculateBoundingVolumeJob::setRoot(QEntity
    *root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-calculateboundingvolumejob.html#setRoot

    Parameters
    ----------

    root : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::CalculateBoundingVolumeJob::setRoot(QEntity *root)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore26CalculateBoundingVolumeJob7setRootEPNS_7QEntit'
        'yE',
        self._addressOf(root),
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

  @overload(WAIT['Qt3DCore.QCoreAspect'])
  @overload(NoneType)
  def __init__(self, aspect: Optional[Qt3DCore.QCoreAspect]) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::CalculateBoundingVolumeJob::CalculateBoundingVolumeJob(
    QCoreAspect *aspect)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-calculateboundingvolumejob.html

    Parameters
    ----------

    aspect : Optional[Qt3DCore.QCoreAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DCore::CalculateBoundingVolumeJob::CalculateBoundingVolumeJob(
    #      QCoreAspect *aspect)
    self._noteCreation(CalculateBoundingVolumeJob, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore26CalculateBoundingVolumeJobC1EPNS_11QCoreAspect'
        'E',
        self._addressOf(aspect),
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

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::CalculateBoundingVolumeJob::isRequired()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-calculateboundingvolumejob.html
    """
    #  bool Qt3DCore::CalculateBoundingVolumeJob::isRequired()
    ritual = 'ritual_ZN8Qt3DCore26CalculateBoundingVolumeJob10isRequiredEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore26CalculateBoundingVolumeJob10isRequiredEv')
    return self.uglySide.call(ritual)

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::CalculateBoundingVolumeJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-calculateboundingvolumejob.html#run
    """
    #  void Qt3DCore::CalculateBoundingVolumeJob::run()
    ritual = 'ritual_ZN8Qt3DCore26CalculateBoundingVolumeJob3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore26CalculateBoundingVolumeJob3runEv'
    self.uglySide.call(ritual)

  @overload(WAIT['Qt3DCore.QAspectEngine'])
  @overload(NoneType)
  def postFrame(
      self,
      aspectEngine: Optional[Qt3DCore.QAspectEngine],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::CalculateBoundingVolumeJob::postFrame(QAspectEngine
    *aspectEngine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-calculateboundingvolumejob.html#postFrame

    Parameters
    ----------

    aspectEngine : Optional[Qt3DCore.QAspectEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::CalculateBoundingVolumeJob::postFrame(QAspectEngine
    #      *aspectEngine)
    ritual = (
        'ritual_ZN8Qt3DCore26CalculateBoundingVolumeJob9postFrameEPNS_13QAs'
        'pectEngineE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore26CalculateBoundingVolumeJob9postFrameEPNS'
          '_13QAspectEngineE')
    self.uglySide.call(ritual, self._addressOf(aspectEngine))

  @overload(WAIT['Qt3DCore.BoundingVolumeJobProcessor'])
  @overload(NoneType)
  def addWatcher(
      self,
      watcher: Optional[Qt3DCore.BoundingVolumeJobProcessor],
  ) -> None:
    """
    Calls Qt's 'void Qt3DCore::CalculateBoundingVolumeJob::addWatcher(
    QWeakPointer<BoundingVolumeJobProcessor> watcher)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-calculateboundingvolumejob.html

    Parameters
    ----------

    watcher : Optional[Qt3DCore.BoundingVolumeJobProcessor]
      Passed on as a QSharedPointer<Qt3DCore::BoundingVolumeJobProcessor> Qt
      shares the object by: the one the object holds, or, for an object
      Python owned alone, a first one, which takes the object over. None is
      passed on as no object.
    """
    #  void Qt3DCore::CalculateBoundingVolumeJob::addWatcher(
    #      QWeakPointer<BoundingVolumeJobProcessor> watcher)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore26CalculateBoundingVolumeJob10addWatcherE12QWeak'
        'PointerINS_26BoundingVolumeJobProcessorEE',
        self._sharedOf(watcher, 'Qt3DCore',
        'Qt3DCore_CalculateBoundingVolumeJob__qsp_Qt3DCore_BoundingVolumeJobProcessor'),
    )

  @overload(WAIT['Qt3DCore.BoundingVolumeJobProcessor'])
  @overload(NoneType)
  def removeWatcher(
      self,
      watcher: Optional[Qt3DCore.BoundingVolumeJobProcessor],
  ) -> None:
    """
    Calls Qt's 'void Qt3DCore::CalculateBoundingVolumeJob::removeWatcher(
    QWeakPointer<BoundingVolumeJobProcessor> watcher)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-calculateboundingvolumejob.html

    Parameters
    ----------

    watcher : Optional[Qt3DCore.BoundingVolumeJobProcessor]
      Passed on as a QSharedPointer<Qt3DCore::BoundingVolumeJobProcessor> Qt
      shares the object by: the one the object holds, or, for an object
      Python owned alone, a first one, which takes the object over. None is
      passed on as no object.
    """
    #  void Qt3DCore::CalculateBoundingVolumeJob::removeWatcher(
    #      QWeakPointer<BoundingVolumeJobProcessor> watcher)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore26CalculateBoundingVolumeJob13removeWatcherE12QW'
        'eakPointerINS_26BoundingVolumeJobProcessorEE',
        self._sharedOf(watcher, 'Qt3DCore',
        'Qt3DCore_CalculateBoundingVolumeJob__qsp_Qt3DCore_BoundingVolumeJobProcessor'),
    )
