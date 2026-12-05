"""
QSSGBindTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGBindTarget to be private: it declares the class in a header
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
  from ..QtCore import QDebug
  from ..QtQuick3DUtils import QSSGRenderTextureFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QSSGRenderTextureFormat = WAIT['QSSGRenderTextureFormat']


class QSSGBindTarget(QSSGCommand):
  """
  The cute side of Qt's QSSGBindTarget: a plain Python object standing in
  front of one C++ QSSGBindTarget.

  It is built on the cute 'QSSGCommand', as Qt's QSSGBindTarget is built on
  Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGBindTarget around as a copy, so every C++ QSSGBindTarget
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGBindTarget that has a ritual and that Python can
  call so far, 1 name in all: 'addDebug'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGBindTarget that Python
  can read are attributes, 1 in all: 'm_outputFormat'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGBindTarget::~QSSGBindTarget()': the destructor: Python removes
    its C++ QSSGBindTarget by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGBindTarget is created at the first use, not by
    'QSSGBindTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGBindTarget back gives a copy the ritual made for
    Python, in a new cute QSSGBindTarget.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBindTarget'

  #  Qt's '~QSSGBindTarget()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGBindTarget behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QSSGBindTargetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGBindTarget, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_outputFormat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_outputFormat.GET
  def _getM_outputFormat(self) -> QSSGRenderTextureFormat:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat
    QSSGBindTarget::m_outputFormat' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGBindTarget.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderTextureFormat
    #      QSSGBindTarget::m_outputFormat
    address = self.uglySide.call(
        'ritual_get_14QSSGBindTarget14m_outputFormat',
    )
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_outputFormat.SET
  def _setM_outputFormat(self, value: QSSGRenderTextureFormat) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat
    QSSGBindTarget::m_outputFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    if not isinstance(value, QSSGRenderTextureFormat):
      raise TypeException('m_outputFormat', value, QSSGRenderTextureFormat)
    #  writes the data member QSSGRenderTextureFormat
    #      QSSGBindTarget::m_outputFormat
    self.uglySide.call(
        'ritual_set_14QSSGBindTarget14m_outputFormat', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGBindTarget:
    """
    Gives a new QSSGBindTarget made by Qt's copy constructor: a C++
    QSSGBindTarget of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGBindTarget(self)

  def __deepcopy__(self, memo: dict) -> QSSGBindTarget:
    """As '__copy__': C++ copies a QSSGBindTarget whole."""
    return QSSGBindTarget(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderTextureFormat)
  def __init__(self, inFormat: QSSGRenderTextureFormat) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBindTarget::QSSGBindTarget(QSSGRenderTextureFormat inFormat)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindtarget.html#QSSGBindTarget

    Parameters
    ----------

    inFormat : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.
    """
    #  QSSGBindTarget::QSSGBindTarget(QSSGRenderTextureFormat inFormat)
    self._noteCreation(QSSGBindTarget, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGBindTargetC1E23QSSGRenderTextureFormat',
        self._valueOf(inFormat),
    ))

  @overload(THIS)
  def __init__(self, command: QSSGBindTarget) -> None:
    """
    Notes what was given, for Qt's 'QSSGBindTarget::QSSGBindTarget(const
    QSSGBindTarget &command)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindtarget.html#QSSGBindTarget

    Parameters
    ----------

    command : QSSGBindTarget
      Passed on as a value: Qt reads the C++ QSSGBindTarget, which stays
      Python's own.
    """
    #  QSSGBindTarget::QSSGBindTarget(const QSSGBindTarget &command)
    self._noteCreation(QSSGBindTarget, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGBindTargetC1ERKS_',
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
    Calls Qt's 'void QSSGBindTarget::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindtarget.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGBindTarget::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK14QSSGBindTarget8addDebugER6QDebug',
        self._addressOf(stream),
    )
