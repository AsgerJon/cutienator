"""
QSGSoftwareRenderLoop binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwarerenderloop_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGSoftwareRenderLoop to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from ..QtGui import QSurface
from . import QSGRenderLoop

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QAnimationDriver, QMetaObject
  from ..QtGui import QImage
  from . import QQuickWindow, QSGContext, QSGRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWindow = WAIT['QQuickWindow']
  QSGContext = WAIT['QSGContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareRenderLoop(QSGRenderLoop):
  """
  The cute side of Qt's QSGSoftwareRenderLoop: a plain Python object standing
  in front of one C++ QSGSoftwareRenderLoop.

  It is built on the cute 'QSGRenderLoop', as Qt's QSGSoftwareRenderLoop is
  built on Qt's QSGRenderLoop, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGSoftwareRenderLoop that has a ritual and that
  Python can call so far, 14 names in all: 'metaObject', 'show', 'hide',
  'windowDestroyed', 'exposureChanged', 'grab', 'maybeUpdate', 'update',
  'handleUpdateRequest', 'releaseResources', 'windowSurfaceType',
  'animationDriver', 'sceneGraphContext', 'createRenderContext'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QSGSoftwareRenderLoop that Python can
  read are attributes, 4 in all: 'm_backingStores', 'sg', 'rc',
  'grabContent'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGSoftwareRenderLoop::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QSGSoftwareRenderLoop::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QSGSoftwareRenderLoop::~QSGSoftwareRenderLoop()': the destructor:
    Python never removes a C++ QSGSoftwareRenderLoop.

  What has no ritual
  ------------------

  5 of the 22 functions Qt declares: 2 not a gap; 2 leans on
  'QSGSoftwareRenderLoop; 1 Qt's library has no name for it, and its code in
  Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QSGSoftwareRenderLoop is created at the first use, not by
    'QSGSoftwareRenderLoop(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGSoftwareRenderLoop.
  - Qt tells when it has removed the C++ QSGSoftwareRenderLoop. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGSoftwareRenderLoop that has no cute function yet,
    '__init__', 'renderWindow', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSGSoftwareRenderLoop, each a class in here
  #  as in C++.

  class WindowData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGSoftwareRenderLoop::WindowData: a plain Python
    object standing in front of one C++ QSGSoftwareRenderLoop::WindowData.

    C++ hands a QSGSoftwareRenderLoop::WindowData around as a copy, so every
    C++ QSGSoftwareRenderLoop::WindowData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSGSoftwareRenderLoop::WindowData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGSoftwareRenderLoop::WindowData that Python can read are attributes, 2
    in all: 'updatePending', 'grabOnly'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGSoftwareRenderLoop::WindowData::~WindowData()': the
      destructor: Python removes its C++ QSGSoftwareRenderLoop::WindowData by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSGSoftwareRenderLoop::WindowData is created at the first use,
      not by 'QSGSoftwareRenderLoop::WindowData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGSoftwareRenderLoop::WindowData back gives a copy
      the ritual made for Python, in a new cute
      QSGSoftwareRenderLoop::WindowData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGSoftwareRenderLoop::WindowData'

    #  Qt's '~QSGSoftwareRenderLoop::WindowData()'. Naming it makes this a
    #  value class: Python owns every C++ QSGSoftwareRenderLoop::WindowData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QSGSoftwareRenderLoop10WindowDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGSoftwareRenderLoop::WindowData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    updatePending = Field()
    grabOnly = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @updatePending.GET
    def _getUpdatePending(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGSoftwareRenderLoop::WindowData::updatePending'.
      """
      #  reads the data member bool
      #      QSGSoftwareRenderLoop::WindowData::updatePending
      return self.uglySide.call(
          'ritual_get_21QSGSoftwareRenderLoop10WindowData13updatePending',
      )

    @grabOnly.GET
    def _getGrabOnly(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGSoftwareRenderLoop::WindowData::grabOnly'.
      """
      #  reads the data member bool
      #      QSGSoftwareRenderLoop::WindowData::grabOnly
      return self.uglySide.call(
          'ritual_get_21QSGSoftwareRenderLoop10WindowData8grabOnly',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @updatePending.SET
    def _setUpdatePending(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGSoftwareRenderLoop::WindowData::updatePending'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('updatePending', value, bool)
      #  writes the data member bool
      #      QSGSoftwareRenderLoop::WindowData::updatePending
      self.uglySide.call(
          'ritual_set_21QSGSoftwareRenderLoop10WindowData13updatePending',
          value,
      )

    @grabOnly.SET
    def _setGrabOnly(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGSoftwareRenderLoop::WindowData::grabOnly'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('grabOnly', value, bool)
      #  writes the data member bool
      #      QSGSoftwareRenderLoop::WindowData::grabOnly
      self.uglySide.call(
          'ritual_set_21QSGSoftwareRenderLoop10WindowData8grabOnly', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WindowData:
      """
      Gives a new QSGSoftwareRenderLoop::WindowData made by Qt's copy
      constructor: a C++ QSGSoftwareRenderLoop::WindowData of its own, which
      Python owns, holding what this one holds.
      """
      return QSGSoftwareRenderLoop.WindowData(self)

    def __deepcopy__(self, memo: dict) -> WindowData:
      """As '__copy__': C++ copies a QSGSoftwareRenderLoop::WindowData whole."""
      return QSGSoftwareRenderLoop.WindowData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGSoftwareRenderLoop::WindowData::WindowData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgsoftwarerenderloop-windowdata.html#WindowData
      """
      #  QSGSoftwareRenderLoop::WindowData::WindowData()
      self._noteCreation(
          QSGSoftwareRenderLoop.WindowData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN21QSGSoftwareRenderLoop10WindowDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGSoftwareRenderLoop.WindowData) -> None:
      """
      Notes what was given, for Qt's
      'QSGSoftwareRenderLoop::WindowData::WindowData(const
      QSGSoftwareRenderLoop::WindowData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgsoftwarerenderloop-windowdata.html#WindowData

      Parameters
      ----------

      other : QSGSoftwareRenderLoop.WindowData
        Passed on as a value: Qt reads the C++
        QSGSoftwareRenderLoop::WindowData, which stays Python's own.
      """
      #  QSGSoftwareRenderLoop::WindowData::WindowData(const
      #      QSGSoftwareRenderLoop::WindowData &other)
      self._noteCreation(
          QSGSoftwareRenderLoop.WindowData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN21QSGSoftwareRenderLoop10WindowDataC1ERKS0_',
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
  __qt_class__ = 'QSGSoftwareRenderLoop'

  #  A C++ QSGSoftwareRenderLoop Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGSoftwareRenderLoop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareRenderLoop, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_backingStores = Field()
  sg = Field()
  rc = Field()
  grabContent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_backingStores.GET
  def _getM_backingStores(self) -> QHash[QQuickWindow, QBackingStore]:
    """
    Reads Qt's data member 'QHash<QQuickWindow *, QBackingStore *>
    QSGSoftwareRenderLoop::m_backingStores' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGSoftwareRenderLoop. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QQuickWindow *, QBackingStore *>
    #      QSGSoftwareRenderLoop::m_backingStores
    address = self.uglySide.call(
        'ritual_get_21QSGSoftwareRenderLoop15m_backingStores',
    )
    from ..QtGui import QBackingStore
    return QHash[QQuickWindow, QBackingStore]._cuteInside(address, self)

  @sg.GET
  def _getSg(self) -> Optional[QSGContext]:
    """
    Reads Qt's data member 'QSGContext * QSGSoftwareRenderLoop::sg'.
    """
    #  reads the data member QSGContext * QSGSoftwareRenderLoop::sg
    address = self.uglySide.call('ritual_get_21QSGSoftwareRenderLoop2sg')
    from . import QSGContext
    return QSGContext._cuteAt(address)

  @rc.GET
  def _getRc(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext * QSGSoftwareRenderLoop::rc'.
    """
    #  reads the data member QSGRenderContext * QSGSoftwareRenderLoop::rc
    address = self.uglySide.call('ritual_get_21QSGSoftwareRenderLoop2rc')
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @grabContent.GET
  def _getGrabContent(self) -> QImage:
    """
    Reads Qt's data member 'QImage QSGSoftwareRenderLoop::grabContent' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareRenderLoop. It keeps this object alive
    while it is held.
    """
    #  reads the data member QImage QSGSoftwareRenderLoop::grabContent
    address = self.uglySide.call(
        'ritual_get_21QSGSoftwareRenderLoop11grabContent',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGSoftwareRenderLoop::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGSoftwareRenderLoop::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QSGSoftwareRenderLoop10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def windowSurfaceType(self) -> QSurface.SurfaceType:
    """
    Calls Qt's 'QSurface::SurfaceType
    QSGSoftwareRenderLoop::windowSurfaceType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#windowSurfaceType

    Returns
    -------

    QSurface.SurfaceType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSurface.SurfaceType(number)' gives.
    """
    #  QSurface::SurfaceType QSGSoftwareRenderLoop::windowSurfaceType() const
    ritual = 'ritual_ZNK21QSGSoftwareRenderLoop17windowSurfaceTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSGSoftwareRenderLoop17windowSurfaceTypeEv'
    return QSurface.SurfaceType(self.uglySide.call(ritual))

  def animationDriver(self) -> Optional[QAnimationDriver]:
    """
    Calls Qt's 'QAnimationDriver *QSGSoftwareRenderLoop::animationDriver()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#animationDriver

    Returns
    -------

    Optional[QAnimationDriver]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationDriver *QSGSoftwareRenderLoop::animationDriver() const
    ritual = 'ritual_ZNK21QSGSoftwareRenderLoop15animationDriverEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSGSoftwareRenderLoop15animationDriverEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QAnimationDriver
    return QAnimationDriver._cuteAt(address)

  def sceneGraphContext(self) -> Optional[QSGContext]:
    """
    Calls Qt's 'QSGContext *QSGSoftwareRenderLoop::sceneGraphContext()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#sceneGraphContext

    Returns
    -------

    Optional[QSGContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGContext *QSGSoftwareRenderLoop::sceneGraphContext() const
    ritual = 'ritual_ZNK21QSGSoftwareRenderLoop17sceneGraphContextEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSGSoftwareRenderLoop17sceneGraphContextEv'
    address = self.uglySide.call(ritual)
    from . import QSGContext
    return QSGContext._cuteAt(address)

  @overload(QSGContext)
  @overload(NoneType)
  def createRenderContext(
      self,
      sg: Optional[QSGContext],
  ) -> Optional[QSGRenderContext]:
    """
    Calls Qt's 'QSGRenderContext
    *QSGSoftwareRenderLoop::createRenderContext(QSGContext *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#createRenderContext

    Parameters
    ----------

    sg : Optional[QSGContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGRenderContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderContext
    #      *QSGSoftwareRenderLoop::createRenderContext(QSGContext *a0) const
    ritual = (
        'ritual_ZNK21QSGSoftwareRenderLoop19createRenderContextEP10QSGConte'
        'xt')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QSGSoftwareRenderLoop19createRenderContextEP10QS'
          'GContext')
    address = self.uglySide.call(ritual, self._addressOf(sg))
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_backingStores.SET
  def _setM_backingStores(
      self,
      value: QHash[QQuickWindow, QBackingStore],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QQuickWindow *, QBackingStore *>
    QSGSoftwareRenderLoop::m_backingStores'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QBackingStore
    if isinstance(value, (list, tuple)):
      value = QHash[QQuickWindow, QBackingStore](value)
    if not isinstance(value, QHash[QQuickWindow, QBackingStore]):
      raise TypeException(
          'm_backingStores', value, QHash[QQuickWindow, QBackingStore])
    #  writes the data member QHash<QQuickWindow *, QBackingStore *>
    #      QSGSoftwareRenderLoop::m_backingStores
    self.uglySide.call(
        'ritual_set_21QSGSoftwareRenderLoop15m_backingStores',
        self._valueOf(value),
    )

  @sg.SET
  def _setSg(self, value: QSGContext) -> None:
    """
    Writes Qt's data member 'QSGContext * QSGSoftwareRenderLoop::sg'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGContext
    if not isinstance(value, (QSGContext, NoneType)):
      raise TypeException('sg', value, QSGContext, NoneType)
    #  writes the data member QSGContext * QSGSoftwareRenderLoop::sg
    self.uglySide.call(
        'ritual_set_21QSGSoftwareRenderLoop2sg', self._addressOf(value),
    )

  @rc.SET
  def _setRc(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext * QSGSoftwareRenderLoop::rc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('rc', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext * QSGSoftwareRenderLoop::rc
    self.uglySide.call(
        'ritual_set_21QSGSoftwareRenderLoop2rc', self._addressOf(value),
    )

  @grabContent.SET
  def _setGrabContent(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QSGSoftwareRenderLoop::grabContent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('grabContent', value, QImage)
    #  writes the data member QImage QSGSoftwareRenderLoop::grabContent
    self.uglySide.call(
        'ritual_set_21QSGSoftwareRenderLoop11grabContent',
        self._valueOf(value),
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
    Qt's 'QSGSoftwareRenderLoop::QSGSoftwareRenderLoop()': leans on
    'QSGSoftwareRenderLoop::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareRenderLoop.__init__' has no cute function yet. Qt's "
        "'QSGSoftwareRenderLoop::QSGSoftwareRenderLoop()': leans on "
        "'QSGSoftwareRenderLoop::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QQuickWindow)
  @overload(NoneType)
  def show(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::show(QQuickWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#show

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::show(QQuickWindow *window)
    ritual = 'ritual_ZN21QSGSoftwareRenderLoop4showEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareRenderLoop4showEP12QQuickWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def hide(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::hide(QQuickWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#hide

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::hide(QQuickWindow *window)
    ritual = 'ritual_ZN21QSGSoftwareRenderLoop4hideEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareRenderLoop4hideEP12QQuickWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def windowDestroyed(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::windowDestroyed(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#windowDestroyed

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::windowDestroyed(QQuickWindow *window)
    ritual = (
        'ritual_ZN21QSGSoftwareRenderLoop15windowDestroyedEP12QQuickWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGSoftwareRenderLoop15windowDestroyedEP12QQuickW'
          'indow')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def exposureChanged(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::exposureChanged(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#exposureChanged

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::exposureChanged(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN21QSGSoftwareRenderLoop15exposureChangedEP12QQuickWindow',
        self._addressOf(window),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def grab(self, window: Optional[QQuickWindow]) -> QImage:
    """
    Calls Qt's 'QImage QSGSoftwareRenderLoop::grab(QQuickWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#grab

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSGSoftwareRenderLoop::grab(QQuickWindow *window)
    address = self.uglySide.call(
        'ritual_ZN21QSGSoftwareRenderLoop4grabEP12QQuickWindow',
        self._addressOf(window),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(QQuickWindow)
  @overload(NoneType)
  def maybeUpdate(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::maybeUpdate(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#maybeUpdate

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::maybeUpdate(QQuickWindow *window)
    ritual = 'ritual_ZN21QSGSoftwareRenderLoop11maybeUpdateEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGSoftwareRenderLoop11maybeUpdateEP12QQuickWindo'
          'w')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def update(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::update(QQuickWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#update

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::update(QQuickWindow *window)
    ritual = 'ritual_ZN21QSGSoftwareRenderLoop6updateEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareRenderLoop6updateEP12QQuickWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleUpdateRequest(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::handleUpdateRequest(QQuickWindow
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#handleUpdateRequest

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::handleUpdateRequest(QQuickWindow *a0)
    self.uglySide.call(
        'ritual_ZN21QSGSoftwareRenderLoop19handleUpdateRequestEP12QQuickWin'
        'dow',
        self._addressOf(window),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def releaseResources(self, a0: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderLoop::releaseResources(QQuickWindow
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderloop.html#releaseResources

    Parameters
    ----------

    a0 : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderLoop::releaseResources(QQuickWindow *a0)
    ritual = (
        'ritual_ZN21QSGSoftwareRenderLoop16releaseResourcesEP12QQuickWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGSoftwareRenderLoop16releaseResourcesEP12QQuick'
          'Window')
    self.uglySide.call(ritual, self._addressOf(a0))

  @staticmethod
  def renderWindow(*__, **_) -> Never:
    """
    Qt's 'void QSGSoftwareRenderLoop::renderWindow(QQuickWindow *window, bool
    isNewExpose)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QSG_renderWindow'; did you mean 'renderWindow'?.
    """
    raise NotImplementedError(
        "'QSGSoftwareRenderLoop.renderWindow' has no cute function yet. "
        "Qt's 'void QSGSoftwareRenderLoop::renderWindow(QQuickWindow "
        "*window, bool isNewExpose)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'QSG_renderWindow'; did you mean "
        "'renderWindow'?.")
