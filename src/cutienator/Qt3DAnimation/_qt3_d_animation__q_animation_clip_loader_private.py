"""
Qt3DAnimation::QAnimationClipLoaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationcliploader_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAnimationClipLoaderPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAnimationClipLoaderPrivate(Qt3DAnimation.QAbstractAnimationClipPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationClipLoaderPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAnimationClipLoaderPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractAnimationClipPrivate', as
  Qt's Qt3DAnimation::QAnimationClipLoaderPrivate is built on Qt's
  Qt3DAnimation::QAbstractAnimationClipPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAnimationClipLoaderPrivate that has
  a ritual and that Python can call so far, 2 names in all: 'setStatus',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DAnimation::QAnimationClipLoaderPrivate that Python can
  read are attributes, 2 in all: 'm_source', 'm_status'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAnimationClipLoader
    *Qt3DAnimation::QAnimationClipLoaderPrivate::q_func() const': takes in
    Python what 'QAnimationClipLoader
    *Qt3DAnimation::QAnimationClipLoaderPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationClipLoaderPrivate is created at the
    first use, not by 'Qt3DAnimation::QAnimationClipLoaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAnimationClipLoaderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAnimationClipLoaderPrivate'

  #  A C++ Qt3DAnimation::QAnimationClipLoaderPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAnimationClipLoaderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAnimationClipLoaderPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_source = Field()
  m_status = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DAnimation::QAnimationClipLoaderPrivate::m_source' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAnimationClipLoaderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DAnimation::QAnimationClipLoaderPrivate::m_source
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationClipLoaderPrivate8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> Qt3DAnimation.QAnimationClipLoader.Status:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationClipLoader::Status
    Qt3DAnimation::QAnimationClipLoaderPrivate::m_status'.
    """
    #  reads the data member QAnimationClipLoader::Status
    #      Qt3DAnimation::QAnimationClipLoaderPrivate::m_status
    return Qt3DAnimation.QAnimationClipLoader.Status(self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationClipLoaderPrivate8m_status',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DAnimation::QAnimationClipLoaderPrivate::m_source'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DAnimation::QAnimationClipLoaderPrivate::m_source
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationClipLoaderPrivate8m_source',
        self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(
      self,
      value: Qt3DAnimation.QAnimationClipLoader.Status,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationClipLoader::Status
    Qt3DAnimation::QAnimationClipLoaderPrivate::m_status'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationClipLoader.Status):
      raise TypeException(
          'm_status', value, Qt3DAnimation.QAnimationClipLoader.Status)
    #  writes the data member QAnimationClipLoader::Status
    #      Qt3DAnimation::QAnimationClipLoaderPrivate::m_status
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationClipLoaderPrivate8m_status',
        value.value,
    )

  @overload(Qt3DAnimation.QAnimationClipLoader.Status)
  def setStatus(
      self,
      status: Qt3DAnimation.QAnimationClipLoader.Status,
  ) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QAnimationClipLoaderPrivate::setStatus(
    QAnimationClipLoader::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcliploaderprivate.html

    Parameters
    ----------

    status : Qt3DAnimation.QAnimationClipLoader.Status
      Passed on as its number.
    """
    #  void Qt3DAnimation::QAnimationClipLoaderPrivate::setStatus(
    #      QAnimationClipLoader::Status status)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QAnimationClipLoaderPrivate9setStatusENS'
        '_20QAnimationClipLoader6StatusE',
        status.value,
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
    'Qt3DAnimation::QAnimationClipLoaderPrivate::QAnimationClipLoaderPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcliploaderprivate.html
    """
    #  Qt3DAnimation::QAnimationClipLoaderPrivate::
    #      QAnimationClipLoaderPrivate()
    self._noteCreation(QAnimationClipLoaderPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation27QAnimationClipLoaderPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QAnimationClipLoader]:
    """
    Calls Qt's 'QAnimationClipLoader
    *Qt3DAnimation::QAnimationClipLoaderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcliploaderprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationClipLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationClipLoader
    #      *Qt3DAnimation::QAnimationClipLoaderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QAnimationClipLoaderPrivate6q_funcEv',
    )
    return Qt3DAnimation.QAnimationClipLoader._cuteAt(address)
