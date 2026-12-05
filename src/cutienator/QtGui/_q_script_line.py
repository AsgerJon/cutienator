"""
QScriptLine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QScriptLine to be private: it declares the class in a header it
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
  from typing import Optional

  from . import QFixed, QTextEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextEngine = WAIT['QTextEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScriptLine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScriptLine: a plain Python object standing in front
  of one C++ QScriptLine.

  C++ hands a QScriptLine around as a copy, so every C++ QScriptLine behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScriptLine that has a ritual and that Python can
  call so far, 3 names in all: 'height', 'base', 'setDefaultHeight'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScriptLine that Python can read are attributes, 15 in all: 'descent',
  'ascent', 'leading', 'x', 'y', 'width', 'textWidth', 'textAdvance',
  'from_', 'trailingSpaces', 'length', 'justified', 'gridfitted',
  'hasTrailingSpaces', 'leadingIncluded'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QScriptLine::operator+=(const QScriptLine &other)': an
    operator Python has no name for.
  - Qt's 'QScriptLine::~QScriptLine()': the destructor: Python removes its
    C++ QScriptLine by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScriptLine is created at the first use, not by
    'QScriptLine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScriptLine back gives a copy the ritual made for
    Python, in a new cute QScriptLine.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScriptLine'

  #  Qt's '~QScriptLine()'. Naming it makes this a value class: Python owns
  #  every C++ QScriptLine behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QScriptLineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScriptLine, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  descent = Field()
  ascent = Field()
  leading = Field()
  x = Field()
  y = Field()
  width = Field()
  textWidth = Field()
  textAdvance = Field()
  from_ = Field()
  trailingSpaces = Field()
  length = Field()
  justified = Field()
  gridfitted = Field()
  hasTrailingSpaces = Field()
  leadingIncluded = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @descent.GET
  def _getDescent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::descent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::descent
    address = self.uglySide.call('ritual_get_11QScriptLine7descent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @ascent.GET
  def _getAscent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::ascent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::ascent
    address = self.uglySide.call('ritual_get_11QScriptLine6ascent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @leading.GET
  def _getLeading(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::leading' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::leading
    address = self.uglySide.call('ritual_get_11QScriptLine7leading')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @x.GET
  def _getX(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::x' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::x
    address = self.uglySide.call('ritual_get_11QScriptLine1x')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @y.GET
  def _getY(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::y' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::y
    address = self.uglySide.call('ritual_get_11QScriptLine1y')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @width.GET
  def _getWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::width' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::width
    address = self.uglySide.call('ritual_get_11QScriptLine5width')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @textWidth.GET
  def _getTextWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::textWidth' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::textWidth
    address = self.uglySide.call('ritual_get_11QScriptLine9textWidth')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @textAdvance.GET
  def _getTextAdvance(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QScriptLine::textAdvance' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QScriptLine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QScriptLine::textAdvance
    address = self.uglySide.call('ritual_get_11QScriptLine11textAdvance')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @from_.GET
  def _getFrom_(self) -> int:
    """
    Reads Qt's data member 'int QScriptLine::from'.
    """
    #  reads the data member int QScriptLine::from
    return self.uglySide.call('ritual_get_11QScriptLine4from')

  @trailingSpaces.GET
  def _getTrailingSpaces(self) -> int:
    """
    Reads Qt's data member 'unsigned short QScriptLine::trailingSpaces'.
    """
    #  reads the data member unsigned short QScriptLine::trailingSpaces
    return self.uglySide.call('ritual_get_11QScriptLine14trailingSpaces')

  @length.GET
  def _getLength(self) -> int:
    """
    Reads Qt's data member 'int QScriptLine::length'.
    """
    #  reads the data member int QScriptLine::length
    return self.uglySide.call('ritual_get_11QScriptLine6length')

  @justified.GET
  def _getJustified(self) -> int:
    """
    Reads Qt's data member 'uint QScriptLine::justified'.
    """
    #  reads the data member uint QScriptLine::justified
    return self.uglySide.call('ritual_get_11QScriptLine9justified')

  @gridfitted.GET
  def _getGridfitted(self) -> int:
    """
    Reads Qt's data member 'uint QScriptLine::gridfitted'.
    """
    #  reads the data member uint QScriptLine::gridfitted
    return self.uglySide.call('ritual_get_11QScriptLine10gridfitted')

  @hasTrailingSpaces.GET
  def _getHasTrailingSpaces(self) -> int:
    """
    Reads Qt's data member 'uint QScriptLine::hasTrailingSpaces'.
    """
    #  reads the data member uint QScriptLine::hasTrailingSpaces
    return self.uglySide.call('ritual_get_11QScriptLine17hasTrailingSpaces')

  @leadingIncluded.GET
  def _getLeadingIncluded(self) -> int:
    """
    Reads Qt's data member 'uint QScriptLine::leadingIncluded'.
    """
    #  reads the data member uint QScriptLine::leadingIncluded
    return self.uglySide.call('ritual_get_11QScriptLine15leadingIncluded')

  def height(self) -> QFixed:
    """
    Calls Qt's 'QFixed QScriptLine::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscriptline.html#height

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QScriptLine::height() const
    address = self.uglySide.call('ritual_ZNK11QScriptLine6heightEv')
    from . import QFixed
    return QFixed._cuteOwning(address)

  def base(self) -> QFixed:
    """
    Calls Qt's 'QFixed QScriptLine::base() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscriptline.html#base

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QScriptLine::base() const
    address = self.uglySide.call('ritual_ZNK11QScriptLine4baseEv')
    from . import QFixed
    return QFixed._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @descent.SET
  def _setDescent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::descent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('descent', value, QFixed)
    #  writes the data member QFixed QScriptLine::descent
    self.uglySide.call(
        'ritual_set_11QScriptLine7descent', self._valueOf(value),
    )

  @ascent.SET
  def _setAscent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::ascent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('ascent', value, QFixed)
    #  writes the data member QFixed QScriptLine::ascent
    self.uglySide.call(
        'ritual_set_11QScriptLine6ascent', self._valueOf(value),
    )

  @leading.SET
  def _setLeading(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::leading'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('leading', value, QFixed)
    #  writes the data member QFixed QScriptLine::leading
    self.uglySide.call(
        'ritual_set_11QScriptLine7leading', self._valueOf(value),
    )

  @x.SET
  def _setX(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('x', value, QFixed)
    #  writes the data member QFixed QScriptLine::x
    self.uglySide.call('ritual_set_11QScriptLine1x', self._valueOf(value))

  @y.SET
  def _setY(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('y', value, QFixed)
    #  writes the data member QFixed QScriptLine::y
    self.uglySide.call('ritual_set_11QScriptLine1y', self._valueOf(value))

  @width.SET
  def _setWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('width', value, QFixed)
    #  writes the data member QFixed QScriptLine::width
    self.uglySide.call(
        'ritual_set_11QScriptLine5width', self._valueOf(value),
    )

  @textWidth.SET
  def _setTextWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::textWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('textWidth', value, QFixed)
    #  writes the data member QFixed QScriptLine::textWidth
    self.uglySide.call(
        'ritual_set_11QScriptLine9textWidth', self._valueOf(value),
    )

  @textAdvance.SET
  def _setTextAdvance(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QScriptLine::textAdvance'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('textAdvance', value, QFixed)
    #  writes the data member QFixed QScriptLine::textAdvance
    self.uglySide.call(
        'ritual_set_11QScriptLine11textAdvance', self._valueOf(value),
    )

  @from_.SET
  def _setFrom_(self, value: int) -> None:
    """
    Writes Qt's data member 'int QScriptLine::from'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('from_', value, int)
    #  writes the data member int QScriptLine::from
    self.uglySide.call('ritual_set_11QScriptLine4from', value)

  @trailingSpaces.SET
  def _setTrailingSpaces(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short QScriptLine::trailingSpaces'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('trailingSpaces', value, int)
    #  writes the data member unsigned short QScriptLine::trailingSpaces
    self.uglySide.call('ritual_set_11QScriptLine14trailingSpaces', value)

  @length.SET
  def _setLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QScriptLine::length'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('length', value, int)
    #  writes the data member int QScriptLine::length
    self.uglySide.call('ritual_set_11QScriptLine6length', value)

  @justified.SET
  def _setJustified(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QScriptLine::justified'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('justified', value, int)
    #  writes the data member uint QScriptLine::justified
    self.uglySide.call('ritual_set_11QScriptLine9justified', value)

  @gridfitted.SET
  def _setGridfitted(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QScriptLine::gridfitted'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gridfitted', value, int)
    #  writes the data member uint QScriptLine::gridfitted
    self.uglySide.call('ritual_set_11QScriptLine10gridfitted', value)

  @hasTrailingSpaces.SET
  def _setHasTrailingSpaces(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QScriptLine::hasTrailingSpaces'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasTrailingSpaces', value, int)
    #  writes the data member uint QScriptLine::hasTrailingSpaces
    self.uglySide.call('ritual_set_11QScriptLine17hasTrailingSpaces', value)

  @leadingIncluded.SET
  def _setLeadingIncluded(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QScriptLine::leadingIncluded'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('leadingIncluded', value, int)
    #  writes the data member uint QScriptLine::leadingIncluded
    self.uglySide.call('ritual_set_11QScriptLine15leadingIncluded', value)

  @overload(QTextEngine)
  @overload(NoneType)
  def setDefaultHeight(self, eng: Optional[QTextEngine]) -> None:
    """
    Calls Qt's 'void QScriptLine::setDefaultHeight(QTextEngine *eng)'.

    Qt's own words: https://doc.qt.io/qt-6/qscriptline.html#setDefaultHeight

    Parameters
    ----------

    eng : Optional[QTextEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScriptLine::setDefaultHeight(QTextEngine *eng)
    self.uglySide.call(
        'ritual_ZN11QScriptLine16setDefaultHeightEP11QTextEngine',
        self._addressOf(eng),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScriptLine:
    """
    Gives a new QScriptLine made by Qt's copy constructor: a C++ QScriptLine
    of its own, which Python owns, holding what this one holds.
    """
    return QScriptLine(self)

  def __deepcopy__(self, memo: dict) -> QScriptLine:
    """As '__copy__': C++ copies a QScriptLine whole."""
    return QScriptLine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScriptLine::QScriptLine()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscriptline.html#QScriptLine
    """
    #  QScriptLine::QScriptLine()
    self._noteCreation(QScriptLine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QScriptLineC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScriptLine) -> None:
    """
    Notes what was given, for Qt's 'QScriptLine::QScriptLine(const
    QScriptLine &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscriptline.html#QScriptLine

    Parameters
    ----------

    other : QScriptLine
      Passed on as a value: Qt reads the C++ QScriptLine, which stays
      Python's own.
    """
    #  QScriptLine::QScriptLine(const QScriptLine &other)
    self._noteCreation(QScriptLine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QScriptLineC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QScriptLine>': the list of QScriptLine, which
#  'QList[QScriptLine]' gives. It is made here, so that there is one as soon
#  as there can be a QScriptLine. Qt has a name of its own for it.
QScriptLineArray = QList.createSpecialization(
    QScriptLine, 'value',
    name='QScriptLineArray',
    make='ritual_list_make_QScriptLine',
    add='ritual_list_add_QScriptLine',
    size='ritual_list_size_QScriptLine',
    at='ritual_list_at_QScriptLine',
    drop='ritual_list_drop_QScriptLine',
)
