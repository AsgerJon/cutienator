"""
QMovableTabWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtabbar_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMovableTabWidget to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPaintEvent, QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintEvent = WAIT['QPaintEvent']
  QPixmap = WAIT['QPixmap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMovableTabWidget(QWidget):
  """
  The cute side of Qt's QMovableTabWidget: a plain Python object standing in
  front of one C++ QMovableTabWidget.

  It is built on the cute 'QWidget', as Qt's QMovableTabWidget is built on
  Qt's QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMovableTabWidget that has a ritual and that Python
  can call so far, 2 names in all: 'setPixmap', 'paintEvent'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QMovableTabWidget that Python can read are attributes, 1 in all:
  'm_pixmap'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QMovableTabWidget is created at the first use, not by
    'QMovableTabWidget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMovableTabWidget.
  - Qt tells when it has removed the C++ QMovableTabWidget. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMovableTabWidget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMovableTabWidget, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pixmap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pixmap.GET
  def _getM_pixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QMovableTabWidget::m_pixmap' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMovableTabWidget. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPixmap QMovableTabWidget::m_pixmap
    address = self.uglySide.call('ritual_get_17QMovableTabWidget8m_pixmap')
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pixmap.SET
  def _setM_pixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QMovableTabWidget::m_pixmap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_pixmap', value, QPixmap)
    #  writes the data member QPixmap QMovableTabWidget::m_pixmap
    self.uglySide.call(
        'ritual_set_17QMovableTabWidget8m_pixmap', self._valueOf(value),
    )

  @overload(QPixmap)
  def setPixmap(self, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'void QMovableTabWidget::setPixmap(const QPixmap &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qmovabletabwidget.html#setPixmap

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  void QMovableTabWidget::setPixmap(const QPixmap &pixmap)
    self.uglySide.call(
        'ritual_ZN17QMovableTabWidget9setPixmapERK7QPixmap',
        self._valueOf(pixmap),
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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Notes what was given, for Qt's
    'QMovableTabWidget::QMovableTabWidget(QWidget *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmovabletabwidget.html#QMovableTabWidget

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QMovableTabWidget::QMovableTabWidget(QWidget *parent)
    self._noteCreation(QMovableTabWidget, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QMovableTabWidgetC1EP7QWidget',
        self._addressOf(parent),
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

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, e: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QMovableTabWidget::paintEvent(QPaintEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qmovabletabwidget.html#paintEvent

    Parameters
    ----------

    e : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMovableTabWidget::paintEvent(QPaintEvent *e)
    ritual = 'ritual_ZN17QMovableTabWidget10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QMovableTabWidget10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(e))
