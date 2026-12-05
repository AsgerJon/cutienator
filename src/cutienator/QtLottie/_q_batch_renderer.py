"""
QBatchRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QBatchRenderer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QLottieAnimation, QLottieRoot
  from ..QtCore import QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLottieAnimation = WAIT['QLottieAnimation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBatchRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBatchRenderer: a plain Python object standing in
  front of one C++ QBatchRenderer.

  What exists
  -----------

  Every function of Qt's QBatchRenderer that has a ritual and that Python can
  call so far, 7 names in all: 'metaObject', 'getFrame', 'frameReady',
  'registerAnimator', 'deregisterAnimator', 'frameRendered', 'run'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QBatchRenderer that Python can
  read are attributes, 2 in all: 'm_cacheSize', 'm_lastRenderedFrame'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBatchRenderer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QBatchRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QBatchRenderer::~QBatchRenderer()': the destructor: Python never
    removes a C++ QBatchRenderer.

  What has no ritual
  ------------------

  11 of the 21 functions Qt declares: 5 leans on
  'lcLottieQtLottieRenderThread()', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken; 2 not a gap; 2
  forbidden; 2 leans on 'QBatchRenderer.

  What to expect
  --------------

  - The C++ QBatchRenderer is created at the first use, not by
    'QBatchRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBatchRenderer.
  - Qt tells when it has removed the C++ QBatchRenderer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QBatchRenderer that has no cute function yet,
    '__init__', 'deleteInstance', 'gotoFrame', 'instance', 'prerender',
    'pruneFrameCache', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QBatchRenderer, each a class in here as in
  #  C++.

  class Entry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QBatchRenderer::Entry: a plain Python object
    standing in front of one C++ QBatchRenderer::Entry.

    C++ hands a QBatchRenderer::Entry around as a copy, so every C++
    QBatchRenderer::Entry behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QBatchRenderer::Entry yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QBatchRenderer::Entry that Python can read are attributes, 7 in all:
    'animator', 'lottieTreeBlueprint', 'startFrame', 'endFrame',
    'currentFrame', 'animDir', 'frameCache'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QBatchRenderer::Entry::~Entry()': the destructor: Python removes
      its C++ QBatchRenderer::Entry by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QBatchRenderer::Entry is created at the first use, not by
      'QBatchRenderer::Entry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QBatchRenderer::Entry back gives a copy the ritual
      made for Python, in a new cute QBatchRenderer::Entry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QBatchRenderer::Entry'

    #  Qt's '~QBatchRenderer::Entry()'. Naming it makes this a value class:
    #  Python owns every C++ QBatchRenderer::Entry behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QBatchRenderer5EntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QBatchRenderer::Entry, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    animator = Field()
    lottieTreeBlueprint = Field()
    startFrame = Field()
    endFrame = Field()
    currentFrame = Field()
    animDir = Field()
    frameCache = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @animator.GET
    def _getAnimator(self) -> Optional[QLottieAnimation]:
      """
      Reads Qt's data member 'QLottieAnimation *
      QBatchRenderer::Entry::animator'.
      """
      #  reads the data member QLottieAnimation *
      #      QBatchRenderer::Entry::animator
      address = self.uglySide.call(
          'ritual_get_14QBatchRenderer5Entry8animator',
      )
      from . import QLottieAnimation
      return QLottieAnimation._cuteAt(address)

    @lottieTreeBlueprint.GET
    def _getLottieTreeBlueprint(self) -> Optional[QLottieRoot]:
      """
      Reads Qt's data member 'QLottieRoot *
      QBatchRenderer::Entry::lottieTreeBlueprint'.
      """
      #  reads the data member QLottieRoot *
      #      QBatchRenderer::Entry::lottieTreeBlueprint
      address = self.uglySide.call(
          'ritual_get_14QBatchRenderer5Entry19lottieTreeBlueprint',
      )
      from . import QLottieRoot
      return QLottieRoot._cuteAt(address)

    @startFrame.GET
    def _getStartFrame(self) -> int:
      """
      Reads Qt's data member 'int QBatchRenderer::Entry::startFrame'.
      """
      #  reads the data member int QBatchRenderer::Entry::startFrame
      return self.uglySide.call(
          'ritual_get_14QBatchRenderer5Entry10startFrame',
      )

    @endFrame.GET
    def _getEndFrame(self) -> int:
      """
      Reads Qt's data member 'int QBatchRenderer::Entry::endFrame'.
      """
      #  reads the data member int QBatchRenderer::Entry::endFrame
      return self.uglySide.call('ritual_get_14QBatchRenderer5Entry8endFrame')

    @currentFrame.GET
    def _getCurrentFrame(self) -> int:
      """
      Reads Qt's data member 'int QBatchRenderer::Entry::currentFrame'.
      """
      #  reads the data member int QBatchRenderer::Entry::currentFrame
      return self.uglySide.call(
          'ritual_get_14QBatchRenderer5Entry12currentFrame',
      )

    @animDir.GET
    def _getAnimDir(self) -> int:
      """
      Reads Qt's data member 'int QBatchRenderer::Entry::animDir'.
      """
      #  reads the data member int QBatchRenderer::Entry::animDir
      return self.uglySide.call('ritual_get_14QBatchRenderer5Entry7animDir')

    @frameCache.GET
    def _getFrameCache(self) -> QHash[int, QLottieRoot]:
      """
      Reads Qt's data member 'QHash<int, QLottieRoot *>
      QBatchRenderer::Entry::frameCache' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QBatchRenderer::Entry. It keeps this object alive while it is held.
      """
      #  reads the data member QHash<int, QLottieRoot *>
      #      QBatchRenderer::Entry::frameCache
      address = self.uglySide.call(
          'ritual_get_14QBatchRenderer5Entry10frameCache',
      )
      from . import QLottieRoot
      return QHash[int, QLottieRoot]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @animator.SET
    def _setAnimator(self, value: QLottieAnimation) -> None:
      """
      Writes Qt's data member 'QLottieAnimation *
      QBatchRenderer::Entry::animator'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from . import QLottieAnimation
      if not isinstance(value, (QLottieAnimation, NoneType)):
        raise TypeException('animator', value, QLottieAnimation, NoneType)
      #  writes the data member QLottieAnimation *
      #      QBatchRenderer::Entry::animator
      self.uglySide.call(
          'ritual_set_14QBatchRenderer5Entry8animator',
          self._addressOf(value),
      )

    @lottieTreeBlueprint.SET
    def _setLottieTreeBlueprint(self, value: QLottieRoot) -> None:
      """
      Writes Qt's data member 'QLottieRoot *
      QBatchRenderer::Entry::lottieTreeBlueprint'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QLottieRoot
      if not isinstance(value, (QLottieRoot, NoneType)):
        raise TypeException(
            'lottieTreeBlueprint', value, QLottieRoot, NoneType)
      #  writes the data member QLottieRoot *
      #      QBatchRenderer::Entry::lottieTreeBlueprint
      self.uglySide.call(
          'ritual_set_14QBatchRenderer5Entry19lottieTreeBlueprint',
          self._addressOf(value),
      )

    @startFrame.SET
    def _setStartFrame(self, value: int) -> None:
      """
      Writes Qt's data member 'int QBatchRenderer::Entry::startFrame'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('startFrame', value, int)
      #  writes the data member int QBatchRenderer::Entry::startFrame
      self.uglySide.call(
          'ritual_set_14QBatchRenderer5Entry10startFrame', value,
      )

    @endFrame.SET
    def _setEndFrame(self, value: int) -> None:
      """
      Writes Qt's data member 'int QBatchRenderer::Entry::endFrame'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('endFrame', value, int)
      #  writes the data member int QBatchRenderer::Entry::endFrame
      self.uglySide.call('ritual_set_14QBatchRenderer5Entry8endFrame', value)

    @currentFrame.SET
    def _setCurrentFrame(self, value: int) -> None:
      """
      Writes Qt's data member 'int QBatchRenderer::Entry::currentFrame'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('currentFrame', value, int)
      #  writes the data member int QBatchRenderer::Entry::currentFrame
      self.uglySide.call(
          'ritual_set_14QBatchRenderer5Entry12currentFrame', value,
      )

    @animDir.SET
    def _setAnimDir(self, value: int) -> None:
      """
      Writes Qt's data member 'int QBatchRenderer::Entry::animDir'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('animDir', value, int)
      #  writes the data member int QBatchRenderer::Entry::animDir
      self.uglySide.call('ritual_set_14QBatchRenderer5Entry7animDir', value)

    @frameCache.SET
    def _setFrameCache(self, value: QHash[int, QLottieRoot]) -> None:
      """
      Writes Qt's data member 'QHash<int, QLottieRoot *>
      QBatchRenderer::Entry::frameCache'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QLottieRoot
      if isinstance(value, (list, tuple)):
        value = QHash[int, QLottieRoot](value)
      if not isinstance(value, QHash[int, QLottieRoot]):
        raise TypeException('frameCache', value, QHash[int, QLottieRoot])
      #  writes the data member QHash<int, QLottieRoot *>
      #      QBatchRenderer::Entry::frameCache
      self.uglySide.call(
          'ritual_set_14QBatchRenderer5Entry10frameCache',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Entry:
      """
      Gives a new QBatchRenderer::Entry made by Qt's copy constructor: a C++
      QBatchRenderer::Entry of its own, which Python owns, holding what this
      one holds.
      """
      return QBatchRenderer.Entry(self)

    def __deepcopy__(self, memo: dict) -> Entry:
      """As '__copy__': C++ copies a QBatchRenderer::Entry whole."""
      return QBatchRenderer.Entry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QBatchRenderer::Entry::Entry()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbatchrenderer-entry.html#Entry
      """
      #  QBatchRenderer::Entry::Entry()
      self._noteCreation(QBatchRenderer.Entry, lambda: Rituals.callFrom(
          'QtLottie', 'ritual_ZN14QBatchRenderer5EntryC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QBatchRenderer.Entry) -> None:
      """
      Notes what was given, for Qt's 'QBatchRenderer::Entry::Entry(const
      QBatchRenderer::Entry &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbatchrenderer-entry.html#Entry

      Parameters
      ----------

      other : QBatchRenderer.Entry
        Passed on as a value: Qt reads the C++ QBatchRenderer::Entry, which
        stays Python's own.
      """
      #  QBatchRenderer::Entry::Entry(const QBatchRenderer::Entry &other)
      self._noteCreation(QBatchRenderer.Entry, lambda: Rituals.callFrom(
          'QtLottie', 'ritual_ZN14QBatchRenderer5EntryC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBatchRenderer'
  #  The signals Qt declares in QBatchRenderer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('frameReady',)

  #  A C++ QBatchRenderer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBatchRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBatchRenderer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_cacheSize = Field()
  m_lastRenderedFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cacheSize.GET
  def _getM_cacheSize(self) -> int:
    """
    Reads Qt's data member 'int QBatchRenderer::m_cacheSize'.
    """
    #  reads the data member int QBatchRenderer::m_cacheSize
    return self.uglySide.call('ritual_get_14QBatchRenderer11m_cacheSize')

  @m_lastRenderedFrame.GET
  def _getM_lastRenderedFrame(self) -> int:
    """
    Reads Qt's data member 'int QBatchRenderer::m_lastRenderedFrame'.
    """
    #  reads the data member int QBatchRenderer::m_lastRenderedFrame
    return self.uglySide.call(
        'ritual_get_14QBatchRenderer19m_lastRenderedFrame',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBatchRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbatchrenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBatchRenderer::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QBatchRenderer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cacheSize.SET
  def _setM_cacheSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QBatchRenderer::m_cacheSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cacheSize', value, int)
    #  writes the data member int QBatchRenderer::m_cacheSize
    self.uglySide.call('ritual_set_14QBatchRenderer11m_cacheSize', value)

  @m_lastRenderedFrame.SET
  def _setM_lastRenderedFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QBatchRenderer::m_lastRenderedFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastRenderedFrame', value, int)
    #  writes the data member int QBatchRenderer::m_lastRenderedFrame
    self.uglySide.call(
        'ritual_set_14QBatchRenderer19m_lastRenderedFrame', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QBatchRenderer::QBatchRenderer()': leans on
    'lcLottieQtLottieRenderThread()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBatchRenderer.__init__' has no cute function yet. Qt's "
        "'QBatchRenderer::QBatchRenderer()': leans on "
        "'lcLottieQtLottieRenderThread()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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

  @overload(QLottieAnimation, int)
  @overload(NoneType, int)
  def getFrame(
      self,
      animator: Optional[QLottieAnimation],
      frameNumber: int,
  ) -> Optional[QLottieRoot]:
    """
    Calls Qt's 'QLottieRoot *QBatchRenderer::getFrame(QLottieAnimation
    *animator, int frameNumber)'.

    Qt's own words: https://doc.qt.io/qt-6/qbatchrenderer.html#getFrame

    Parameters
    ----------

    animator : Optional[QLottieAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    frameNumber : int
      Passed on as it is.

    Returns
    -------

    Optional[QLottieRoot]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieRoot *QBatchRenderer::getFrame(QLottieAnimation *animator, int
    #      frameNumber)
    address = self.uglySide.call(
        'ritual_ZN14QBatchRenderer8getFrameEP16QLottieAnimationi',
        self._addressOf(animator), frameNumber,
    )
    from . import QLottieRoot
    return QLottieRoot._cuteAt(address)

  @overload(QLottieAnimation, int)
  @overload(NoneType, int)
  def frameReady(
      self,
      animator: Optional[QLottieAnimation],
      frameNumber: int,
  ) -> None:
    """
    Calls Qt's 'void QBatchRenderer::frameReady(QLottieAnimation *animator,
    int frameNumber)'.

    Qt's own words: https://doc.qt.io/qt-6/qbatchrenderer.html#frameReady

    Parameters
    ----------

    animator : Optional[QLottieAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    frameNumber : int
      Passed on as it is.
    """
    #  void QBatchRenderer::frameReady(QLottieAnimation *animator, int
    #      frameNumber)
    self.uglySide.call(
        'ritual_ZN14QBatchRenderer10frameReadyEP16QLottieAnimationi',
        self._addressOf(animator), frameNumber,
    )

  @overload(QLottieAnimation)
  @overload(NoneType)
  def registerAnimator(self, animator: Optional[QLottieAnimation]) -> None:
    """
    Calls Qt's 'void QBatchRenderer::registerAnimator(QLottieAnimation
    *animator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbatchrenderer.html#registerAnimator

    Parameters
    ----------

    animator : Optional[QLottieAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBatchRenderer::registerAnimator(QLottieAnimation *animator)
    self.uglySide.call(
        'ritual_ZN14QBatchRenderer16registerAnimatorEP16QLottieAnimation',
        self._addressOf(animator),
    )

  @overload(QLottieAnimation)
  @overload(NoneType)
  def deregisterAnimator(self, animator: Optional[QLottieAnimation]) -> None:
    """
    Calls Qt's 'void QBatchRenderer::deregisterAnimator(QLottieAnimation
    *animator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbatchrenderer.html#deregisterAnimator

    Parameters
    ----------

    animator : Optional[QLottieAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBatchRenderer::deregisterAnimator(QLottieAnimation *animator)
    self.uglySide.call(
        'ritual_ZN14QBatchRenderer18deregisterAnimatorEP16QLottieAnimation',
        self._addressOf(animator),
    )

  @overload(QLottieAnimation, int)
  @overload(NoneType, int)
  def frameRendered(
      self,
      animator: Optional[QLottieAnimation],
      frameNumber: int,
  ) -> None:
    """
    Calls Qt's 'void QBatchRenderer::frameRendered(QLottieAnimation
    *animator, int frameNumber)'.

    Qt's own words: https://doc.qt.io/qt-6/qbatchrenderer.html#frameRendered

    Parameters
    ----------

    animator : Optional[QLottieAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    frameNumber : int
      Passed on as it is.
    """
    #  void QBatchRenderer::frameRendered(QLottieAnimation *animator, int
    #      frameNumber)
    self.uglySide.call(
        'ritual_ZN14QBatchRenderer13frameRenderedEP16QLottieAnimationi',
        self._addressOf(animator), frameNumber,
    )

  def run(self) -> None:
    """
    Calls Qt's 'void QBatchRenderer::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qbatchrenderer.html#run
    """
    #  void QBatchRenderer::run()
    self.uglySide.call('ritual_ZN14QBatchRenderer3runEv')

  @staticmethod
  def deleteInstance(*__, **_) -> Never:
    """
    Qt's 'void QBatchRenderer::deleteInstance()': leans on
    'QBatchRenderer::m_rendererInstance', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBatchRenderer.deleteInstance' has no cute function yet. Qt's "
        "'void QBatchRenderer::deleteInstance()': leans on "
        "'QBatchRenderer::m_rendererInstance', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def gotoFrame(*__, **_) -> Never:
    """
    Qt's 'bool QBatchRenderer::gotoFrame(QLottieAnimation *animator, int
    frame)': leans on 'lcLottieQtLottieRenderThread()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBatchRenderer.gotoFrame' has no cute function yet. Qt's 'bool "
        "QBatchRenderer::gotoFrame(QLottieAnimation *animator, int frame)': "
        "leans on 'lcLottieQtLottieRenderThread()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QBatchRenderer *QBatchRenderer::instance()': leans on
    'lcLottieQtLottieRenderThread()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBatchRenderer.instance' has no cute function yet. Qt's "
        "'QBatchRenderer *QBatchRenderer::instance()': leans on "
        "'lcLottieQtLottieRenderThread()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def prerender(*__, **_) -> Never:
    """
    Qt's 'void QBatchRenderer::prerender(Entry *animEntry)': leans on
    'lcLottieQtLottieRenderThread()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBatchRenderer.prerender' has no cute function yet. Qt's 'void "
        "QBatchRenderer::prerender(Entry *animEntry)': leans on "
        "'lcLottieQtLottieRenderThread()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def pruneFrameCache(*__, **_) -> Never:
    """
    Qt's 'void QBatchRenderer::pruneFrameCache(Entry *e)': leans on
    'lcLottieQtLottieRenderThread()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBatchRenderer.pruneFrameCache' has no cute function yet. Qt's "
        "'void QBatchRenderer::pruneFrameCache(Entry *e)': leans on "
        "'lcLottieQtLottieRenderThread()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
