"""
Qt3DInput::QActionInput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/qactioninput.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QActionInput(Qt3DInput.QAbstractActionInput):
  """
  The cute side of Qt's Qt3DInput::QActionInput: a plain Python object
  standing in front of one C++ Qt3DInput::QActionInput.

  It is built on the cute 'Qt3DInput::QAbstractActionInput', as Qt's
  Qt3DInput::QActionInput is built on Qt's Qt3DInput::QAbstractActionInput,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QActionInput that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'tr', 'sourceDevice',
  'buttons', 'setSourceDevice', 'setButtons', 'sourceDeviceChanged',
  'buttonsChanged', 'd_func'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DInput::QActionInput::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Qt3DInput::QActionInput::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DInput::QActionInput::~QActionInput()': the destructor: Python
    never removes a C++ Qt3DInput::QActionInput.
  - Qt's 'const QActionInputPrivate *Qt3DInput::QActionInput::d_func()
    const': takes in Python what 'QActionInputPrivate
    *Qt3DInput::QActionInput::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DInput::QActionInput is created at the first use, not by
    'Qt3DInput::QActionInput(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QActionInput.
  - Qt tells when it has removed the C++ Qt3DInput::QActionInput. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString Qt3DInput::QActionInput::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DInput::QActionInput::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput12QActionInput2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QActionInput'
  #  The signals Qt declares in Qt3DInput::QActionInput, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('sourceDeviceChanged', 'buttonsChanged')

  #  A C++ Qt3DInput::QActionInput Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QActionInput'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DInput::QActionInput::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DInput::QActionInput::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput12QActionInput10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sourceDevice(self) -> Optional[Qt3DInput.QAbstractPhysicalDevice]:
    """
    Calls Qt's 'QAbstractPhysicalDevice
    *Qt3DInput::QActionInput::sourceDevice() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#sourceDevice

    Returns
    -------

    Optional[Qt3DInput.QAbstractPhysicalDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractPhysicalDevice *Qt3DInput::QActionInput::sourceDevice() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput12QActionInput12sourceDeviceEv',
    )
    return Qt3DInput.QAbstractPhysicalDevice._cuteAt(address)

  def buttons(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> Qt3DInput::QActionInput::buttons() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#buttons

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> Qt3DInput::QActionInput::buttons() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput12QActionInput7buttonsEv',
    )
    return QList[int]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DInput.QAbstractPhysicalDevice'])
  @overload(NoneType)
  def setSourceDevice(
      self,
      sourceDevice: Optional[Qt3DInput.QAbstractPhysicalDevice],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QActionInput::setSourceDevice(QAbstractPhysicalDevice
    *sourceDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#setSourceDevice

    Parameters
    ----------

    sourceDevice : Optional[Qt3DInput.QAbstractPhysicalDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::QActionInput::setSourceDevice(QAbstractPhysicalDevice
    #      *sourceDevice)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput12QActionInput15setSourceDeviceEPNS_23QAbstract'
        'PhysicalDeviceE',
        self._addressOf(sourceDevice),
    )

  @overload(QList[int])
  def setButtons(self, buttons: QList[int]) -> None:
    """
    Calls Qt's 'void Qt3DInput::QActionInput::setButtons(const QList<int>
    &buttons)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#setButtons

    Parameters
    ----------

    buttons : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DInput::QActionInput::setButtons(const QList<int> &buttons)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput12QActionInput10setButtonsERK5QListIiE',
        self._valueOf(buttons),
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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QActionInput::QActionInput(Qt3DCore::QNode *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#QActionInput

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DInput::QActionInput::QActionInput(Qt3DCore::QNode *parent)
    self._noteCreation(QActionInput, lambda: Rituals.callFrom(
        'Qt3DInput',
        'ritual_ZN9Qt3DInput12QActionInputC1EPN8Qt3DCore5QNodeE',
        self._addressOf(parent),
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

  @overload(WAIT['Qt3DInput.QAbstractPhysicalDevice'])
  @overload(NoneType)
  def sourceDeviceChanged(
      self,
      sourceDevice: Optional[Qt3DInput.QAbstractPhysicalDevice],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QActionInput::sourceDeviceChanged(QAbstractPhysicalDevice
    *sourceDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#sourceDeviceChanged

    Parameters
    ----------

    sourceDevice : Optional[Qt3DInput.QAbstractPhysicalDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::QActionInput::sourceDeviceChanged(
    #      QAbstractPhysicalDevice *sourceDevice)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput12QActionInput19sourceDeviceChangedEPNS_23QAbst'
        'ractPhysicalDeviceE',
        self._addressOf(sourceDevice),
    )

  @overload(QList[int])
  def buttonsChanged(self, buttons: QList[int]) -> None:
    """
    Calls Qt's 'void Qt3DInput::QActionInput::buttonsChanged(const QList<int>
    &buttons)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#buttonsChanged

    Parameters
    ----------

    buttons : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DInput::QActionInput::buttonsChanged(const QList<int>
    #      &buttons)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput12QActionInput14buttonsChangedERK5QListIiE',
        self._valueOf(buttons),
    )

  def d_func(self) -> Optional[Qt3DInput.QActionInputPrivate]:
    """
    Calls Qt's 'QActionInputPrivate *Qt3DInput::QActionInput::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-qactioninput.html#d_func

    Returns
    -------

    Optional[Qt3DInput.QActionInputPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QActionInputPrivate *Qt3DInput::QActionInput::d_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput12QActionInput6d_funcEv',
    )
    return Qt3DInput.QActionInputPrivate._cuteAt(address)
