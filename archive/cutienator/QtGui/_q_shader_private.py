"""
QShaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qshader_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QShaderPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap
from . import QShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShaderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderPrivate: a plain Python object standing in
  front of one C++ QShaderPrivate.

  C++ hands a QShaderPrivate around as a copy, so every C++ QShaderPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QShaderPrivate that has a ritual and that Python can
  call so far, 3 names in all: 'get', 'readCount', 'qtQsbVersion'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QShaderPrivate that Python can read are attributes, 5 in all: 'ref',
  'qsbVersion', 'stage', 'desc', 'shaders'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QShaderPrivate *QShaderPrivate::get(const QShader *s)': takes
    in Python what 'QShaderPrivate *QShaderPrivate::get(QShader *s)' takes.
  - Qt's 'QShaderPrivate::~QShaderPrivate()': the destructor: Python removes
    its C++ QShaderPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QShaderPrivate is created at the first use, not by
    'QShaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShaderPrivate back gives a copy the ritual made for
    Python, in a new cute QShaderPrivate.
  """

  #  The enums Qt writes inside QShaderPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class MslNativeShaderInfoExtraBufferBindings(CuteNum):
    """
    The enum 'QShaderPrivate::MslNativeShaderInfoExtraBufferBindings' of Qt,
    with the 8 names Qt gives in it.
    """

    MslTessVertIndicesBufferBinding = Kee[int](0)
    MslTessVertTescOutputBufferBinding = Kee[int](1)
    MslTessTescTessLevelBufferBinding = Kee[int](2)
    MslTessTescPatchOutputBufferBinding = Kee[int](3)
    MslTessTescParamsBufferBinding = Kee[int](4)
    MslTessTescInputBufferBinding = Kee[int](5)
    MslBufferSizeBufferBinding = Kee[int](6)
    MslMultiViewMaskBufferBinding = Kee[int](7)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QShader)
  @overload(NoneType)
  def get(s: Optional[QShader]) -> Optional[QShaderPrivate]:
    """
    Calls Qt's 'QShaderPrivate *QShaderPrivate::get(QShader *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderprivate.html#get

    Parameters
    ----------

    s : Optional[QShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QShaderPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QShaderPrivate *QShaderPrivate::get(QShader *s)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN14QShaderPrivate3getEP7QShader',
        CuteMixin._addressOf(s),
    )
    return QShaderPrivate._cuteAt(address)

  @staticmethod
  @overload(QDataStream)
  @overload(NoneType)
  def readCount(stream: Optional[QDataStream]) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QShaderPrivate::readCount(QDataStream *stream, int
    *count)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderprivate.html#readCount

    Parameters
    ----------

    stream : Optional[QDataStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'count'.
    """
    #  bool QShaderPrivate::readCount(QDataStream *stream, int *count)
    count = ctypes.c_int()
    given = Rituals.callFrom(
        'QtGui', 'ritual_ZN14QShaderPrivate9readCountEP11QDataStreamPi',
        CuteMixin._addressOf(stream), ctypes.addressof(count),
    )
    return given, count.value

  @staticmethod
  @overload(QShader.SerializedFormatVersion)
  def qtQsbVersion(qtVersion: QShader.SerializedFormatVersion) -> int:
    """
    Calls Qt's 'int
    QShaderPrivate::qtQsbVersion(QShader::SerializedFormatVersion
    qtVersion)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderprivate.html#qtQsbVersion

    Parameters
    ----------

    qtVersion : QShader.SerializedFormatVersion
      Passed on as its number.
    """
    #  int QShaderPrivate::qtQsbVersion(QShader::SerializedFormatVersion
    #      qtVersion)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN14QShaderPrivate12qtQsbVersionEN7QShader23SerializedForma'
        'tVersionE',
        qtVersion.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderPrivate'

  #  Qt's '~QShaderPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QShaderPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QShaderPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShaderPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()
  qsbVersion = Field()
  stage = Field()
  desc = Field()
  shaders = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QShaderPrivate::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QShaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QShaderPrivate::ref
    address = self.uglySide.call('ritual_get_14QShaderPrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @qsbVersion.GET
  def _getQsbVersion(self) -> int:
    """
    Reads Qt's data member 'int QShaderPrivate::qsbVersion'.
    """
    #  reads the data member int QShaderPrivate::qsbVersion
    return self.uglySide.call('ritual_get_14QShaderPrivate10qsbVersion')

  @stage.GET
  def _getStage(self) -> QShader.Stage:
    """
    Reads Qt's data member 'QShader::Stage QShaderPrivate::stage'.
    """
    #  reads the data member QShader::Stage QShaderPrivate::stage
    return QShader.Stage(self.uglySide.call(
        'ritual_get_14QShaderPrivate5stage',
    ))

  @desc.GET
  def _getDesc(self) -> QShaderDescription:
    """
    Reads Qt's data member 'QShaderDescription QShaderPrivate::desc' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QShaderPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QShaderDescription QShaderPrivate::desc
    address = self.uglySide.call('ritual_get_14QShaderPrivate4desc')
    from . import QShaderDescription
    return QShaderDescription._cuteInside(address, self)

  @shaders.GET
  def _getShaders(self) -> QMap[QShaderKey, QShaderCode]:
    """
    Reads Qt's data member 'QMap<QShaderKey, QShaderCode>
    QShaderPrivate::shaders' in place: what it gives stands for the member
    itself, and a change made through it changes this QShaderPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMap<QShaderKey, QShaderCode>
    #      QShaderPrivate::shaders
    address = self.uglySide.call('ritual_get_14QShaderPrivate7shaders')
    from . import QShaderCode
    return QMap[QShaderKey, QShaderCode]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QShaderPrivate::ref'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QShaderPrivate::ref
    self.uglySide.call(
        'ritual_set_14QShaderPrivate3ref', self._valueOf(value),
    )

  @qsbVersion.SET
  def _setQsbVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QShaderPrivate::qsbVersion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('qsbVersion', value, int)
    #  writes the data member int QShaderPrivate::qsbVersion
    self.uglySide.call('ritual_set_14QShaderPrivate10qsbVersion', value)

  @stage.SET
  def _setStage(self, value: QShader.Stage) -> None:
    """
    Writes Qt's data member 'QShader::Stage QShaderPrivate::stage'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QShader.Stage):
      raise TypeException('stage', value, QShader.Stage)
    #  writes the data member QShader::Stage QShaderPrivate::stage
    self.uglySide.call('ritual_set_14QShaderPrivate5stage', value.value)

  @desc.SET
  def _setDesc(self, value: QShaderDescription) -> None:
    """
    Writes Qt's data member 'QShaderDescription QShaderPrivate::desc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QShaderDescription
    if not isinstance(value, QShaderDescription):
      raise TypeException('desc', value, QShaderDescription)
    #  writes the data member QShaderDescription QShaderPrivate::desc
    self.uglySide.call(
        'ritual_set_14QShaderPrivate4desc', self._valueOf(value),
    )

  @shaders.SET
  def _setShaders(self, value: QMap[QShaderKey, QShaderCode]) -> None:
    """
    Writes Qt's data member 'QMap<QShaderKey, QShaderCode>
    QShaderPrivate::shaders'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QShaderCode
    if isinstance(value, (list, tuple)):
      value = QMap[QShaderKey, QShaderCode](value)
    if not isinstance(value, QMap[QShaderKey, QShaderCode]):
      raise TypeException('shaders', value, QMap[QShaderKey, QShaderCode])
    #  writes the data member QMap<QShaderKey, QShaderCode>
    #      QShaderPrivate::shaders
    self.uglySide.call(
        'ritual_set_14QShaderPrivate7shaders', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderPrivate:
    """
    Gives a new QShaderPrivate made by Qt's copy constructor: a C++
    QShaderPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QShaderPrivate(self)

  def __deepcopy__(self, memo: dict) -> QShaderPrivate:
    """As '__copy__': C++ copies a QShaderPrivate whole."""
    return QShaderPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QShaderPrivate::QShaderPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshaderprivate.html#QShaderPrivate
    """
    #  QShaderPrivate::QShaderPrivate()
    self._noteCreation(QShaderPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QShaderPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderPrivate) -> None:
    """
    Notes what was given, for Qt's 'QShaderPrivate::QShaderPrivate(const
    QShaderPrivate &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshaderprivate.html#QShaderPrivate

    Parameters
    ----------

    other : QShaderPrivate
      Passed on as a value: Qt reads the C++ QShaderPrivate, which stays
      Python's own.
    """
    #  QShaderPrivate::QShaderPrivate(const QShaderPrivate &other)
    self._noteCreation(QShaderPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QShaderPrivateC1ERKS_', self._valueOf(other),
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
