"""
QSSGSubRenderPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSubRenderPass to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGResourceId
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QSSGSubRenderPass(QSSGCommand):
  """
  The cute side of Qt's QSSGSubRenderPass: a plain Python object standing in
  front of one C++ QSSGSubRenderPass.

  It is built on the cute 'QSSGCommand', as Qt's QSSGSubRenderPass is built
  on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGSubRenderPass around as a copy, so every C++
  QSSGSubRenderPass behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGSubRenderPass that has a ritual and that Python
  can call so far, 2 names in all: 'setSubPass', 'addDebug'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSubRenderPass that Python can read are attributes, 1 in all:
  'm_userPassId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSubRenderPass::~QSSGSubRenderPass()': the destructor: Python
    removes its C++ QSSGSubRenderPass by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSubRenderPass is created at the first use, not by
    'QSSGSubRenderPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSubRenderPass back gives a copy the ritual made
    for Python, in a new cute QSSGSubRenderPass.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSubRenderPass'

  #  Qt's '~QSSGSubRenderPass()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGSubRenderPass behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSSGSubRenderPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSubRenderPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_userPassId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_userPassId.GET
  def _getM_userPassId(self) -> QSSGResourceId:
    """
    Reads Qt's data member 'QSSGResourceId QSSGSubRenderPass::m_userPassId'.
    """
    #  reads the data member QSSGResourceId QSSGSubRenderPass::m_userPassId
    return QSSGResourceId(self.uglySide.call(
        'ritual_get_17QSSGSubRenderPass12m_userPassId',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_userPassId.SET
  def _setM_userPassId(self, value: QSSGResourceId) -> None:
    """
    Writes Qt's data member 'QSSGResourceId QSSGSubRenderPass::m_userPassId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGResourceId):
      raise TypeException('m_userPassId', value, QSSGResourceId)
    #  writes the data member QSSGResourceId QSSGSubRenderPass::m_userPassId
    self.uglySide.call(
        'ritual_set_17QSSGSubRenderPass12m_userPassId', value.value,
    )

  @overload(QSSGResourceId)
  def setSubPass(self, userPassId: QSSGResourceId) -> None:
    """
    Calls Qt's 'void QSSGSubRenderPass::setSubPass(QSSGResourceId
    userPassId)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgsubrenderpass.html#setSubPass

    Parameters
    ----------

    userPassId : QSSGResourceId
      Passed on as its number.
    """
    #  void QSSGSubRenderPass::setSubPass(QSSGResourceId userPassId)
    self.uglySide.call(
        'ritual_ZN17QSSGSubRenderPass10setSubPassE14QSSGResourceId',
        userPassId.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGSubRenderPass:
    """
    Gives a new QSSGSubRenderPass made by Qt's copy constructor: a C++
    QSSGSubRenderPass of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGSubRenderPass(self)

  def __deepcopy__(self, memo: dict) -> QSSGSubRenderPass:
    """As '__copy__': C++ copies a QSSGSubRenderPass whole."""
    return QSSGSubRenderPass(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSubRenderPass::QSSGSubRenderPass()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgsubrenderpass.html#QSSGSubRenderPass
    """
    #  QSSGSubRenderPass::QSSGSubRenderPass()
    self._noteCreation(QSSGSubRenderPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGSubRenderPassC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGSubRenderPass) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSubRenderPass::QSSGSubRenderPass(const QSSGSubRenderPass &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgsubrenderpass.html#QSSGSubRenderPass

    Parameters
    ----------

    other : QSSGSubRenderPass
      Passed on as a value: Qt reads the C++ QSSGSubRenderPass, which stays
      Python's own.
    """
    #  QSSGSubRenderPass::QSSGSubRenderPass(const QSSGSubRenderPass &other)
    self._noteCreation(QSSGSubRenderPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGSubRenderPassC1ERKS_',
        self._valueOf(other),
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
    Calls Qt's 'void QSSGSubRenderPass::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgsubrenderpass.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGSubRenderPass::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK17QSSGSubRenderPass8addDebugER6QDebug',
        self._addressOf(stream),
    )
