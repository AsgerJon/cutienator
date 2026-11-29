"""
Qt3DInput::Input::LoadProxyDeviceJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/loadproxydevicejob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::Input::LoadProxyDeviceJob to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LoadProxyDeviceJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DInput::Input::LoadProxyDeviceJob: a plain Python
  object standing in front of one C++ Qt3DInput::Input::LoadProxyDeviceJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DInput::Input::LoadProxyDeviceJob is built on Qt's Qt3DCore::QAspectJob,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::LoadProxyDeviceJob that has a
  ritual and that Python can call so far, 4 names in all: 'setProxiesToLoad',
  'setInputHandler', 'inputHandler', 'proxies'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's Qt3DInput::Input::LoadProxyDeviceJob that Python can read
  are attributes, 2 in all: 'm_inputHandler', 'm_proxies'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::Input::LoadProxyDeviceJob::~LoadProxyDeviceJob()': the
    destructor: Python never removes a C++
    Qt3DInput::Input::LoadProxyDeviceJob.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here; 1 Qt's library has no name for it, and its code in
  Qt's source does not compile apart from its file; 1 leans on 'Qt3DInput.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::LoadProxyDeviceJob is created at the first use,
    not by 'Qt3DInput::Input::LoadProxyDeviceJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::LoadProxyDeviceJob.
  - Each name of Qt's Qt3DInput::Input::LoadProxyDeviceJob that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'Qt3DInput::Input::LoadProxyDeviceJob'

  #  A C++ Qt3DInput::Input::LoadProxyDeviceJob Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_Input_LoadProxyDeviceJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::LoadProxyDeviceJob, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_inputHandler = Field()
  m_proxies = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.GET
  def _getM_inputHandler(self) -> Optional[Qt3DInput.Input.InputHandler]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::LoadProxyDeviceJob::m_inputHandler'.
    """
    #  reads the data member InputHandler *
    #      Qt3DInput::Input::LoadProxyDeviceJob::m_inputHandler
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input18LoadProxyDeviceJob14m_inputHandler',
    )
    return Qt3DInput.Input.InputHandler._cuteAt(address)

  @m_proxies.GET
  def _getM_proxies(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::LoadProxyDeviceJob::m_proxies' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::Input::LoadProxyDeviceJob. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::LoadProxyDeviceJob::m_proxies
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input18LoadProxyDeviceJob9m_proxies',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  def inputHandler(self) -> Optional[Qt3DInput.Input.InputHandler]:
    """
    Calls Qt's 'InputHandler
    *Qt3DInput::Input::LoadProxyDeviceJob::inputHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-loadproxydevicejob.html

    Returns
    -------

    Optional[Qt3DInput.Input.InputHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  InputHandler *Qt3DInput::Input::LoadProxyDeviceJob::inputHandler()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input18LoadProxyDeviceJob12inputHandlerEv',
    )
    return Qt3DInput.Input.InputHandler._cuteAt(address)

  def proxies(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::LoadProxyDeviceJob::proxies() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-loadproxydevicejob.html#proxies

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::LoadProxyDeviceJob::proxies() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input18LoadProxyDeviceJob7proxiesEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.SET
  def _setM_inputHandler(self, value: Qt3DInput.Input.InputHandler) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::LoadProxyDeviceJob::m_inputHandler'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputHandler, NoneType)):
      raise TypeException(
          'm_inputHandler', value, Qt3DInput.Input.InputHandler, NoneType)
    #  writes the data member InputHandler *
    #      Qt3DInput::Input::LoadProxyDeviceJob::m_inputHandler
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input18LoadProxyDeviceJob14m_inputHandler',
        self._addressOf(value),
    )

  @m_proxies.SET
  def _setM_proxies(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::LoadProxyDeviceJob::m_proxies'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_proxies', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::LoadProxyDeviceJob::m_proxies
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input18LoadProxyDeviceJob9m_proxies',
        self._valueOf(value),
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def setProxiesToLoad(self, proxies: QList[Qt3DCore.QNodeId]) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::LoadProxyDeviceJob::setProxiesToLoad(const
    QList<Qt3DCore::QNodeId> &proxies)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-loadproxydevicejob.html

    Parameters
    ----------

    proxies : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DInput::Input::LoadProxyDeviceJob::setProxiesToLoad(const
    #      QList<Qt3DCore::QNodeId> &proxies)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input18LoadProxyDeviceJob16setProxiesToLoadERK'
        '5QListIN8Qt3DCore7QNodeIdEE',
        self._valueOf(proxies),
    )

  @overload(WAIT['Qt3DInput.Input.InputHandler'])
  @overload(NoneType)
  def setInputHandler(
      self,
      handler: Optional[Qt3DInput.Input.InputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::LoadProxyDeviceJob::setInputHandler(InputHandler
    *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-loadproxydevicejob.html

    Parameters
    ----------

    handler : Optional[Qt3DInput.Input.InputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      Qt3DInput::Input::LoadProxyDeviceJob::setInputHandler(InputHandler
    #      *handler)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input18LoadProxyDeviceJob15setInputHandlerEPNS'
        '0_12InputHandlerE',
        self._addressOf(handler),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DInput::Input::LoadProxyDeviceJob::LoadProxyDeviceJob()': leans
    on 'Qt3DInput::Input::InputHandler::createPhysicalDevice(QString
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.LoadProxyDeviceJob.__init__' has no cute function "
        "yet. Qt's "
        "'Qt3DInput::Input::LoadProxyDeviceJob::LoadProxyDeviceJob()': "
        "leans on "
        "'Qt3DInput::Input::InputHandler::createPhysicalDevice(QString "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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
