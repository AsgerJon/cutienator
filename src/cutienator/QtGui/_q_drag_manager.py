"""
QDragManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdnd_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDragManager to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QDrag
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDrag = WAIT['QDrag']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDragManager(QObject):
  """
  The cute side of Qt's QDragManager: a plain Python object standing in front
  of one C++ QDragManager.

  It is built on the cute 'QObject', as Qt's QDragManager is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDragManager that has a ritual and that Python can
  call so far, 8 names in all: 'metaObject', 'tr', 'self', 'drag',
  'setCurrentTarget', 'currentTarget', 'object', 'source'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QDragManager that Python can read are attributes, 3 in all:
  'm_currentDropTarget', 'm_platformDrag', 'm_object'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDragManager::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QDragManager::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QDragManager::~QDragManager()': the destructor: Python never
    removes a C++ QDragManager.
  - Qt's 'writes the data member QPointer<QDrag> QDragManager::m_object': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 18 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QDragManager is created at the first use, not by
    'QDragManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDragManager.
  - Qt tells when it has removed the C++ QDragManager. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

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
    Calls Qt's 'QString QDragManager::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#tr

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
    #  QString QDragManager::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QDragManager2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def self() -> Optional[QDragManager]:
    """
    Calls Qt's 'QDragManager *QDragManager::self()'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#self

    Returns
    -------

    Optional[QDragManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDragManager *QDragManager::self()
    address = Rituals.callFrom('QtGui', 'ritual_ZN12QDragManager4selfEv')
    return QDragManager._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDragManager'

  #  A C++ QDragManager Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDragManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDragManager, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_currentDropTarget = Field()
  m_platformDrag = Field()
  m_object = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentDropTarget.GET
  def _getM_currentDropTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QDragManager::m_currentDropTarget'.
    """
    #  reads the data member QObject * QDragManager::m_currentDropTarget
    address = self.uglySide.call(
        'ritual_get_12QDragManager19m_currentDropTarget',
    )
    return QObject._cuteAt(address)

  @m_platformDrag.GET
  def _getM_platformDrag(self) -> Optional[QPlatformDrag]:
    """
    Reads Qt's data member 'QPlatformDrag * QDragManager::m_platformDrag'.
    """
    #  reads the data member QPlatformDrag * QDragManager::m_platformDrag
    address = self.uglySide.call('ritual_get_12QDragManager14m_platformDrag')
    from . import QPlatformDrag
    return QPlatformDrag._cuteAt(address)

  @m_object.GET
  def _getM_object(self) -> Optional[QDrag]:
    """
    Reads Qt's data member 'QPointer<QDrag> QDragManager::m_object'.
    """
    #  reads the data member QPointer<QDrag> QDragManager::m_object
    address = self.uglySide.call('ritual_get_12QDragManager8m_object')
    from . import QDrag
    return QDrag._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDragManager::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDragManager::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QDragManager10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def currentTarget(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QDragManager::currentTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#currentTarget

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QDragManager::currentTarget() const
    address = self.uglySide.call('ritual_ZNK12QDragManager13currentTargetEv')
    return QObject._cuteAt(address)

  def object(self) -> Optional[QDrag]:
    """
    Calls Qt's 'QPointer<QDrag> QDragManager::object() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#object

    Returns
    -------

    Optional[QDrag]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  QPointer<QDrag> QDragManager::object() const
    address = self.uglySide.call('ritual_ZNK12QDragManager6objectEv')
    from . import QDrag
    return QDrag._cuteAt(address)

  def source(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QDragManager::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#source

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QDragManager::source() const
    address = self.uglySide.call('ritual_ZNK12QDragManager6sourceEv')
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentDropTarget.SET
  def _setM_currentDropTarget(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QDragManager::m_currentDropTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_currentDropTarget', value, QObject, NoneType)
    #  writes the data member QObject * QDragManager::m_currentDropTarget
    self.uglySide.call(
        'ritual_set_12QDragManager19m_currentDropTarget',
        self._addressOf(value, 'QObject'),
    )

  @m_platformDrag.SET
  def _setM_platformDrag(self, value: QPlatformDrag) -> None:
    """
    Writes Qt's data member 'QPlatformDrag * QDragManager::m_platformDrag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlatformDrag
    if not isinstance(value, (QPlatformDrag, NoneType)):
      raise TypeException('m_platformDrag', value, QPlatformDrag, NoneType)
    #  writes the data member QPlatformDrag * QDragManager::m_platformDrag
    self.uglySide.call(
        'ritual_set_12QDragManager14m_platformDrag', self._addressOf(value),
    )

  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, bool)
  @overload(NoneType, bool)
  def setCurrentTarget(
      self,
      target: Optional[QObject],
      dropped: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QDragManager::setCurrentTarget(QObject *target, bool
    dropped)'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#setCurrentTarget

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dropped : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QDragManager::setCurrentTarget(QObject *target, bool dropped)
    self.uglySide.call(
        'ritual_ZN12QDragManager16setCurrentTargetEP7QObjectb',
        self._addressOf(target, 'QObject'), dropped,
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
    Notes what was given, for Qt's 'QDragManager::QDragManager()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#QDragManager
    """
    #  QDragManager::QDragManager()
    self._noteCreation(QDragManager, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QDragManagerC1Ev',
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

  @overload(QDrag)
  @overload(NoneType)
  def drag(self, o: Optional[QDrag]) -> Qt.DropAction:
    """
    Calls Qt's 'Qt::DropAction QDragManager::drag(QDrag *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdragmanager.html#drag

    Parameters
    ----------

    o : Optional[QDrag]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.DropAction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.DropAction(number)'
      gives.
    """
    #  Qt::DropAction QDragManager::drag(QDrag *a0)
    return Qt.DropAction(self.uglySide.call(
        'ritual_ZN12QDragManager4dragEP5QDrag', self._addressOf(o),
    ))
