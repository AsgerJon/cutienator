"""
QFontDialogPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qfontdialog_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFontDialogPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtGui import QFontDatabase
from . import QDialogPrivate, QFontDialog

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtGui import QFont, QPlatformDialogHelper, QPlatformFontDialogHelper
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QPlatformDialogHelper = WAIT['QPlatformDialogHelper']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontDialogPrivate(QDialogPrivate):
  """
  The cute side of Qt's QFontDialogPrivate: a plain Python object standing in
  front of one C++ QFontDialogPrivate.

  It is built on the cute 'QDialogPrivate', as Qt's QFontDialogPrivate is
  built on Qt's QDialogPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFontDialogPrivate that has a ritual and that Python
  can call so far, 18 names in all: 'q_func', 'platformFontDialogHelper',
  'updateFamilies', 'updateStyles', 'updateSizes', 'getFont', 'sizeChanged',
  'familyHighlighted', 'writingSystemHighlighted', 'styleHighlighted',
  'sizeHighlighted', 'updateSample', 'updateSampleFont',
  'retranslateStrings', 'canBeNativeDialog', 'setVisible', 'initHelper',
  'helperPrepareShow'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QFontDialogPrivate that Python can read are
  attributes, 32 in all: 'familyAccel', 'familyEdit', 'familyList',
  'styleAccel', 'styleEdit', 'styleList', 'sizeAccel', 'sizeEdit',
  'sizeList', 'effects', 'strikeout', 'underline', 'color', 'sample',
  'sampleEdit', 'writingSystemAccel', 'writingSystemCombo', 'buttonLayout',
  'effectsLayout', 'sampleLayout', 'sampleEditLayout', 'buttonBox', 'family',
  'writingSystem', 'style', 'size', 'smoothScalable', 'selectedFont',
  'options', 'receiverToDisconnectOnClose', 'memberToDisconnectOnClose',
  'optionsExplicitlySet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QFontDialog *QFontDialogPrivate::q_func() const': takes in
    Python what 'QFontDialog *QFontDialogPrivate::q_func()' takes.
  - Qt's 'QFontDialogPrivate::~QFontDialogPrivate()': the destructor: Python
    never removes a C++ QFontDialogPrivate.
  - Qt's 'writes the data member QFontListView *
    QFontDialogPrivate::familyList': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QFontListView *
    QFontDialogPrivate::styleList': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QFontListView *
    QFontDialogPrivate::sizeList': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QSharedPointer<QFontDialogOptions>
    QFontDialogPrivate::options': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QObject>
    QFontDialogPrivate::receiverToDisconnectOnClose': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 23 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on 'QFontListView.

  What to expect
  --------------

  - The C++ QFontDialogPrivate is created at the first use, not by
    'QFontDialogPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFontDialogPrivate.
  - Each name of Qt's QFontDialogPrivate that has no cute function yet,
    '_q_runNativeAppModalPanel', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QFont, QWidget, str, QFontDialog.FontDialogOptions)
  @overload(QFont, NoneType, str, QFontDialog.FontDialogOptions)
  def getFont(
      initial: QFont,
      parent: Optional[QWidget],
      title: str,
      options: QFontDialog.FontDialogOptions,
  ) -> Tuple[QFont, bool]:
    """
    Calls Qt's 'QFont QFontDialogPrivate::getFont(bool *ok, const QFont
    &initial, QWidget *parent, const QString &title,
    QFontDialog::FontDialogOptions options)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogprivate.html#getFont

    Parameters
    ----------

    initial : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    title : str
      Passed on as it is: a QString is made of it for the call.

    options : QFontDialog.FontDialogOptions
      Passed on as its number.

    Returns
    -------

    Tuple[QFont, bool]
      A new cute QFont around the copy Qt gave back. Python owns it. Then
      what Qt left in 'ok'.
    """
    #  QFont QFontDialogPrivate::getFont(bool *ok, const QFont &initial,
    #      QWidget *parent, const QString &title,
    #      QFontDialog::FontDialogOptions options)
    ok = ctypes.c_bool()
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN18QFontDialogPrivate7getFontEPbRK5QFontP7QWidgetRK7QStrin'
        'g6QFlagsIN11QFontDialog16FontDialogOptionEE',
        ctypes.addressof(ok), CuteMixin._valueOf(initial),
        CuteMixin._addressOf(parent), title, options.value,
    )
    from ..QtGui import QFont
    given = QFont._cuteOwning(address)
    return given, ok.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontDialogPrivate'

  #  A C++ QFontDialogPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFontDialogPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontDialogPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  familyAccel = Field()
  familyEdit = Field()
  familyList = Field()
  styleAccel = Field()
  styleEdit = Field()
  styleList = Field()
  sizeAccel = Field()
  sizeEdit = Field()
  sizeList = Field()
  effects = Field()
  strikeout = Field()
  underline = Field()
  color = Field()
  sample = Field()
  sampleEdit = Field()
  writingSystemAccel = Field()
  writingSystemCombo = Field()
  buttonLayout = Field()
  effectsLayout = Field()
  sampleLayout = Field()
  sampleEditLayout = Field()
  buttonBox = Field()
  family = Field()
  writingSystem = Field()
  style = Field()
  size = Field()
  smoothScalable = Field()
  selectedFont = Field()
  options = Field()
  receiverToDisconnectOnClose = Field()
  memberToDisconnectOnClose = Field()
  optionsExplicitlySet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @familyAccel.GET
  def _getFamilyAccel(self) -> Optional[QLabel]:
    """
    Reads Qt's data member 'QLabel * QFontDialogPrivate::familyAccel'.
    """
    #  reads the data member QLabel * QFontDialogPrivate::familyAccel
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate11familyAccel',
    )
    from . import QLabel
    return QLabel._cuteAt(address)

  @familyEdit.GET
  def _getFamilyEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit * QFontDialogPrivate::familyEdit'.
    """
    #  reads the data member QLineEdit * QFontDialogPrivate::familyEdit
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate10familyEdit',
    )
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @familyList.GET
  def _getFamilyList(self) -> Optional[int]:
    """
    Reads Qt's data member 'QFontListView * QFontDialogPrivate::familyList'.
    """
    #  reads the data member QFontListView * QFontDialogPrivate::familyList
    return self.uglySide.call('ritual_get_18QFontDialogPrivate10familyList')

  @styleAccel.GET
  def _getStyleAccel(self) -> Optional[QLabel]:
    """
    Reads Qt's data member 'QLabel * QFontDialogPrivate::styleAccel'.
    """
    #  reads the data member QLabel * QFontDialogPrivate::styleAccel
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate10styleAccel',
    )
    from . import QLabel
    return QLabel._cuteAt(address)

  @styleEdit.GET
  def _getStyleEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit * QFontDialogPrivate::styleEdit'.
    """
    #  reads the data member QLineEdit * QFontDialogPrivate::styleEdit
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate9styleEdit')
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @styleList.GET
  def _getStyleList(self) -> Optional[int]:
    """
    Reads Qt's data member 'QFontListView * QFontDialogPrivate::styleList'.
    """
    #  reads the data member QFontListView * QFontDialogPrivate::styleList
    return self.uglySide.call('ritual_get_18QFontDialogPrivate9styleList')

  @sizeAccel.GET
  def _getSizeAccel(self) -> Optional[QLabel]:
    """
    Reads Qt's data member 'QLabel * QFontDialogPrivate::sizeAccel'.
    """
    #  reads the data member QLabel * QFontDialogPrivate::sizeAccel
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate9sizeAccel')
    from . import QLabel
    return QLabel._cuteAt(address)

  @sizeEdit.GET
  def _getSizeEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit * QFontDialogPrivate::sizeEdit'.
    """
    #  reads the data member QLineEdit * QFontDialogPrivate::sizeEdit
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate8sizeEdit')
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @sizeList.GET
  def _getSizeList(self) -> Optional[int]:
    """
    Reads Qt's data member 'QFontListView * QFontDialogPrivate::sizeList'.
    """
    #  reads the data member QFontListView * QFontDialogPrivate::sizeList
    return self.uglySide.call('ritual_get_18QFontDialogPrivate8sizeList')

  @effects.GET
  def _getEffects(self) -> Optional[QGroupBox]:
    """
    Reads Qt's data member 'QGroupBox * QFontDialogPrivate::effects'.
    """
    #  reads the data member QGroupBox * QFontDialogPrivate::effects
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate7effects')
    from . import QGroupBox
    return QGroupBox._cuteAt(address)

  @strikeout.GET
  def _getStrikeout(self) -> Optional[QCheckBox]:
    """
    Reads Qt's data member 'QCheckBox * QFontDialogPrivate::strikeout'.
    """
    #  reads the data member QCheckBox * QFontDialogPrivate::strikeout
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate9strikeout')
    from . import QCheckBox
    return QCheckBox._cuteAt(address)

  @underline.GET
  def _getUnderline(self) -> Optional[QCheckBox]:
    """
    Reads Qt's data member 'QCheckBox * QFontDialogPrivate::underline'.
    """
    #  reads the data member QCheckBox * QFontDialogPrivate::underline
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate9underline')
    from . import QCheckBox
    return QCheckBox._cuteAt(address)

  @color.GET
  def _getColor(self) -> Optional[QComboBox]:
    """
    Reads Qt's data member 'QComboBox * QFontDialogPrivate::color'.
    """
    #  reads the data member QComboBox * QFontDialogPrivate::color
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate5color')
    from . import QComboBox
    return QComboBox._cuteAt(address)

  @sample.GET
  def _getSample(self) -> Optional[QGroupBox]:
    """
    Reads Qt's data member 'QGroupBox * QFontDialogPrivate::sample'.
    """
    #  reads the data member QGroupBox * QFontDialogPrivate::sample
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate6sample')
    from . import QGroupBox
    return QGroupBox._cuteAt(address)

  @sampleEdit.GET
  def _getSampleEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit * QFontDialogPrivate::sampleEdit'.
    """
    #  reads the data member QLineEdit * QFontDialogPrivate::sampleEdit
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate10sampleEdit',
    )
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @writingSystemAccel.GET
  def _getWritingSystemAccel(self) -> Optional[QLabel]:
    """
    Reads Qt's data member 'QLabel * QFontDialogPrivate::writingSystemAccel'.
    """
    #  reads the data member QLabel * QFontDialogPrivate::writingSystemAccel
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate18writingSystemAccel',
    )
    from . import QLabel
    return QLabel._cuteAt(address)

  @writingSystemCombo.GET
  def _getWritingSystemCombo(self) -> Optional[QComboBox]:
    """
    Reads Qt's data member 'QComboBox *
    QFontDialogPrivate::writingSystemCombo'.
    """
    #  reads the data member QComboBox *
    #      QFontDialogPrivate::writingSystemCombo
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate18writingSystemCombo',
    )
    from . import QComboBox
    return QComboBox._cuteAt(address)

  @buttonLayout.GET
  def _getButtonLayout(self) -> Optional[QBoxLayout]:
    """
    Reads Qt's data member 'QBoxLayout * QFontDialogPrivate::buttonLayout'.
    """
    #  reads the data member QBoxLayout * QFontDialogPrivate::buttonLayout
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate12buttonLayout',
    )
    from . import QBoxLayout
    return QBoxLayout._cuteAt(address)

  @effectsLayout.GET
  def _getEffectsLayout(self) -> Optional[QBoxLayout]:
    """
    Reads Qt's data member 'QBoxLayout * QFontDialogPrivate::effectsLayout'.
    """
    #  reads the data member QBoxLayout * QFontDialogPrivate::effectsLayout
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate13effectsLayout',
    )
    from . import QBoxLayout
    return QBoxLayout._cuteAt(address)

  @sampleLayout.GET
  def _getSampleLayout(self) -> Optional[QBoxLayout]:
    """
    Reads Qt's data member 'QBoxLayout * QFontDialogPrivate::sampleLayout'.
    """
    #  reads the data member QBoxLayout * QFontDialogPrivate::sampleLayout
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate12sampleLayout',
    )
    from . import QBoxLayout
    return QBoxLayout._cuteAt(address)

  @sampleEditLayout.GET
  def _getSampleEditLayout(self) -> Optional[QBoxLayout]:
    """
    Reads Qt's data member 'QBoxLayout *
    QFontDialogPrivate::sampleEditLayout'.
    """
    #  reads the data member QBoxLayout *
    #      QFontDialogPrivate::sampleEditLayout
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate16sampleEditLayout',
    )
    from . import QBoxLayout
    return QBoxLayout._cuteAt(address)

  @buttonBox.GET
  def _getButtonBox(self) -> Optional[QDialogButtonBox]:
    """
    Reads Qt's data member 'QDialogButtonBox *
    QFontDialogPrivate::buttonBox'.
    """
    #  reads the data member QDialogButtonBox * QFontDialogPrivate::buttonBox
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate9buttonBox')
    from . import QDialogButtonBox
    return QDialogButtonBox._cuteAt(address)

  @family.GET
  def _getFamily(self) -> str:
    """
    Reads Qt's data member 'QString QFontDialogPrivate::family'.
    """
    #  reads the data member QString QFontDialogPrivate::family
    return self.uglySide.call('ritual_get_18QFontDialogPrivate6family')

  @writingSystem.GET
  def _getWritingSystem(self) -> QFontDatabase.WritingSystem:
    """
    Reads Qt's data member 'QFontDatabase::WritingSystem
    QFontDialogPrivate::writingSystem'.
    """
    #  reads the data member QFontDatabase::WritingSystem
    #      QFontDialogPrivate::writingSystem
    return QFontDatabase.WritingSystem(self.uglySide.call(
        'ritual_get_18QFontDialogPrivate13writingSystem',
    ))

  @style.GET
  def _getStyle(self) -> str:
    """
    Reads Qt's data member 'QString QFontDialogPrivate::style'.
    """
    #  reads the data member QString QFontDialogPrivate::style
    return self.uglySide.call('ritual_get_18QFontDialogPrivate5style')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'int QFontDialogPrivate::size'.
    """
    #  reads the data member int QFontDialogPrivate::size
    return self.uglySide.call('ritual_get_18QFontDialogPrivate4size')

  @smoothScalable.GET
  def _getSmoothScalable(self) -> bool:
    """
    Reads Qt's data member 'bool QFontDialogPrivate::smoothScalable'.
    """
    #  reads the data member bool QFontDialogPrivate::smoothScalable
    return self.uglySide.call(
        'ritual_get_18QFontDialogPrivate14smoothScalable',
    )

  @selectedFont.GET
  def _getSelectedFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QFontDialogPrivate::selectedFont' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFontDialogPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont QFontDialogPrivate::selectedFont
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate12selectedFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @options.GET
  def _getOptions(self) -> Optional[QFontDialogOptions]:
    """
    Reads Qt's data member 'QSharedPointer<QFontDialogOptions>
    QFontDialogPrivate::options'.
    """
    #  reads the data member QSharedPointer<QFontDialogOptions>
    #      QFontDialogPrivate::options
    address = self.uglySide.call('ritual_get_18QFontDialogPrivate7options')
    from ..QtGui import QFontDialogOptions
    return QFontDialogOptions._cuteShared(
        address,
        'QtWidgets',
        'QFontDialogPrivate__qsp_QFontDialogOptions')

  @receiverToDisconnectOnClose.GET
  def _getReceiverToDisconnectOnClose(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QFontDialogPrivate::receiverToDisconnectOnClose'.
    """
    #  reads the data member QPointer<QObject>
    #      QFontDialogPrivate::receiverToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate27receiverToDisconnectOnClose',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @memberToDisconnectOnClose.GET
  def _getMemberToDisconnectOnClose(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QFontDialogPrivate::memberToDisconnectOnClose' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QFontDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QFontDialogPrivate::memberToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_18QFontDialogPrivate25memberToDisconnectOnClose',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @optionsExplicitlySet.GET
  def _getOptionsExplicitlySet(self) -> bool:
    """
    Reads Qt's data member 'bool QFontDialogPrivate::optionsExplicitlySet'.
    """
    #  reads the data member bool QFontDialogPrivate::optionsExplicitlySet
    return self.uglySide.call(
        'ritual_get_18QFontDialogPrivate20optionsExplicitlySet',
    )

  def platformFontDialogHelper(self) -> Optional[QPlatformFontDialogHelper]:
    """
    Calls Qt's 'QPlatformFontDialogHelper
    *QFontDialogPrivate::platformFontDialogHelper() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#platformFontDialogHelper

    Returns
    -------

    Optional[QPlatformFontDialogHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformFontDialogHelper
    #      *QFontDialogPrivate::platformFontDialogHelper() const
    address = self.uglySide.call(
        'ritual_ZNK18QFontDialogPrivate24platformFontDialogHelperEv',
    )
    from ..QtGui import QPlatformFontDialogHelper
    return QPlatformFontDialogHelper._cuteAt(address)

  def canBeNativeDialog(self) -> bool:
    """
    Calls Qt's 'bool QFontDialogPrivate::canBeNativeDialog() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#canBeNativeDialog
    """
    #  bool QFontDialogPrivate::canBeNativeDialog() const
    ritual = 'ritual_ZNK18QFontDialogPrivate17canBeNativeDialogEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QFontDialogPrivate17canBeNativeDialogEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @familyAccel.SET
  def _setFamilyAccel(self, value: QLabel) -> None:
    """
    Writes Qt's data member 'QLabel * QFontDialogPrivate::familyAccel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLabel
    if not isinstance(value, (QLabel, NoneType)):
      raise TypeException('familyAccel', value, QLabel, NoneType)
    #  writes the data member QLabel * QFontDialogPrivate::familyAccel
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate11familyAccel',
        self._addressOf(value),
    )

  @familyEdit.SET
  def _setFamilyEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit * QFontDialogPrivate::familyEdit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('familyEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit * QFontDialogPrivate::familyEdit
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate10familyEdit',
        self._addressOf(value),
    )

  @styleAccel.SET
  def _setStyleAccel(self, value: QLabel) -> None:
    """
    Writes Qt's data member 'QLabel * QFontDialogPrivate::styleAccel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLabel
    if not isinstance(value, (QLabel, NoneType)):
      raise TypeException('styleAccel', value, QLabel, NoneType)
    #  writes the data member QLabel * QFontDialogPrivate::styleAccel
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate10styleAccel',
        self._addressOf(value),
    )

  @styleEdit.SET
  def _setStyleEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit * QFontDialogPrivate::styleEdit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('styleEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit * QFontDialogPrivate::styleEdit
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate9styleEdit', self._addressOf(value),
    )

  @sizeAccel.SET
  def _setSizeAccel(self, value: QLabel) -> None:
    """
    Writes Qt's data member 'QLabel * QFontDialogPrivate::sizeAccel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLabel
    if not isinstance(value, (QLabel, NoneType)):
      raise TypeException('sizeAccel', value, QLabel, NoneType)
    #  writes the data member QLabel * QFontDialogPrivate::sizeAccel
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate9sizeAccel', self._addressOf(value),
    )

  @sizeEdit.SET
  def _setSizeEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit * QFontDialogPrivate::sizeEdit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('sizeEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit * QFontDialogPrivate::sizeEdit
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate8sizeEdit', self._addressOf(value),
    )

  @effects.SET
  def _setEffects(self, value: QGroupBox) -> None:
    """
    Writes Qt's data member 'QGroupBox * QFontDialogPrivate::effects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGroupBox
    if not isinstance(value, (QGroupBox, NoneType)):
      raise TypeException('effects', value, QGroupBox, NoneType)
    #  writes the data member QGroupBox * QFontDialogPrivate::effects
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate7effects', self._addressOf(value),
    )

  @strikeout.SET
  def _setStrikeout(self, value: QCheckBox) -> None:
    """
    Writes Qt's data member 'QCheckBox * QFontDialogPrivate::strikeout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCheckBox
    if not isinstance(value, (QCheckBox, NoneType)):
      raise TypeException('strikeout', value, QCheckBox, NoneType)
    #  writes the data member QCheckBox * QFontDialogPrivate::strikeout
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate9strikeout', self._addressOf(value),
    )

  @underline.SET
  def _setUnderline(self, value: QCheckBox) -> None:
    """
    Writes Qt's data member 'QCheckBox * QFontDialogPrivate::underline'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCheckBox
    if not isinstance(value, (QCheckBox, NoneType)):
      raise TypeException('underline', value, QCheckBox, NoneType)
    #  writes the data member QCheckBox * QFontDialogPrivate::underline
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate9underline', self._addressOf(value),
    )

  @color.SET
  def _setColor(self, value: QComboBox) -> None:
    """
    Writes Qt's data member 'QComboBox * QFontDialogPrivate::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QComboBox
    if not isinstance(value, (QComboBox, NoneType)):
      raise TypeException('color', value, QComboBox, NoneType)
    #  writes the data member QComboBox * QFontDialogPrivate::color
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate5color', self._addressOf(value),
    )

  @sample.SET
  def _setSample(self, value: QGroupBox) -> None:
    """
    Writes Qt's data member 'QGroupBox * QFontDialogPrivate::sample'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGroupBox
    if not isinstance(value, (QGroupBox, NoneType)):
      raise TypeException('sample', value, QGroupBox, NoneType)
    #  writes the data member QGroupBox * QFontDialogPrivate::sample
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate6sample', self._addressOf(value),
    )

  @sampleEdit.SET
  def _setSampleEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit * QFontDialogPrivate::sampleEdit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('sampleEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit * QFontDialogPrivate::sampleEdit
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate10sampleEdit',
        self._addressOf(value),
    )

  @writingSystemAccel.SET
  def _setWritingSystemAccel(self, value: QLabel) -> None:
    """
    Writes Qt's data member 'QLabel *
    QFontDialogPrivate::writingSystemAccel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QLabel
    if not isinstance(value, (QLabel, NoneType)):
      raise TypeException('writingSystemAccel', value, QLabel, NoneType)
    #  writes the data member QLabel * QFontDialogPrivate::writingSystemAccel
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate18writingSystemAccel',
        self._addressOf(value),
    )

  @writingSystemCombo.SET
  def _setWritingSystemCombo(self, value: QComboBox) -> None:
    """
    Writes Qt's data member 'QComboBox *
    QFontDialogPrivate::writingSystemCombo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QComboBox
    if not isinstance(value, (QComboBox, NoneType)):
      raise TypeException('writingSystemCombo', value, QComboBox, NoneType)
    #  writes the data member QComboBox *
    #      QFontDialogPrivate::writingSystemCombo
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate18writingSystemCombo',
        self._addressOf(value),
    )

  @buttonLayout.SET
  def _setButtonLayout(self, value: QBoxLayout) -> None:
    """
    Writes Qt's data member 'QBoxLayout * QFontDialogPrivate::buttonLayout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBoxLayout
    if not isinstance(value, (QBoxLayout, NoneType)):
      raise TypeException('buttonLayout', value, QBoxLayout, NoneType)
    #  writes the data member QBoxLayout * QFontDialogPrivate::buttonLayout
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate12buttonLayout',
        self._addressOf(value),
    )

  @effectsLayout.SET
  def _setEffectsLayout(self, value: QBoxLayout) -> None:
    """
    Writes Qt's data member 'QBoxLayout * QFontDialogPrivate::effectsLayout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBoxLayout
    if not isinstance(value, (QBoxLayout, NoneType)):
      raise TypeException('effectsLayout', value, QBoxLayout, NoneType)
    #  writes the data member QBoxLayout * QFontDialogPrivate::effectsLayout
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate13effectsLayout',
        self._addressOf(value),
    )

  @sampleLayout.SET
  def _setSampleLayout(self, value: QBoxLayout) -> None:
    """
    Writes Qt's data member 'QBoxLayout * QFontDialogPrivate::sampleLayout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBoxLayout
    if not isinstance(value, (QBoxLayout, NoneType)):
      raise TypeException('sampleLayout', value, QBoxLayout, NoneType)
    #  writes the data member QBoxLayout * QFontDialogPrivate::sampleLayout
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate12sampleLayout',
        self._addressOf(value),
    )

  @sampleEditLayout.SET
  def _setSampleEditLayout(self, value: QBoxLayout) -> None:
    """
    Writes Qt's data member 'QBoxLayout *
    QFontDialogPrivate::sampleEditLayout'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QBoxLayout
    if not isinstance(value, (QBoxLayout, NoneType)):
      raise TypeException('sampleEditLayout', value, QBoxLayout, NoneType)
    #  writes the data member QBoxLayout *
    #      QFontDialogPrivate::sampleEditLayout
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate16sampleEditLayout',
        self._addressOf(value),
    )

  @buttonBox.SET
  def _setButtonBox(self, value: QDialogButtonBox) -> None:
    """
    Writes Qt's data member 'QDialogButtonBox *
    QFontDialogPrivate::buttonBox'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDialogButtonBox
    if not isinstance(value, (QDialogButtonBox, NoneType)):
      raise TypeException('buttonBox', value, QDialogButtonBox, NoneType)
    #  writes the data member QDialogButtonBox *
    #      QFontDialogPrivate::buttonBox
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate9buttonBox', self._addressOf(value),
    )

  @family.SET
  def _setFamily(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFontDialogPrivate::family'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('family', value, str)
    #  writes the data member QString QFontDialogPrivate::family
    self.uglySide.call('ritual_set_18QFontDialogPrivate6family', value)

  @writingSystem.SET
  def _setWritingSystem(self, value: QFontDatabase.WritingSystem) -> None:
    """
    Writes Qt's data member 'QFontDatabase::WritingSystem
    QFontDialogPrivate::writingSystem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QFontDatabase.WritingSystem):
      raise TypeException(
          'writingSystem', value, QFontDatabase.WritingSystem)
    #  writes the data member QFontDatabase::WritingSystem
    #      QFontDialogPrivate::writingSystem
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate13writingSystem', value.value,
    )

  @style.SET
  def _setStyle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFontDialogPrivate::style'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('style', value, str)
    #  writes the data member QString QFontDialogPrivate::style
    self.uglySide.call('ritual_set_18QFontDialogPrivate5style', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFontDialogPrivate::size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member int QFontDialogPrivate::size
    self.uglySide.call('ritual_set_18QFontDialogPrivate4size', value)

  @smoothScalable.SET
  def _setSmoothScalable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontDialogPrivate::smoothScalable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('smoothScalable', value, bool)
    #  writes the data member bool QFontDialogPrivate::smoothScalable
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate14smoothScalable', value,
    )

  @selectedFont.SET
  def _setSelectedFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QFontDialogPrivate::selectedFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('selectedFont', value, QFont)
    #  writes the data member QFont QFontDialogPrivate::selectedFont
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate12selectedFont',
        self._valueOf(value),
    )

  @memberToDisconnectOnClose.SET
  def _setMemberToDisconnectOnClose(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QFontDialogPrivate::memberToDisconnectOnClose'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('memberToDisconnectOnClose', value, QByteArray)
    #  writes the data member QByteArray
    #      QFontDialogPrivate::memberToDisconnectOnClose
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate25memberToDisconnectOnClose',
        self._valueOf(value),
    )

  @optionsExplicitlySet.SET
  def _setOptionsExplicitlySet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontDialogPrivate::optionsExplicitlySet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('optionsExplicitlySet', value, bool)
    #  writes the data member bool QFontDialogPrivate::optionsExplicitlySet
    self.uglySide.call(
        'ritual_set_18QFontDialogPrivate20optionsExplicitlySet', value,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogprivate.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QFontDialogPrivate::setVisible(bool visible)
    ritual = 'ritual_ZN18QFontDialogPrivate10setVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QFontDialogPrivate10setVisibleEb'
    self.uglySide.call(ritual, visible)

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
    'QFontDialogPrivate::QFontDialogPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#QFontDialogPrivate
    """
    #  QFontDialogPrivate::QFontDialogPrivate()
    self._noteCreation(QFontDialogPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QFontDialogPrivateC1Ev',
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

  def q_func(self) -> Optional[QFontDialog]:
    """
    Calls Qt's 'QFontDialog *QFontDialogPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogprivate.html#q_func

    Returns
    -------

    Optional[QFontDialog]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontDialog *QFontDialogPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QFontDialogPrivate6q_funcEv')
    return QFontDialog._cuteAt(address)

  def updateFamilies(self) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::updateFamilies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#updateFamilies
    """
    #  void QFontDialogPrivate::updateFamilies()
    self.uglySide.call('ritual_ZN18QFontDialogPrivate14updateFamiliesEv')

  def updateStyles(self) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::updateStyles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#updateStyles
    """
    #  void QFontDialogPrivate::updateStyles()
    self.uglySide.call('ritual_ZN18QFontDialogPrivate12updateStylesEv')

  def updateSizes(self) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::updateSizes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#updateSizes
    """
    #  void QFontDialogPrivate::updateSizes()
    self.uglySide.call('ritual_ZN18QFontDialogPrivate11updateSizesEv')

  @overload(str)
  def sizeChanged(self, s: str) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::sizeChanged(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#sizeChanged

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFontDialogPrivate::sizeChanged(const QString &a0)
    self.uglySide.call(
        'ritual_ZN18QFontDialogPrivate11sizeChangedERK7QString', s,
    )

  @overload(int)
  def familyHighlighted(self, i: int) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::familyHighlighted(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#familyHighlighted

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QFontDialogPrivate::familyHighlighted(int a0)
    self.uglySide.call(
        'ritual_ZN18QFontDialogPrivate17familyHighlightedEi', i,
    )

  @overload(int)
  def writingSystemHighlighted(self, index: int) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::writingSystemHighlighted(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#writingSystemHighlighted

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QFontDialogPrivate::writingSystemHighlighted(int a0)
    self.uglySide.call(
        'ritual_ZN18QFontDialogPrivate24writingSystemHighlightedEi', index,
    )

  @overload(int)
  def styleHighlighted(self, index: int) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::styleHighlighted(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#styleHighlighted

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QFontDialogPrivate::styleHighlighted(int a0)
    self.uglySide.call(
        'ritual_ZN18QFontDialogPrivate16styleHighlightedEi', index,
    )

  @overload(int)
  def sizeHighlighted(self, index: int) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::sizeHighlighted(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#sizeHighlighted

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QFontDialogPrivate::sizeHighlighted(int a0)
    self.uglySide.call(
        'ritual_ZN18QFontDialogPrivate15sizeHighlightedEi', index,
    )

  def updateSample(self) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::updateSample()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#updateSample
    """
    #  void QFontDialogPrivate::updateSample()
    self.uglySide.call('ritual_ZN18QFontDialogPrivate12updateSampleEv')

  @overload(QFont)
  def updateSampleFont(self, newFont: QFont) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::updateSampleFont(const QFont
    &newFont)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#updateSampleFont

    Parameters
    ----------

    newFont : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QFontDialogPrivate::updateSampleFont(const QFont &newFont)
    self.uglySide.call(
        'ritual_ZN18QFontDialogPrivate16updateSampleFontERK5QFont',
        self._valueOf(newFont),
    )

  def retranslateStrings(self) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::retranslateStrings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#retranslateStrings
    """
    #  void QFontDialogPrivate::retranslateStrings()
    self.uglySide.call('ritual_ZN18QFontDialogPrivate18retranslateStringsEv')

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def initHelper(self, h: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void QFontDialogPrivate::initHelper(QPlatformDialogHelper
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogprivate.html#initHelper

    Parameters
    ----------

    h : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFontDialogPrivate::initHelper(QPlatformDialogHelper *a0)
    ritual = (
        'ritual_ZN18QFontDialogPrivate10initHelperEP21QPlatformDialogHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QFontDialogPrivate10initHelperEP21QPlatformDialog'
          'Helper')
    self.uglySide.call(ritual, self._addressOf(h))

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def helperPrepareShow(self, a0: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void
    QFontDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogprivate.html#helperPrepareShow

    Parameters
    ----------

    a0 : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFontDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)
    ritual = (
        'ritual_ZN18QFontDialogPrivate17helperPrepareShowEP21QPlatformDialo'
        'gHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QFontDialogPrivate17helperPrepareShowEP21QPlatfor'
          'mDialogHelper')
    self.uglySide.call(ritual, self._addressOf(a0))

  @staticmethod
  def _q_runNativeAppModalPanel(*__, **_) -> Never:
    """
    Qt's 'void QFontDialogPrivate::_q_runNativeAppModalPanel()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QFontDialogPrivate._q_runNativeAppModalPanel' has no cute "
        "function yet. Qt's 'void "
        "QFontDialogPrivate::_q_runNativeAppModalPanel()': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")
