"""
qdesigner_internal::DesignerIconCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::DesignerIconCache to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QIcon

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DesignerIconCache(QObject):
  """
  The cute side of Qt's qdesigner_internal::DesignerIconCache: a plain Python
  object standing in front of one C++ qdesigner_internal::DesignerIconCache.

  It is built on the cute 'QObject', as Qt's
  qdesigner_internal::DesignerIconCache is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::DesignerIconCache that has a
  ritual and that Python can call so far, 5 names in all: 'metaObject', 'tr',
  'icon', 'clear', 'reloaded'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's qdesigner_internal::DesignerIconCache
  that Python can read are attributes, 1 in all: 'm_pixmapCache'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::DesignerIconCache::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::DesignerIconCache::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::DesignerIconCache is created at the first
    use, not by 'qdesigner_internal::DesignerIconCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::DesignerIconCache.
  - Qt tells when it has removed the C++
    qdesigner_internal::DesignerIconCache. Every call on the cute object, and
    every use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++.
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
    Calls Qt's 'QString qdesigner_internal::DesignerIconCache::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-designericoncache.html#tr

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
    #  QString qdesigner_internal::DesignerIconCache::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal17DesignerIconCache2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::DesignerIconCache'
  #  The signals Qt declares in qdesigner_internal::DesignerIconCache, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('reloaded',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::DesignerIconCache, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_pixmapCache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pixmapCache.GET
  def _getM_pixmapCache(
      self,
  ) -> Optional[qdesigner_internal.DesignerPixmapCache]:
    """
    Reads Qt's data member 'qdesigner_internal::DesignerPixmapCache *
    qdesigner_internal::DesignerIconCache::m_pixmapCache'.
    """
    #  reads the data member DesignerPixmapCache *
    #      qdesigner_internal::DesignerIconCache::m_pixmapCache
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal17DesignerIconCache13m_pixmapCache',
    )
    return qdesigner_internal.DesignerPixmapCache._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::DesignerIconCache::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-designericoncache.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *qdesigner_internal::DesignerIconCache::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal17DesignerIconCache10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(WAIT['qdesigner_internal.PropertySheetIconValue'])
  def icon(self, value: qdesigner_internal.PropertySheetIconValue) -> QIcon:
    """
    Calls Qt's 'QIcon qdesigner_internal::DesignerIconCache::icon(const
    PropertySheetIconValue &value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-designericoncache.html#icon

    Parameters
    ----------

    value : qdesigner_internal.PropertySheetIconValue
      Passed on as a value: Qt reads the C++
      qdesigner_internal::PropertySheetIconValue, which stays Python's own.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon qdesigner_internal::DesignerIconCache::icon(const
    #      PropertySheetIconValue &value) const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal17DesignerIconCache4iconERKNS_22Prop'
        'ertySheetIconValueE',
        self._valueOf(value),
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pixmapCache.SET
  def _setM_pixmapCache(
      self,
      value: qdesigner_internal.DesignerPixmapCache,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::DesignerPixmapCache *
    qdesigner_internal::DesignerIconCache::m_pixmapCache'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.DesignerPixmapCache, NoneType)):
      raise TypeException(
          'm_pixmapCache', value, qdesigner_internal.DesignerPixmapCache, NoneType)
    #  writes the data member DesignerPixmapCache *
    #      qdesigner_internal::DesignerIconCache::m_pixmapCache
    self.uglySide.call(
        'ritual_set_18qdesigner_internal17DesignerIconCache13m_pixmapCache',
        self._addressOf(value),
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

  @overload(WAIT['qdesigner_internal.DesignerPixmapCache'])
  @overload(NoneType)
  @overload(WAIT['qdesigner_internal.DesignerPixmapCache'], QObject)
  @overload(WAIT['qdesigner_internal.DesignerPixmapCache'], NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pixmapCache: Optional[qdesigner_internal.DesignerPixmapCache],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::DesignerIconCache::DesignerIconCache(
    DesignerPixmapCache *pixmapCache, QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-designericoncache.html

    Parameters
    ----------

    pixmapCache : Optional[qdesigner_internal.DesignerPixmapCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qdesigner_internal::DesignerIconCache::DesignerIconCache(
    #      DesignerPixmapCache *pixmapCache, QObject *parent)
    self._noteCreation(DesignerIconCache, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal17DesignerIconCacheC1EPNS_19DesignerP'
        'ixmapCacheEP7QObject',
        self._addressOf(pixmapCache), self._addressOf(parent, 'QObject'),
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

  def clear(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DesignerIconCache::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-designericoncache.html#clear
    """
    #  void qdesigner_internal::DesignerIconCache::clear()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal17DesignerIconCache5clearEv',
    )

  def reloaded(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DesignerIconCache::reloaded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-designericoncache.html#reloaded
    """
    #  void qdesigner_internal::DesignerIconCache::reloaded()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal17DesignerIconCache8reloadedEv',
    )
