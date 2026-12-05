"""
QQuickIconPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickicon_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickIconPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QQuickIcon
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickIcon = WAIT['QQuickIcon']


class QQuickIconPrivate(QSharedData):
  """
  The cute side of Qt's QQuickIconPrivate: a plain Python object standing in
  front of one C++ QQuickIconPrivate.

  It is built on the cute 'QSharedData', as Qt's QQuickIconPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QQuickIconPrivate around as a copy, so every C++
  QQuickIconPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickIconPrivate that has a ritual and that Python
  can call so far, 1 name in all: 'isResolved'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQuickIconPrivate that
  Python can read are attributes, 8 in all: 'resolveMask', 'name', 'source',
  'resolvedSource', 'width', 'height', 'color', 'cache'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickIconPrivate::~QQuickIconPrivate()': the destructor: Python
    removes its C++ QQuickIconPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickIconPrivate is created at the first use, not by
    'QQuickIconPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickIconPrivate back gives a copy the ritual made
    for Python, in a new cute QQuickIconPrivate.
  """

  #  The enums Qt writes inside QQuickIconPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ResolveProperties(CuteNum):
    """
    The enum 'QQuickIconPrivate::ResolveProperties' of Qt, with the 7 names
    Qt gives in it.
    """

    NameResolved = Kee[int](1)
    SourceResolved = Kee[int](2)
    WidthResolved = Kee[int](4)
    HeightResolved = Kee[int](8)
    ColorResolved = Kee[int](16)
    CacheResolved = Kee[int](32)
    AllPropertiesResolved = Kee[int](131071)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickIcon, int)
  def isResolved(icon: QQuickIcon, resolveMask: int) -> bool:
    """
    Calls Qt's 'bool QQuickIconPrivate::isResolved(const QQuickIcon &icon,
    int resolveMask)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickiconprivate.html#isResolved

    Parameters
    ----------

    icon : QQuickIcon
      Passed on as a value: Qt reads the C++ QQuickIcon, which stays Python's
      own.

    resolveMask : int
      Passed on as it is.
    """
    #  bool QQuickIconPrivate::isResolved(const QQuickIcon &icon, int
    #      resolveMask)
    return Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN17QQuickIconPrivate10isResolvedERK10QQuickIconi',
        CuteMixin._valueOf(icon), resolveMask,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickIconPrivate'

  #  Qt's '~QQuickIconPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickIconPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQuickIconPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickIconPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  resolveMask = Field()
  name = Field()
  source = Field()
  resolvedSource = Field()
  width = Field()
  height = Field()
  color = Field()
  cache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resolveMask.GET
  def _getResolveMask(self) -> int:
    """
    Reads Qt's data member 'int QQuickIconPrivate::resolveMask'.
    """
    #  reads the data member int QQuickIconPrivate::resolveMask
    return self.uglySide.call('ritual_get_17QQuickIconPrivate11resolveMask')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQuickIconPrivate::name'.
    """
    #  reads the data member QString QQuickIconPrivate::name
    return self.uglySide.call('ritual_get_17QQuickIconPrivate4name')

  @source.GET
  def _getSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickIconPrivate::source' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickIconPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQuickIconPrivate::source
    address = self.uglySide.call('ritual_get_17QQuickIconPrivate6source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @resolvedSource.GET
  def _getResolvedSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickIconPrivate::resolvedSource' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickIconPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQuickIconPrivate::resolvedSource
    address = self.uglySide.call(
        'ritual_get_17QQuickIconPrivate14resolvedSource',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QQuickIconPrivate::width'.
    """
    #  reads the data member int QQuickIconPrivate::width
    return self.uglySide.call('ritual_get_17QQuickIconPrivate5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QQuickIconPrivate::height'.
    """
    #  reads the data member int QQuickIconPrivate::height
    return self.uglySide.call('ritual_get_17QQuickIconPrivate6height')

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickIconPrivate::color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickIconPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QQuickIconPrivate::color
    address = self.uglySide.call('ritual_get_17QQuickIconPrivate5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @cache.GET
  def _getCache(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickIconPrivate::cache'.
    """
    #  reads the data member bool QQuickIconPrivate::cache
    return self.uglySide.call('ritual_get_17QQuickIconPrivate5cache')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resolveMask.SET
  def _setResolveMask(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickIconPrivate::resolveMask'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resolveMask', value, int)
    #  writes the data member int QQuickIconPrivate::resolveMask
    self.uglySide.call('ritual_set_17QQuickIconPrivate11resolveMask', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickIconPrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QQuickIconPrivate::name
    self.uglySide.call('ritual_set_17QQuickIconPrivate4name', value)

  @source.SET
  def _setSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickIconPrivate::source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('source', value, QUrl)
    #  writes the data member QUrl QQuickIconPrivate::source
    self.uglySide.call(
        'ritual_set_17QQuickIconPrivate6source', self._valueOf(value),
    )

  @resolvedSource.SET
  def _setResolvedSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickIconPrivate::resolvedSource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('resolvedSource', value, QUrl)
    #  writes the data member QUrl QQuickIconPrivate::resolvedSource
    self.uglySide.call(
        'ritual_set_17QQuickIconPrivate14resolvedSource',
        self._valueOf(value),
    )

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickIconPrivate::width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QQuickIconPrivate::width
    self.uglySide.call('ritual_set_17QQuickIconPrivate5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickIconPrivate::height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QQuickIconPrivate::height
    self.uglySide.call('ritual_set_17QQuickIconPrivate6height', value)

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickIconPrivate::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QQuickIconPrivate::color
    self.uglySide.call(
        'ritual_set_17QQuickIconPrivate5color', self._valueOf(value),
    )

  @cache.SET
  def _setCache(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickIconPrivate::cache'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cache', value, bool)
    #  writes the data member bool QQuickIconPrivate::cache
    self.uglySide.call('ritual_set_17QQuickIconPrivate5cache', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickIconPrivate:
    """
    Gives a new QQuickIconPrivate made by Qt's copy constructor: a C++
    QQuickIconPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickIconPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuickIconPrivate:
    """As '__copy__': C++ copies a QQuickIconPrivate whole."""
    return QQuickIconPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickIconPrivate::QQuickIconPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconprivate.html#QQuickIconPrivate
    """
    #  QQuickIconPrivate::QQuickIconPrivate()
    self._noteCreation(QQuickIconPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN17QQuickIconPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickIconPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuickIconPrivate::QQuickIconPrivate(const QQuickIconPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconprivate.html#QQuickIconPrivate

    Parameters
    ----------

    other : QQuickIconPrivate
      Passed on as a value: Qt reads the C++ QQuickIconPrivate, which stays
      Python's own.
    """
    #  QQuickIconPrivate::QQuickIconPrivate(const QQuickIconPrivate &other)
    self._noteCreation(QQuickIconPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN17QQuickIconPrivateC1ERKS_',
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
