"""
Qt3DAnimation::QCallbackMapping binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/qcallbackmapping.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCallbackMapping(Qt3DAnimation.QAbstractChannelMapping):
  """
  The cute side of Qt's Qt3DAnimation::QCallbackMapping: a plain Python
  object standing in front of one C++ Qt3DAnimation::QCallbackMapping.

  It is built on the cute 'Qt3DAnimation::QAbstractChannelMapping', as Qt's
  Qt3DAnimation::QCallbackMapping is built on Qt's
  Qt3DAnimation::QAbstractChannelMapping, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QCallbackMapping that has a ritual
  and that Python can call so far, 8 names in all: 'metaObject', 'tr',
  'channelName', 'callback', 'setCallback', 'setChannelName',
  'channelNameChanged', 'd_func'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DAnimation::QCallbackMapping::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int Qt3DAnimation::QCallbackMapping::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DAnimation::QCallbackMapping::~QCallbackMapping()': the
    destructor: Python never removes a C++ Qt3DAnimation::QCallbackMapping.
  - Qt's 'const QCallbackMappingPrivate
    *Qt3DAnimation::QCallbackMapping::d_func() const': takes in Python what
    'QCallbackMappingPrivate *Qt3DAnimation::QCallbackMapping::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QCallbackMapping is created at the first use, not
    by 'Qt3DAnimation::QCallbackMapping(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QCallbackMapping.
  - Qt tells when it has removed the C++ Qt3DAnimation::QCallbackMapping.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString Qt3DAnimation::QCallbackMapping::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html#tr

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
    #  QString Qt3DAnimation::QCallbackMapping::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation16QCallbackMapping2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QCallbackMapping'
  #  The signals Qt declares in Qt3DAnimation::QCallbackMapping, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('channelNameChanged',)

  #  A C++ Qt3DAnimation::QCallbackMapping Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QCallbackMapping'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DAnimation::QCallbackMapping::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DAnimation::QCallbackMapping::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation16QCallbackMapping10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def channelName(self) -> str:
    """
    Calls Qt's 'QString Qt3DAnimation::QCallbackMapping::channelName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html#channelName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DAnimation::QCallbackMapping::channelName() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation16QCallbackMapping11channelNameEv',
    )

  def callback(self) -> Optional[Qt3DAnimation.QAnimationCallback]:
    """
    Calls Qt's 'QAnimationCallback
    *Qt3DAnimation::QCallbackMapping::callback() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html#callback

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationCallback]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationCallback *Qt3DAnimation::QCallbackMapping::callback() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation16QCallbackMapping8callbackEv',
    )
    return Qt3DAnimation.QAnimationCallback._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, WAIT['Qt3DAnimation.QAnimationCallback'])
  @overload(int, NoneType)
  @overload(
      int, WAIT['Qt3DAnimation.QAnimationCallback'],
      Qt3DAnimation.QAnimationCallback.Flags,
  )
  @overload(int, NoneType, Qt3DAnimation.QAnimationCallback.Flags)
  def setCallback(
      self,
      type: int,
      callback: Optional[Qt3DAnimation.QAnimationCallback],
      flags: Qt3DAnimation.QAnimationCallback.Flags = (
          Qt3DAnimation.QAnimationCallback.Flags.OnOwningThread),
  ) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QCallbackMapping::setCallback(int type,
    QAnimationCallback *callback, QAnimationCallback::Flags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html#setCallback

    Parameters
    ----------

    type : int
      Passed on as it is.

    callback : Optional[Qt3DAnimation.QAnimationCallback]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : Qt3DAnimation.QAnimationCallback.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt3DAnimation.QAnimationCallback.Flags.OnOwningThread.
    """
    #  void Qt3DAnimation::QCallbackMapping::setCallback(int type,
    #      QAnimationCallback *callback, QAnimationCallback::Flags flags)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation16QCallbackMapping11setCallbackEiPNS_18QAn'
        'imationCallbackE6QFlagsINS1_4FlagEE',
        type, self._addressOf(callback), flags.value,
    )

  @overload(str)
  def setChannelName(self, channelName: str) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QCallbackMapping::setChannelName(const
    QString &channelName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html#setChannelName

    Parameters
    ----------

    channelName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DAnimation::QCallbackMapping::setChannelName(const QString
    #      &channelName)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation16QCallbackMapping14setChannelNameERK7QStr'
        'ing',
        channelName,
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
    'Qt3DAnimation::QCallbackMapping::QCallbackMapping(Qt3DCore::QNode
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DAnimation::QCallbackMapping::QCallbackMapping(Qt3DCore::QNode
    #      *parent)
    self._noteCreation(QCallbackMapping, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation16QCallbackMappingC1EPN8Qt3DCore5QNodeE',
        self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DAnimation.QCallbackMappingPrivate'])
  @overload(WAIT['Qt3DAnimation.QCallbackMappingPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DAnimation.QCallbackMappingPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DAnimation.QCallbackMappingPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QCallbackMapping::QCallbackMapping(
    QCallbackMappingPrivate &dd, Qt3DCore::QNode *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html

    Parameters
    ----------

    dd : Qt3DAnimation.QCallbackMappingPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DAnimation::QCallbackMapping::QCallbackMapping(
    #      QCallbackMappingPrivate &dd, Qt3DCore::QNode *parent)
    self._noteCreation(QCallbackMapping, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation16QCallbackMappingC1ERNS_23QCallbackMappin'
        'gPrivateEPN8Qt3DCore5QNodeE',
        self._addressOf(dd), self._addressOf(parent),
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

  @overload(str)
  def channelNameChanged(self, channelName: str) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QCallbackMapping::channelNameChanged(QString
    channelName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html

    Parameters
    ----------

    channelName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DAnimation::QCallbackMapping::channelNameChanged(QString
    #      channelName)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation16QCallbackMapping18channelNameChangedE7QS'
        'tring',
        channelName,
    )

  def d_func(self) -> Optional[Qt3DAnimation.QCallbackMappingPrivate]:
    """
    Calls Qt's 'QCallbackMappingPrivate
    *Qt3DAnimation::QCallbackMapping::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmapping.html#d_func

    Returns
    -------

    Optional[Qt3DAnimation.QCallbackMappingPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCallbackMappingPrivate *Qt3DAnimation::QCallbackMapping::d_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation16QCallbackMapping6d_funcEv',
    )
    return Qt3DAnimation.QCallbackMappingPrivate._cuteAt(address)
