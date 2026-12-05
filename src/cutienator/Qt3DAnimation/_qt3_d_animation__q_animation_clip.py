"""
Qt3DAnimation::QAnimationClip binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/qanimationclip.h, Qt 6.12.0. Changes made here are lost.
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


class QAnimationClip(Qt3DAnimation.QAbstractAnimationClip):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationClip: a plain Python object
  standing in front of one C++ Qt3DAnimation::QAnimationClip.

  It is built on the cute 'Qt3DAnimation::QAbstractAnimationClip', as Qt's
  Qt3DAnimation::QAnimationClip is built on Qt's
  Qt3DAnimation::QAbstractAnimationClip, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAnimationClip that has a ritual and
  that Python can call so far, 6 names in all: 'metaObject', 'tr',
  'clipData', 'setClipData', 'clipDataChanged', 'd_func'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DAnimation::QAnimationClip::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int Qt3DAnimation::QAnimationClip::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DAnimation::QAnimationClip::~QAnimationClip()': the destructor:
    Python never removes a C++ Qt3DAnimation::QAnimationClip.
  - Qt's 'const QAnimationClipPrivate
    *Qt3DAnimation::QAnimationClip::d_func() const': takes in Python what
    'QAnimationClipPrivate *Qt3DAnimation::QAnimationClip::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationClip is created at the first use, not by
    'Qt3DAnimation::QAnimationClip(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAnimationClip.
  - Qt tells when it has removed the C++ Qt3DAnimation::QAnimationClip. Every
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
    Calls Qt's 'QString Qt3DAnimation::QAnimationClip::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#tr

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
    #  QString Qt3DAnimation::QAnimationClip::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation14QAnimationClip2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAnimationClip'
  #  The signals Qt declares in Qt3DAnimation::QAnimationClip, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('clipDataChanged',)

  #  What C++ makes a Qt3DAnimation::QAnimationClip of, unasked, where a
  #  Qt3DAnimation::QAnimationClip is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a Qt3DAnimation::QAnimationClip is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt3DAnimation.QAnimationClipPrivate',)

  #  A C++ Qt3DAnimation::QAnimationClip Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAnimationClip'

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
    *Qt3DAnimation::QAnimationClip::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DAnimation::QAnimationClip::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation14QAnimationClip10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def clipData(self) -> Qt3DAnimation.QAnimationClipData:
    """
    Calls Qt's 'Qt3DAnimation::QAnimationClipData
    Qt3DAnimation::QAnimationClip::clipData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#clipData

    Returns
    -------

    Qt3DAnimation.QAnimationClipData
      A new cute Qt3DAnimation::QAnimationClipData around the copy Qt gave
      back. Python owns it.
    """
    #  Qt3DAnimation::QAnimationClipData
    #      Qt3DAnimation::QAnimationClip::clipData() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation14QAnimationClip8clipDataEv',
    )
    return Qt3DAnimation.QAnimationClipData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DAnimation.QAnimationClipData'])
  def setClipData(self, clipData: Qt3DAnimation.QAnimationClipData) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QAnimationClip::setClipData(const
    Qt3DAnimation::QAnimationClipData &clipData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#setClipData

    Parameters
    ----------

    clipData : Qt3DAnimation.QAnimationClipData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAnimationClipData, which stays Python's own.
    """
    #  void Qt3DAnimation::QAnimationClip::setClipData(const
    #      Qt3DAnimation::QAnimationClipData &clipData)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation14QAnimationClip11setClipDataERKNS_18QAnim'
        'ationClipDataE',
        self._valueOf(clipData),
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
    'Qt3DAnimation::QAnimationClip::QAnimationClip(Qt3DCore::QNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#QAnimationClip

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DAnimation::QAnimationClip::QAnimationClip(Qt3DCore::QNode *parent)
    self._noteCreation(QAnimationClip, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation14QAnimationClipC1EPN8Qt3DCore5QNodeE',
        self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DAnimation.QAnimationClipPrivate'])
  @overload(WAIT['Qt3DAnimation.QAnimationClipPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DAnimation.QAnimationClipPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DAnimation.QAnimationClipPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAnimationClip::QAnimationClip(QAnimationClipPrivate &dd,
    Qt3DCore::QNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#QAnimationClip

    Parameters
    ----------

    dd : Qt3DAnimation.QAnimationClipPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DAnimation::QAnimationClip::QAnimationClip(QAnimationClipPrivate
    #      &dd, Qt3DCore::QNode *parent)
    self._noteCreation(QAnimationClip, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation14QAnimationClipC1ERNS_21QAnimationClipPri'
        'vateEPN8Qt3DCore5QNodeE',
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

  @overload(WAIT['Qt3DAnimation.QAnimationClipData'])
  def clipDataChanged(
      self,
      clipData: Qt3DAnimation.QAnimationClipData,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QAnimationClip::clipDataChanged(Qt3DAnimation::
    QAnimationClipData clipData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#clipDataChanged

    Parameters
    ----------

    clipData : Qt3DAnimation.QAnimationClipData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAnimationClipData, which stays Python's own.
    """
    #  void Qt3DAnimation::QAnimationClip::clipDataChanged(Qt3DAnimation::
    #      QAnimationClipData clipData)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation14QAnimationClip15clipDataChangedENS_18QAn'
        'imationClipDataE',
        self._valueOf(clipData),
    )

  def d_func(self) -> Optional[Qt3DAnimation.QAnimationClipPrivate]:
    """
    Calls Qt's 'QAnimationClipPrivate
    *Qt3DAnimation::QAnimationClip::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclip.html#d_func

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationClipPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationClipPrivate *Qt3DAnimation::QAnimationClip::d_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation14QAnimationClip6d_funcEv',
    )
    return Qt3DAnimation.QAnimationClipPrivate._cuteAt(address)
