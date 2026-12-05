"""
QTextToSpeechPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTextToSpeech/6.12.0/QtTextToSpeech/private/qtexttospeech_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QTextToSpeechPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject, QObjectPrivate
from . import QTextToSpeech

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextToSpeechPrivate(QObjectPrivate):
  """
  The cute side of Qt's QTextToSpeechPrivate: a plain Python object standing
  in front of one C++ QTextToSpeechPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QTextToSpeechPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTextToSpeechPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'updateState',
  'disconnectSynthesizeFunctor'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QTextToSpeechPrivate that Python can
  read are attributes, 12 in all: 'q_ptr', 'm_plugin', 'm_providerName',
  'm_metaData', 'm_state', 'm_synthesizeConnection', 'm_slotObject',
  'm_utteranceCounter', 'm_currentUtterance', 'm_storedPitch',
  'm_storedVolume', 'm_storedRate'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTextToSpeech *QTextToSpeechPrivate::q_func() const': takes
    in Python what 'QTextToSpeech *QTextToSpeechPrivate::q_func()' takes.
  - Qt's 'QTextToSpeechPrivate::~QTextToSpeechPrivate()': the destructor:
    Python never removes a C++ QTextToSpeechPrivate.

  What has no ritual
  ------------------

  5 of the 11 functions Qt declares: 3 leans on 'QTextToSpeechPrivate; 2 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ QTextToSpeechPrivate is created at the first use, not by
    'QTextToSpeechPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextToSpeechPrivate.
  - Each name of Qt's QTextToSpeechPrivate that has no cute function yet,
    'loadMeta', 'loadPlugin', 'loadPluginMetadata', 'plugins',
    'setEngineProvider', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextToSpeechPrivate'

  #  What C++ makes a QTextToSpeechPrivate of, unasked, where a
  #  QTextToSpeechPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QTextToSpeechPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTextToSpeech',)

  #  A C++ QTextToSpeechPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTextToSpeechPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextToSpeechPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_plugin = Field()
  m_providerName = Field()
  m_metaData = Field()
  m_state = Field()
  m_synthesizeConnection = Field()
  m_slotObject = Field()
  m_utteranceCounter = Field()
  m_currentUtterance = Field()
  m_storedPitch = Field()
  m_storedVolume = Field()
  m_storedRate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QTextToSpeech]:
    """
    Reads Qt's data member 'QTextToSpeech * QTextToSpeechPrivate::q_ptr'.
    """
    #  reads the data member QTextToSpeech * QTextToSpeechPrivate::q_ptr
    address = self.uglySide.call('ritual_get_20QTextToSpeechPrivate5q_ptr')
    return QTextToSpeech._cuteAt(address)

  @m_plugin.GET
  def _getM_plugin(self) -> Optional[QTextToSpeechPlugin]:
    """
    Reads Qt's data member 'QTextToSpeechPlugin *
    QTextToSpeechPrivate::m_plugin'.
    """
    #  reads the data member QTextToSpeechPlugin *
    #      QTextToSpeechPrivate::m_plugin
    address = self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate8m_plugin',
    )
    from . import QTextToSpeechPlugin
    return QTextToSpeechPlugin._cuteAt(address)

  @m_providerName.GET
  def _getM_providerName(self) -> str:
    """
    Reads Qt's data member 'QString QTextToSpeechPrivate::m_providerName'.
    """
    #  reads the data member QString QTextToSpeechPrivate::m_providerName
    return self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate14m_providerName',
    )

  @m_metaData.GET
  def _getM_metaData(self) -> QCborMap:
    """
    Reads Qt's data member 'QCborMap QTextToSpeechPrivate::m_metaData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextToSpeechPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QCborMap QTextToSpeechPrivate::m_metaData
    address = self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate10m_metaData',
    )
    from ..QtCore import QCborMap
    return QCborMap._cuteInside(address, self)

  @m_state.GET
  def _getM_state(self) -> QTextToSpeech.State:
    """
    Reads Qt's data member 'QTextToSpeech::State
    QTextToSpeechPrivate::m_state'.
    """
    #  reads the data member QTextToSpeech::State
    #      QTextToSpeechPrivate::m_state
    return QTextToSpeech.State(self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate7m_state',
    ))

  @m_synthesizeConnection.GET
  def _getM_synthesizeConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QTextToSpeechPrivate::m_synthesizeConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QTextToSpeechPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QTextToSpeechPrivate::m_synthesizeConnection
    address = self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate22m_synthesizeConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_slotObject.GET
  def _getM_slotObject(self) -> Optional[QtPrivate.QSlotObjectBase]:
    """
    Reads Qt's data member 'QtPrivate::QSlotObjectBase *
    QTextToSpeechPrivate::m_slotObject'.
    """
    #  reads the data member QtPrivate::QSlotObjectBase *
    #      QTextToSpeechPrivate::m_slotObject
    address = self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate12m_slotObject',
    )
    return QtPrivate.QSlotObjectBase._cuteAt(address)

  @m_utteranceCounter.GET
  def _getM_utteranceCounter(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QTextToSpeechPrivate::m_utteranceCounter'.
    """
    #  reads the data member qsizetype
    #      QTextToSpeechPrivate::m_utteranceCounter
    return self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate18m_utteranceCounter',
    )

  @m_currentUtterance.GET
  def _getM_currentUtterance(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QTextToSpeechPrivate::m_currentUtterance'.
    """
    #  reads the data member qsizetype
    #      QTextToSpeechPrivate::m_currentUtterance
    return self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate18m_currentUtterance',
    )

  @m_storedPitch.GET
  def _getM_storedPitch(self) -> float:
    """
    Reads Qt's data member 'double QTextToSpeechPrivate::m_storedPitch'.
    """
    #  reads the data member double QTextToSpeechPrivate::m_storedPitch
    return self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate13m_storedPitch',
    )

  @m_storedVolume.GET
  def _getM_storedVolume(self) -> float:
    """
    Reads Qt's data member 'double QTextToSpeechPrivate::m_storedVolume'.
    """
    #  reads the data member double QTextToSpeechPrivate::m_storedVolume
    return self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate14m_storedVolume',
    )

  @m_storedRate.GET
  def _getM_storedRate(self) -> float:
    """
    Reads Qt's data member 'double QTextToSpeechPrivate::m_storedRate'.
    """
    #  reads the data member double QTextToSpeechPrivate::m_storedRate
    return self.uglySide.call(
        'ritual_get_20QTextToSpeechPrivate12m_storedRate',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QTextToSpeech) -> None:
    """
    Writes Qt's data member 'QTextToSpeech * QTextToSpeechPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QTextToSpeech, NoneType)):
      raise TypeException('q_ptr', value, QTextToSpeech, NoneType)
    #  writes the data member QTextToSpeech * QTextToSpeechPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate5q_ptr', self._addressOf(value),
    )

  @m_plugin.SET
  def _setM_plugin(self, value: QTextToSpeechPlugin) -> None:
    """
    Writes Qt's data member 'QTextToSpeechPlugin *
    QTextToSpeechPrivate::m_plugin'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextToSpeechPlugin
    if not isinstance(value, (QTextToSpeechPlugin, NoneType)):
      raise TypeException('m_plugin', value, QTextToSpeechPlugin, NoneType)
    #  writes the data member QTextToSpeechPlugin *
    #      QTextToSpeechPrivate::m_plugin
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate8m_plugin', self._addressOf(value),
    )

  @m_providerName.SET
  def _setM_providerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextToSpeechPrivate::m_providerName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_providerName', value, str)
    #  writes the data member QString QTextToSpeechPrivate::m_providerName
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate14m_providerName', value,
    )

  @m_metaData.SET
  def _setM_metaData(self, value: QCborMap) -> None:
    """
    Writes Qt's data member 'QCborMap QTextToSpeechPrivate::m_metaData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QCborMap
    if not isinstance(value, QCborMap):
      raise TypeException('m_metaData', value, QCborMap)
    #  writes the data member QCborMap QTextToSpeechPrivate::m_metaData
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate10m_metaData',
        self._valueOf(value),
    )

  @m_state.SET
  def _setM_state(self, value: QTextToSpeech.State) -> None:
    """
    Writes Qt's data member 'QTextToSpeech::State
    QTextToSpeechPrivate::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextToSpeech.State):
      raise TypeException('m_state', value, QTextToSpeech.State)
    #  writes the data member QTextToSpeech::State
    #      QTextToSpeechPrivate::m_state
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate7m_state', value.value,
    )

  @m_synthesizeConnection.SET
  def _setM_synthesizeConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QTextToSpeechPrivate::m_synthesizeConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_synthesizeConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QTextToSpeechPrivate::m_synthesizeConnection
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate22m_synthesizeConnection',
        self._valueOf(value),
    )

  @m_slotObject.SET
  def _setM_slotObject(self, value: QtPrivate.QSlotObjectBase) -> None:
    """
    Writes Qt's data member 'QtPrivate::QSlotObjectBase *
    QTextToSpeechPrivate::m_slotObject'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QSlotObjectBase, NoneType)):
      raise TypeException(
          'm_slotObject', value, QtPrivate.QSlotObjectBase, NoneType)
    #  writes the data member QtPrivate::QSlotObjectBase *
    #      QTextToSpeechPrivate::m_slotObject
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate12m_slotObject',
        self._addressOf(value, 'QtPrivate::QSlotObjectBase'),
    )

  @m_utteranceCounter.SET
  def _setM_utteranceCounter(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QTextToSpeechPrivate::m_utteranceCounter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_utteranceCounter', value, int)
    #  writes the data member qsizetype
    #      QTextToSpeechPrivate::m_utteranceCounter
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate18m_utteranceCounter', value,
    )

  @m_currentUtterance.SET
  def _setM_currentUtterance(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QTextToSpeechPrivate::m_currentUtterance'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentUtterance', value, int)
    #  writes the data member qsizetype
    #      QTextToSpeechPrivate::m_currentUtterance
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate18m_currentUtterance', value,
    )

  @m_storedPitch.SET
  def _setM_storedPitch(self, value: float) -> None:
    """
    Writes Qt's data member 'double QTextToSpeechPrivate::m_storedPitch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_storedPitch', value, int, float)
    #  writes the data member double QTextToSpeechPrivate::m_storedPitch
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate13m_storedPitch', value,
    )

  @m_storedVolume.SET
  def _setM_storedVolume(self, value: float) -> None:
    """
    Writes Qt's data member 'double QTextToSpeechPrivate::m_storedVolume'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_storedVolume', value, int, float)
    #  writes the data member double QTextToSpeechPrivate::m_storedVolume
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate14m_storedVolume', value,
    )

  @m_storedRate.SET
  def _setM_storedRate(self, value: float) -> None:
    """
    Writes Qt's data member 'double QTextToSpeechPrivate::m_storedRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_storedRate', value, int, float)
    #  writes the data member double QTextToSpeechPrivate::m_storedRate
    self.uglySide.call(
        'ritual_set_20QTextToSpeechPrivate12m_storedRate', value,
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

  @overload(QTextToSpeech)
  @overload(NoneType)
  def __init__(self, speech: Optional[QTextToSpeech]) -> None:
    """
    Notes what was given, for Qt's
    'QTextToSpeechPrivate::QTextToSpeechPrivate(QTextToSpeech *speech)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechprivate.html#QTextToSpeechPrivate

    Parameters
    ----------

    speech : Optional[QTextToSpeech]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTextToSpeechPrivate::QTextToSpeechPrivate(QTextToSpeech *speech)
    self._noteCreation(QTextToSpeechPrivate, lambda: Rituals.callFrom(
        'QtTextToSpeech',
        'ritual_ZN20QTextToSpeechPrivateC1EP13QTextToSpeech',
        self._addressOf(speech),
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

  def q_func(self) -> Optional[QTextToSpeech]:
    """
    Calls Qt's 'QTextToSpeech *QTextToSpeechPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechprivate.html#q_func

    Returns
    -------

    Optional[QTextToSpeech]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextToSpeech *QTextToSpeechPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QTextToSpeechPrivate6q_funcEv')
    return QTextToSpeech._cuteAt(address)

  @overload(QTextToSpeech.State)
  def updateState(self, newState: QTextToSpeech.State) -> None:
    """
    Calls Qt's 'void QTextToSpeechPrivate::updateState(QTextToSpeech::State
    newState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechprivate.html#updateState

    Parameters
    ----------

    newState : QTextToSpeech.State
      Passed on as its number.
    """
    #  void QTextToSpeechPrivate::updateState(QTextToSpeech::State newState)
    self.uglySide.call(
        'ritual_ZN20QTextToSpeechPrivate11updateStateEN13QTextToSpeech5Stat'
        'eE',
        newState.value,
    )

  def disconnectSynthesizeFunctor(self) -> None:
    """
    Calls Qt's 'void QTextToSpeechPrivate::disconnectSynthesizeFunctor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechprivate.html
    """
    #  void QTextToSpeechPrivate::disconnectSynthesizeFunctor()
    self.uglySide.call(
        'ritual_ZN20QTextToSpeechPrivate27disconnectSynthesizeFunctorEv',
    )

  @staticmethod
  def loadMeta(*__, **_) -> Never:
    """
    Qt's 'bool QTextToSpeechPrivate::loadMeta()': leans on
    'QTextToSpeechPrivate::m_mutex', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QTextToSpeechPrivate.loadMeta' has no cute function yet. Qt's "
        "'bool QTextToSpeechPrivate::loadMeta()': leans on "
        "'QTextToSpeechPrivate::m_mutex', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def loadPlugin(*__, **_) -> Never:
    """
    Qt's 'void QTextToSpeechPrivate::loadPlugin()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'loader'.
    """
    raise NotImplementedError(
        "'QTextToSpeechPrivate.loadPlugin' has no cute function yet. Qt's "
        "'void QTextToSpeechPrivate::loadPlugin()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'loader'.")

  @staticmethod
  def loadPluginMetadata(*__, **_) -> Never:
    """
    Qt's 'void QTextToSpeechPrivate::loadPluginMetadata(QMultiHash<QString,
    QCborMap> &list)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'loader'.
    """
    raise NotImplementedError(
        "'QTextToSpeechPrivate.loadPluginMetadata' has no cute function "
        "yet. Qt's 'void "
        "QTextToSpeechPrivate::loadPluginMetadata(QMultiHash<QString, "
        "QCborMap> &list)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'loader'.")

  @staticmethod
  def plugins(*__, **_) -> Never:
    """
    Qt's 'QMultiHash<QString, QCborMap> QTextToSpeechPrivate::plugins(bool
    reload)': leans on 'QTextToSpeechPrivate::m_mutex', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QTextToSpeechPrivate.plugins' has no cute function yet. Qt's "
        "'QMultiHash<QString, QCborMap> QTextToSpeechPrivate::plugins(bool "
        "reload)': leans on 'QTextToSpeechPrivate::m_mutex', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setEngineProvider(*__, **_) -> Never:
    """
    Qt's 'void QTextToSpeechPrivate::setEngineProvider(const QString &engine,
    const QVariantMap &params)': leans on 'QTextToSpeechPrivate::m_mutex',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QTextToSpeechPrivate.setEngineProvider' has no cute function yet. "
        "Qt's 'void QTextToSpeechPrivate::setEngineProvider(const QString "
        "&engine, const QVariantMap &params)': leans on "
        "'QTextToSpeechPrivate::m_mutex', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
