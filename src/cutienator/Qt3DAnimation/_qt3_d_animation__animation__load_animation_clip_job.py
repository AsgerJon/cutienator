"""
Qt3DAnimation::Animation::LoadAnimationClipJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/loadanimationclipjob_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::LoadAnimationClipJob to be private: it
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
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LoadAnimationClipJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DAnimation::Animation::LoadAnimationClipJob: a
  plain Python object standing in front of one C++
  Qt3DAnimation::Animation::LoadAnimationClipJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DAnimation::Animation::LoadAnimationClipJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::LoadAnimationClipJob that
  has a ritual and that Python can call so far, 4 names in all: 'setHandler',
  'handler', 'clearDirtyAnimationClips', 'run'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::LoadAnimationClipJob that Python can read are
  attributes, 1 in all: 'm_handler'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    Qt3DAnimation::Animation::LoadAnimationClipJob::addDirtyAnimationClips(
    const QVector<HAnimationClip> &animationClipHandles)': names
    'QVector<Qt3DAnimation::Animation::HAnimationClip>', which has no cute
    class yet.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::LoadAnimationClipJob is created at the
    first use, not by 'Qt3DAnimation::Animation::LoadAnimationClipJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DAnimation::Animation::LoadAnimationClipJob.
  - Each name of Qt's Qt3DAnimation::Animation::LoadAnimationClipJob that has
    no cute function yet, 'addDirtyAnimationClips', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::LoadAnimationClipJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::LoadAnimationClipJob,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_handler = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handler.GET
  def _getM_handler(self) -> Optional[Qt3DAnimation.Animation.Handler]:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::Handler *
    Qt3DAnimation::Animation::LoadAnimationClipJob::m_handler'.
    """
    #  reads the data member Handler *
    #      Qt3DAnimation::Animation::LoadAnimationClipJob::m_handler
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation20LoadAnimationClipJob9m_handl'
        'er',
    )
    return Qt3DAnimation.Animation.Handler._cuteAt(address)

  def handler(self) -> Optional[Qt3DAnimation.Animation.Handler]:
    """
    Calls Qt's 'Handler
    *Qt3DAnimation::Animation::LoadAnimationClipJob::handler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-loadanimationclipjob.html

    Returns
    -------

    Optional[Qt3DAnimation.Animation.Handler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Handler *Qt3DAnimation::Animation::LoadAnimationClipJob::handler()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation20LoadAnimationClipJob7handlerE'
        'v',
    )
    return Qt3DAnimation.Animation.Handler._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handler.SET
  def _setM_handler(self, value: Qt3DAnimation.Animation.Handler) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::Animation::Handler *
    Qt3DAnimation::Animation::LoadAnimationClipJob::m_handler'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.Animation.Handler, NoneType)):
      raise TypeException(
          'm_handler', value, Qt3DAnimation.Animation.Handler, NoneType)
    #  writes the data member Handler *
    #      Qt3DAnimation::Animation::LoadAnimationClipJob::m_handler
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation20LoadAnimationClipJob9m_handl'
        'er',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DAnimation.Animation.Handler'])
  @overload(NoneType)
  def setHandler(
      self,
      handler: Optional[Qt3DAnimation.Animation.Handler],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::LoadAnimationClipJob::setHandler(Handler
    *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-loadanimationclipjob.html

    Parameters
    ----------

    handler : Optional[Qt3DAnimation.Animation.Handler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      Qt3DAnimation::Animation::LoadAnimationClipJob::setHandler(Handler
    #      *handler)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation20LoadAnimationClipJob10setHandl'
        'erEPNS0_7HandlerE',
        self._addressOf(handler),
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
    'Qt3DAnimation::Animation::LoadAnimationClipJob::LoadAnimationClipJob()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-loadanimationclipjob.html
    """
    #  Qt3DAnimation::Animation::LoadAnimationClipJob::LoadAnimationClipJob()
    self._noteCreation(LoadAnimationClipJob, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation20LoadAnimationClipJobC1Ev',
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

  def clearDirtyAnimationClips(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::LoadAnimationClipJob::clearDirtyAnimationClips(
    )'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-loadanimationclipjob.html
    """
    #  void Qt3DAnimation::Animation::LoadAnimationClipJob::
    #      clearDirtyAnimationClips()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation20LoadAnimationClipJob24clearDir'
        'tyAnimationClipsEv',
    )

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::LoadAnimationClipJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-loadanimationclipjob.html
    """
    #  void Qt3DAnimation::Animation::LoadAnimationClipJob::run()
    ritual = 'ritual_ZN13Qt3DAnimation9Animation20LoadAnimationClipJob3runEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13Qt3DAnimation9Animation20LoadAnimationClipJob3run'
          'Ev')
    self.uglySide.call(ritual)

  @staticmethod
  def addDirtyAnimationClips(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DAnimation::Animation::LoadAnimationClipJob::addDirtyAnimationClips(
    const QVector<HAnimationClip> &animationClipHandles)': names
    'QVector<Qt3DAnimation::Animation::HAnimationClip>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.LoadAnimationClipJob.addDirtyAnimationClip"
        "s' has no cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::LoadAnimationClipJob::addDirtyAnimationCl"
        "ips(const QVector<HAnimationClip> &animationClipHandles)': names "
        "'QVector<Qt3DAnimation::Animation::HAnimationClip>', which has no "
        "cute class yet.")
