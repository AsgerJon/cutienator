"""
QCachedPainter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qstyle_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCachedPainter to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect, QSize
  from ..QtGui import QPainter
  from . import QStyleOption
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']
  QStyleOption = WAIT['QStyleOption']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCachedPainter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCachedPainter: a plain Python object standing in
  front of one C++ QCachedPainter.

  What exists
  -----------

  Every function of Qt's QCachedPainter that has a ritual and that Python can
  call so far, 5 names in all: 'finish', 'needsPainting', 'pixmapRect',
  'painter', 'cleanupPixmapCache'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QCachedPainter that Python can read
  are attributes, 7 in all: 'm_painter', 'm_option', 'm_pixmapName',
  'm_pixmap', 'm_paintRect', 'm_alreadyCached', 'm_pixmapDrawn'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCachedPainter::~QCachedPainter()': the destructor: Python never
    removes a C++ QCachedPainter.
  - Qt's 'QPainter *QCachedPainter::operator->()': an operator Python has no
    name for.

  What to expect
  --------------

  - The C++ QCachedPainter is created at the first use, not by
    'QCachedPainter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCachedPainter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def cleanupPixmapCache() -> None:
    """
    Calls Qt's 'void QCachedPainter::cleanupPixmapCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcachedpainter.html#cleanupPixmapCache
    """
    #  void QCachedPainter::cleanupPixmapCache()
    Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QCachedPainter18cleanupPixmapCacheEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCachedPainter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCachedPainter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_painter = Field()
  m_option = Field()
  m_pixmapName = Field()
  m_pixmap = Field()
  m_paintRect = Field()
  m_alreadyCached = Field()
  m_pixmapDrawn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_painter.GET
  def _getM_painter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QCachedPainter::m_painter'.
    """
    #  reads the data member QPainter * QCachedPainter::m_painter
    address = self.uglySide.call('ritual_get_14QCachedPainter9m_painter')
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)

  @m_option.GET
  def _getM_option(self) -> Optional[QStyleOption]:
    """
    Reads Qt's data member 'const QStyleOption * QCachedPainter::m_option'.
    """
    #  reads the data member const QStyleOption * QCachedPainter::m_option
    address = self.uglySide.call('ritual_get_14QCachedPainter8m_option')
    from . import QStyleOption
    return QStyleOption._cuteAt(address)

  @m_pixmapName.GET
  def _getM_pixmapName(self) -> str:
    """
    Reads Qt's data member 'QString QCachedPainter::m_pixmapName'.
    """
    #  reads the data member QString QCachedPainter::m_pixmapName
    return self.uglySide.call('ritual_get_14QCachedPainter12m_pixmapName')

  @m_pixmap.GET
  def _getM_pixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QCachedPainter::m_pixmap' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QCachedPainter. It keeps this object alive while it is held.
    """
    #  reads the data member QPixmap QCachedPainter::m_pixmap
    address = self.uglySide.call('ritual_get_14QCachedPainter8m_pixmap')
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_paintRect.GET
  def _getM_paintRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QCachedPainter::m_paintRect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QCachedPainter. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QCachedPainter::m_paintRect
    address = self.uglySide.call('ritual_get_14QCachedPainter11m_paintRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_alreadyCached.GET
  def _getM_alreadyCached(self) -> bool:
    """
    Reads Qt's data member 'bool QCachedPainter::m_alreadyCached'.
    """
    #  reads the data member bool QCachedPainter::m_alreadyCached
    return self.uglySide.call('ritual_get_14QCachedPainter15m_alreadyCached')

  @m_pixmapDrawn.GET
  def _getM_pixmapDrawn(self) -> bool:
    """
    Reads Qt's data member 'bool QCachedPainter::m_pixmapDrawn'.
    """
    #  reads the data member bool QCachedPainter::m_pixmapDrawn
    return self.uglySide.call('ritual_get_14QCachedPainter13m_pixmapDrawn')

  def needsPainting(self) -> bool:
    """
    Calls Qt's 'bool QCachedPainter::needsPainting() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcachedpainter.html#needsPainting
    """
    #  bool QCachedPainter::needsPainting() const
    return self.uglySide.call('ritual_ZNK14QCachedPainter13needsPaintingEv')

  def pixmapRect(self) -> QRect:
    """
    Calls Qt's 'QRect QCachedPainter::pixmapRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcachedpainter.html#pixmapRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QCachedPainter::pixmapRect() const
    address = self.uglySide.call('ritual_ZNK14QCachedPainter10pixmapRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_painter.SET
  def _setM_painter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QCachedPainter::m_painter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('m_painter', value, QPainter, NoneType)
    #  writes the data member QPainter * QCachedPainter::m_painter
    self.uglySide.call(
        'ritual_set_14QCachedPainter9m_painter', self._addressOf(value),
    )

  @m_option.SET
  def _setM_option(self, value: QStyleOption) -> None:
    """
    Writes Qt's data member 'const QStyleOption * QCachedPainter::m_option'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QStyleOption
    if not isinstance(value, (QStyleOption, NoneType)):
      raise TypeException('m_option', value, QStyleOption, NoneType)
    #  writes the data member const QStyleOption * QCachedPainter::m_option
    self.uglySide.call(
        'ritual_set_14QCachedPainter8m_option', self._addressOf(value),
    )

  @m_pixmapName.SET
  def _setM_pixmapName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCachedPainter::m_pixmapName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pixmapName', value, str)
    #  writes the data member QString QCachedPainter::m_pixmapName
    self.uglySide.call('ritual_set_14QCachedPainter12m_pixmapName', value)

  @m_pixmap.SET
  def _setM_pixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QCachedPainter::m_pixmap'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_pixmap', value, QPixmap)
    #  writes the data member QPixmap QCachedPainter::m_pixmap
    self.uglySide.call(
        'ritual_set_14QCachedPainter8m_pixmap', self._valueOf(value),
    )

  @m_paintRect.SET
  def _setM_paintRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QCachedPainter::m_paintRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_paintRect', value, QRect)
    #  writes the data member QRect QCachedPainter::m_paintRect
    self.uglySide.call(
        'ritual_set_14QCachedPainter11m_paintRect', self._valueOf(value),
    )

  @m_alreadyCached.SET
  def _setM_alreadyCached(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCachedPainter::m_alreadyCached'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_alreadyCached', value, bool)
    #  writes the data member bool QCachedPainter::m_alreadyCached
    self.uglySide.call('ritual_set_14QCachedPainter15m_alreadyCached', value)

  @m_pixmapDrawn.SET
  def _setM_pixmapDrawn(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCachedPainter::m_pixmapDrawn'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pixmapDrawn', value, bool)
    #  writes the data member bool QCachedPainter::m_pixmapDrawn
    self.uglySide.call('ritual_set_14QCachedPainter13m_pixmapDrawn', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPainter, str, QStyleOption)
  @overload(QPainter, str, NoneType)
  @overload(NoneType, str, QStyleOption)
  @overload(NoneType, str, NoneType)
  @overload(QPainter, str, QStyleOption, QSize)
  @overload(QPainter, str, NoneType, QSize)
  @overload(NoneType, str, QStyleOption, QSize)
  @overload(NoneType, str, NoneType, QSize)
  @overload(QPainter, str, QStyleOption, QSize, QRect)
  @overload(QPainter, str, NoneType, QSize, QRect)
  @overload(NoneType, str, QStyleOption, QSize, QRect)
  @overload(NoneType, str, NoneType, QSize, QRect)
  def __init__(
      self,
      painter: Optional[QPainter],
      cachePrefix: str,
      option: Optional[QStyleOption],
      size: Optional[QSize] = None,
      paintRect: Optional[QRect] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QCachedPainter::QCachedPainter(QPainter
    *painter, const QString &cachePrefix, const QStyleOption *option, QSize
    size, QRect paintRect)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcachedpainter.html#QCachedPainter

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cachePrefix : str
      Passed on as it is: a QString is made of it for the call.

    option : Optional[QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : Optional[QSize]
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
      May be left out, as in Qt: a new 'QSize()' is then passed on.

    paintRect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.
    """
    #  QCachedPainter::QCachedPainter(QPainter *painter, const QString
    #      &cachePrefix, const QStyleOption *option, QSize size, QRect
    #      paintRect)
    if size is None:
      from ..QtCore import QSize
      size = QSize()
    if paintRect is None:
      from ..QtCore import QRect
      paintRect = QRect()
    self._noteCreation(QCachedPainter, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN14QCachedPainterC1EP8QPainterRK7QStringPK12QStyleOption5Q'
        'Size5QRect',
        self._addressOf(painter), cachePrefix, self._addressOf(option),
        self._valueOf(size), self._valueOf(paintRect),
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

  def finish(self) -> None:
    """
    Calls Qt's 'void QCachedPainter::finish()'.

    Qt's own words: https://doc.qt.io/qt-6/qcachedpainter.html#finish
    """
    #  void QCachedPainter::finish()
    self.uglySide.call('ritual_ZN14QCachedPainter6finishEv')

  def painter(self) -> Optional[QPainter]:
    """
    Calls Qt's 'QPainter *QCachedPainter::painter()'.

    Qt's own words: https://doc.qt.io/qt-6/qcachedpainter.html#painter

    Returns
    -------

    Optional[QPainter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPainter *QCachedPainter::painter()
    address = self.uglySide.call('ritual_ZN14QCachedPainter7painterEv')
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)
