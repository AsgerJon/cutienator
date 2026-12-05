"""
QtPrivate::QAutoResetEventEventFD binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qautoresetevent_linux_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtPrivate::QAutoResetEventEventFD to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAutoResetEventEventFD(QObject):
  """
  The cute side of Qt's QtPrivate::QAutoResetEventEventFD: a plain Python
  object standing in front of one C++ QtPrivate::QAutoResetEventEventFD.

  It is built on the cute 'QObject', as Qt's
  QtPrivate::QAutoResetEventEventFD is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtPrivate::QAutoResetEventEventFD that has a ritual
  and that Python can call so far, 5 names in all: 'metaObject', 'tr',
  'isValid', 'set', 'activated'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QtPrivate::QAutoResetEventEventFD that
  Python can read are attributes, 1 in all: 'm_fd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtPrivate::QAutoResetEventEventFD::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QtPrivate::QAutoResetEventEventFD::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtPrivate::QAutoResetEventEventFD::~QAutoResetEventEventFD()': the
    destructor: Python never removes a C++ QtPrivate::QAutoResetEventEventFD.

  What has no ritual
  ------------------

  8 of the 17 functions Qt declares: 4 forbidden; 2 not a gap; 2 a template.

  What to expect
  --------------

  - The C++ QtPrivate::QAutoResetEventEventFD is created at the first use,
    not by 'QtPrivate::QAutoResetEventEventFD(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::QAutoResetEventEventFD.
  - Qt tells when it has removed the C++ QtPrivate::QAutoResetEventEventFD.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtPrivate::QAutoResetEventEventFD that has no cute
    function yet, 'callOnActivated', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
    Calls Qt's 'QString QtPrivate::QAutoResetEventEventFD::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qautoreseteventeventfd.html#tr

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
    #  QString QtPrivate::QAutoResetEventEventFD::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN9QtPrivate22QAutoResetEventEventFD2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QAutoResetEventEventFD'
  #  The signals Qt declares in QtPrivate::QAutoResetEventEventFD, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('activated',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QAutoResetEventEventFD, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_fd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fd.GET
  def _getM_fd(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::QAutoResetEventEventFD::m_fd'.
    """
    #  reads the data member int QtPrivate::QAutoResetEventEventFD::m_fd
    return self.uglySide.call(
        'ritual_get_9QtPrivate22QAutoResetEventEventFD4m_fd',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtPrivate::QAutoResetEventEventFD::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qautoreseteventeventfd.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtPrivate::QAutoResetEventEventFD::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate22QAutoResetEventEventFD10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QAutoResetEventEventFD::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qautoreseteventeventfd.html#isValid
    """
    #  bool QtPrivate::QAutoResetEventEventFD::isValid() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate22QAutoResetEventEventFD7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fd.SET
  def _setM_fd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::QAutoResetEventEventFD::m_fd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fd', value, int)
    #  writes the data member int QtPrivate::QAutoResetEventEventFD::m_fd
    self.uglySide.call(
        'ritual_set_9QtPrivate22QAutoResetEventEventFD4m_fd', value,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QAutoResetEventEventFD::QAutoResetEventEventFD(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qautoreseteventeventfd.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QtPrivate::QAutoResetEventEventFD::QAutoResetEventEventFD(QObject
    #      *parent)
    self._noteCreation(QAutoResetEventEventFD, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN9QtPrivate22QAutoResetEventEventFDC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def set(self) -> None:
    """
    Calls Qt's 'void QtPrivate::QAutoResetEventEventFD::set()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qautoreseteventeventfd.html#set
    """
    #  void QtPrivate::QAutoResetEventEventFD::set()
    self.uglySide.call('ritual_ZN9QtPrivate22QAutoResetEventEventFD3setEv')

  def activated(self) -> None:
    """
    Calls Qt's 'void QtPrivate::QAutoResetEventEventFD::activated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qautoreseteventeventfd.html#activated
    """
    #  void QtPrivate::QAutoResetEventEventFD::activated()
    self.uglySide.call(
        'ritual_ZN9QtPrivate22QAutoResetEventEventFD9activatedEv',
    )

  @staticmethod
  def callOnActivated(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::QAutoResetEventEventFD::callOnActivated': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QtPrivate.QAutoResetEventEventFD.callOnActivated' has no cute "
        "function yet. Qt's "
        "'QtPrivate::QAutoResetEventEventFD::callOnActivated': a template: "
        "a pattern and no single function.")
