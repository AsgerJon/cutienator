"""
QSvgGlyph binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgfont_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgGlyph to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QPainterPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']


class QSvgGlyph(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgGlyph: a plain Python object standing in front of
  one C++ QSvgGlyph.

  C++ hands a QSvgGlyph around as a copy, so every C++ QSvgGlyph behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSvgGlyph yet. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QSvgGlyph that Python can read are
  attributes, 3 in all: 'm_unicode', 'm_path', 'm_horizAdvX'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgGlyph::~QSvgGlyph()': the destructor: Python removes its C++
    QSvgGlyph by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgGlyph is created at the first use, not by 'QSvgGlyph(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgGlyph back gives a copy the ritual made for
    Python, in a new cute QSvgGlyph.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgGlyph'

  #  Qt's '~QSvgGlyph()'. Naming it makes this a value class: Python owns
  #  every C++ QSvgGlyph behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QSvgGlyphD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgGlyph, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_unicode = Field()
  m_path = Field()
  m_horizAdvX = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_unicode.GET
  def _getM_unicode(self) -> str:
    """
    Reads Qt's data member 'QString QSvgGlyph::m_unicode'.
    """
    #  reads the data member QString QSvgGlyph::m_unicode
    return self.uglySide.call('ritual_get_9QSvgGlyph9m_unicode')

  @m_path.GET
  def _getM_path(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QSvgGlyph::m_path' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgGlyph. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath QSvgGlyph::m_path
    address = self.uglySide.call('ritual_get_9QSvgGlyph6m_path')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_horizAdvX.GET
  def _getM_horizAdvX(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgGlyph::m_horizAdvX'.
    """
    #  reads the data member qreal QSvgGlyph::m_horizAdvX
    return self.uglySide.call('ritual_get_9QSvgGlyph11m_horizAdvX')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_unicode.SET
  def _setM_unicode(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgGlyph::m_unicode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_unicode', value, str)
    #  writes the data member QString QSvgGlyph::m_unicode
    self.uglySide.call('ritual_set_9QSvgGlyph9m_unicode', value)

  @m_path.SET
  def _setM_path(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QSvgGlyph::m_path'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_path', value, QPainterPath)
    #  writes the data member QPainterPath QSvgGlyph::m_path
    self.uglySide.call('ritual_set_9QSvgGlyph6m_path', self._valueOf(value))

  @m_horizAdvX.SET
  def _setM_horizAdvX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgGlyph::m_horizAdvX'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_horizAdvX', value, int, float)
    #  writes the data member qreal QSvgGlyph::m_horizAdvX
    self.uglySide.call('ritual_set_9QSvgGlyph11m_horizAdvX', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgGlyph:
    """
    Gives a new QSvgGlyph made by Qt's copy constructor: a C++ QSvgGlyph of
    its own, which Python owns, holding what this one holds.
    """
    return QSvgGlyph(self)

  def __deepcopy__(self, memo: dict) -> QSvgGlyph:
    """As '__copy__': C++ copies a QSvgGlyph whole."""
    return QSvgGlyph(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QPainterPath, float)
  def __init__(
      self,
      unicode: str,
      path: QPainterPath,
      horizAdvX: float,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgGlyph::QSvgGlyph(const QString
    &unicode, const QPainterPath &path, qreal horizAdvX)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgglyph.html#QSvgGlyph

    Parameters
    ----------

    unicode : str
      Passed on as it is: a QString is made of it for the call.

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    horizAdvX : float
      Passed on as it is.
    """
    #  QSvgGlyph::QSvgGlyph(const QString &unicode, const QPainterPath &path,
    #      qreal horizAdvX)
    self._noteCreation(QSvgGlyph, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN9QSvgGlyphC1ERK7QStringRK12QPainterPathd',
        unicode, self._valueOf(path), horizAdvX,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgGlyph::QSvgGlyph()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgglyph.html#QSvgGlyph
    """
    #  QSvgGlyph::QSvgGlyph()
    self._noteCreation(QSvgGlyph, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN9QSvgGlyphC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgGlyph) -> None:
    """
    Notes what was given, for Qt's 'QSvgGlyph::QSvgGlyph(const QSvgGlyph
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgglyph.html#QSvgGlyph

    Parameters
    ----------

    other : QSvgGlyph
      Passed on as a value: Qt reads the C++ QSvgGlyph, which stays Python's
      own.
    """
    #  QSvgGlyph::QSvgGlyph(const QSvgGlyph &other)
    self._noteCreation(QSvgGlyph, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN9QSvgGlyphC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QSvgGlyph>': the list of QSvgGlyph, which 'QList[QSvgGlyph]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QSvgGlyph.
QList.createSpecialization(
    QSvgGlyph, 'value',
    make='ritual_list_make_QSvgGlyph',
    add='ritual_list_add_QSvgGlyph',
    size='ritual_list_size_QSvgGlyph',
    at='ritual_list_at_QSvgGlyph',
    drop='ritual_list_drop_QSvgGlyph',
)
