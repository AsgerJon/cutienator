"""
QQuick3DQuaternionAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dquaternionanimation_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DQuaternionAnimation to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQuick import QQuickPropertyAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QQuaternion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuaternion = WAIT['QQuaternion']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DQuaternionAnimation(QQuickPropertyAnimation):
  """
  The cute side of Qt's QQuick3DQuaternionAnimation: a plain Python object
  standing in front of one C++ QQuick3DQuaternionAnimation.

  It is built on the cute 'QQuickPropertyAnimation', as Qt's
  QQuick3DQuaternionAnimation is built on Qt's QQuickPropertyAnimation, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DQuaternionAnimation that has a ritual and
  that Python can call so far, 28 names in all: 'metaObject', 'tr', 'd_func',
  'from_', 'setFrom', 'to', 'setTo', 'type', 'setType', 'fromXRotation',
  'setFromXRotation', 'fromYRotation', 'setFromYRotation', 'fromZRotation',
  'setFromZRotation', 'toXRotation', 'setToXRotation', 'toYRotation',
  'setToYRotation', 'toZRotation', 'setToZRotation', 'typeChanged',
  'fromXRotationChanged', 'fromYRotationChanged', 'fromZRotationChanged',
  'toXRotationChanged', 'toYRotationChanged', 'toZRotationChanged'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DQuaternionAnimation::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuick3DQuaternionAnimation::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuick3DQuaternionAnimationPrivate
    *QQuick3DQuaternionAnimation::d_func() const': takes in Python what
    'QQuick3DQuaternionAnimationPrivate
    *QQuick3DQuaternionAnimation::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DQuaternionAnimation is created at the first use, not by
    'QQuick3DQuaternionAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DQuaternionAnimation.
  - Qt tells when it has removed the C++ QQuick3DQuaternionAnimation. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DQuaternionAnimation, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Type(CuteNum):
    """
    The enum 'QQuick3DQuaternionAnimation::Type' of Qt, with the 2 names Qt
    gives in it.
    """

    Slerp = Kee[int](0)
    Nlerp = Kee[int](1)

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
    Calls Qt's 'QString QQuick3DQuaternionAnimation::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#tr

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
    #  QString QQuick3DQuaternionAnimation::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN27QQuick3DQuaternionAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DQuaternionAnimation'
  #  The signals Qt declares in QQuick3DQuaternionAnimation, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'typeChanged', 'fromXRotationChanged', 'fromYRotationChanged',
      'fromZRotationChanged', 'toXRotationChanged', 'toYRotationChanged',
      'toZRotationChanged',
  )

  #  What C++ makes a QQuick3DQuaternionAnimation of, unasked, where a
  #  QQuick3DQuaternionAnimation is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuick3DQuaternionAnimation is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuick3DQuaternionAnimation Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DQuaternionAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DQuaternionAnimation::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DQuaternionAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def from_(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuick3DQuaternionAnimation::from() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#from

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuick3DQuaternionAnimation::from() const
    address = self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation4fromEv',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteOwning(address)

  def to(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuick3DQuaternionAnimation::to() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#to

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuick3DQuaternionAnimation::to() const
    address = self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation2toEv',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteOwning(address)

  def type(self) -> Type:
    """
    Calls Qt's 'Type QQuick3DQuaternionAnimation::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QQuick3DQuaternionAnimation::type() const
    return QQuick3DQuaternionAnimation.Type(self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation4typeEv',
    ))

  def fromXRotation(self) -> float:
    """
    Calls Qt's 'float QQuick3DQuaternionAnimation::fromXRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#fromXRotation
    """
    #  float QQuick3DQuaternionAnimation::fromXRotation() const
    return self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation13fromXRotationEv',
    )

  def fromYRotation(self) -> float:
    """
    Calls Qt's 'float QQuick3DQuaternionAnimation::fromYRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#fromYRotation
    """
    #  float QQuick3DQuaternionAnimation::fromYRotation() const
    return self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation13fromYRotationEv',
    )

  def fromZRotation(self) -> float:
    """
    Calls Qt's 'float QQuick3DQuaternionAnimation::fromZRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#fromZRotation
    """
    #  float QQuick3DQuaternionAnimation::fromZRotation() const
    return self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation13fromZRotationEv',
    )

  def toXRotation(self) -> float:
    """
    Calls Qt's 'float QQuick3DQuaternionAnimation::toXRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#toXRotation
    """
    #  float QQuick3DQuaternionAnimation::toXRotation() const
    return self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation11toXRotationEv',
    )

  def toYRotation(self) -> float:
    """
    Calls Qt's 'float QQuick3DQuaternionAnimation::toYRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#toYRotation
    """
    #  float QQuick3DQuaternionAnimation::toYRotation() const
    return self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation11toYRotationEv',
    )

  def toZRotation(self) -> float:
    """
    Calls Qt's 'float QQuick3DQuaternionAnimation::toZRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#toZRotation
    """
    #  float QQuick3DQuaternionAnimation::toZRotation() const
    return self.uglySide.call(
        'ritual_ZNK27QQuick3DQuaternionAnimation11toZRotationEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuaternion)
  def setFrom(self, f: QQuaternion) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setFrom(const QQuaternion
    &f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setFrom

    Parameters
    ----------

    f : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void QQuick3DQuaternionAnimation::setFrom(const QQuaternion &f)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation7setFromERK11QQuaternion',
        self._valueOf(f),
    )

  @overload(QQuaternion)
  def setTo(self, t: QQuaternion) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setTo(const QQuaternion
    &t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setTo

    Parameters
    ----------

    t : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void QQuick3DQuaternionAnimation::setTo(const QQuaternion &t)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation5setToERK11QQuaternion',
        self._valueOf(t),
    )

  @overload(Type)
  def setType(self, type: Type) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setType(Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setType

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  void QQuick3DQuaternionAnimation::setType(Type type)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation7setTypeENS_4TypeE',
        type.value,
    )

  @overload(float)
  def setFromXRotation(self, f: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setFromXRotation(float f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setFromXRotation

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::setFromXRotation(float f)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation16setFromXRotationEf', f,
    )

  @overload(float)
  def setFromYRotation(self, f: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setFromYRotation(float f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setFromYRotation

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::setFromYRotation(float f)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation16setFromYRotationEf', f,
    )

  @overload(float)
  def setFromZRotation(self, f: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setFromZRotation(float f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setFromZRotation

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::setFromZRotation(float f)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation16setFromZRotationEf', f,
    )

  @overload(float)
  def setToXRotation(self, f: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setToXRotation(float f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setToXRotation

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::setToXRotation(float f)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation14setToXRotationEf', f,
    )

  @overload(float)
  def setToYRotation(self, f: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setToYRotation(float f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setToYRotation

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::setToYRotation(float f)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation14setToYRotationEf', f,
    )

  @overload(float)
  def setToZRotation(self, f: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::setToZRotation(float f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#setToZRotation

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::setToZRotation(float f)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation14setToZRotationEf', f,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DQuaternionAnimation::QQuick3DQuaternionAnimation(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DQuaternionAnimation::QQuick3DQuaternionAnimation(QObject
    #      *parent)
    self._noteCreation(QQuick3DQuaternionAnimation, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN27QQuick3DQuaternionAnimationC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQuick3DQuaternionAnimationPrivate
    *QQuick3DQuaternionAnimation::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQuick3DQuaternionAnimationPrivate *', as
      a number; None when Qt gave back no address.
    """
    #  QQuick3DQuaternionAnimationPrivate
    #      *QQuick3DQuaternionAnimation::d_func()
    return self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation6d_funcEv',
    )

  @overload(Type)
  def typeChanged(self, type: Type) -> None:
    """
    Calls Qt's 'void
    QQuick3DQuaternionAnimation::typeChanged(QQuick3DQuaternionAnimation::
    Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html#typeChanged

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  void QQuick3DQuaternionAnimation::typeChanged(
    #      QQuick3DQuaternionAnimation::Type type)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation11typeChangedENS_4TypeE',
        type.value,
    )

  @overload(float)
  def fromXRotationChanged(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::fromXRotationChanged(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::fromXRotationChanged(float value)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation20fromXRotationChangedEf',
        value,
    )

  @overload(float)
  def fromYRotationChanged(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::fromYRotationChanged(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::fromYRotationChanged(float value)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation20fromYRotationChangedEf',
        value,
    )

  @overload(float)
  def fromZRotationChanged(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::fromZRotationChanged(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::fromZRotationChanged(float value)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation20fromZRotationChangedEf',
        value,
    )

  @overload(float)
  def toXRotationChanged(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::toXRotationChanged(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::toXRotationChanged(float value)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation18toXRotationChangedEf',
        value,
    )

  @overload(float)
  def toYRotationChanged(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::toYRotationChanged(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::toYRotationChanged(float value)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation18toYRotationChangedEf',
        value,
    )

  @overload(float)
  def toZRotationChanged(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DQuaternionAnimation::toZRotationChanged(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dquaternionanimation.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DQuaternionAnimation::toZRotationChanged(float value)
    self.uglySide.call(
        'ritual_ZN27QQuick3DQuaternionAnimation18toZRotationChangedEf',
        value,
    )
