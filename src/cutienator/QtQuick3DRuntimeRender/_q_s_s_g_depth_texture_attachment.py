"""
QSSGDepthTextureAttachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGDepthTextureAttachment to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGColorAttachment

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']


class QSSGDepthTextureAttachment(QSSGColorAttachment):
  """
  The cute side of Qt's QSSGDepthTextureAttachment: a plain Python object
  standing in front of one C++ QSSGDepthTextureAttachment.

  It is built on the cute 'QSSGColorAttachment', as Qt's
  QSSGDepthTextureAttachment is built on Qt's QSSGColorAttachment, and has
  everything that class has.

  C++ hands a QSSGDepthTextureAttachment around as a copy, so every C++
  QSSGDepthTextureAttachment behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGDepthTextureAttachment that has a ritual and
  that Python can call so far, 1 name in all: 'addDebug'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGDepthTextureAttachment::~QSSGDepthTextureAttachment()': the
    destructor: Python removes its C++ QSSGDepthTextureAttachment by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGDepthTextureAttachment is created at the first use, not by
    'QSSGDepthTextureAttachment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGDepthTextureAttachment back gives a copy the
    ritual made for Python, in a new cute QSSGDepthTextureAttachment.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGDepthTextureAttachment'

  #  What C++ makes a QSSGDepthTextureAttachment of, unasked, where a
  #  QSSGDepthTextureAttachment is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QSSGDepthTextureAttachment is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QSSGDepthTextureAttachment()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGDepthTextureAttachment behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGDepthTextureAttachmentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGDepthTextureAttachment:
    """
    Gives a new QSSGDepthTextureAttachment made by Qt's copy constructor: a
    C++ QSSGDepthTextureAttachment of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGDepthTextureAttachment(self)

  def __deepcopy__(self, memo: dict) -> QSSGDepthTextureAttachment:
    """As '__copy__': C++ copies a QSSGDepthTextureAttachment whole."""
    return QSSGDepthTextureAttachment(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def __init__(self, name: QByteArray) -> None:
    """
    Notes what was given, for Qt's
    'QSSGDepthTextureAttachment::QSSGDepthTextureAttachment(const QByteArray
    &name)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdepthtextureattachment.html

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QSSGDepthTextureAttachment::QSSGDepthTextureAttachment(const
    #      QByteArray &name)
    self._noteCreation(QSSGDepthTextureAttachment, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGDepthTextureAttachmentC1ERK10QByteArray',
        self._valueOf(name),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGDepthTextureAttachment) -> None:
    """
    Notes what was given, for Qt's
    'QSSGDepthTextureAttachment::QSSGDepthTextureAttachment(const
    QSSGDepthTextureAttachment &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdepthtextureattachment.html

    Parameters
    ----------

    other : QSSGDepthTextureAttachment
      Passed on as a value: Qt reads the C++ QSSGDepthTextureAttachment,
      which stays Python's own.
    """
    #  QSSGDepthTextureAttachment::QSSGDepthTextureAttachment(const
    #      QSSGDepthTextureAttachment &other)
    self._noteCreation(QSSGDepthTextureAttachment, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGDepthTextureAttachmentC1ERKS_',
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
    Calls Qt's 'void QSSGDepthTextureAttachment::addDebug(QDebug &stream)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdepthtextureattachment.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGDepthTextureAttachment::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK26QSSGDepthTextureAttachment8addDebugER6QDebug',
        self._addressOf(stream),
    )
