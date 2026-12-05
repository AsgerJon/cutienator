"""
QSSGDepthStencilAttachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGDepthStencilAttachment to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QRhiTexture
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QSSGDepthStencilAttachment(QSSGCommand):
  """
  The cute side of Qt's QSSGDepthStencilAttachment: a plain Python object
  standing in front of one C++ QSSGDepthStencilAttachment.

  It is built on the cute 'QSSGCommand', as Qt's QSSGDepthStencilAttachment
  is built on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGDepthStencilAttachment around as a copy, so every C++
  QSSGDepthStencilAttachment behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGDepthStencilAttachment that has a ritual and
  that Python can call so far, 1 name in all: 'addDebug'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGDepthStencilAttachment that Python can read are attributes, 1 in all:
  'm_format'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGDepthStencilAttachment::~QSSGDepthStencilAttachment()': the
    destructor: Python removes its C++ QSSGDepthStencilAttachment by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGDepthStencilAttachment is created at the first use, not by
    'QSSGDepthStencilAttachment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGDepthStencilAttachment back gives a copy the
    ritual made for Python, in a new cute QSSGDepthStencilAttachment.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGDepthStencilAttachment'

  #  Qt's '~QSSGDepthStencilAttachment()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGDepthStencilAttachment behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGDepthStencilAttachmentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGDepthStencilAttachment, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.GET
  def _getM_format(self) -> QRhiTexture.Format:
    """
    Reads Qt's data member 'QRhiTexture::Format
    QSSGDepthStencilAttachment::m_format'.
    """
    #  reads the data member QRhiTexture::Format
    #      QSSGDepthStencilAttachment::m_format
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_get_26QSSGDepthStencilAttachment8m_format',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.SET
  def _setM_format(self, value: QRhiTexture.Format) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Format
    QSSGDepthStencilAttachment::m_format'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Format):
      raise TypeException('m_format', value, QRhiTexture.Format)
    #  writes the data member QRhiTexture::Format
    #      QSSGDepthStencilAttachment::m_format
    self.uglySide.call(
        'ritual_set_26QSSGDepthStencilAttachment8m_format', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGDepthStencilAttachment:
    """
    Gives a new QSSGDepthStencilAttachment made by Qt's copy constructor: a
    C++ QSSGDepthStencilAttachment of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGDepthStencilAttachment(self)

  def __deepcopy__(self, memo: dict) -> QSSGDepthStencilAttachment:
    """As '__copy__': C++ copies a QSSGDepthStencilAttachment whole."""
    return QSSGDepthStencilAttachment(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGDepthStencilAttachment::QSSGDepthStencilAttachment()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdepthstencilattachment.html
    """
    #  QSSGDepthStencilAttachment::QSSGDepthStencilAttachment()
    self._noteCreation(QSSGDepthStencilAttachment, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGDepthStencilAttachmentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGDepthStencilAttachment) -> None:
    """
    Notes what was given, for Qt's
    'QSSGDepthStencilAttachment::QSSGDepthStencilAttachment(const
    QSSGDepthStencilAttachment &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdepthstencilattachment.html

    Parameters
    ----------

    other : QSSGDepthStencilAttachment
      Passed on as a value: Qt reads the C++ QSSGDepthStencilAttachment,
      which stays Python's own.
    """
    #  QSSGDepthStencilAttachment::QSSGDepthStencilAttachment(const
    #      QSSGDepthStencilAttachment &other)
    self._noteCreation(QSSGDepthStencilAttachment, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGDepthStencilAttachmentC1ERKS_',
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
    Calls Qt's 'void QSSGDepthStencilAttachment::addDebug(QDebug &stream)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdepthstencilattachment.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGDepthStencilAttachment::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK26QSSGDepthStencilAttachment8addDebugER6QDebug',
        self._addressOf(stream),
    )
