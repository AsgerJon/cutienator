"""
QScriptItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QScriptItem to be private: it declares the class in a header it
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
  from . import QFixed, QScriptAnalysis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScriptAnalysis = WAIT['QScriptAnalysis']


class QScriptItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScriptItem: a plain Python object standing in front
  of one C++ QScriptItem.

  C++ hands a QScriptItem around as a copy, so every C++ QScriptItem behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScriptItem that has a ritual and that Python can
  call so far, 1 name in all: 'height'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QScriptItem that Python can
  read are attributes, 8 in all: 'position', 'analysis', 'num_glyphs',
  'descent', 'ascent', 'leading', 'width', 'glyph_data_offset'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScriptItem::~QScriptItem()': the destructor: Python removes its
    C++ QScriptItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScriptItem is created at the first use, not by
    'QScriptItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScriptItem back gives a copy the ritual made for
    Python, in a new cute QScriptItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScriptItem'

  #  Qt's '~QScriptItem()'. Naming it makes this a value class: Python owns
  #  every C++ QScriptItem behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QScriptItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScriptItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  position = Field()
  analysis = Field()
  num_glyphs = Field()
  descent = Field()
  ascent = Field()
  leading = Field()
  width = Field()
  glyph_data_offset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> int:
    """
    Reads Qt's data member 'int QScriptItem::position'.
    """
    #  reads the data member int QScriptItem::position
    return self.uglySide.call('ritual_get_11QScriptItem8position')

  @analysis.GET
  def _getAnalysis(self) -> QScriptAnalysis:
    """
    Reads Qt's data member 'QScriptAnalysis QScriptItem::analysis' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScriptItem. It keeps this object alive while it is held.
    """
    #  reads the data member QScriptAnalysis QScriptItem::analysis
    address = self.uglySide.call('ritual_get_11QScriptItem8analysis')
    from . import QScriptAnalysis
    return QScriptAnalysis._cuteInside(address, self)

  @num_glyphs.GET
  def _getNum_glyphs(self) -> int:
    """
    Reads Qt's data member 'unsigned short QScriptItem::num_glyphs'.
    """
    #  reads the data member unsigned short QScriptItem::num_glyphs
    return self.uglySide.call('ritual_get_11QScriptItem10num_glyphs')

  @descent.GET
  def _getDescent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptItem::descent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptItem. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptItem::descent
    address = self.uglySide.call('ritual_get_11QScriptItem7descent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @ascent.GET
  def _getAscent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptItem::ascent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptItem. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptItem::ascent
    address = self.uglySide.call('ritual_get_11QScriptItem6ascent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @leading.GET
  def _getLeading(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptItem::leading' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptItem. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptItem::leading
    address = self.uglySide.call('ritual_get_11QScriptItem7leading')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @width.GET
  def _getWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptItem::width' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptItem. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptItem::width
    address = self.uglySide.call('ritual_get_11QScriptItem5width')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @glyph_data_offset.GET
  def _getGlyph_data_offset(self) -> int:
    """
    Reads Qt's data member 'int QScriptItem::glyph_data_offset'.
    """
    #  reads the data member int QScriptItem::glyph_data_offset
    return self.uglySide.call('ritual_get_11QScriptItem17glyph_data_offset')

  def height(self) -> QFixed:
    """
    Calls Qt's 'QFixed QScriptItem::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscriptitem.html#height

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QScriptItem::height() const
    address = self.uglySide.call('ritual_ZNK11QScriptItem6heightEv')
    from . import QFixed
    return QFixed._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QScriptItem::position'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('position', value, int)
    #  writes the data member int QScriptItem::position
    self.uglySide.call('ritual_set_11QScriptItem8position', value)

  @analysis.SET
  def _setAnalysis(self, value: QScriptAnalysis) -> None:
    """
    Writes Qt's data member 'QScriptAnalysis QScriptItem::analysis'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QScriptAnalysis
    if not isinstance(value, QScriptAnalysis):
      raise TypeException('analysis', value, QScriptAnalysis)
    #  writes the data member QScriptAnalysis QScriptItem::analysis
    self.uglySide.call(
        'ritual_set_11QScriptItem8analysis', self._valueOf(value),
    )

  @num_glyphs.SET
  def _setNum_glyphs(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short QScriptItem::num_glyphs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('num_glyphs', value, int)
    #  writes the data member unsigned short QScriptItem::num_glyphs
    self.uglySide.call('ritual_set_11QScriptItem10num_glyphs', value)

  @descent.SET
  def _setDescent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptItem::descent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('descent', value, QFixed)
    #  writes the data member QFixed QScriptItem::descent
    self.uglySide.call(
        'ritual_set_11QScriptItem7descent', self._valueOf(value),
    )

  @ascent.SET
  def _setAscent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptItem::ascent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('ascent', value, QFixed)
    #  writes the data member QFixed QScriptItem::ascent
    self.uglySide.call(
        'ritual_set_11QScriptItem6ascent', self._valueOf(value),
    )

  @leading.SET
  def _setLeading(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptItem::leading'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('leading', value, QFixed)
    #  writes the data member QFixed QScriptItem::leading
    self.uglySide.call(
        'ritual_set_11QScriptItem7leading', self._valueOf(value),
    )

  @width.SET
  def _setWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptItem::width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('width', value, QFixed)
    #  writes the data member QFixed QScriptItem::width
    self.uglySide.call(
        'ritual_set_11QScriptItem5width', self._valueOf(value),
    )

  @glyph_data_offset.SET
  def _setGlyph_data_offset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QScriptItem::glyph_data_offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glyph_data_offset', value, int)
    #  writes the data member int QScriptItem::glyph_data_offset
    self.uglySide.call('ritual_set_11QScriptItem17glyph_data_offset', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScriptItem:
    """
    Gives a new QScriptItem made by Qt's copy constructor: a C++ QScriptItem
    of its own, which Python owns, holding what this one holds.
    """
    return QScriptItem(self)

  def __deepcopy__(self, memo: dict) -> QScriptItem:
    """As '__copy__': C++ copies a QScriptItem whole."""
    return QScriptItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QScriptAnalysis)
  def __init__(self, p: int, a: QScriptAnalysis) -> None:
    """
    Notes what was given, for Qt's 'QScriptItem::QScriptItem(int p,
    QScriptAnalysis a)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscriptitem.html#QScriptItem

    Parameters
    ----------

    p : int
      Passed on as it is.

    a : QScriptAnalysis
      Passed on as a value: Qt reads the C++ QScriptAnalysis, which stays
      Python's own.
    """
    #  QScriptItem::QScriptItem(int p, QScriptAnalysis a)
    self._noteCreation(QScriptItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QScriptItemC1Ei15QScriptAnalysis',
        p, self._valueOf(a),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScriptItem::QScriptItem()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscriptitem.html#QScriptItem
    """
    #  QScriptItem::QScriptItem()
    self._noteCreation(QScriptItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QScriptItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScriptItem) -> None:
    """
    Notes what was given, for Qt's 'QScriptItem::QScriptItem(const
    QScriptItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscriptitem.html#QScriptItem

    Parameters
    ----------

    other : QScriptItem
      Passed on as a value: Qt reads the C++ QScriptItem, which stays
      Python's own.
    """
    #  QScriptItem::QScriptItem(const QScriptItem &other)
    self._noteCreation(QScriptItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QScriptItemC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QScriptItem>': the list of QScriptItem, which
#  'QList[QScriptItem]' gives. It is made here, so that there is one as soon
#  as there can be a QScriptItem. Qt has a name of its own for it.
QScriptItemArray = QList.createSpecialization(
    QScriptItem, 'value',
    name='QScriptItemArray',
    make='ritual_list_make_QScriptItem',
    add='ritual_list_add_QScriptItem',
    size='ritual_list_size_QScriptItem',
    at='ritual_list_at_QScriptItem',
    drop='ritual_list_drop_QScriptItem',
)
