"""
QLabelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlabel_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLabelPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QFramePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QPoint, QRect, QRectF, QSize
  from . import QLabel, QMenu
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLabelPrivate(QFramePrivate):
  """
  The cute side of Qt's QLabelPrivate: a plain Python object standing in
  front of one C++ QLabelPrivate.

  It is built on the cute 'QFramePrivate', as Qt's QLabelPrivate is built on
  Qt's QFramePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLabelPrivate that has a ritual and that Python can
  call so far, 20 names in all: 'q_func', 'init', 'clearContents',
  'updateLabel', 'sizeForWidth', 'movieUpdated', 'movieResized',
  'updateShortcut', 'buddyDeleted', 'needTextControl', 'ensureTextPopulated',
  'ensureTextLayouted', 'ensureTextControl', 'sendControlEvent',
  'linkHovered', 'layoutRect', 'documentRect', 'layoutPoint',
  'textDirection', 'createStandardContextMenu'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QLabelPrivate that
  Python can read are attributes, 28 in all: 'sh', 'msh', 'text', 'icon',
  'pixmapSize', 'picture', 'movie', 'control', 'shortcutCursor', 'cursor',
  'buddy', 'shortcutId', 'textformat', 'effectiveTextFormat',
  'textInteractionFlags', 'sizePolicy', 'margin', 'align', 'indent',
  'valid_hints', 'scaledcontents', 'textLayoutDirty', 'textDirty',
  'isTextLabel', 'hasShortcut', 'validCursor', 'onAnchor',
  'openExternalLinks'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QLabel *QLabelPrivate::q_func() const': takes in Python what
    'QLabel *QLabelPrivate::q_func()' takes.
  - Qt's 'QLabelPrivate::~QLabelPrivate()': the destructor: Python never
    removes a C++ QLabelPrivate.
  - Qt's 'writes the data member std::optional<QIcon> QLabelPrivate::icon': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<QPicture>
    QLabelPrivate::picture': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QMovie> QLabelPrivate::movie': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget> QLabelPrivate::buddy': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QLabelPrivate is created at the first use, not by
    'QLabelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLabelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLabelPrivate'

  #  A C++ QLabelPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLabelPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLabelPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  sh = Field()
  msh = Field()
  text = Field()
  icon = Field()
  pixmapSize = Field()
  picture = Field()
  movie = Field()
  control = Field()
  shortcutCursor = Field()
  cursor = Field()
  buddy = Field()
  shortcutId = Field()
  textformat = Field()
  effectiveTextFormat = Field()
  textInteractionFlags = Field()
  sizePolicy = Field()
  margin = Field()
  align = Field()
  indent = Field()
  valid_hints = Field()
  scaledcontents = Field()
  textLayoutDirty = Field()
  textDirty = Field()
  isTextLabel = Field()
  hasShortcut = Field()
  validCursor = Field()
  onAnchor = Field()
  openExternalLinks = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sh.GET
  def _getSh(self) -> QSize:
    """
    Reads Qt's data member 'QSize QLabelPrivate::sh' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QLabelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QLabelPrivate::sh
    address = self.uglySide.call('ritual_get_13QLabelPrivate2sh')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @msh.GET
  def _getMsh(self) -> QSize:
    """
    Reads Qt's data member 'QSize QLabelPrivate::msh' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QLabelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QLabelPrivate::msh
    address = self.uglySide.call('ritual_get_13QLabelPrivate3msh')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QLabelPrivate::text'.
    """
    #  reads the data member QString QLabelPrivate::text
    return self.uglySide.call('ritual_get_13QLabelPrivate4text')

  @icon.GET
  def _getIcon(self) -> Optional[QIcon]:
    """
    Reads Qt's data member 'std::optional<QIcon> QLabelPrivate::icon'.
    """
    #  reads the data member std::optional<QIcon> QLabelPrivate::icon
    address = self.uglySide.call('ritual_get_13QLabelPrivate4icon')
    if address is None:
      return None
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  @pixmapSize.GET
  def _getPixmapSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QLabelPrivate::pixmapSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QLabelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QLabelPrivate::pixmapSize
    address = self.uglySide.call('ritual_get_13QLabelPrivate10pixmapSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @picture.GET
  def _getPicture(self) -> Optional[QPicture]:
    """
    Reads Qt's data member 'std::optional<QPicture> QLabelPrivate::picture'.
    """
    #  reads the data member std::optional<QPicture> QLabelPrivate::picture
    address = self.uglySide.call('ritual_get_13QLabelPrivate7picture')
    if address is None:
      return None
    from ..QtGui import QPicture
    return QPicture._cuteOwning(address)

  @movie.GET
  def _getMovie(self) -> Optional[QMovie]:
    """
    Reads Qt's data member 'QPointer<QMovie> QLabelPrivate::movie'.
    """
    #  reads the data member QPointer<QMovie> QLabelPrivate::movie
    address = self.uglySide.call('ritual_get_13QLabelPrivate5movie')
    from ..QtGui import QMovie
    return QMovie._cuteAt(address)

  @control.GET
  def _getControl(self) -> Optional[QWidgetTextControl]:
    """
    Reads Qt's data member 'QWidgetTextControl * QLabelPrivate::control'.
    """
    #  reads the data member QWidgetTextControl * QLabelPrivate::control
    address = self.uglySide.call('ritual_get_13QLabelPrivate7control')
    from . import QWidgetTextControl
    return QWidgetTextControl._cuteAt(address)

  @shortcutCursor.GET
  def _getShortcutCursor(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor QLabelPrivate::shortcutCursor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QLabelPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTextCursor QLabelPrivate::shortcutCursor
    address = self.uglySide.call(
        'ritual_get_13QLabelPrivate14shortcutCursor',
    )
    from ..QtGui import QTextCursor
    return QTextCursor._cuteInside(address, self)

  @cursor.GET
  def _getCursor(self) -> QCursor:
    """
    Reads Qt's data member 'QCursor QLabelPrivate::cursor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLabelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCursor QLabelPrivate::cursor
    address = self.uglySide.call('ritual_get_13QLabelPrivate6cursor')
    from ..QtGui import QCursor
    return QCursor._cuteInside(address, self)

  @buddy.GET
  def _getBuddy(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QLabelPrivate::buddy'.
    """
    #  reads the data member QPointer<QWidget> QLabelPrivate::buddy
    address = self.uglySide.call('ritual_get_13QLabelPrivate5buddy')
    from . import QWidget
    return QWidget._cuteAt(address)

  @shortcutId.GET
  def _getShortcutId(self) -> int:
    """
    Reads Qt's data member 'int QLabelPrivate::shortcutId'.
    """
    #  reads the data member int QLabelPrivate::shortcutId
    return self.uglySide.call('ritual_get_13QLabelPrivate10shortcutId')

  @textformat.GET
  def _getTextformat(self) -> Qt.TextFormat:
    """
    Reads Qt's data member 'Qt::TextFormat QLabelPrivate::textformat'.
    """
    #  reads the data member Qt::TextFormat QLabelPrivate::textformat
    return Qt.TextFormat(self.uglySide.call(
        'ritual_get_13QLabelPrivate10textformat',
    ))

  @effectiveTextFormat.GET
  def _getEffectiveTextFormat(self) -> Qt.TextFormat:
    """
    Reads Qt's data member 'Qt::TextFormat
    QLabelPrivate::effectiveTextFormat'.
    """
    #  reads the data member Qt::TextFormat
    #      QLabelPrivate::effectiveTextFormat
    return Qt.TextFormat(self.uglySide.call(
        'ritual_get_13QLabelPrivate19effectiveTextFormat',
    ))

  @textInteractionFlags.GET
  def _getTextInteractionFlags(self) -> Qt.TextInteractionFlags:
    """
    Reads Qt's data member 'Qt::TextInteractionFlags
    QLabelPrivate::textInteractionFlags'.
    """
    #  reads the data member Qt::TextInteractionFlags
    #      QLabelPrivate::textInteractionFlags
    return Qt.TextInteractionFlags(self.uglySide.call(
        'ritual_get_13QLabelPrivate20textInteractionFlags',
    ))

  @sizePolicy.GET
  def _getSizePolicy(self) -> QSizePolicy:
    """
    Reads Qt's data member 'QSizePolicy QLabelPrivate::sizePolicy' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QLabelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSizePolicy QLabelPrivate::sizePolicy
    address = self.uglySide.call('ritual_get_13QLabelPrivate10sizePolicy')
    from . import QSizePolicy
    return QSizePolicy._cuteInside(address, self)

  @margin.GET
  def _getMargin(self) -> int:
    """
    Reads Qt's data member 'int QLabelPrivate::margin'.
    """
    #  reads the data member int QLabelPrivate::margin
    return self.uglySide.call('ritual_get_13QLabelPrivate6margin')

  @align.GET
  def _getAlign(self) -> int:
    """
    Reads Qt's data member 'int QLabelPrivate::align'.
    """
    #  reads the data member int QLabelPrivate::align
    return self.uglySide.call('ritual_get_13QLabelPrivate5align')

  @indent.GET
  def _getIndent(self) -> int:
    """
    Reads Qt's data member 'int QLabelPrivate::indent'.
    """
    #  reads the data member int QLabelPrivate::indent
    return self.uglySide.call('ritual_get_13QLabelPrivate6indent')

  @valid_hints.GET
  def _getValid_hints(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::valid_hints'.
    """
    #  reads the data member uint QLabelPrivate::valid_hints
    return self.uglySide.call('ritual_get_13QLabelPrivate11valid_hints')

  @scaledcontents.GET
  def _getScaledcontents(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::scaledcontents'.
    """
    #  reads the data member uint QLabelPrivate::scaledcontents
    return self.uglySide.call('ritual_get_13QLabelPrivate14scaledcontents')

  @textLayoutDirty.GET
  def _getTextLayoutDirty(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::textLayoutDirty'.
    """
    #  reads the data member uint QLabelPrivate::textLayoutDirty
    return self.uglySide.call('ritual_get_13QLabelPrivate15textLayoutDirty')

  @textDirty.GET
  def _getTextDirty(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::textDirty'.
    """
    #  reads the data member uint QLabelPrivate::textDirty
    return self.uglySide.call('ritual_get_13QLabelPrivate9textDirty')

  @isTextLabel.GET
  def _getIsTextLabel(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::isTextLabel'.
    """
    #  reads the data member uint QLabelPrivate::isTextLabel
    return self.uglySide.call('ritual_get_13QLabelPrivate11isTextLabel')

  @hasShortcut.GET
  def _getHasShortcut(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::hasShortcut'.
    """
    #  reads the data member uint QLabelPrivate::hasShortcut
    return self.uglySide.call('ritual_get_13QLabelPrivate11hasShortcut')

  @validCursor.GET
  def _getValidCursor(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::validCursor'.
    """
    #  reads the data member uint QLabelPrivate::validCursor
    return self.uglySide.call('ritual_get_13QLabelPrivate11validCursor')

  @onAnchor.GET
  def _getOnAnchor(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::onAnchor'.
    """
    #  reads the data member uint QLabelPrivate::onAnchor
    return self.uglySide.call('ritual_get_13QLabelPrivate8onAnchor')

  @openExternalLinks.GET
  def _getOpenExternalLinks(self) -> int:
    """
    Reads Qt's data member 'uint QLabelPrivate::openExternalLinks'.
    """
    #  reads the data member uint QLabelPrivate::openExternalLinks
    return self.uglySide.call(
        'ritual_get_13QLabelPrivate17openExternalLinks',
    )

  @overload(int)
  def sizeForWidth(self, w: int) -> QSize:
    """
    Calls Qt's 'QSize QLabelPrivate::sizeForWidth(int w) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#sizeForWidth

    Parameters
    ----------

    w : int
      Passed on as it is.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QLabelPrivate::sizeForWidth(int w) const
    address = self.uglySide.call(
        'ritual_ZNK13QLabelPrivate12sizeForWidthEi', w,
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def needTextControl(self) -> bool:
    """
    Calls Qt's 'bool QLabelPrivate::needTextControl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#needTextControl
    """
    #  bool QLabelPrivate::needTextControl() const
    return self.uglySide.call('ritual_ZNK13QLabelPrivate15needTextControlEv')

  def layoutRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QLabelPrivate::layoutRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#layoutRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QLabelPrivate::layoutRect() const
    address = self.uglySide.call('ritual_ZNK13QLabelPrivate10layoutRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def documentRect(self) -> QRect:
    """
    Calls Qt's 'QRect QLabelPrivate::documentRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#documentRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QLabelPrivate::documentRect() const
    address = self.uglySide.call('ritual_ZNK13QLabelPrivate12documentRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QPoint)
  def layoutPoint(self, p: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint QLabelPrivate::layoutPoint(const QPoint &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#layoutPoint

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QLabelPrivate::layoutPoint(const QPoint &p) const
    address = self.uglySide.call(
        'ritual_ZNK13QLabelPrivate11layoutPointERK6QPoint', self._valueOf(p),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def textDirection(self) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection QLabelPrivate::textDirection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#textDirection

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection QLabelPrivate::textDirection() const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK13QLabelPrivate13textDirectionEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sh.SET
  def _setSh(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QLabelPrivate::sh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('sh', value, QSize)
    #  writes the data member QSize QLabelPrivate::sh
    self.uglySide.call('ritual_set_13QLabelPrivate2sh', self._valueOf(value))

  @msh.SET
  def _setMsh(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QLabelPrivate::msh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('msh', value, QSize)
    #  writes the data member QSize QLabelPrivate::msh
    self.uglySide.call(
        'ritual_set_13QLabelPrivate3msh', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QLabelPrivate::text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QLabelPrivate::text
    self.uglySide.call('ritual_set_13QLabelPrivate4text', value)

  @pixmapSize.SET
  def _setPixmapSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QLabelPrivate::pixmapSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixmapSize', value, QSize)
    #  writes the data member QSize QLabelPrivate::pixmapSize
    self.uglySide.call(
        'ritual_set_13QLabelPrivate10pixmapSize', self._valueOf(value),
    )

  @control.SET
  def _setControl(self, value: QWidgetTextControl) -> None:
    """
    Writes Qt's data member 'QWidgetTextControl * QLabelPrivate::control'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidgetTextControl
    if not isinstance(value, (QWidgetTextControl, NoneType)):
      raise TypeException('control', value, QWidgetTextControl, NoneType)
    #  writes the data member QWidgetTextControl * QLabelPrivate::control
    self.uglySide.call(
        'ritual_set_13QLabelPrivate7control', self._addressOf(value),
    )

  @shortcutCursor.SET
  def _setShortcutCursor(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor QLabelPrivate::shortcutCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextCursor
    if not isinstance(value, QTextCursor):
      raise TypeException('shortcutCursor', value, QTextCursor)
    #  writes the data member QTextCursor QLabelPrivate::shortcutCursor
    self.uglySide.call(
        'ritual_set_13QLabelPrivate14shortcutCursor', self._valueOf(value),
    )

  @cursor.SET
  def _setCursor(self, value: QCursor) -> None:
    """
    Writes Qt's data member 'QCursor QLabelPrivate::cursor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QCursor
    if not isinstance(value, QCursor):
      raise TypeException('cursor', value, QCursor)
    #  writes the data member QCursor QLabelPrivate::cursor
    self.uglySide.call(
        'ritual_set_13QLabelPrivate6cursor', self._valueOf(value),
    )

  @shortcutId.SET
  def _setShortcutId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLabelPrivate::shortcutId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shortcutId', value, int)
    #  writes the data member int QLabelPrivate::shortcutId
    self.uglySide.call('ritual_set_13QLabelPrivate10shortcutId', value)

  @textformat.SET
  def _setTextformat(self, value: Qt.TextFormat) -> None:
    """
    Writes Qt's data member 'Qt::TextFormat QLabelPrivate::textformat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextFormat):
      raise TypeException('textformat', value, Qt.TextFormat)
    #  writes the data member Qt::TextFormat QLabelPrivate::textformat
    self.uglySide.call('ritual_set_13QLabelPrivate10textformat', value.value)

  @effectiveTextFormat.SET
  def _setEffectiveTextFormat(self, value: Qt.TextFormat) -> None:
    """
    Writes Qt's data member 'Qt::TextFormat
    QLabelPrivate::effectiveTextFormat'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextFormat):
      raise TypeException('effectiveTextFormat', value, Qt.TextFormat)
    #  writes the data member Qt::TextFormat
    #      QLabelPrivate::effectiveTextFormat
    self.uglySide.call(
        'ritual_set_13QLabelPrivate19effectiveTextFormat', value.value,
    )

  @textInteractionFlags.SET
  def _setTextInteractionFlags(self, value: Qt.TextInteractionFlags) -> None:
    """
    Writes Qt's data member 'Qt::TextInteractionFlags
    QLabelPrivate::textInteractionFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextInteractionFlags):
      raise TypeException(
          'textInteractionFlags', value, Qt.TextInteractionFlags)
    #  writes the data member Qt::TextInteractionFlags
    #      QLabelPrivate::textInteractionFlags
    self.uglySide.call(
        'ritual_set_13QLabelPrivate20textInteractionFlags', value.value,
    )

  @sizePolicy.SET
  def _setSizePolicy(self, value: QSizePolicy) -> None:
    """
    Writes Qt's data member 'QSizePolicy QLabelPrivate::sizePolicy'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSizePolicy
    if not isinstance(value, QSizePolicy):
      raise TypeException('sizePolicy', value, QSizePolicy)
    #  writes the data member QSizePolicy QLabelPrivate::sizePolicy
    self.uglySide.call(
        'ritual_set_13QLabelPrivate10sizePolicy', self._valueOf(value),
    )

  @margin.SET
  def _setMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLabelPrivate::margin'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('margin', value, int)
    #  writes the data member int QLabelPrivate::margin
    self.uglySide.call('ritual_set_13QLabelPrivate6margin', value)

  @align.SET
  def _setAlign(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLabelPrivate::align'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('align', value, int)
    #  writes the data member int QLabelPrivate::align
    self.uglySide.call('ritual_set_13QLabelPrivate5align', value)

  @indent.SET
  def _setIndent(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLabelPrivate::indent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indent', value, int)
    #  writes the data member int QLabelPrivate::indent
    self.uglySide.call('ritual_set_13QLabelPrivate6indent', value)

  @valid_hints.SET
  def _setValid_hints(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::valid_hints'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('valid_hints', value, int)
    #  writes the data member uint QLabelPrivate::valid_hints
    self.uglySide.call('ritual_set_13QLabelPrivate11valid_hints', value)

  @scaledcontents.SET
  def _setScaledcontents(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::scaledcontents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scaledcontents', value, int)
    #  writes the data member uint QLabelPrivate::scaledcontents
    self.uglySide.call('ritual_set_13QLabelPrivate14scaledcontents', value)

  @textLayoutDirty.SET
  def _setTextLayoutDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::textLayoutDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textLayoutDirty', value, int)
    #  writes the data member uint QLabelPrivate::textLayoutDirty
    self.uglySide.call('ritual_set_13QLabelPrivate15textLayoutDirty', value)

  @textDirty.SET
  def _setTextDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::textDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textDirty', value, int)
    #  writes the data member uint QLabelPrivate::textDirty
    self.uglySide.call('ritual_set_13QLabelPrivate9textDirty', value)

  @isTextLabel.SET
  def _setIsTextLabel(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::isTextLabel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isTextLabel', value, int)
    #  writes the data member uint QLabelPrivate::isTextLabel
    self.uglySide.call('ritual_set_13QLabelPrivate11isTextLabel', value)

  @hasShortcut.SET
  def _setHasShortcut(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::hasShortcut'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasShortcut', value, int)
    #  writes the data member uint QLabelPrivate::hasShortcut
    self.uglySide.call('ritual_set_13QLabelPrivate11hasShortcut', value)

  @validCursor.SET
  def _setValidCursor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::validCursor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('validCursor', value, int)
    #  writes the data member uint QLabelPrivate::validCursor
    self.uglySide.call('ritual_set_13QLabelPrivate11validCursor', value)

  @onAnchor.SET
  def _setOnAnchor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::onAnchor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('onAnchor', value, int)
    #  writes the data member uint QLabelPrivate::onAnchor
    self.uglySide.call('ritual_set_13QLabelPrivate8onAnchor', value)

  @openExternalLinks.SET
  def _setOpenExternalLinks(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLabelPrivate::openExternalLinks'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('openExternalLinks', value, int)
    #  writes the data member uint QLabelPrivate::openExternalLinks
    self.uglySide.call(
        'ritual_set_13QLabelPrivate17openExternalLinks', value,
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
    Notes what was given, for Qt's 'QLabelPrivate::QLabelPrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#QLabelPrivate
    """
    #  QLabelPrivate::QLabelPrivate()
    self._noteCreation(QLabelPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QLabelPrivateC1Ev',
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

  def q_func(self) -> Optional[QLabel]:
    """
    Calls Qt's 'QLabel *QLabelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#q_func

    Returns
    -------

    Optional[QLabel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLabel *QLabelPrivate::q_func()
    address = self.uglySide.call('ritual_ZN13QLabelPrivate6q_funcEv')
    from . import QLabel
    return QLabel._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#init
    """
    #  void QLabelPrivate::init()
    self.uglySide.call('ritual_ZN13QLabelPrivate4initEv')

  def clearContents(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::clearContents()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#clearContents
    """
    #  void QLabelPrivate::clearContents()
    self.uglySide.call('ritual_ZN13QLabelPrivate13clearContentsEv')

  def updateLabel(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::updateLabel()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#updateLabel
    """
    #  void QLabelPrivate::updateLabel()
    self.uglySide.call('ritual_ZN13QLabelPrivate11updateLabelEv')

  @overload(QRect)
  def movieUpdated(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QLabelPrivate::movieUpdated(const QRect &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#movieUpdated

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QLabelPrivate::movieUpdated(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN13QLabelPrivate12movieUpdatedERK5QRect',
        self._valueOf(rect),
    )

  @overload(QSize)
  def movieResized(self, size: QSize) -> None:
    """
    Calls Qt's 'void QLabelPrivate::movieResized(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#movieResized

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QLabelPrivate::movieResized(const QSize &size)
    self.uglySide.call(
        'ritual_ZN13QLabelPrivate12movieResizedERK5QSize',
        self._valueOf(size),
    )

  def updateShortcut(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::updateShortcut()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#updateShortcut
    """
    #  void QLabelPrivate::updateShortcut()
    self.uglySide.call('ritual_ZN13QLabelPrivate14updateShortcutEv')

  def buddyDeleted(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::buddyDeleted()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#buddyDeleted
    """
    #  void QLabelPrivate::buddyDeleted()
    self.uglySide.call('ritual_ZN13QLabelPrivate12buddyDeletedEv')

  def ensureTextPopulated(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::ensureTextPopulated() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlabelprivate.html#ensureTextPopulated
    """
    #  void QLabelPrivate::ensureTextPopulated() const
    self.uglySide.call('ritual_ZNK13QLabelPrivate19ensureTextPopulatedEv')

  def ensureTextLayouted(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::ensureTextLayouted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlabelprivate.html#ensureTextLayouted
    """
    #  void QLabelPrivate::ensureTextLayouted() const
    self.uglySide.call('ritual_ZNK13QLabelPrivate18ensureTextLayoutedEv')

  def ensureTextControl(self) -> None:
    """
    Calls Qt's 'void QLabelPrivate::ensureTextControl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlabelprivate.html#ensureTextControl
    """
    #  void QLabelPrivate::ensureTextControl() const
    self.uglySide.call('ritual_ZNK13QLabelPrivate17ensureTextControlEv')

  @overload(QEvent)
  @overload(NoneType)
  def sendControlEvent(self, e: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QLabelPrivate::sendControlEvent(QEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlabelprivate.html#sendControlEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabelPrivate::sendControlEvent(QEvent *e)
    self.uglySide.call(
        'ritual_ZN13QLabelPrivate16sendControlEventEP6QEvent',
        self._addressOf(e),
    )

  @overload(str)
  def linkHovered(self, link: str) -> None:
    """
    Calls Qt's 'void QLabelPrivate::linkHovered(const QString &link)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabelprivate.html#linkHovered

    Parameters
    ----------

    link : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLabelPrivate::linkHovered(const QString &link)
    self.uglySide.call(
        'ritual_ZN13QLabelPrivate11linkHoveredERK7QString', link,
    )

  @overload(QPoint)
  def createStandardContextMenu(self, pos: QPoint) -> Optional[QMenu]:
    """
    Calls Qt's 'QMenu *QLabelPrivate::createStandardContextMenu(const QPoint
    &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlabelprivate.html#createStandardContextMenu

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Optional[QMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenu *QLabelPrivate::createStandardContextMenu(const QPoint &pos)
    address = self.uglySide.call(
        'ritual_ZN13QLabelPrivate25createStandardContextMenuERK6QPoint',
        self._valueOf(pos),
    )
    from . import QMenu
    return QMenu._cuteAt(address)
