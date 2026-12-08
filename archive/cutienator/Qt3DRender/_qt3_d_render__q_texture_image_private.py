"""
Qt3DRender::QTextureImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtextureimage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QTextureImagePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QTextureImagePrivate(Qt3DRender.QAbstractTextureImagePrivate):
  """
  The cute side of Qt's Qt3DRender::QTextureImagePrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QTextureImagePrivate.

  It is built on the cute 'Qt3DRender::QAbstractTextureImagePrivate', as Qt's
  Qt3DRender::QTextureImagePrivate is built on Qt's
  Qt3DRender::QAbstractTextureImagePrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTextureImagePrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QTextureImagePrivate that Python can read are attributes, 3 in
  all: 'm_source', 'm_status', 'm_mirrored'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTextureImage *Qt3DRender::QTextureImagePrivate::q_func()
    const': takes in Python what 'QTextureImage
    *Qt3DRender::QTextureImagePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QTextureImagePrivate is created at the first use, not
    by 'Qt3DRender::QTextureImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QTextureImagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTextureImagePrivate'

  #  A C++ Qt3DRender::QTextureImagePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QTextureImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QTextureImagePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_status = Field()
  m_mirrored = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl Qt3DRender::QTextureImagePrivate::m_source'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QTextureImagePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl Qt3DRender::QTextureImagePrivate::m_source
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QTextureImagePrivate8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> Qt3DRender.QTextureImage.Status:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage::Status
    Qt3DRender::QTextureImagePrivate::m_status'.
    """
    #  reads the data member QTextureImage::Status
    #      Qt3DRender::QTextureImagePrivate::m_status
    return Qt3DRender.QTextureImage.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender20QTextureImagePrivate8m_status',
    ))

  @m_mirrored.GET
  def _getM_mirrored(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QTextureImagePrivate::m_mirrored'.
    """
    #  reads the data member bool
    #      Qt3DRender::QTextureImagePrivate::m_mirrored
    return self.uglySide.call(
        'ritual_get_10Qt3DRender20QTextureImagePrivate10m_mirrored',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QTextureImagePrivate::m_source'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl Qt3DRender::QTextureImagePrivate::m_source
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QTextureImagePrivate8m_source',
        self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: Qt3DRender.QTextureImage.Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage::Status
    Qt3DRender::QTextureImagePrivate::m_status'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QTextureImage.Status):
      raise TypeException('m_status', value, Qt3DRender.QTextureImage.Status)
    #  writes the data member QTextureImage::Status
    #      Qt3DRender::QTextureImagePrivate::m_status
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QTextureImagePrivate8m_status',
        value.value,
    )

  @m_mirrored.SET
  def _setM_mirrored(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QTextureImagePrivate::m_mirrored'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrored', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QTextureImagePrivate::m_mirrored
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QTextureImagePrivate10m_mirrored', value,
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
    'Qt3DRender::QTextureImagePrivate::QTextureImagePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimageprivate.html
    """
    #  Qt3DRender::QTextureImagePrivate::QTextureImagePrivate()
    self._noteCreation(QTextureImagePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender20QTextureImagePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QTextureImage]:
    """
    Calls Qt's 'QTextureImage *Qt3DRender::QTextureImagePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimageprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QTextureImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextureImage *Qt3DRender::QTextureImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender20QTextureImagePrivate6q_funcEv',
    )
    return Qt3DRender.QTextureImage._cuteAt(address)
