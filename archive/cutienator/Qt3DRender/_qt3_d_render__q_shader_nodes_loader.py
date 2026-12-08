"""
Qt3DRender::QShaderNodesLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshadernodesloader_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QShaderNodesLoader to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice, QJsonObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QJsonObject = WAIT['QJsonObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShaderNodesLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QShaderNodesLoader: a plain Python object
  standing in front of one C++ Qt3DRender::QShaderNodesLoader.

  C++ hands a Qt3DRender::QShaderNodesLoader around as a copy, so every C++
  Qt3DRender::QShaderNodesLoader behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderNodesLoader that has a ritual and
  that Python can call so far, 4 names in all: 'status', 'device',
  'setDevice', 'load'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's Qt3DRender::QShaderNodesLoader that Python can
  read are attributes, 2 in all: 'm_status', 'm_device'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHash<QString, QShaderNode> Qt3DRender::QShaderNodesLoader::nodes()
    const': gives a type Python has no way to take yet.
  - Qt's 'Qt3DRender::QShaderNodesLoader::~QShaderNodesLoader()': the
    destructor: Python removes its C++ Qt3DRender::QShaderNodesLoader by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderNodesLoader is created at the first use, not
    by 'Qt3DRender::QShaderNodesLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QShaderNodesLoader back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QShaderNodesLoader.
  - Each name of Qt's Qt3DRender::QShaderNodesLoader that has no cute
    function yet, 'nodes', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside Qt3DRender::QShaderNodesLoader, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class Status(CuteNum):
    """
    The enum 'Qt3DRender::QShaderNodesLoader::Status' of Qt, with the 4 names
    Qt gives in it.
    """

    Null = Kee[int](0)
    Waiting = Kee[int](1)
    Ready = Kee[int](2)
    Error = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderNodesLoader'

  #  Qt's '~Qt3DRender::QShaderNodesLoader()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QShaderNodesLoader behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender18QShaderNodesLoaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderNodesLoader, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_status = Field()
  m_device = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'Qt3DRender::QShaderNodesLoader::Status
    Qt3DRender::QShaderNodesLoader::m_status'.
    """
    #  reads the data member Status Qt3DRender::QShaderNodesLoader::m_status
    return QShaderNodesLoader.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender18QShaderNodesLoader8m_status',
    ))

  @m_device.GET
  def _getM_device(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    Qt3DRender::QShaderNodesLoader::m_device'.
    """
    #  reads the data member QIODevice *
    #      Qt3DRender::QShaderNodesLoader::m_device
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QShaderNodesLoader8m_device',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def status(self) -> Status:
    """
    Calls Qt's 'Status Qt3DRender::QShaderNodesLoader::status() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodesloader.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status Qt3DRender::QShaderNodesLoader::status() const
    return QShaderNodesLoader.Status(self.uglySide.call(
        'ritual_ZNK10Qt3DRender18QShaderNodesLoader6statusEv',
    ))

  def device(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *Qt3DRender::QShaderNodesLoader::device() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodesloader.html#device

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *Qt3DRender::QShaderNodesLoader::device() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender18QShaderNodesLoader6deviceEv',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderNodesLoader::Status
    Qt3DRender::QShaderNodesLoader::m_status'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QShaderNodesLoader.Status):
      raise TypeException('m_status', value, QShaderNodesLoader.Status)
    #  writes the data member Status Qt3DRender::QShaderNodesLoader::m_status
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QShaderNodesLoader8m_status', value.value,
    )

  @m_device.SET
  def _setM_device(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    Qt3DRender::QShaderNodesLoader::m_device'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_device', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      Qt3DRender::QShaderNodesLoader::m_device
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QShaderNodesLoader8m_device',
        self._addressOf(value),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def setDevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderNodesLoader::setDevice(QIODevice
    *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodesloader.html#setDevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QShaderNodesLoader::setDevice(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender18QShaderNodesLoader9setDeviceEP9QIODevice',
        self._addressOf(device),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderNodesLoader:
    """
    Gives a new Qt3DRender::QShaderNodesLoader made by Qt's copy constructor:
    a C++ Qt3DRender::QShaderNodesLoader of its own, which Python owns,
    holding what this one holds.
    """
    return QShaderNodesLoader(self)

  def __deepcopy__(self, memo: dict) -> QShaderNodesLoader:
    """As '__copy__': C++ copies a Qt3DRender::QShaderNodesLoader whole."""
    return QShaderNodesLoader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderNodesLoader::QShaderNodesLoader()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodesloader.html
    """
    #  Qt3DRender::QShaderNodesLoader::QShaderNodesLoader()
    self._noteCreation(QShaderNodesLoader, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QShaderNodesLoaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderNodesLoader) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderNodesLoader::QShaderNodesLoader(const
    Qt3DRender::QShaderNodesLoader &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodesloader.html

    Parameters
    ----------

    other : QShaderNodesLoader
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderNodesLoader,
      which stays Python's own.
    """
    #  Qt3DRender::QShaderNodesLoader::QShaderNodesLoader(const
    #      Qt3DRender::QShaderNodesLoader &other)
    self._noteCreation(QShaderNodesLoader, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QShaderNodesLoaderC1ERKS0_',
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

  @overload()
  def load(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderNodesLoader::load()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodesloader.html#load
    """
    #  void Qt3DRender::QShaderNodesLoader::load()
    self.uglySide.call('ritual_ZN10Qt3DRender18QShaderNodesLoader4loadEv')

  @overload(QJsonObject)
  def load(self, prototypesObject: QJsonObject) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderNodesLoader::load(const QJsonObject
    &prototypesObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodesloader.html#load

    Parameters
    ----------

    prototypesObject : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void Qt3DRender::QShaderNodesLoader::load(const QJsonObject
    #      &prototypesObject)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender18QShaderNodesLoader4loadERK11QJsonObject',
        self._valueOf(prototypesObject),
    )

  @staticmethod
  def nodes(*__, **_) -> Never:
    """
    Qt's 'QHash<QString, QShaderNode> Qt3DRender::QShaderNodesLoader::nodes()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.QShaderNodesLoader.nodes' has no cute function yet. "
        "Qt's 'QHash<QString, QShaderNode> "
        "Qt3DRender::QShaderNodesLoader::nodes() const': gives a type "
        "Python has no way to take yet.")
