"""
QQuick3DShaderUtilsApplyValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DShaderUtilsApplyValue to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from . import QQuick3DShaderUtilsRenderCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick3DRuntimeRender import QSSGCommand

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DShaderUtilsApplyValue(QQuick3DShaderUtilsRenderCommand):
  """
  The cute side of Qt's QQuick3DShaderUtilsApplyValue: a plain Python object
  standing in front of one C++ QQuick3DShaderUtilsApplyValue.

  It is built on the cute 'QQuick3DShaderUtilsRenderCommand', as Qt's
  QQuick3DShaderUtilsApplyValue is built on Qt's
  QQuick3DShaderUtilsRenderCommand, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DShaderUtilsApplyValue that has a ritual and
  that Python can call so far, 3 names in all: 'metaObject', 'tr',
  'cloneCommand'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuick3DShaderUtilsApplyValue that Python can read are
  attributes, 3 in all: 'command', 'value', 'target'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DShaderUtilsApplyValue::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuick3DShaderUtilsApplyValue::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DShaderUtilsApplyValue::~QQuick3DShaderUtilsApplyValue()':
    the destructor: Python never removes a C++ QQuick3DShaderUtilsApplyValue.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DShaderUtilsApplyValue is created at the first use, not by
    'QQuick3DShaderUtilsApplyValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DShaderUtilsApplyValue.
  - Qt tells when it has removed the C++ QQuick3DShaderUtilsApplyValue. Every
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
    Calls Qt's 'QString QQuick3DShaderUtilsApplyValue::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsapplyvalue.html#tr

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
    #  QString QQuick3DShaderUtilsApplyValue::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN29QQuick3DShaderUtilsApplyValue2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DShaderUtilsApplyValue'

  #  A C++ QQuick3DShaderUtilsApplyValue Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DShaderUtilsApplyValue'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DShaderUtilsApplyValue, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  command = Field()
  value = Field()
  target = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @command.GET
  def _getCommand(self) -> QSSGApplyValue:
    """
    Reads Qt's data member 'QSSGApplyValue
    QQuick3DShaderUtilsApplyValue::command' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DShaderUtilsApplyValue. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGApplyValue
    #      QQuick3DShaderUtilsApplyValue::command
    address = self.uglySide.call(
        'ritual_get_29QQuick3DShaderUtilsApplyValue7command',
    )
    from ..QtQuick3DRuntimeRender import QSSGApplyValue
    return QSSGApplyValue._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> Optional[QVariant]:
    """
    Reads Qt's data member 'QVariant & QQuick3DShaderUtilsApplyValue::value'.
    """
    #  reads the data member QVariant & QQuick3DShaderUtilsApplyValue::value
    address = self.uglySide.call(
        'ritual_get_29QQuick3DShaderUtilsApplyValue5value',
    )
    from ..QtCore import QVariant
    return QVariant._cuteAt(address)

  @target.GET
  def _getTarget(self) -> Optional[QByteArray]:
    """
    Reads Qt's data member 'QByteArray &
    QQuick3DShaderUtilsApplyValue::target'.
    """
    #  reads the data member QByteArray &
    #      QQuick3DShaderUtilsApplyValue::target
    address = self.uglySide.call(
        'ritual_get_29QQuick3DShaderUtilsApplyValue6target',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuick3DShaderUtilsApplyValue::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsapplyvalue.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DShaderUtilsApplyValue::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QQuick3DShaderUtilsApplyValue10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @command.SET
  def _setCommand(self, value: QSSGApplyValue) -> None:
    """
    Writes Qt's data member 'QSSGApplyValue
    QQuick3DShaderUtilsApplyValue::command'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGApplyValue
    if not isinstance(value, QSSGApplyValue):
      raise TypeException('command', value, QSSGApplyValue)
    #  writes the data member QSSGApplyValue
    #      QQuick3DShaderUtilsApplyValue::command
    self.uglySide.call(
        'ritual_set_29QQuick3DShaderUtilsApplyValue7command',
        self._valueOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DShaderUtilsApplyValue::QQuick3DShaderUtilsApplyValue()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsapplyvalue.html
    """
    #  QQuick3DShaderUtilsApplyValue::QQuick3DShaderUtilsApplyValue()
    self._noteCreation(
        QQuick3DShaderUtilsApplyValue, lambda: Rituals.callFrom(
            'QtQuick3D', 'ritual_ZN29QQuick3DShaderUtilsApplyValueC1Ev',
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

  def cloneCommand(self) -> Optional[QSSGCommand]:
    """
    Calls Qt's 'QSSGCommand *QQuick3DShaderUtilsApplyValue::cloneCommand()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsapplyvalue.html#cloneCommand

    Returns
    -------

    Optional[QSSGCommand]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGCommand *QQuick3DShaderUtilsApplyValue::cloneCommand()
    ritual = 'ritual_ZN29QQuick3DShaderUtilsApplyValue12cloneCommandEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN29QQuick3DShaderUtilsApplyValue12cloneCommandEv'
    address = self.uglySide.call(ritual)
    from ..QtQuick3DRuntimeRender import QSSGCommand
    return QSSGCommand._cuteAt(address)
