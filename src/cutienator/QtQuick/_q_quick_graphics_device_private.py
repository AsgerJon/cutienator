"""
QQuickGraphicsDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickgraphicsdevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickGraphicsDevicePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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
  from typing import Optional

  from . import QQuickGraphicsDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickGraphicsDevice = WAIT['QQuickGraphicsDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGraphicsDevicePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickGraphicsDevicePrivate: a plain Python object
  standing in front of one C++ QQuickGraphicsDevicePrivate.

  C++ hands a QQuickGraphicsDevicePrivate around as a copy, so every C++
  QQuickGraphicsDevicePrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickGraphicsDevicePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'get'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickGraphicsDevicePrivate that Python can read are attributes, 2 in all:
  'ref', 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickGraphicsDevicePrivate
    *QQuickGraphicsDevicePrivate::get(const QQuickGraphicsDevice *p)': takes
    in Python what 'QQuickGraphicsDevicePrivate
    *QQuickGraphicsDevicePrivate::get(QQuickGraphicsDevice *p)' takes.
  - Qt's 'QQuickGraphicsDevicePrivate::~QQuickGraphicsDevicePrivate()': the
    destructor: Python removes its C++ QQuickGraphicsDevicePrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickGraphicsDevicePrivate is created at the first use, not by
    'QQuickGraphicsDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickGraphicsDevicePrivate back gives a copy the
    ritual made for Python, in a new cute QQuickGraphicsDevicePrivate.
  """

  #  The enums Qt writes inside QQuickGraphicsDevicePrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QQuickGraphicsDevicePrivate::Type' of Qt, with the 9 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Null = Kee[int](0)
    OpenGLContext = Kee[int](1)
    Adapter = Kee[int](2)
    DeviceAndContext = Kee[int](3)
    DeviceAndCommandQueue = Kee[int](4)
    PhysicalDevice = Kee[int](5)
    DeviceObjects = Kee[int](6)
    Rhi = Kee[int](7)
    RhiAdapter = Kee[int](8)

  #  The classes Qt writes inside QQuickGraphicsDevicePrivate, each a class
  #  in here as in C++.

  class Adapter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphicsDevicePrivate::Adapter: a plain
    Python object standing in front of one C++
    QQuickGraphicsDevicePrivate::Adapter.

    C++ hands a QQuickGraphicsDevicePrivate::Adapter around as a copy, so
    every C++ QQuickGraphicsDevicePrivate::Adapter behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphicsDevicePrivate::Adapter yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphicsDevicePrivate::Adapter that Python can read are attributes,
    3 in all: 'luidLow', 'luidHigh', 'featureLevel'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphicsDevicePrivate::Adapter::~Adapter()': the
      destructor: Python removes its C++ QQuickGraphicsDevicePrivate::Adapter
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphicsDevicePrivate::Adapter is created at the first
      use, not by 'QQuickGraphicsDevicePrivate::Adapter(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphicsDevicePrivate::Adapter back gives a
      copy the ritual made for Python, in a new cute
      QQuickGraphicsDevicePrivate::Adapter.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphicsDevicePrivate::Adapter'

    #  Qt's '~QQuickGraphicsDevicePrivate::Adapter()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QQuickGraphicsDevicePrivate::Adapter behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN27QQuickGraphicsDevicePrivate7AdapterD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphicsDevicePrivate::Adapter, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    luidLow = Field()
    luidHigh = Field()
    featureLevel = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @luidLow.GET
    def _getLuidLow(self) -> int:
      """
      Reads Qt's data member 'quint32
      QQuickGraphicsDevicePrivate::Adapter::luidLow'.
      """
      #  reads the data member quint32
      #      QQuickGraphicsDevicePrivate::Adapter::luidLow
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate7Adapter7luidLow',
      )

    @luidHigh.GET
    def _getLuidHigh(self) -> int:
      """
      Reads Qt's data member 'qint32
      QQuickGraphicsDevicePrivate::Adapter::luidHigh'.
      """
      #  reads the data member qint32
      #      QQuickGraphicsDevicePrivate::Adapter::luidHigh
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate7Adapter8luidHigh',
      )

    @featureLevel.GET
    def _getFeatureLevel(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickGraphicsDevicePrivate::Adapter::featureLevel'.
      """
      #  reads the data member int
      #      QQuickGraphicsDevicePrivate::Adapter::featureLevel
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate7Adapter12featureLevel',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @luidLow.SET
    def _setLuidLow(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QQuickGraphicsDevicePrivate::Adapter::luidLow'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('luidLow', value, int)
      #  writes the data member quint32
      #      QQuickGraphicsDevicePrivate::Adapter::luidLow
      self.uglySide.call(
          'ritual_set_27QQuickGraphicsDevicePrivate7Adapter7luidLow', value,
      )

    @luidHigh.SET
    def _setLuidHigh(self, value: int) -> None:
      """
      Writes Qt's data member 'qint32
      QQuickGraphicsDevicePrivate::Adapter::luidHigh'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('luidHigh', value, int)
      #  writes the data member qint32
      #      QQuickGraphicsDevicePrivate::Adapter::luidHigh
      self.uglySide.call(
          'ritual_set_27QQuickGraphicsDevicePrivate7Adapter8luidHigh', value,
      )

    @featureLevel.SET
    def _setFeatureLevel(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickGraphicsDevicePrivate::Adapter::featureLevel'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('featureLevel', value, int)
      #  writes the data member int
      #      QQuickGraphicsDevicePrivate::Adapter::featureLevel
      self.uglySide.call(
          'ritual_set_27QQuickGraphicsDevicePrivate7Adapter12featureLevel',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Adapter:
      """
      Gives a new QQuickGraphicsDevicePrivate::Adapter made by Qt's copy
      constructor: a C++ QQuickGraphicsDevicePrivate::Adapter of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickGraphicsDevicePrivate.Adapter(self)

    def __deepcopy__(self, memo: dict) -> Adapter:
      """As '__copy__': C++ copies a QQuickGraphicsDevicePrivate::Adapter whole."""
      return QQuickGraphicsDevicePrivate.Adapter(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::Adapter::Adapter()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-adapter.html#Adapter
      """
      #  QQuickGraphicsDevicePrivate::Adapter::Adapter()
      self._noteCreation(
          QQuickGraphicsDevicePrivate.Adapter, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate7AdapterC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphicsDevicePrivate.Adapter) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::Adapter::Adapter(const
      QQuickGraphicsDevicePrivate::Adapter &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-adapter.html#Adapter

      Parameters
      ----------

      other : QQuickGraphicsDevicePrivate.Adapter
        Passed on as a value: Qt reads the C++
        QQuickGraphicsDevicePrivate::Adapter, which stays Python's own.
      """
      #  QQuickGraphicsDevicePrivate::Adapter::Adapter(const
      #      QQuickGraphicsDevicePrivate::Adapter &other)
      self._noteCreation(
          QQuickGraphicsDevicePrivate.Adapter, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate7AdapterC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class DeviceAndCommandQueue(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphicsDevicePrivate::DeviceAndCommandQueue:
    a plain Python object standing in front of one C++
    QQuickGraphicsDevicePrivate::DeviceAndCommandQueue.

    C++ hands a QQuickGraphicsDevicePrivate::DeviceAndCommandQueue around as
    a copy, so every C++ QQuickGraphicsDevicePrivate::DeviceAndCommandQueue
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphicsDevicePrivate::DeviceAndCommandQueue
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QQuickGraphicsDevicePrivate::DeviceAndCommandQueue that
    Python can read are attributes, 2 in all: 'device', 'cmdQueue'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::
      ~DeviceAndCommandQueue()': the destructor: Python removes its C++
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue by it, and has no
      other use for it.
    - Qt's 'writes the data member void *
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::device': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void *
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::cmdQueue': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuickGraphicsDevicePrivate::DeviceAndCommandQueue is created
      at the first use, not by
      'QQuickGraphicsDevicePrivate::DeviceAndCommandQueue(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphicsDevicePrivate::DeviceAndCommandQueue
      back gives a copy the ritual made for Python, in a new cute
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphicsDevicePrivate::DeviceAndCommandQueue'

    #  Qt's '~QQuickGraphicsDevicePrivate::DeviceAndCommandQueue()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QQuickGraphicsDevicePrivate::DeviceAndCommandQueue behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QQuickGraphicsDevicePrivate21DeviceAndCommandQueueD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuickGraphicsDevicePrivate::DeviceAndCommandQueue, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    device = Field()
    cmdQueue = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @device.GET
    def _getDevice(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::device'.
      """
      #  reads the data member void *
      #      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::device
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate21DeviceAndCommandQueue6'
          'device',
      )

    @cmdQueue.GET
    def _getCmdQueue(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::cmdQueue'.
      """
      #  reads the data member void *
      #      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::cmdQueue
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate21DeviceAndCommandQueue8'
          'cmdQueue',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeviceAndCommandQueue:
      """
      Gives a new QQuickGraphicsDevicePrivate::DeviceAndCommandQueue made by
      Qt's copy constructor: a C++
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphicsDevicePrivate.DeviceAndCommandQueue(self)

    def __deepcopy__(self, memo: dict) -> DeviceAndCommandQueue:
      """As '__copy__': C++ copies a QQuickGraphicsDevicePrivate::DeviceAndCommandQueue whole."""
      return QQuickGraphicsDevicePrivate.DeviceAndCommandQueue(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::
      DeviceAndCommandQueue()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-deviceandcommandqueue.html
      """
      #  QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::
      #      DeviceAndCommandQueue()
      self._noteCreation(
          QQuickGraphicsDevicePrivate.DeviceAndCommandQueue,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate21DeviceAndCommandQueu'
              'eC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickGraphicsDevicePrivate.DeviceAndCommandQueue,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::
      DeviceAndCommandQueue(const
      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-deviceandcommandqueue.html

      Parameters
      ----------

      other : QQuickGraphicsDevicePrivate.DeviceAndCommandQueue
        Passed on as a value: Qt reads the C++
        QQuickGraphicsDevicePrivate::DeviceAndCommandQueue, which stays
        Python's own.
      """
      #  QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::
      #      DeviceAndCommandQueue(const
      #      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue &other)
      self._noteCreation(
          QQuickGraphicsDevicePrivate.DeviceAndCommandQueue,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate21DeviceAndCommandQueu'
              'eC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class DeviceAndContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphicsDevicePrivate::DeviceAndContext: a
    plain Python object standing in front of one C++
    QQuickGraphicsDevicePrivate::DeviceAndContext.

    C++ hands a QQuickGraphicsDevicePrivate::DeviceAndContext around as a
    copy, so every C++ QQuickGraphicsDevicePrivate::DeviceAndContext behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphicsDevicePrivate::DeviceAndContext yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuickGraphicsDevicePrivate::DeviceAndContext that Python can read
    are attributes, 2 in all: 'device', 'context'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuickGraphicsDevicePrivate::DeviceAndContext::~DeviceAndContext()':
      the destructor: Python removes its C++
      QQuickGraphicsDevicePrivate::DeviceAndContext by it, and has no other
      use for it.
    - Qt's 'writes the data member void *
      QQuickGraphicsDevicePrivate::DeviceAndContext::device': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void *
      QQuickGraphicsDevicePrivate::DeviceAndContext::context': a data member
      of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuickGraphicsDevicePrivate::DeviceAndContext is created at the
      first use, not by 'QQuickGraphicsDevicePrivate::DeviceAndContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphicsDevicePrivate::DeviceAndContext back
      gives a copy the ritual made for Python, in a new cute
      QQuickGraphicsDevicePrivate::DeviceAndContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphicsDevicePrivate::DeviceAndContext'

    #  Qt's '~QQuickGraphicsDevicePrivate::DeviceAndContext()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQuickGraphicsDevicePrivate::DeviceAndContext behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QQuickGraphicsDevicePrivate16DeviceAndContextD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuickGraphicsDevicePrivate::DeviceAndContext, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    device = Field()
    context = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @device.GET
    def _getDevice(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickGraphicsDevicePrivate::DeviceAndContext::device'.
      """
      #  reads the data member void *
      #      QQuickGraphicsDevicePrivate::DeviceAndContext::device
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate16DeviceAndContext6devic'
          'e',
      )

    @context.GET
    def _getContext(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickGraphicsDevicePrivate::DeviceAndContext::context'.
      """
      #  reads the data member void *
      #      QQuickGraphicsDevicePrivate::DeviceAndContext::context
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate16DeviceAndContext7conte'
          'xt',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeviceAndContext:
      """
      Gives a new QQuickGraphicsDevicePrivate::DeviceAndContext made by Qt's
      copy constructor: a C++ QQuickGraphicsDevicePrivate::DeviceAndContext
      of its own, which Python owns, holding what this one holds.
      """
      return QQuickGraphicsDevicePrivate.DeviceAndContext(self)

    def __deepcopy__(self, memo: dict) -> DeviceAndContext:
      """As '__copy__': C++ copies a QQuickGraphicsDevicePrivate::DeviceAndContext whole."""
      return QQuickGraphicsDevicePrivate.DeviceAndContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::DeviceAndContext::DeviceAndContext()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-deviceandcontext.html
      """
      #  QQuickGraphicsDevicePrivate::DeviceAndContext::DeviceAndContext()
      self._noteCreation(
          QQuickGraphicsDevicePrivate.DeviceAndContext,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate16DeviceAndContextC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickGraphicsDevicePrivate.DeviceAndContext,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::DeviceAndContext::DeviceAndContext(const
      QQuickGraphicsDevicePrivate::DeviceAndContext &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-deviceandcontext.html

      Parameters
      ----------

      other : QQuickGraphicsDevicePrivate.DeviceAndContext
        Passed on as a value: Qt reads the C++
        QQuickGraphicsDevicePrivate::DeviceAndContext, which stays Python's
        own.
      """
      #  QQuickGraphicsDevicePrivate::DeviceAndContext::DeviceAndContext(
      #      const QQuickGraphicsDevicePrivate::DeviceAndContext &other)
      self._noteCreation(
          QQuickGraphicsDevicePrivate.DeviceAndContext,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate16DeviceAndContextC1ER'
              'KS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class DeviceObjects(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphicsDevicePrivate::DeviceObjects: a plain
    Python object standing in front of one C++
    QQuickGraphicsDevicePrivate::DeviceObjects.

    C++ hands a QQuickGraphicsDevicePrivate::DeviceObjects around as a copy,
    so every C++ QQuickGraphicsDevicePrivate::DeviceObjects behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphicsDevicePrivate::DeviceObjects yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuickGraphicsDevicePrivate::DeviceObjects that Python can read are
    attributes, 4 in all: 'physicalDevice', 'device', 'queueFamilyIndex',
    'queueIndex'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphicsDevicePrivate::DeviceObjects::~DeviceObjects()':
      the destructor: Python removes its C++
      QQuickGraphicsDevicePrivate::DeviceObjects by it, and has no other use
      for it.
    - Qt's 'writes the data member void *
      QQuickGraphicsDevicePrivate::DeviceObjects::physicalDevice': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void *
      QQuickGraphicsDevicePrivate::DeviceObjects::device': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuickGraphicsDevicePrivate::DeviceObjects is created at the
      first use, not by 'QQuickGraphicsDevicePrivate::DeviceObjects(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphicsDevicePrivate::DeviceObjects back
      gives a copy the ritual made for Python, in a new cute
      QQuickGraphicsDevicePrivate::DeviceObjects.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphicsDevicePrivate::DeviceObjects'

    #  Qt's '~QQuickGraphicsDevicePrivate::DeviceObjects()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickGraphicsDevicePrivate::DeviceObjects behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QQuickGraphicsDevicePrivate13DeviceObjectsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphicsDevicePrivate::DeviceObjects,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    physicalDevice = Field()
    device = Field()
    queueFamilyIndex = Field()
    queueIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @physicalDevice.GET
    def _getPhysicalDevice(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickGraphicsDevicePrivate::DeviceObjects::physicalDevice'.
      """
      #  reads the data member void *
      #      QQuickGraphicsDevicePrivate::DeviceObjects::physicalDevice
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects14physica'
          'lDevice',
      )

    @device.GET
    def _getDevice(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickGraphicsDevicePrivate::DeviceObjects::device'.
      """
      #  reads the data member void *
      #      QQuickGraphicsDevicePrivate::DeviceObjects::device
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects6device',
      )

    @queueFamilyIndex.GET
    def _getQueueFamilyIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickGraphicsDevicePrivate::DeviceObjects::queueFamilyIndex'.
      """
      #  reads the data member int
      #      QQuickGraphicsDevicePrivate::DeviceObjects::queueFamilyIndex
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects16queueFa'
          'milyIndex',
      )

    @queueIndex.GET
    def _getQueueIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickGraphicsDevicePrivate::DeviceObjects::queueIndex'.
      """
      #  reads the data member int
      #      QQuickGraphicsDevicePrivate::DeviceObjects::queueIndex
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects10queueIn'
          'dex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @queueFamilyIndex.SET
    def _setQueueFamilyIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickGraphicsDevicePrivate::DeviceObjects::queueFamilyIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('queueFamilyIndex', value, int)
      #  writes the data member int
      #      QQuickGraphicsDevicePrivate::DeviceObjects::queueFamilyIndex
      self.uglySide.call(
          'ritual_set_27QQuickGraphicsDevicePrivate13DeviceObjects16queueFa'
          'milyIndex',
          value,
      )

    @queueIndex.SET
    def _setQueueIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickGraphicsDevicePrivate::DeviceObjects::queueIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('queueIndex', value, int)
      #  writes the data member int
      #      QQuickGraphicsDevicePrivate::DeviceObjects::queueIndex
      self.uglySide.call(
          'ritual_set_27QQuickGraphicsDevicePrivate13DeviceObjects10queueIn'
          'dex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeviceObjects:
      """
      Gives a new QQuickGraphicsDevicePrivate::DeviceObjects made by Qt's
      copy constructor: a C++ QQuickGraphicsDevicePrivate::DeviceObjects of
      its own, which Python owns, holding what this one holds.
      """
      return QQuickGraphicsDevicePrivate.DeviceObjects(self)

    def __deepcopy__(self, memo: dict) -> DeviceObjects:
      """As '__copy__': C++ copies a QQuickGraphicsDevicePrivate::DeviceObjects whole."""
      return QQuickGraphicsDevicePrivate.DeviceObjects(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::DeviceObjects::DeviceObjects()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-deviceobjects.html
      """
      #  QQuickGraphicsDevicePrivate::DeviceObjects::DeviceObjects()
      self._noteCreation(
          QQuickGraphicsDevicePrivate.DeviceObjects,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate13DeviceObjectsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickGraphicsDevicePrivate.DeviceObjects,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::DeviceObjects::DeviceObjects(const
      QQuickGraphicsDevicePrivate::DeviceObjects &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-deviceobjects.html

      Parameters
      ----------

      other : QQuickGraphicsDevicePrivate.DeviceObjects
        Passed on as a value: Qt reads the C++
        QQuickGraphicsDevicePrivate::DeviceObjects, which stays Python's own.
      """
      #  QQuickGraphicsDevicePrivate::DeviceObjects::DeviceObjects(const
      #      QQuickGraphicsDevicePrivate::DeviceObjects &other)
      self._noteCreation(
          QQuickGraphicsDevicePrivate.DeviceObjects,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate13DeviceObjectsC1ERKS0'
              '_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class PhysicalDevice(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphicsDevicePrivate::PhysicalDevice: a
    plain Python object standing in front of one C++
    QQuickGraphicsDevicePrivate::PhysicalDevice.

    C++ hands a QQuickGraphicsDevicePrivate::PhysicalDevice around as a copy,
    so every C++ QQuickGraphicsDevicePrivate::PhysicalDevice behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphicsDevicePrivate::PhysicalDevice yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuickGraphicsDevicePrivate::PhysicalDevice that Python can read are
    attributes, 1 in all: 'physicalDevice'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphicsDevicePrivate::PhysicalDevice::~PhysicalDevice()':
      the destructor: Python removes its C++
      QQuickGraphicsDevicePrivate::PhysicalDevice by it, and has no other use
      for it.
    - Qt's 'writes the data member void *
      QQuickGraphicsDevicePrivate::PhysicalDevice::physicalDevice': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuickGraphicsDevicePrivate::PhysicalDevice is created at the
      first use, not by 'QQuickGraphicsDevicePrivate::PhysicalDevice(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphicsDevicePrivate::PhysicalDevice back
      gives a copy the ritual made for Python, in a new cute
      QQuickGraphicsDevicePrivate::PhysicalDevice.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphicsDevicePrivate::PhysicalDevice'

    #  Qt's '~QQuickGraphicsDevicePrivate::PhysicalDevice()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickGraphicsDevicePrivate::PhysicalDevice behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QQuickGraphicsDevicePrivate14PhysicalDeviceD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphicsDevicePrivate::PhysicalDevice,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    physicalDevice = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @physicalDevice.GET
    def _getPhysicalDevice(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickGraphicsDevicePrivate::PhysicalDevice::physicalDevice'.
      """
      #  reads the data member void *
      #      QQuickGraphicsDevicePrivate::PhysicalDevice::physicalDevice
      return self.uglySide.call(
          'ritual_get_27QQuickGraphicsDevicePrivate14PhysicalDevice14physic'
          'alDevice',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PhysicalDevice:
      """
      Gives a new QQuickGraphicsDevicePrivate::PhysicalDevice made by Qt's
      copy constructor: a C++ QQuickGraphicsDevicePrivate::PhysicalDevice of
      its own, which Python owns, holding what this one holds.
      """
      return QQuickGraphicsDevicePrivate.PhysicalDevice(self)

    def __deepcopy__(self, memo: dict) -> PhysicalDevice:
      """As '__copy__': C++ copies a QQuickGraphicsDevicePrivate::PhysicalDevice whole."""
      return QQuickGraphicsDevicePrivate.PhysicalDevice(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::PhysicalDevice::PhysicalDevice()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-physicaldevice.html
      """
      #  QQuickGraphicsDevicePrivate::PhysicalDevice::PhysicalDevice()
      self._noteCreation(
          QQuickGraphicsDevicePrivate.PhysicalDevice,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate14PhysicalDeviceC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickGraphicsDevicePrivate.PhysicalDevice,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphicsDevicePrivate::PhysicalDevice::PhysicalDevice(const
      QQuickGraphicsDevicePrivate::PhysicalDevice &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate-physicaldevice.html

      Parameters
      ----------

      other : QQuickGraphicsDevicePrivate.PhysicalDevice
        Passed on as a value: Qt reads the C++
        QQuickGraphicsDevicePrivate::PhysicalDevice, which stays Python's
        own.
      """
      #  QQuickGraphicsDevicePrivate::PhysicalDevice::PhysicalDevice(const
      #      QQuickGraphicsDevicePrivate::PhysicalDevice &other)
      self._noteCreation(
          QQuickGraphicsDevicePrivate.PhysicalDevice,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN27QQuickGraphicsDevicePrivate14PhysicalDeviceC1ERKS'
              '0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickGraphicsDevice)
  @overload(NoneType)
  def get(
      p: Optional[QQuickGraphicsDevice],
  ) -> Optional[QQuickGraphicsDevicePrivate]:
    """
    Calls Qt's 'QQuickGraphicsDevicePrivate
    *QQuickGraphicsDevicePrivate::get(QQuickGraphicsDevice *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate.html#get

    Parameters
    ----------

    p : Optional[QQuickGraphicsDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickGraphicsDevicePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickGraphicsDevicePrivate
    #      *QQuickGraphicsDevicePrivate::get(QQuickGraphicsDevice *p)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickGraphicsDevicePrivate3getEP20QQuickGraphicsDevice',
        CuteMixin._addressOf(p),
    )
    return QQuickGraphicsDevicePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGraphicsDevicePrivate'

  #  Qt's '~QQuickGraphicsDevicePrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickGraphicsDevicePrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQuickGraphicsDevicePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGraphicsDevicePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  ref = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QQuickGraphicsDevicePrivate::ref' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphicsDevicePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QQuickGraphicsDevicePrivate::ref
    address = self.uglySide.call(
        'ritual_get_27QQuickGraphicsDevicePrivate3ref',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QQuickGraphicsDevicePrivate::Type
    QQuickGraphicsDevicePrivate::type'.
    """
    #  reads the data member Type QQuickGraphicsDevicePrivate::type
    return QQuickGraphicsDevicePrivate.Type(self.uglySide.call(
        'ritual_get_27QQuickGraphicsDevicePrivate4type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QQuickGraphicsDevicePrivate::ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QQuickGraphicsDevicePrivate::ref
    self.uglySide.call(
        'ritual_set_27QQuickGraphicsDevicePrivate3ref', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQuickGraphicsDevicePrivate::Type
    QQuickGraphicsDevicePrivate::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickGraphicsDevicePrivate.Type):
      raise TypeException('type', value, QQuickGraphicsDevicePrivate.Type)
    #  writes the data member Type QQuickGraphicsDevicePrivate::type
    self.uglySide.call(
        'ritual_set_27QQuickGraphicsDevicePrivate4type', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickGraphicsDevicePrivate:
    """
    Gives a new QQuickGraphicsDevicePrivate made by Qt's copy constructor: a
    C++ QQuickGraphicsDevicePrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickGraphicsDevicePrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuickGraphicsDevicePrivate:
    """As '__copy__': C++ copies a QQuickGraphicsDevicePrivate whole."""
    return QQuickGraphicsDevicePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGraphicsDevicePrivate::QQuickGraphicsDevicePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate.html
    """
    #  QQuickGraphicsDevicePrivate::QQuickGraphicsDevicePrivate()
    self._noteCreation(QQuickGraphicsDevicePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QQuickGraphicsDevicePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickGraphicsDevicePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGraphicsDevicePrivate::QQuickGraphicsDevicePrivate(const
    QQuickGraphicsDevicePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdeviceprivate.html

    Parameters
    ----------

    other : QQuickGraphicsDevicePrivate
      Passed on as a value: Qt reads the C++ QQuickGraphicsDevicePrivate,
      which stays Python's own.
    """
    #  QQuickGraphicsDevicePrivate::QQuickGraphicsDevicePrivate(const
    #      QQuickGraphicsDevicePrivate &other)
    self._noteCreation(QQuickGraphicsDevicePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QQuickGraphicsDevicePrivateC1ERKS_',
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
