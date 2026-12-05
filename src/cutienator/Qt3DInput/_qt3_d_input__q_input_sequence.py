"""
Qt3DInput::QInputSequence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/qinputsequence.h, Qt 6.12.0. Changes made here are lost.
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


class QInputSequence(Qt3DInput.QAbstractActionInput):
  """
  The cute side of Qt's Qt3DInput::QInputSequence: a plain Python object
  standing in front of one C++ Qt3DInput::QInputSequence.

  It is built on the cute 'Qt3DInput::QAbstractActionInput', as Qt's
  Qt3DInput::QInputSequence is built on Qt's Qt3DInput::QAbstractActionInput,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QInputSequence that has a ritual and that
  Python can call so far, 12 names in all: 'metaObject', 'tr', 'timeout',
  'buttonInterval', 'addSequence', 'removeSequence', 'sequences',
  'setTimeout', 'setButtonInterval', 'timeoutChanged',
  'buttonIntervalChanged', 'd_func'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DInput::QInputSequence::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DInput::QInputSequence::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DInput::QInputSequence::~QInputSequence()': the destructor:
    Python never removes a C++ Qt3DInput::QInputSequence.
  - Qt's 'const QInputSequencePrivate *Qt3DInput::QInputSequence::d_func()
    const': takes in Python what 'QInputSequencePrivate
    *Qt3DInput::QInputSequence::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DInput::QInputSequence is created at the first use, not by
    'Qt3DInput::QInputSequence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QInputSequence.
  - Qt tells when it has removed the C++ Qt3DInput::QInputSequence. Every
    call on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString Qt3DInput::QInputSequence::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#tr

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
    #  QString Qt3DInput::QInputSequence::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput14QInputSequence2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QInputSequence'
  #  The signals Qt declares in Qt3DInput::QInputSequence, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('timeoutChanged', 'buttonIntervalChanged')

  #  A C++ Qt3DInput::QInputSequence Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QInputSequence'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DInput::QInputSequence::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DInput::QInputSequence::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput14QInputSequence10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def timeout(self) -> int:
    """
    Calls Qt's 'int Qt3DInput::QInputSequence::timeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#timeout
    """
    #  int Qt3DInput::QInputSequence::timeout() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput14QInputSequence7timeoutEv',
    )

  def buttonInterval(self) -> int:
    """
    Calls Qt's 'int Qt3DInput::QInputSequence::buttonInterval() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#buttonInterval
    """
    #  int Qt3DInput::QInputSequence::buttonInterval() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput14QInputSequence14buttonIntervalEv',
    )

  def sequences(self) -> QList[Qt3DInput.QAbstractActionInput]:
    """
    Calls Qt's 'QList<QAbstractActionInput *>
    Qt3DInput::QInputSequence::sequences() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#sequences

    Returns
    -------

    QList[Qt3DInput.QAbstractActionInput]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstractActionInput *> Qt3DInput::QInputSequence::sequences()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput14QInputSequence9sequencesEv',
    )
    return QList[Qt3DInput.QAbstractActionInput]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setTimeout(self, timeout: int) -> None:
    """
    Calls Qt's 'void Qt3DInput::QInputSequence::setTimeout(int timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#setTimeout

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  void Qt3DInput::QInputSequence::setTimeout(int timeout)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput14QInputSequence10setTimeoutEi', timeout,
    )

  @overload(int)
  def setButtonInterval(self, buttonInterval: int) -> None:
    """
    Calls Qt's 'void Qt3DInput::QInputSequence::setButtonInterval(int
    buttonInterval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#setButtonInterval

    Parameters
    ----------

    buttonInterval : int
      Passed on as it is.
    """
    #  void Qt3DInput::QInputSequence::setButtonInterval(int buttonInterval)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput14QInputSequence17setButtonIntervalEi',
        buttonInterval,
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
    'Qt3DInput::QInputSequence::QInputSequence(Qt3DCore::QNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#QInputSequence

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DInput::QInputSequence::QInputSequence(Qt3DCore::QNode *parent)
    self._noteCreation(QInputSequence, lambda: Rituals.callFrom(
        'Qt3DInput',
        'ritual_ZN9Qt3DInput14QInputSequenceC1EPN8Qt3DCore5QNodeE',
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

  @overload(Qt3DInput.QAbstractActionInput)
  @overload(NoneType)
  def addSequence(
      self,
      input: Optional[Qt3DInput.QAbstractActionInput],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QInputSequence::addSequence(QAbstractActionInput *input)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#addSequence

    Parameters
    ----------

    input : Optional[Qt3DInput.QAbstractActionInput]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::QInputSequence::addSequence(QAbstractActionInput
    #      *input)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput14QInputSequence11addSequenceEPNS_20QAbstractAc'
        'tionInputE',
        self._addressOf(input),
    )

  @overload(Qt3DInput.QAbstractActionInput)
  @overload(NoneType)
  def removeSequence(
      self,
      input: Optional[Qt3DInput.QAbstractActionInput],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QInputSequence::removeSequence(QAbstractActionInput *input)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#removeSequence

    Parameters
    ----------

    input : Optional[Qt3DInput.QAbstractActionInput]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::QInputSequence::removeSequence(QAbstractActionInput
    #      *input)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput14QInputSequence14removeSequenceEPNS_20QAbstrac'
        'tActionInputE',
        self._addressOf(input),
    )

  @overload(int)
  def timeoutChanged(self, timeout: int) -> None:
    """
    Calls Qt's 'void Qt3DInput::QInputSequence::timeoutChanged(int timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#timeoutChanged

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  void Qt3DInput::QInputSequence::timeoutChanged(int timeout)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput14QInputSequence14timeoutChangedEi', timeout,
    )

  @overload(int)
  def buttonIntervalChanged(self, buttonInterval: int) -> None:
    """
    Calls Qt's 'void Qt3DInput::QInputSequence::buttonIntervalChanged(int
    buttonInterval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html

    Parameters
    ----------

    buttonInterval : int
      Passed on as it is.
    """
    #  void Qt3DInput::QInputSequence::buttonIntervalChanged(int
    #      buttonInterval)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput14QInputSequence21buttonIntervalChangedEi',
        buttonInterval,
    )

  def d_func(self) -> Optional[Qt3DInput.QInputSequencePrivate]:
    """
    Calls Qt's 'QInputSequencePrivate *Qt3DInput::QInputSequence::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequence.html#d_func

    Returns
    -------

    Optional[Qt3DInput.QInputSequencePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputSequencePrivate *Qt3DInput::QInputSequence::d_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput14QInputSequence6d_funcEv',
    )
    return Qt3DInput.QInputSequencePrivate._cuteAt(address)
