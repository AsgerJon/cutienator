"""
QSSGBindShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGBindShader to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']


class QSSGBindShader(QSSGCommand):
  """
  The cute side of Qt's QSSGBindShader: a plain Python object standing in
  front of one C++ QSSGBindShader.

  It is built on the cute 'QSSGCommand', as Qt's QSSGBindShader is built on
  Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGBindShader around as a copy, so every C++ QSSGBindShader
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGBindShader that has a ritual and that Python can
  call so far, 1 name in all: 'addDebug'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QSSGBindShader that Python
  can read are attributes, 1 in all: 'm_shaderPathKey'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGBindShader::~QSSGBindShader()': the destructor: Python removes
    its C++ QSSGBindShader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGBindShader is created at the first use, not by
    'QSSGBindShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGBindShader back gives a copy the ritual made for
    Python, in a new cute QSSGBindShader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBindShader'

  #  What C++ makes a QSSGBindShader of, unasked, where a QSSGBindShader is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSSGBindShader is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QSSGBindShader()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGBindShader behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QSSGBindShaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGBindShader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_shaderPathKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderPathKey.GET
  def _getM_shaderPathKey(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGBindShader::m_shaderPathKey' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGBindShader. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray QSSGBindShader::m_shaderPathKey
    address = self.uglySide.call(
        'ritual_get_14QSSGBindShader15m_shaderPathKey',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderPathKey.SET
  def _setM_shaderPathKey(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGBindShader::m_shaderPathKey'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_shaderPathKey', value, QByteArray)
    #  writes the data member QByteArray QSSGBindShader::m_shaderPathKey
    self.uglySide.call(
        'ritual_set_14QSSGBindShader15m_shaderPathKey', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGBindShader:
    """
    Gives a new QSSGBindShader made by Qt's copy constructor: a C++
    QSSGBindShader of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGBindShader(self)

  def __deepcopy__(self, memo: dict) -> QSSGBindShader:
    """As '__copy__': C++ copies a QSSGBindShader whole."""
    return QSSGBindShader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def __init__(self, inShaderPathKey: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'QSSGBindShader::QSSGBindShader(const
    QByteArray &inShaderPathKey)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindshader.html#QSSGBindShader

    Parameters
    ----------

    inShaderPathKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QSSGBindShader::QSSGBindShader(const QByteArray &inShaderPathKey)
    self._noteCreation(QSSGBindShader, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGBindShaderC1ERK10QByteArray',
        self._valueOf(inShaderPathKey),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGBindShader::QSSGBindShader()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindshader.html#QSSGBindShader
    """
    #  QSSGBindShader::QSSGBindShader()
    self._noteCreation(QSSGBindShader, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGBindShaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, command: QSSGBindShader) -> None:
    """
    Notes what was given, for Qt's 'QSSGBindShader::QSSGBindShader(const
    QSSGBindShader &command)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindshader.html#QSSGBindShader

    Parameters
    ----------

    command : QSSGBindShader
      Passed on as a value: Qt reads the C++ QSSGBindShader, which stays
      Python's own.
    """
    #  QSSGBindShader::QSSGBindShader(const QSSGBindShader &command)
    self._noteCreation(QSSGBindShader, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGBindShaderC1ERKS_',
        self._valueOf(command),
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGBindShader::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindshader.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGBindShader::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK14QSSGBindShader8addDebugER6QDebug',
        self._addressOf(stream),
    )
