"""
QQuickIconLabelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qquickiconlabel_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickIconLabelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from ..QtQuick import QQuickItemPrivate
from . import QQuickIconLabel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF, QSizeF
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickIconLabelPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickIconLabelPrivate: a plain Python object
  standing in front of one C++ QQuickIconLabelPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickIconLabelPrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has. Qt's
  QQuickIconLabelPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickIconLabelPrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickIconLabelPrivate that has a ritual and that
  Python can call so far, 24 names in all: 'q_func', 'hasIcon', 'hasText',
  'createImage', 'destroyImage', 'updateImage', 'syncImage',
  'updateOrSyncImage', 'createLabel', 'destroyLabel', 'updateLabel',
  'syncLabel', 'updateOrSyncLabel', 'updateImplicitSize', 'layout',
  'watchChanges', 'itemImplicitWidthChanged', 'itemImplicitHeightChanged',
  'itemDestroyed', 'textChange', 'displayChange', 'beginClass',
  'completeComponent', 'alignedRect'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQuickIconLabelPrivate that Python
  can read are attributes, 15 in all: 'mirrored', 'display', 'alignment',
  'spacing', 'topPadding', 'leftPadding', 'rightPadding', 'bottomPadding',
  'font', 'color', 'text', 'icon', 'defaultIconColor', 'image', 'label'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickIconLabel *QQuickIconLabelPrivate::q_func() const':
    takes in Python what 'QQuickIconLabel *QQuickIconLabelPrivate::q_func()'
    takes.
  - Qt's 'QQuickIconLabelPrivate::~QQuickIconLabelPrivate()': the destructor:
    Python never removes a C++ QQuickIconLabelPrivate.

  What has no ritual
  ------------------

  3 of the 30 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickIconLabelPrivate is created at the first use, not by
    'QQuickIconLabelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickIconLabelPrivate.
  - Each name of Qt's QQuickIconLabelPrivate that has no cute function yet,
    'isLeftToRight', 'setPositioningDirty', 'unwatchChanges', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickItem)
  @overload(NoneType)
  def beginClass(item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::beginClass(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#beginClass

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickIconLabelPrivate::beginClass(QQuickItem *item)
    Rituals.call(
        'ritual_ZN22QQuickIconLabelPrivate10beginClassEP10QQuickItem',
        CuteMixin._addressOf(item),
    )

  @staticmethod
  @overload(QQuickItem)
  @overload(NoneType)
  def completeComponent(item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::completeComponent(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#completeComponent

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickIconLabelPrivate::completeComponent(QQuickItem *item)
    Rituals.call(
        'ritual_ZN22QQuickIconLabelPrivate17completeComponentEP10QQuickItem',
        CuteMixin._addressOf(item),
    )

  @staticmethod
  @overload(bool, Qt.Alignment, QSizeF, QRectF)
  def alignedRect(
      mirrored: bool,
      alignment: Qt.Alignment,
      size: QSizeF,
      rectangle: QRectF,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickIconLabelPrivate::alignedRect(bool mirrored,
    Qt::Alignment alignment, const QSizeF &size, const QRectF &rectangle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#alignedRect

    Parameters
    ----------

    mirrored : bool
      Passed on as it is.

    alignment : Qt.Alignment
      Passed on as its number.

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    rectangle : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickIconLabelPrivate::alignedRect(bool mirrored,
    #      Qt::Alignment alignment, const QSizeF &size, const QRectF
    #      &rectangle)
    address = Rituals.call(
        'ritual_ZN22QQuickIconLabelPrivate11alignedRectEb6QFlagsIN2Qt13Alig'
        'nmentFlagEERK6QSizeFRK6QRectF',
        mirrored, alignment.value, CuteMixin._valueOf(size),
        CuteMixin._valueOf(rectangle),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickIconLabelPrivate'

  #  A C++ QQuickIconLabelPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickIconLabelPrivate'

  #  The functions Qt calls itself that QQuickIconLabelPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateImplicitSize': (
          ('_ZN22QQuickIconLabelPrivate18updateImplicitSizeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'layout': (
          ('_ZN22QQuickIconLabelPrivate6layoutEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'itemImplicitWidthChanged': (
          ('_ZN22QQuickIconLabelPrivate24itemImplicitWidthChangedEP10QQuick'
           'Item',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemImplicitHeightChanged': (
          ('_ZN22QQuickIconLabelPrivate25itemImplicitHeightChangedEP10QQuic'
           'kItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemDestroyed': (
          ('_ZN22QQuickIconLabelPrivate13itemDestroyedEP10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'textChange': (
          ('_ZN22QQuickIconLabelPrivate10textChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'displayChange': (
          ('_ZN22QQuickIconLabelPrivate13displayChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickIconLabelPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mirrored = Field()
  display = Field()
  alignment = Field()
  spacing = Field()
  topPadding = Field()
  leftPadding = Field()
  rightPadding = Field()
  bottomPadding = Field()
  font = Field()
  color = Field()
  text = Field()
  icon = Field()
  defaultIconColor = Field()
  image = Field()
  label = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mirrored.GET
  def _getMirrored(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickIconLabelPrivate::mirrored'.
    """
    #  reads the data member bool QQuickIconLabelPrivate::mirrored
    return self.uglySide.call('ritual_get_22QQuickIconLabelPrivate8mirrored')

  @display.GET
  def _getDisplay(self) -> QQuickIconLabel.Display:
    """
    Reads Qt's data member 'QQuickIconLabel::Display
    QQuickIconLabelPrivate::display'.
    """
    #  reads the data member QQuickIconLabel::Display
    #      QQuickIconLabelPrivate::display
    return QQuickIconLabel.Display(self.uglySide.call(
        'ritual_get_22QQuickIconLabelPrivate7display',
    ))

  @alignment.GET
  def _getAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QQuickIconLabelPrivate::alignment'.
    """
    #  reads the data member Qt::Alignment QQuickIconLabelPrivate::alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_22QQuickIconLabelPrivate9alignment',
    ))

  @spacing.GET
  def _getSpacing(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickIconLabelPrivate::spacing'.
    """
    #  reads the data member qreal QQuickIconLabelPrivate::spacing
    return self.uglySide.call('ritual_get_22QQuickIconLabelPrivate7spacing')

  @topPadding.GET
  def _getTopPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickIconLabelPrivate::topPadding'.
    """
    #  reads the data member qreal QQuickIconLabelPrivate::topPadding
    return self.uglySide.call(
        'ritual_get_22QQuickIconLabelPrivate10topPadding',
    )

  @leftPadding.GET
  def _getLeftPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickIconLabelPrivate::leftPadding'.
    """
    #  reads the data member qreal QQuickIconLabelPrivate::leftPadding
    return self.uglySide.call(
        'ritual_get_22QQuickIconLabelPrivate11leftPadding',
    )

  @rightPadding.GET
  def _getRightPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickIconLabelPrivate::rightPadding'.
    """
    #  reads the data member qreal QQuickIconLabelPrivate::rightPadding
    return self.uglySide.call(
        'ritual_get_22QQuickIconLabelPrivate12rightPadding',
    )

  @bottomPadding.GET
  def _getBottomPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickIconLabelPrivate::bottomPadding'.
    """
    #  reads the data member qreal QQuickIconLabelPrivate::bottomPadding
    return self.uglySide.call(
        'ritual_get_22QQuickIconLabelPrivate13bottomPadding',
    )

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickIconLabelPrivate::font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickIconLabelPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFont QQuickIconLabelPrivate::font
    address = self.uglySide.call('ritual_get_22QQuickIconLabelPrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickIconLabelPrivate::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickIconLabelPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QQuickIconLabelPrivate::color
    address = self.uglySide.call('ritual_get_22QQuickIconLabelPrivate5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQuickIconLabelPrivate::text'.
    """
    #  reads the data member QString QQuickIconLabelPrivate::text
    return self.uglySide.call('ritual_get_22QQuickIconLabelPrivate4text')

  @icon.GET
  def _getIcon(self) -> QQuickIcon:
    """
    Reads Qt's data member 'QQuickIcon QQuickIconLabelPrivate::icon' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickIconLabelPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QQuickIcon QQuickIconLabelPrivate::icon
    address = self.uglySide.call('ritual_get_22QQuickIconLabelPrivate4icon')
    from ..QtQuickTemplates2 import QQuickIcon
    return QQuickIcon._cuteInside(address, self)

  @defaultIconColor.GET
  def _getDefaultIconColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickIconLabelPrivate::defaultIconColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickIconLabelPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickIconLabelPrivate::defaultIconColor
    address = self.uglySide.call(
        'ritual_get_22QQuickIconLabelPrivate16defaultIconColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @image.GET
  def _getImage(self) -> Optional[QQuickIconImage]:
    """
    Reads Qt's data member 'QQuickIconImage * QQuickIconLabelPrivate::image'.
    """
    #  reads the data member QQuickIconImage * QQuickIconLabelPrivate::image
    address = self.uglySide.call('ritual_get_22QQuickIconLabelPrivate5image')
    from . import QQuickIconImage
    return QQuickIconImage._cuteAt(address)

  @label.GET
  def _getLabel(self) -> Optional[QQuickMnemonicLabel]:
    """
    Reads Qt's data member 'QQuickMnemonicLabel *
    QQuickIconLabelPrivate::label'.
    """
    #  reads the data member QQuickMnemonicLabel *
    #      QQuickIconLabelPrivate::label
    address = self.uglySide.call('ritual_get_22QQuickIconLabelPrivate5label')
    from . import QQuickMnemonicLabel
    return QQuickMnemonicLabel._cuteAt(address)

  def hasIcon(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::hasIcon() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#hasIcon
    """
    #  bool QQuickIconLabelPrivate::hasIcon() const
    return self.uglySide.call('ritual_ZNK22QQuickIconLabelPrivate7hasIconEv')

  def hasText(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::hasText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#hasText
    """
    #  bool QQuickIconLabelPrivate::hasText() const
    return self.uglySide.call('ritual_ZNK22QQuickIconLabelPrivate7hasTextEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mirrored.SET
  def _setMirrored(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickIconLabelPrivate::mirrored'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mirrored', value, bool)
    #  writes the data member bool QQuickIconLabelPrivate::mirrored
    self.uglySide.call('ritual_set_22QQuickIconLabelPrivate8mirrored', value)

  @display.SET
  def _setDisplay(self, value: QQuickIconLabel.Display) -> None:
    """
    Writes Qt's data member 'QQuickIconLabel::Display
    QQuickIconLabelPrivate::display'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickIconLabel.Display):
      raise TypeException('display', value, QQuickIconLabel.Display)
    #  writes the data member QQuickIconLabel::Display
    #      QQuickIconLabelPrivate::display
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate7display', value.value,
    )

  @alignment.SET
  def _setAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QQuickIconLabelPrivate::alignment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QQuickIconLabelPrivate::alignment
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate9alignment', value.value,
    )

  @spacing.SET
  def _setSpacing(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickIconLabelPrivate::spacing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('spacing', value, int, float)
    #  writes the data member qreal QQuickIconLabelPrivate::spacing
    self.uglySide.call('ritual_set_22QQuickIconLabelPrivate7spacing', value)

  @topPadding.SET
  def _setTopPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickIconLabelPrivate::topPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('topPadding', value, int, float)
    #  writes the data member qreal QQuickIconLabelPrivate::topPadding
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate10topPadding', value,
    )

  @leftPadding.SET
  def _setLeftPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickIconLabelPrivate::leftPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('leftPadding', value, int, float)
    #  writes the data member qreal QQuickIconLabelPrivate::leftPadding
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate11leftPadding', value,
    )

  @rightPadding.SET
  def _setRightPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickIconLabelPrivate::rightPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rightPadding', value, int, float)
    #  writes the data member qreal QQuickIconLabelPrivate::rightPadding
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate12rightPadding', value,
    )

  @bottomPadding.SET
  def _setBottomPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickIconLabelPrivate::bottomPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bottomPadding', value, int, float)
    #  writes the data member qreal QQuickIconLabelPrivate::bottomPadding
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate13bottomPadding', value,
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickIconLabelPrivate::font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQuickIconLabelPrivate::font
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate4font', self._valueOf(value),
    )

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickIconLabelPrivate::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QQuickIconLabelPrivate::color
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate5color', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickIconLabelPrivate::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQuickIconLabelPrivate::text
    self.uglySide.call('ritual_set_22QQuickIconLabelPrivate4text', value)

  @icon.SET
  def _setIcon(self, value: QQuickIcon) -> None:
    """
    Writes Qt's data member 'QQuickIcon QQuickIconLabelPrivate::icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuickTemplates2 import QQuickIcon
    if not isinstance(value, QQuickIcon):
      raise TypeException('icon', value, QQuickIcon)
    #  writes the data member QQuickIcon QQuickIconLabelPrivate::icon
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate4icon', self._valueOf(value),
    )

  @defaultIconColor.SET
  def _setDefaultIconColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickIconLabelPrivate::defaultIconColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('defaultIconColor', value, QColor)
    #  writes the data member QColor QQuickIconLabelPrivate::defaultIconColor
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate16defaultIconColor',
        self._valueOf(value),
    )

  @image.SET
  def _setImage(self, value: QQuickIconImage) -> None:
    """
    Writes Qt's data member 'QQuickIconImage *
    QQuickIconLabelPrivate::image'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickIconImage
    if not isinstance(value, (QQuickIconImage, NoneType)):
      raise TypeException('image', value, QQuickIconImage, NoneType)
    #  writes the data member QQuickIconImage * QQuickIconLabelPrivate::image
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate5image', self._addressOf(value),
    )

  @label.SET
  def _setLabel(self, value: QQuickMnemonicLabel) -> None:
    """
    Writes Qt's data member 'QQuickMnemonicLabel *
    QQuickIconLabelPrivate::label'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickMnemonicLabel
    if not isinstance(value, (QQuickMnemonicLabel, NoneType)):
      raise TypeException('label', value, QQuickMnemonicLabel, NoneType)
    #  writes the data member QQuickMnemonicLabel *
    #      QQuickIconLabelPrivate::label
    self.uglySide.call(
        'ritual_set_22QQuickIconLabelPrivate5label', self._addressOf(value),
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
    Notes what was given, for Qt's
    'QQuickIconLabelPrivate::QQuickIconLabelPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#QQuickIconLabelPrivate
    """
    #  QQuickIconLabelPrivate::QQuickIconLabelPrivate()
    self._noteCreation(QQuickIconLabelPrivate, lambda: Rituals.call(
        'ritual_ZN22QQuickIconLabelPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickIconLabel]:
    """
    Calls Qt's 'QQuickIconLabel *QQuickIconLabelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickiconlabelprivate.html#q_func

    Returns
    -------

    Optional[QQuickIconLabel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickIconLabel *QQuickIconLabelPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate6q_funcEv',
    )
    return QQuickIconLabel._cuteAt(address)

  def createImage(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::createImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#createImage
    """
    #  bool QQuickIconLabelPrivate::createImage()
    return self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate11createImageEv',
    )

  def destroyImage(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::destroyImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#destroyImage
    """
    #  bool QQuickIconLabelPrivate::destroyImage()
    return self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate12destroyImageEv',
    )

  def updateImage(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::updateImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#updateImage
    """
    #  bool QQuickIconLabelPrivate::updateImage()
    return self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate11updateImageEv',
    )

  def syncImage(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::syncImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#syncImage
    """
    #  void QQuickIconLabelPrivate::syncImage()
    self.uglySide.call('ritual_ZN22QQuickIconLabelPrivate9syncImageEv')

  def updateOrSyncImage(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::updateOrSyncImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#updateOrSyncImage
    """
    #  void QQuickIconLabelPrivate::updateOrSyncImage()
    self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate17updateOrSyncImageEv',
    )

  def createLabel(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::createLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#createLabel
    """
    #  bool QQuickIconLabelPrivate::createLabel()
    return self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate11createLabelEv',
    )

  def destroyLabel(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::destroyLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#destroyLabel
    """
    #  bool QQuickIconLabelPrivate::destroyLabel()
    return self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate12destroyLabelEv',
    )

  def updateLabel(self) -> bool:
    """
    Calls Qt's 'bool QQuickIconLabelPrivate::updateLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#updateLabel
    """
    #  bool QQuickIconLabelPrivate::updateLabel()
    return self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate11updateLabelEv',
    )

  def syncLabel(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::syncLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#syncLabel
    """
    #  void QQuickIconLabelPrivate::syncLabel()
    self.uglySide.call('ritual_ZN22QQuickIconLabelPrivate9syncLabelEv')

  def updateOrSyncLabel(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::updateOrSyncLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#updateOrSyncLabel
    """
    #  void QQuickIconLabelPrivate::updateOrSyncLabel()
    self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate17updateOrSyncLabelEv',
    )

  def updateImplicitSize(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::updateImplicitSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#updateImplicitSize
    """
    #  void QQuickIconLabelPrivate::updateImplicitSize()
    ritual = 'ritual_ZN22QQuickIconLabelPrivate18updateImplicitSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickIconLabelPrivate18updateImplicitSizeEv'
    self.uglySide.call(ritual)

  def layout(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::layout()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickiconlabelprivate.html#layout
    """
    #  void QQuickIconLabelPrivate::layout()
    ritual = 'ritual_ZN22QQuickIconLabelPrivate6layoutEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickIconLabelPrivate6layoutEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem)
  @overload(NoneType)
  def watchChanges(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::watchChanges(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#watchChanges

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickIconLabelPrivate::watchChanges(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN22QQuickIconLabelPrivate12watchChangesEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, a0: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickIconLabelPrivate::itemImplicitWidthChanged(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickIconLabelPrivate::itemImplicitWidthChanged(QQuickItem *a0)
    ritual = (
        'ritual_ZN22QQuickIconLabelPrivate24itemImplicitWidthChangedEP10QQu'
        'ickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickIconLabelPrivate24itemImplicitWidthChangedE'
          'P10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, a0: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickIconLabelPrivate::itemImplicitHeightChanged(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickIconLabelPrivate::itemImplicitHeightChanged(QQuickItem *a0)
    ritual = (
        'ritual_ZN22QQuickIconLabelPrivate25itemImplicitHeightChangedEP10QQ'
        'uickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickIconLabelPrivate25itemImplicitHeightChanged'
          'EP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::itemDestroyed(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickIconLabelPrivate::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN22QQuickIconLabelPrivate13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickIconLabelPrivate13itemDestroyedEP10QQuickIt'
          'em')
    self.uglySide.call(ritual, self._addressOf(item))

  def textChange(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::textChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#textChange
    """
    #  void QQuickIconLabelPrivate::textChange()
    ritual = 'ritual_ZN22QQuickIconLabelPrivate10textChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickIconLabelPrivate10textChangeEv'
    self.uglySide.call(ritual)

  def displayChange(self) -> None:
    """
    Calls Qt's 'void QQuickIconLabelPrivate::displayChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconlabelprivate.html#displayChange
    """
    #  void QQuickIconLabelPrivate::displayChange()
    ritual = 'ritual_ZN22QQuickIconLabelPrivate13displayChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickIconLabelPrivate13displayChangeEv'
    self.uglySide.call(ritual)

  @staticmethod
  def isLeftToRight(*__, **_) -> Never:
    """
    Qt's 'bool QQuickIconLabelPrivate::isLeftToRight() const': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuickIconLabelPrivate.isLeftToRight' has no cute function yet. "
        "Qt's 'bool QQuickIconLabelPrivate::isLeftToRight() const': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setPositioningDirty(*__, **_) -> Never:
    """
    Qt's 'void QQuickIconLabelPrivate::setPositioningDirty()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuickIconLabelPrivate.setPositioningDirty' has no cute function "
        "yet. Qt's 'void QQuickIconLabelPrivate::setPositioningDirty()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def unwatchChanges(*__, **_) -> Never:
    """
    Qt's 'void QQuickIconLabelPrivate::unwatchChanges(QQuickItem *item)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'itemChangeTypes'; did you mean 'itemChange'?.
    """
    raise NotImplementedError(
        "'QQuickIconLabelPrivate.unwatchChanges' has no cute function yet. "
        "Qt's 'void QQuickIconLabelPrivate::unwatchChanges(QQuickItem "
        "*item)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'itemChangeTypes'; did you mean 'itemChange'?.")
