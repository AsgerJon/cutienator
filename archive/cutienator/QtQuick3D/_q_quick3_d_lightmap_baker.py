"""
QQuick3DLightmapBaker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dlightmapbaker_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DLightmapBaker to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick import QQuickCloseEvent
  from . import QQuick3DViewport
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DViewport = WAIT['QQuick3DViewport']
  QQuickCloseEvent = WAIT['QQuickCloseEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DLightmapBaker(QObject):
  """
  The cute side of Qt's QQuick3DLightmapBaker: a plain Python object standing
  in front of one C++ QQuick3DLightmapBaker.

  It is built on the cute 'QObject', as Qt's QQuick3DLightmapBaker is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DLightmapBaker that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr', 'bake',
  'denoise', 'onLmCancelButtonClicked', 'onLmWindowClosing', 'updateView'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DLightmapBaker that Python can read are attributes, 7 in all:
  'm_bakingRequested', 'm_denoisingRequested', 'm_currentlyBaking',
  'm_bakingControl', 'm_view', 'm_lmWindow', 'm_windowCancelRequested'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DLightmapBaker::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DLightmapBaker::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DLightmapBaker::~QQuick3DLightmapBaker()': the destructor:
    Python never removes a C++ QQuick3DLightmapBaker.
  - Qt's 'void QQuick3DLightmapBaker::bake(Callback callback)': takes a type
    Python has no way to hand over yet.
  - Qt's 'void QQuick3DLightmapBaker::denoise(Callback callback)': takes a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DLightmapBaker is created at the first use, not by
    'QQuick3DLightmapBaker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DLightmapBaker.
  - Qt tells when it has removed the C++ QQuick3DLightmapBaker. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DLightmapBaker, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class BakingStatus(CuteNum, scoped=True):
    """
    The enum 'QQuick3DLightmapBaker::BakingStatus' of Qt, with the 7 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NULL = Kee[int](0)
    Info = Kee[int](1)
    Warning = Kee[int](2)
    Error = Kee[int](3)
    Cancelled = Kee[int](4)
    Failed = Kee[int](5)
    Complete = Kee[int](6)

  #  The classes Qt writes inside QQuick3DLightmapBaker, each a class in here
  #  as in C++.

  class BakingControl(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DLightmapBaker::BakingControl: a plain
    Python object standing in front of one C++
    QQuick3DLightmapBaker::BakingControl.

    C++ hands a QQuick3DLightmapBaker::BakingControl around as a copy, so
    every C++ QQuick3DLightmapBaker::BakingControl behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuick3DLightmapBaker::BakingControl that has a
    ritual and that Python can call so far, 3 names in all: 'reset',
    'requestCancel', 'isCancelled'. It can be made from Python, in 2 ways;
    see '__init__'. The data members of Qt's
    QQuick3DLightmapBaker::BakingControl that Python can read are attributes,
    1 in all: 'cancelFlag'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DLightmapBaker::BakingControl::~BakingControl()': the
      destructor: Python removes its C++ QQuick3DLightmapBaker::BakingControl
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuick3DLightmapBaker::BakingControl is created at the first
      use, not by 'QQuick3DLightmapBaker::BakingControl(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DLightmapBaker::BakingControl back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DLightmapBaker::BakingControl.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DLightmapBaker::BakingControl'

    #  Qt's '~QQuick3DLightmapBaker::BakingControl()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QQuick3DLightmapBaker::BakingControl behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuick3DLightmapBaker13BakingControlD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DLightmapBaker::BakingControl, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    cancelFlag = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cancelFlag.GET
    def _getCancelFlag(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DLightmapBaker::BakingControl::cancelFlag'.
      """
      #  reads the data member bool
      #      QQuick3DLightmapBaker::BakingControl::cancelFlag
      return self.uglySide.call(
          'ritual_get_21QQuick3DLightmapBaker13BakingControl10cancelFlag',
      )

    def isCancelled(self) -> bool:
      """
      Calls Qt's 'bool QQuick3DLightmapBaker::BakingControl::isCancelled()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dlightmapbaker-bakingcontrol.html
      """
      #  bool QQuick3DLightmapBaker::BakingControl::isCancelled() const
      return self.uglySide.call(
          'ritual_ZNK21QQuick3DLightmapBaker13BakingControl11isCancelledEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cancelFlag.SET
    def _setCancelFlag(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DLightmapBaker::BakingControl::cancelFlag'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('cancelFlag', value, bool)
      #  writes the data member bool
      #      QQuick3DLightmapBaker::BakingControl::cancelFlag
      self.uglySide.call(
          'ritual_set_21QQuick3DLightmapBaker13BakingControl10cancelFlag',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BakingControl:
      """
      Gives a new QQuick3DLightmapBaker::BakingControl made by Qt's copy
      constructor: a C++ QQuick3DLightmapBaker::BakingControl of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DLightmapBaker.BakingControl(self)

    def __deepcopy__(self, memo: dict) -> BakingControl:
      """As '__copy__': C++ copies a QQuick3DLightmapBaker::BakingControl whole."""
      return QQuick3DLightmapBaker.BakingControl(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DLightmapBaker::BakingControl::BakingControl()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dlightmapbaker-bakingcontrol.html
      """
      #  QQuick3DLightmapBaker::BakingControl::BakingControl()
      self._noteCreation(
          QQuick3DLightmapBaker.BakingControl, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN21QQuick3DLightmapBaker13BakingControlC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DLightmapBaker.BakingControl) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DLightmapBaker::BakingControl::BakingControl(const
      QQuick3DLightmapBaker::BakingControl &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dlightmapbaker-bakingcontrol.html

      Parameters
      ----------

      other : QQuick3DLightmapBaker.BakingControl
        Passed on as a value: Qt reads the C++
        QQuick3DLightmapBaker::BakingControl, which stays Python's own.
      """
      #  QQuick3DLightmapBaker::BakingControl::BakingControl(const
      #      QQuick3DLightmapBaker::BakingControl &other)
      self._noteCreation(
          QQuick3DLightmapBaker.BakingControl, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN21QQuick3DLightmapBaker13BakingControlC1ERKS0_',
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

    def reset(self) -> None:
      """
      Calls Qt's 'void QQuick3DLightmapBaker::BakingControl::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dlightmapbaker-bakingcontrol.html#reset
      """
      #  void QQuick3DLightmapBaker::BakingControl::reset()
      self.uglySide.call(
          'ritual_ZN21QQuick3DLightmapBaker13BakingControl5resetEv',
      )

    def requestCancel(self) -> None:
      """
      Calls Qt's 'void
      QQuick3DLightmapBaker::BakingControl::requestCancel()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dlightmapbaker-bakingcontrol.html
      """
      #  void QQuick3DLightmapBaker::BakingControl::requestCancel()
      self.uglySide.call(
          'ritual_ZN21QQuick3DLightmapBaker13BakingControl13requestCancelEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DLightmapBaker::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DLightmapBaker::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN21QQuick3DLightmapBaker2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DLightmapBaker'

  #  A C++ QQuick3DLightmapBaker Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DLightmapBaker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DLightmapBaker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_bakingRequested = Field()
  m_denoisingRequested = Field()
  m_currentlyBaking = Field()
  m_bakingControl = Field()
  m_view = Field()
  m_lmWindow = Field()
  m_windowCancelRequested = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bakingRequested.GET
  def _getM_bakingRequested(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DLightmapBaker::m_bakingRequested'.
    """
    #  reads the data member bool QQuick3DLightmapBaker::m_bakingRequested
    return self.uglySide.call(
        'ritual_get_21QQuick3DLightmapBaker17m_bakingRequested',
    )

  @m_denoisingRequested.GET
  def _getM_denoisingRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DLightmapBaker::m_denoisingRequested'.
    """
    #  reads the data member bool QQuick3DLightmapBaker::m_denoisingRequested
    return self.uglySide.call(
        'ritual_get_21QQuick3DLightmapBaker20m_denoisingRequested',
    )

  @m_currentlyBaking.GET
  def _getM_currentlyBaking(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DLightmapBaker::m_currentlyBaking'.
    """
    #  reads the data member bool QQuick3DLightmapBaker::m_currentlyBaking
    return self.uglySide.call(
        'ritual_get_21QQuick3DLightmapBaker17m_currentlyBaking',
    )

  @m_bakingControl.GET
  def _getM_bakingControl(self) -> Optional[BakingControl]:
    """
    Reads Qt's data member 'QQuick3DLightmapBaker::BakingControl *
    QQuick3DLightmapBaker::m_bakingControl'.
    """
    #  reads the data member BakingControl *
    #      QQuick3DLightmapBaker::m_bakingControl
    address = self.uglySide.call(
        'ritual_get_21QQuick3DLightmapBaker15m_bakingControl',
    )
    return QQuick3DLightmapBaker.BakingControl._cuteAt(address)

  @m_view.GET
  def _getM_view(self) -> Optional[QQuick3DViewport]:
    """
    Reads Qt's data member 'QQuick3DViewport *
    QQuick3DLightmapBaker::m_view'.
    """
    #  reads the data member QQuick3DViewport * QQuick3DLightmapBaker::m_view
    address = self.uglySide.call('ritual_get_21QQuick3DLightmapBaker6m_view')
    from . import QQuick3DViewport
    return QQuick3DViewport._cuteAt(address)

  @m_lmWindow.GET
  def _getM_lmWindow(self) -> Optional[QQuickView]:
    """
    Reads Qt's data member 'QQuickView * QQuick3DLightmapBaker::m_lmWindow'.
    """
    #  reads the data member QQuickView * QQuick3DLightmapBaker::m_lmWindow
    address = self.uglySide.call(
        'ritual_get_21QQuick3DLightmapBaker10m_lmWindow',
    )
    from ..QtQuick import QQuickView
    return QQuickView._cuteAt(address)

  @m_windowCancelRequested.GET
  def _getM_windowCancelRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DLightmapBaker::m_windowCancelRequested'.
    """
    #  reads the data member bool
    #      QQuick3DLightmapBaker::m_windowCancelRequested
    return self.uglySide.call(
        'ritual_get_21QQuick3DLightmapBaker23m_windowCancelRequested',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DLightmapBaker::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DLightmapBaker::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DLightmapBaker10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bakingRequested.SET
  def _setM_bakingRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DLightmapBaker::m_bakingRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_bakingRequested', value, bool)
    #  writes the data member bool QQuick3DLightmapBaker::m_bakingRequested
    self.uglySide.call(
        'ritual_set_21QQuick3DLightmapBaker17m_bakingRequested', value,
    )

  @m_denoisingRequested.SET
  def _setM_denoisingRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DLightmapBaker::m_denoisingRequested'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_denoisingRequested', value, bool)
    #  writes the data member bool
    #      QQuick3DLightmapBaker::m_denoisingRequested
    self.uglySide.call(
        'ritual_set_21QQuick3DLightmapBaker20m_denoisingRequested', value,
    )

  @m_currentlyBaking.SET
  def _setM_currentlyBaking(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DLightmapBaker::m_currentlyBaking'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_currentlyBaking', value, bool)
    #  writes the data member bool QQuick3DLightmapBaker::m_currentlyBaking
    self.uglySide.call(
        'ritual_set_21QQuick3DLightmapBaker17m_currentlyBaking', value,
    )

  @m_bakingControl.SET
  def _setM_bakingControl(self, value: BakingControl) -> None:
    """
    Writes Qt's data member 'QQuick3DLightmapBaker::BakingControl *
    QQuick3DLightmapBaker::m_bakingControl'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DLightmapBaker.BakingControl, NoneType)):
      raise TypeException(
          'm_bakingControl', value, QQuick3DLightmapBaker.BakingControl, NoneType)
    #  writes the data member BakingControl *
    #      QQuick3DLightmapBaker::m_bakingControl
    self.uglySide.call(
        'ritual_set_21QQuick3DLightmapBaker15m_bakingControl',
        self._addressOf(value),
    )

  @m_view.SET
  def _setM_view(self, value: QQuick3DViewport) -> None:
    """
    Writes Qt's data member 'QQuick3DViewport *
    QQuick3DLightmapBaker::m_view'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DViewport
    if not isinstance(value, (QQuick3DViewport, NoneType)):
      raise TypeException('m_view', value, QQuick3DViewport, NoneType)
    #  writes the data member QQuick3DViewport *
    #      QQuick3DLightmapBaker::m_view
    self.uglySide.call(
        'ritual_set_21QQuick3DLightmapBaker6m_view', self._addressOf(value),
    )

  @m_lmWindow.SET
  def _setM_lmWindow(self, value: QQuickView) -> None:
    """
    Writes Qt's data member 'QQuickView * QQuick3DLightmapBaker::m_lmWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickView
    if not isinstance(value, (QQuickView, NoneType)):
      raise TypeException('m_lmWindow', value, QQuickView, NoneType)
    #  writes the data member QQuickView * QQuick3DLightmapBaker::m_lmWindow
    self.uglySide.call(
        'ritual_set_21QQuick3DLightmapBaker10m_lmWindow',
        self._addressOf(value),
    )

  @m_windowCancelRequested.SET
  def _setM_windowCancelRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DLightmapBaker::m_windowCancelRequested'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_windowCancelRequested', value, bool)
    #  writes the data member bool
    #      QQuick3DLightmapBaker::m_windowCancelRequested
    self.uglySide.call(
        'ritual_set_21QQuick3DLightmapBaker23m_windowCancelRequested', value,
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

  @overload(QQuick3DViewport)
  @overload(NoneType)
  def __init__(self, view: Optional[QQuick3DViewport]) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DLightmapBaker::QQuick3DLightmapBaker(QQuick3DViewport *view)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#QQuick3DLightmapBaker

    Parameters
    ----------

    view : Optional[QQuick3DViewport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuick3DLightmapBaker::QQuick3DLightmapBaker(QQuick3DViewport *view)
    self._noteCreation(QQuick3DLightmapBaker, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DLightmapBakerC1EP16QQuick3DViewport',
        self._addressOf(view),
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

  def bake(self) -> None:
    """
    Calls Qt's 'void QQuick3DLightmapBaker::bake()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#bake
    """
    #  void QQuick3DLightmapBaker::bake()
    self.uglySide.call('ritual_ZN21QQuick3DLightmapBaker4bakeEv')

  def denoise(self) -> None:
    """
    Calls Qt's 'void QQuick3DLightmapBaker::denoise()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#denoise
    """
    #  void QQuick3DLightmapBaker::denoise()
    self.uglySide.call('ritual_ZN21QQuick3DLightmapBaker7denoiseEv')

  def onLmCancelButtonClicked(self) -> None:
    """
    Calls Qt's 'void QQuick3DLightmapBaker::onLmCancelButtonClicked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#onLmCancelButtonClicked
    """
    #  void QQuick3DLightmapBaker::onLmCancelButtonClicked()
    self.uglySide.call(
        'ritual_ZN21QQuick3DLightmapBaker23onLmCancelButtonClickedEv',
    )

  @overload(QQuickCloseEvent)
  @overload(NoneType)
  def onLmWindowClosing(self, event: Optional[QQuickCloseEvent]) -> None:
    """
    Calls Qt's 'void
    QQuick3DLightmapBaker::onLmWindowClosing(QQuickCloseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#onLmWindowClosing

    Parameters
    ----------

    event : Optional[QQuickCloseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DLightmapBaker::onLmWindowClosing(QQuickCloseEvent *event)
    self.uglySide.call(
        'ritual_ZN21QQuick3DLightmapBaker17onLmWindowClosingEP16QQuickClose'
        'Event',
        self._addressOf(event),
    )

  def updateView(self) -> None:
    """
    Calls Qt's 'void QQuick3DLightmapBaker::updateView()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dlightmapbaker.html#updateView
    """
    #  void QQuick3DLightmapBaker::updateView()
    self.uglySide.call('ritual_ZN21QQuick3DLightmapBaker10updateViewEv')
