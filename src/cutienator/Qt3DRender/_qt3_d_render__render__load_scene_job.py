"""
Qt3DRender::Render::LoadSceneJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/loadscenejob_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::LoadSceneJob to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LoadSceneJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DRender::Render::LoadSceneJob: a plain Python
  object standing in front of one C++ Qt3DRender::Render::LoadSceneJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DRender::Render::LoadSceneJob is built on Qt's Qt3DCore::QAspectJob, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::LoadSceneJob that has a ritual
  and that Python can call so far, 9 names in all: 'setData',
  'setNodeManagers', 'setSceneImporters', 'nodeManagers', 'sceneImporters',
  'source', 'sceneComponentId', 'run', 'd_func'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::LoadSceneJob that Python can read are attributes, 5 in
  all: 'm_source', 'm_data', 'm_sceneComponent', 'm_managers',
  'm_sceneImporters'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QEntity
    *Qt3DRender::Render::LoadSceneJob::tryLoadScene(QSceneLoader::Status
    &finalStatus, const QStringList &extensions, const std::function<void
    (QSceneImporter *)> &importerSetupFunc)': names
    'Qt3DRender::QSceneLoader::Status', which has no cute class yet.
  - Qt's 'const LoadSceneJobPrivate
    *Qt3DRender::Render::LoadSceneJob::d_func() const': takes in Python what
    'LoadSceneJobPrivate *Qt3DRender::Render::LoadSceneJob::d_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::LoadSceneJob is created at the first use, not
    by 'Qt3DRender::Render::LoadSceneJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::LoadSceneJob.
  - Each name of Qt's Qt3DRender::Render::LoadSceneJob that has no cute
    function yet, 'tryLoadScene', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::LoadSceneJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::LoadSceneJob, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_data = Field()
  m_sceneComponent = Field()
  m_managers = Field()
  m_sceneImporters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl Qt3DRender::Render::LoadSceneJob::m_source'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::LoadSceneJob. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl Qt3DRender::Render::LoadSceneJob::m_source
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12LoadSceneJob8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_data.GET
  def _getM_data(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::Render::LoadSceneJob::m_data' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Render::LoadSceneJob. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::Render::LoadSceneJob::m_data
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12LoadSceneJob6m_data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_sceneComponent.GET
  def _getM_sceneComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::LoadSceneJob::m_sceneComponent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::LoadSceneJob. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::LoadSceneJob::m_sceneComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12LoadSceneJob16m_sceneComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_managers.GET
  def _getM_managers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::LoadSceneJob::m_managers'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::LoadSceneJob::m_managers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12LoadSceneJob10m_managers',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_sceneImporters.GET
  def _getM_sceneImporters(self) -> QList[Qt3DRender.QSceneImporter]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QSceneImporter *>
    Qt3DRender::Render::LoadSceneJob::m_sceneImporters' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::LoadSceneJob. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QSceneImporter *>
    #      Qt3DRender::Render::LoadSceneJob::m_sceneImporters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12LoadSceneJob16m_sceneImporters',
    )
    return QList[Qt3DRender.QSceneImporter]._cuteInside(address, self)

  def nodeManagers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Calls Qt's 'NodeManagers
    *Qt3DRender::Render::LoadSceneJob::nodeManagers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html#nodeManagers

    Returns
    -------

    Optional[Qt3DRender.Render.NodeManagers]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  NodeManagers *Qt3DRender::Render::LoadSceneJob::nodeManagers() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12LoadSceneJob12nodeManagersEv',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  def sceneImporters(self) -> QList[Qt3DRender.QSceneImporter]:
    """
    Calls Qt's 'QList<QSceneImporter *>
    Qt3DRender::Render::LoadSceneJob::sceneImporters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html#sceneImporters

    Returns
    -------

    QList[Qt3DRender.QSceneImporter]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSceneImporter *>
    #      Qt3DRender::Render::LoadSceneJob::sceneImporters() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12LoadSceneJob14sceneImportersEv',
    )
    return QList[Qt3DRender.QSceneImporter]._cuteOwning(address)

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl Qt3DRender::Render::LoadSceneJob::source() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl Qt3DRender::Render::LoadSceneJob::source() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12LoadSceneJob6sourceEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def sceneComponentId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::LoadSceneJob::sceneComponentId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::LoadSceneJob::sceneComponentId()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12LoadSceneJob16sceneComponentIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::Render::LoadSceneJob::m_source'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl Qt3DRender::Render::LoadSceneJob::m_source
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12LoadSceneJob8m_source',
        self._valueOf(value),
    )

  @m_data.SET
  def _setM_data(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::Render::LoadSceneJob::m_data'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_data', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::Render::LoadSceneJob::m_data
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12LoadSceneJob6m_data',
        self._valueOf(value),
    )

  @m_sceneComponent.SET
  def _setM_sceneComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::LoadSceneJob::m_sceneComponent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_sceneComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::LoadSceneJob::m_sceneComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12LoadSceneJob16m_sceneComponent',
        self._valueOf(value),
    )

  @m_managers.SET
  def _setM_managers(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::LoadSceneJob::m_managers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_managers', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::LoadSceneJob::m_managers
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12LoadSceneJob10m_managers',
        self._addressOf(value),
    )

  @m_sceneImporters.SET
  def _setM_sceneImporters(
      self,
      value: QList[Qt3DRender.QSceneImporter],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QSceneImporter *>
    Qt3DRender::Render::LoadSceneJob::m_sceneImporters'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QSceneImporter](value)
    if not isinstance(value, QList[Qt3DRender.QSceneImporter]):
      raise TypeException(
          'm_sceneImporters', value, QList[Qt3DRender.QSceneImporter])
    #  writes the data member QList<QSceneImporter *>
    #      Qt3DRender::Render::LoadSceneJob::m_sceneImporters
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12LoadSceneJob16m_sceneImporters',
        self._valueOf(value),
    )

  @overload(QByteArray)
  def setData(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::LoadSceneJob::setData(const
    QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html#setData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::LoadSceneJob::setData(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12LoadSceneJob7setDataERK10QByteArray',
        self._valueOf(data),
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setNodeManagers(
      self,
      managers: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::LoadSceneJob::setNodeManagers(NodeManagers
    *managers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html

    Parameters
    ----------

    managers : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::LoadSceneJob::setNodeManagers(NodeManagers
    #      *managers)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12LoadSceneJob15setNodeManagersEPNS0_1'
        '2NodeManagersE',
        self._addressOf(managers),
    )

  @overload(QList[WAIT['Qt3DRender.QSceneImporter']])
  def setSceneImporters(
      self,
      sceneImporters: QList[Qt3DRender.QSceneImporter],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::LoadSceneJob::setSceneImporters(const
    QList<QSceneImporter *> sceneImporters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html

    Parameters
    ----------

    sceneImporters : QList[Qt3DRender.QSceneImporter]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::LoadSceneJob::setSceneImporters(const
    #      QList<QSceneImporter *> sceneImporters)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12LoadSceneJob17setSceneImportersE5QLi'
        'stIPNS_14QSceneImporterEE',
        self._valueOf(sceneImporters),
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

  @overload(QUrl, WAIT['Qt3DCore.QNodeId'])
  def __init__(self, source: QUrl, sceneComponent: Qt3DCore.QNodeId) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::LoadSceneJob::LoadSceneJob(const QUrl &source,
    Qt3DCore::QNodeId sceneComponent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html#LoadSceneJob

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    sceneComponent : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  Qt3DRender::Render::LoadSceneJob::LoadSceneJob(const QUrl &source,
    #      Qt3DCore::QNodeId sceneComponent)
    self._noteCreation(LoadSceneJob, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12LoadSceneJobC1ERK4QUrlN8Qt3DCore7QNo'
        'deIdE',
        self._valueOf(source), self._valueOf(sceneComponent),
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

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::LoadSceneJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html#run
    """
    #  void Qt3DRender::Render::LoadSceneJob::run()
    ritual = 'ritual_ZN10Qt3DRender6Render12LoadSceneJob3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10Qt3DRender6Render12LoadSceneJob3runEv'
    self.uglySide.call(ritual)

  def d_func(self) -> Optional[Qt3DRender.Render.LoadSceneJobPrivate]:
    """
    Calls Qt's 'LoadSceneJobPrivate
    *Qt3DRender::Render::LoadSceneJob::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-loadscenejob.html#d_func

    Returns
    -------

    Optional[Qt3DRender.Render.LoadSceneJobPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LoadSceneJobPrivate *Qt3DRender::Render::LoadSceneJob::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12LoadSceneJob6d_funcEv',
    )
    return Qt3DRender.Render.LoadSceneJobPrivate._cuteAt(address)

  @staticmethod
  def tryLoadScene(*__, **_) -> Never:
    """
    Qt's 'Qt3DCore::QEntity
    *Qt3DRender::Render::LoadSceneJob::tryLoadScene(QSceneLoader::Status
    &finalStatus, const QStringList &extensions, const std::function<void
    (QSceneImporter *)> &importerSetupFunc)': names
    'Qt3DRender::QSceneLoader::Status', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.LoadSceneJob.tryLoadScene' has no cute function "
        "yet. Qt's 'Qt3DCore::QEntity "
        "*Qt3DRender::Render::LoadSceneJob::tryLoadScene(QSceneLoader::Statu"
        "s &finalStatus, const QStringList &extensions, const "
        "std::function<void (QSceneImporter *)> &importerSetupFunc)': names "
        "'Qt3DRender::QSceneLoader::Status', which has no cute class yet.")
