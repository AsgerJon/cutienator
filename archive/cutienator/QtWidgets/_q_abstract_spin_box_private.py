"""
QAbstractSpinBoxPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractspinbox_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractSpinBoxPrivate to be private: it declares the class in a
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
from ..QtCore import Qt, QMetaType
from ..QtGui import QValidator
from . import EmitPolicy, QAbstractSpinBox, QStyle, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QPoint, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractSpinBoxPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QAbstractSpinBoxPrivate: a plain Python object
  standing in front of one C++ QAbstractSpinBoxPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QAbstractSpinBoxPrivate
  is built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractSpinBoxPrivate that has a ritual and that
  Python can call so far, 24 names in all: 'q_func', 'init', 'reset',
  'stripped', 'specialValue', 'getZeroVariant', 'setRange', 'setValue',
  'bound', 'roundValue', 'updateEdit', 'emitSignals', 'interpret',
  'textFromValue', 'valueFromText', 'editorTextChanged',
  'editorCursorPositionChanged', 'newHoverControl', 'updateHoverControl',
  'clearCache', 'updateEditFieldGeometry', 'variantCompare', 'variantBound',
  'calculateAdaptiveDecimalStep'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QAbstractSpinBoxPrivate that Python can read are attributes, 38 in
  all: 'prefix', 'suffix', 'specialValueText', 'value', 'minimum', 'maximum',
  'singleStep', 'hoverRect', 'cachedText', 'cachedValue', 'cachedSizeHint',
  'cachedMinimumSizeHint', 'edit', 'validator', 'type',
  'spinClickTimerInterval', 'spinClickThresholdTimerInterval',
  'effectiveSpinRepeatRate', 'acceleration', 'wheelDeltaRemainder',
  'keyboardModifiers', 'stepModifier', 'correctionMode', 'stepType',
  'buttonSymbols', 'hoverControl', 'cachedState', 'buttonState',
  'pendingEmit', 'readOnly', 'wrapping', 'ignoreCursorPositionChanged',
  'frame', 'accelerate', 'keyboardTracking', 'cleared', 'ignoreUpdateEdit',
  'showGroupSeparator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractSpinBox *QAbstractSpinBoxPrivate::q_func() const':
    takes in Python what 'QAbstractSpinBox
    *QAbstractSpinBoxPrivate::q_func()' takes.
  - Qt's 'QAbstractSpinBoxPrivate::~QAbstractSpinBoxPrivate()': the
    destructor: Python never removes a C++ QAbstractSpinBoxPrivate.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QAbstractSpinBoxPrivate.

  What to expect
  --------------

  - The C++ QAbstractSpinBoxPrivate is created at the first use, not by
    'QAbstractSpinBoxPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractSpinBoxPrivate.
  - Each name of Qt's QAbstractSpinBoxPrivate that has no cute function yet,
    '__init__', 'updateState', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVariant, QVariant)
  def variantCompare(arg1: QVariant, arg2: QVariant) -> int:
    """
    Calls Qt's 'int QAbstractSpinBoxPrivate::variantCompare(const QVariant
    &arg1, const QVariant &arg2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#variantCompare

    Parameters
    ----------

    arg1 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    arg2 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  int QAbstractSpinBoxPrivate::variantCompare(const QVariant &arg1,
    #      const QVariant &arg2)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN23QAbstractSpinBoxPrivate14variantCompareERK8QVariantS2_',
        CuteMixin._valueOf(arg1), CuteMixin._valueOf(arg2),
    )

  @staticmethod
  @overload(QVariant, QVariant, QVariant)
  def variantBound(
      min: QVariant,
      value: QVariant,
      max: QVariant,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractSpinBoxPrivate::variantBound(const QVariant
    &min, const QVariant &value, const QVariant &max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#variantBound

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAbstractSpinBoxPrivate::variantBound(const QVariant &min,
    #      const QVariant &value, const QVariant &max)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN23QAbstractSpinBoxPrivate12variantBoundERK8QVariantS2_S2_',
        CuteMixin._valueOf(min), CuteMixin._valueOf(value),
        CuteMixin._valueOf(max),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractSpinBoxPrivate'

  #  A C++ QAbstractSpinBoxPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractSpinBoxPrivate'

  #  The functions Qt calls itself that QAbstractSpinBoxPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'getZeroVariant': (
          ('_ZNK23QAbstractSpinBoxPrivate14getZeroVariantEv',
           ('address', 'value', 'QtCore:QVariant'),
           ()),
      ),
      'setRange': (
          ('_ZN23QAbstractSpinBoxPrivate8setRangeERK8QVariantS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'bound': (
          ('_ZNK23QAbstractSpinBoxPrivate5boundERK8QVariantS2_i',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('address', 'value', 'QtCore:QVariant'),
               ('int', 'number', ''),
           )),
      ),
      'roundValue': (
          ('_ZNK23QAbstractSpinBoxPrivate10roundValueERK8QVariant',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'updateEdit': (
          ('_ZN23QAbstractSpinBoxPrivate10updateEditEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'emitSignals': (
          ('_ZN23QAbstractSpinBoxPrivate11emitSignalsE10EmitPolicyRK8QVaria'
           'nt',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtWidgets:EmitPolicy'),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'interpret': (
          ('_ZN23QAbstractSpinBoxPrivate9interpretE10EmitPolicy',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtWidgets:EmitPolicy'),
           )),
      ),
      'textFromValue': (
          ('_ZNK23QAbstractSpinBoxPrivate13textFromValueERK8QVariant',
           ('address', 'text', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'valueFromText': (
          ('_ZNK23QAbstractSpinBoxPrivate13valueFromTextERK7QString',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'text', ''),
           )),
      ),
      'editorCursorPositionChanged': (
          ('_ZN23QAbstractSpinBoxPrivate27editorCursorPositionChangedEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'newHoverControl': (
          ('_ZN23QAbstractSpinBoxPrivate15newHoverControlERK6QPoint',
           ('int', 'enum', 'QtWidgets:QStyle.SubControl'),
           (
               ('address', 'value', 'QtCore:QPoint'),
           )),
      ),
      'clearCache': (
          ('_ZNK23QAbstractSpinBoxPrivate10clearCacheEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateEditFieldGeometry': (
          ('_ZN23QAbstractSpinBoxPrivate23updateEditFieldGeometryEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'calculateAdaptiveDecimalStep': (
          ('_ZNK23QAbstractSpinBoxPrivate28calculateAdaptiveDecimalStepEi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractSpinBoxPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  prefix = Field()
  suffix = Field()
  specialValueText = Field()
  value = Field()
  minimum = Field()
  maximum = Field()
  singleStep = Field()
  hoverRect = Field()
  cachedText = Field()
  cachedValue = Field()
  cachedSizeHint = Field()
  cachedMinimumSizeHint = Field()
  edit = Field()
  validator = Field()
  type = Field()
  spinClickTimerInterval = Field()
  spinClickThresholdTimerInterval = Field()
  effectiveSpinRepeatRate = Field()
  acceleration = Field()
  wheelDeltaRemainder = Field()
  keyboardModifiers = Field()
  stepModifier = Field()
  correctionMode = Field()
  stepType = Field()
  buttonSymbols = Field()
  hoverControl = Field()
  cachedState = Field()
  buttonState = Field()
  pendingEmit = Field()
  readOnly = Field()
  wrapping = Field()
  ignoreCursorPositionChanged = Field()
  frame = Field()
  accelerate = Field()
  keyboardTracking = Field()
  cleared = Field()
  ignoreUpdateEdit = Field()
  showGroupSeparator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @prefix.GET
  def _getPrefix(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractSpinBoxPrivate::prefix'.
    """
    #  reads the data member QString QAbstractSpinBoxPrivate::prefix
    return self.uglySide.call('ritual_get_23QAbstractSpinBoxPrivate6prefix')

  @suffix.GET
  def _getSuffix(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractSpinBoxPrivate::suffix'.
    """
    #  reads the data member QString QAbstractSpinBoxPrivate::suffix
    return self.uglySide.call('ritual_get_23QAbstractSpinBoxPrivate6suffix')

  @specialValueText.GET
  def _getSpecialValueText(self) -> str:
    """
    Reads Qt's data member 'QString
    QAbstractSpinBoxPrivate::specialValueText'.
    """
    #  reads the data member QString
    #      QAbstractSpinBoxPrivate::specialValueText
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate16specialValueText',
    )

  @value.GET
  def _getValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QAbstractSpinBoxPrivate::value' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSpinBoxPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QAbstractSpinBoxPrivate::value
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate5value',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @minimum.GET
  def _getMinimum(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QAbstractSpinBoxPrivate::minimum' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSpinBoxPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QAbstractSpinBoxPrivate::minimum
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate7minimum',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @maximum.GET
  def _getMaximum(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QAbstractSpinBoxPrivate::maximum' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSpinBoxPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QAbstractSpinBoxPrivate::maximum
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate7maximum',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @singleStep.GET
  def _getSingleStep(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QAbstractSpinBoxPrivate::singleStep' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSpinBoxPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QAbstractSpinBoxPrivate::singleStep
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate10singleStep',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @hoverRect.GET
  def _getHoverRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QAbstractSpinBoxPrivate::hoverRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSpinBoxPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QAbstractSpinBoxPrivate::hoverRect
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate9hoverRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @cachedText.GET
  def _getCachedText(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractSpinBoxPrivate::cachedText'.
    """
    #  reads the data member QString QAbstractSpinBoxPrivate::cachedText
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate10cachedText',
    )

  @cachedValue.GET
  def _getCachedValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QAbstractSpinBoxPrivate::cachedValue' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSpinBoxPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QAbstractSpinBoxPrivate::cachedValue
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate11cachedValue',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @cachedSizeHint.GET
  def _getCachedSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QAbstractSpinBoxPrivate::cachedSizeHint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSpinBoxPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QAbstractSpinBoxPrivate::cachedSizeHint
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate14cachedSizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @cachedMinimumSizeHint.GET
  def _getCachedMinimumSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QAbstractSpinBoxPrivate::cachedMinimumSizeHint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractSpinBoxPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize
    #      QAbstractSpinBoxPrivate::cachedMinimumSizeHint
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate21cachedMinimumSizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @edit.GET
  def _getEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit * QAbstractSpinBoxPrivate::edit'.
    """
    #  reads the data member QLineEdit * QAbstractSpinBoxPrivate::edit
    address = self.uglySide.call('ritual_get_23QAbstractSpinBoxPrivate4edit')
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @validator.GET
  def _getValidator(self) -> Optional[QSpinBoxValidator]:
    """
    Reads Qt's data member 'QSpinBoxValidator *
    QAbstractSpinBoxPrivate::validator'.
    """
    #  reads the data member QSpinBoxValidator *
    #      QAbstractSpinBoxPrivate::validator
    address = self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate9validator',
    )
    from . import QSpinBoxValidator
    return QSpinBoxValidator._cuteAt(address)

  @type.GET
  def _getType(self) -> QMetaType.Type:
    """
    Reads Qt's data member 'QMetaType::Type QAbstractSpinBoxPrivate::type'.
    """
    #  reads the data member QMetaType::Type QAbstractSpinBoxPrivate::type
    return QMetaType.Type(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate4type',
    ))

  @spinClickTimerInterval.GET
  def _getSpinClickTimerInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractSpinBoxPrivate::spinClickTimerInterval'.
    """
    #  reads the data member int
    #      QAbstractSpinBoxPrivate::spinClickTimerInterval
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate22spinClickTimerInterval',
    )

  @spinClickThresholdTimerInterval.GET
  def _getSpinClickThresholdTimerInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractSpinBoxPrivate::spinClickThresholdTimerInterval'.
    """
    #  reads the data member int
    #      QAbstractSpinBoxPrivate::spinClickThresholdTimerInterval
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate31spinClickThresholdTimerInter'
        'val',
    )

  @effectiveSpinRepeatRate.GET
  def _getEffectiveSpinRepeatRate(self) -> float:
    """
    Reads Qt's data member 'qreal
    QAbstractSpinBoxPrivate::effectiveSpinRepeatRate'.
    """
    #  reads the data member qreal
    #      QAbstractSpinBoxPrivate::effectiveSpinRepeatRate
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate23effectiveSpinRepeatRate',
    )

  @acceleration.GET
  def _getAcceleration(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSpinBoxPrivate::acceleration'.
    """
    #  reads the data member int QAbstractSpinBoxPrivate::acceleration
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate12acceleration',
    )

  @wheelDeltaRemainder.GET
  def _getWheelDeltaRemainder(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractSpinBoxPrivate::wheelDeltaRemainder'.
    """
    #  reads the data member int QAbstractSpinBoxPrivate::wheelDeltaRemainder
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate19wheelDeltaRemainder',
    )

  @keyboardModifiers.GET
  def _getKeyboardModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QAbstractSpinBoxPrivate::keyboardModifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QAbstractSpinBoxPrivate::keyboardModifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate17keyboardModifiers',
    ))

  @stepModifier.GET
  def _getStepModifier(self) -> Qt.KeyboardModifier:
    """
    Reads Qt's data member 'Qt::KeyboardModifier
    QAbstractSpinBoxPrivate::stepModifier'.
    """
    #  reads the data member Qt::KeyboardModifier
    #      QAbstractSpinBoxPrivate::stepModifier
    return Qt.KeyboardModifier(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate12stepModifier',
    ))

  @correctionMode.GET
  def _getCorrectionMode(self) -> QAbstractSpinBox.CorrectionMode:
    """
    Reads Qt's data member 'QAbstractSpinBox::CorrectionMode
    QAbstractSpinBoxPrivate::correctionMode'.
    """
    #  reads the data member QAbstractSpinBox::CorrectionMode
    #      QAbstractSpinBoxPrivate::correctionMode
    return QAbstractSpinBox.CorrectionMode(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate14correctionMode',
    ))

  @stepType.GET
  def _getStepType(self) -> QAbstractSpinBox.StepType:
    """
    Reads Qt's data member 'QAbstractSpinBox::StepType
    QAbstractSpinBoxPrivate::stepType'.
    """
    #  reads the data member QAbstractSpinBox::StepType
    #      QAbstractSpinBoxPrivate::stepType
    return QAbstractSpinBox.StepType(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate8stepType',
    ))

  @buttonSymbols.GET
  def _getButtonSymbols(self) -> QAbstractSpinBox.ButtonSymbols:
    """
    Reads Qt's data member 'QAbstractSpinBox::ButtonSymbols
    QAbstractSpinBoxPrivate::buttonSymbols'.
    """
    #  reads the data member QAbstractSpinBox::ButtonSymbols
    #      QAbstractSpinBoxPrivate::buttonSymbols
    return QAbstractSpinBox.ButtonSymbols(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate13buttonSymbols',
    ))

  @hoverControl.GET
  def _getHoverControl(self) -> QStyle.SubControl:
    """
    Reads Qt's data member 'QStyle::SubControl
    QAbstractSpinBoxPrivate::hoverControl'.
    """
    #  reads the data member QStyle::SubControl
    #      QAbstractSpinBoxPrivate::hoverControl
    return QStyle.SubControl(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate12hoverControl',
    ))

  @cachedState.GET
  def _getCachedState(self) -> QValidator.State:
    """
    Reads Qt's data member 'QValidator::State
    QAbstractSpinBoxPrivate::cachedState'.
    """
    #  reads the data member QValidator::State
    #      QAbstractSpinBoxPrivate::cachedState
    return QValidator.State(self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate11cachedState',
    ))

  @buttonState.GET
  def _getButtonState(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::buttonState'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::buttonState
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate11buttonState',
    )

  @pendingEmit.GET
  def _getPendingEmit(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::pendingEmit'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::pendingEmit
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate11pendingEmit',
    )

  @readOnly.GET
  def _getReadOnly(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::readOnly'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::readOnly
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate8readOnly',
    )

  @wrapping.GET
  def _getWrapping(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::wrapping'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::wrapping
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate8wrapping',
    )

  @ignoreCursorPositionChanged.GET
  def _getIgnoreCursorPositionChanged(self) -> int:
    """
    Reads Qt's data member 'uint
    QAbstractSpinBoxPrivate::ignoreCursorPositionChanged'.
    """
    #  reads the data member uint
    #      QAbstractSpinBoxPrivate::ignoreCursorPositionChanged
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate27ignoreCursorPositionChanged',
    )

  @frame.GET
  def _getFrame(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::frame'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::frame
    return self.uglySide.call('ritual_get_23QAbstractSpinBoxPrivate5frame')

  @accelerate.GET
  def _getAccelerate(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::accelerate'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::accelerate
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate10accelerate',
    )

  @keyboardTracking.GET
  def _getKeyboardTracking(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::keyboardTracking'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::keyboardTracking
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate16keyboardTracking',
    )

  @cleared.GET
  def _getCleared(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::cleared'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::cleared
    return self.uglySide.call('ritual_get_23QAbstractSpinBoxPrivate7cleared')

  @ignoreUpdateEdit.GET
  def _getIgnoreUpdateEdit(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSpinBoxPrivate::ignoreUpdateEdit'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::ignoreUpdateEdit
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate16ignoreUpdateEdit',
    )

  @showGroupSeparator.GET
  def _getShowGroupSeparator(self) -> int:
    """
    Reads Qt's data member 'uint
    QAbstractSpinBoxPrivate::showGroupSeparator'.
    """
    #  reads the data member uint QAbstractSpinBoxPrivate::showGroupSeparator
    return self.uglySide.call(
        'ritual_get_23QAbstractSpinBoxPrivate18showGroupSeparator',
    )

  @overload(str)
  def stripped(self, text: str) -> Tuple[str, int]:
    """
    Calls Qt's 'QString QAbstractSpinBoxPrivate::stripped(const QString
    &text, int *pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#stripped

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[str, int]
      The text Qt gave back. Then what Qt left in 'pos'.
    """
    #  QString QAbstractSpinBoxPrivate::stripped(const QString &text, int
    #      *pos) const
    pos = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZNK23QAbstractSpinBoxPrivate8strippedERK7QStringPi',
        text, ctypes.addressof(pos),
    )
    return given, pos.value

  def specialValue(self) -> bool:
    """
    Calls Qt's 'bool QAbstractSpinBoxPrivate::specialValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#specialValue
    """
    #  bool QAbstractSpinBoxPrivate::specialValue() const
    return self.uglySide.call(
        'ritual_ZNK23QAbstractSpinBoxPrivate12specialValueEv',
    )

  def getZeroVariant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractSpinBoxPrivate::getZeroVariant() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#getZeroVariant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAbstractSpinBoxPrivate::getZeroVariant() const
    ritual = 'ritual_ZNK23QAbstractSpinBoxPrivate14getZeroVariantEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QAbstractSpinBoxPrivate14getZeroVariantEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  @overload(QVariant, QVariant)
  @overload(QVariant, QVariant, int)
  def bound(
      self,
      val: QVariant,
      old: Optional[QVariant] = None,
      steps: int = 0,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractSpinBoxPrivate::bound(const QVariant &val,
    const QVariant &old, int steps) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractspinboxprivate.html#bound

    Parameters
    ----------

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    old : Optional[QVariant]
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own. May be left out, as in Qt: a new 'QVariant()' is then passed on.

    steps : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAbstractSpinBoxPrivate::bound(const QVariant &val, const
    #      QVariant &old, int steps) const
    if old is None:
      from ..QtCore import QVariant
      old = QVariant()
    ritual = 'ritual_ZNK23QAbstractSpinBoxPrivate5boundERK8QVariantS2_i'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QAbstractSpinBoxPrivate5boundERK8QVariantS2_i')
    address = self.uglySide.call(
        ritual, self._valueOf(val), self._valueOf(old), steps,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  def roundValue(self, val: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractSpinBoxPrivate::roundValue(const QVariant
    &val) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#roundValue

    Parameters
    ----------

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAbstractSpinBoxPrivate::roundValue(const QVariant &val)
    #      const
    ritual = 'ritual_ZNK23QAbstractSpinBoxPrivate10roundValueERK8QVariant'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QAbstractSpinBoxPrivate10roundValueERK8QVariant')
    address = self.uglySide.call(ritual, self._valueOf(val))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  def textFromValue(self, n: QVariant) -> str:
    """
    Calls Qt's 'QString QAbstractSpinBoxPrivate::textFromValue(const QVariant
    &n) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#textFromValue

    Parameters
    ----------

    n : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractSpinBoxPrivate::textFromValue(const QVariant &n)
    #      const
    ritual = 'ritual_ZNK23QAbstractSpinBoxPrivate13textFromValueERK8QVariant'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QAbstractSpinBoxPrivate13textFromValueERK8QVaria'
          'nt')
    return self.uglySide.call(ritual, self._valueOf(n))

  @overload(str)
  def valueFromText(self, input: str) -> QVariant:
    """
    Calls Qt's 'QVariant QAbstractSpinBoxPrivate::valueFromText(const QString
    &input) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#valueFromText

    Parameters
    ----------

    input : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAbstractSpinBoxPrivate::valueFromText(const QString &input)
    #      const
    ritual = 'ritual_ZNK23QAbstractSpinBoxPrivate13valueFromTextERK7QString'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QAbstractSpinBoxPrivate13valueFromTextERK7QStrin'
          'g')
    address = self.uglySide.call(ritual, input)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def calculateAdaptiveDecimalStep(self, steps: int) -> QVariant:
    """
    Calls Qt's 'QVariant
    QAbstractSpinBoxPrivate::calculateAdaptiveDecimalStep(int steps) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html

    Parameters
    ----------

    steps : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAbstractSpinBoxPrivate::calculateAdaptiveDecimalStep(int
    #      steps) const
    ritual = (
        'ritual_ZNK23QAbstractSpinBoxPrivate28calculateAdaptiveDecimalStepE'
        'i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QAbstractSpinBoxPrivate28calculateAdaptiveDecima'
          'lStepEi')
    address = self.uglySide.call(ritual, steps)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @prefix.SET
  def _setPrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractSpinBoxPrivate::prefix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('prefix', value, str)
    #  writes the data member QString QAbstractSpinBoxPrivate::prefix
    self.uglySide.call('ritual_set_23QAbstractSpinBoxPrivate6prefix', value)

  @suffix.SET
  def _setSuffix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractSpinBoxPrivate::suffix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('suffix', value, str)
    #  writes the data member QString QAbstractSpinBoxPrivate::suffix
    self.uglySide.call('ritual_set_23QAbstractSpinBoxPrivate6suffix', value)

  @specialValueText.SET
  def _setSpecialValueText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstractSpinBoxPrivate::specialValueText'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('specialValueText', value, str)
    #  writes the data member QString
    #      QAbstractSpinBoxPrivate::specialValueText
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate16specialValueText', value,
    )

  @value.SET
  def _setValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QAbstractSpinBoxPrivate::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('value', value, QVariant)
    #  writes the data member QVariant QAbstractSpinBoxPrivate::value
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate5value', self._valueOf(value),
    )

  @minimum.SET
  def _setMinimum(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QAbstractSpinBoxPrivate::minimum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('minimum', value, QVariant)
    #  writes the data member QVariant QAbstractSpinBoxPrivate::minimum
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate7minimum', self._valueOf(value),
    )

  @maximum.SET
  def _setMaximum(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QAbstractSpinBoxPrivate::maximum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('maximum', value, QVariant)
    #  writes the data member QVariant QAbstractSpinBoxPrivate::maximum
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate7maximum', self._valueOf(value),
    )

  @singleStep.SET
  def _setSingleStep(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QAbstractSpinBoxPrivate::singleStep'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('singleStep', value, QVariant)
    #  writes the data member QVariant QAbstractSpinBoxPrivate::singleStep
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate10singleStep',
        self._valueOf(value),
    )

  @hoverRect.SET
  def _setHoverRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QAbstractSpinBoxPrivate::hoverRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('hoverRect', value, QRect)
    #  writes the data member QRect QAbstractSpinBoxPrivate::hoverRect
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate9hoverRect',
        self._valueOf(value),
    )

  @cachedText.SET
  def _setCachedText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractSpinBoxPrivate::cachedText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('cachedText', value, str)
    #  writes the data member QString QAbstractSpinBoxPrivate::cachedText
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate10cachedText', value,
    )

  @cachedValue.SET
  def _setCachedValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QAbstractSpinBoxPrivate::cachedValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('cachedValue', value, QVariant)
    #  writes the data member QVariant QAbstractSpinBoxPrivate::cachedValue
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate11cachedValue',
        self._valueOf(value),
    )

  @cachedSizeHint.SET
  def _setCachedSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QAbstractSpinBoxPrivate::cachedSizeHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('cachedSizeHint', value, QSize)
    #  writes the data member QSize QAbstractSpinBoxPrivate::cachedSizeHint
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate14cachedSizeHint',
        self._valueOf(value),
    )

  @cachedMinimumSizeHint.SET
  def _setCachedMinimumSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QAbstractSpinBoxPrivate::cachedMinimumSizeHint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('cachedMinimumSizeHint', value, QSize)
    #  writes the data member QSize
    #      QAbstractSpinBoxPrivate::cachedMinimumSizeHint
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate21cachedMinimumSizeHint',
        self._valueOf(value),
    )

  @edit.SET
  def _setEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit * QAbstractSpinBoxPrivate::edit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('edit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit * QAbstractSpinBoxPrivate::edit
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate4edit', self._addressOf(value),
    )

  @validator.SET
  def _setValidator(self, value: QSpinBoxValidator) -> None:
    """
    Writes Qt's data member 'QSpinBoxValidator *
    QAbstractSpinBoxPrivate::validator'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSpinBoxValidator
    if not isinstance(value, (QSpinBoxValidator, NoneType)):
      raise TypeException('validator', value, QSpinBoxValidator, NoneType)
    #  writes the data member QSpinBoxValidator *
    #      QAbstractSpinBoxPrivate::validator
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate9validator',
        self._addressOf(value),
    )

  @type.SET
  def _setType(self, value: QMetaType.Type) -> None:
    """
    Writes Qt's data member 'QMetaType::Type QAbstractSpinBoxPrivate::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaType.Type):
      raise TypeException('type', value, QMetaType.Type)
    #  writes the data member QMetaType::Type QAbstractSpinBoxPrivate::type
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate4type', value.value,
    )

  @spinClickTimerInterval.SET
  def _setSpinClickTimerInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractSpinBoxPrivate::spinClickTimerInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('spinClickTimerInterval', value, int)
    #  writes the data member int
    #      QAbstractSpinBoxPrivate::spinClickTimerInterval
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate22spinClickTimerInterval',
        value,
    )

  @spinClickThresholdTimerInterval.SET
  def _setSpinClickThresholdTimerInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractSpinBoxPrivate::spinClickThresholdTimerInterval'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('spinClickThresholdTimerInterval', value, int)
    #  writes the data member int
    #      QAbstractSpinBoxPrivate::spinClickThresholdTimerInterval
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate31spinClickThresholdTimerInter'
        'val',
        value,
    )

  @effectiveSpinRepeatRate.SET
  def _setEffectiveSpinRepeatRate(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QAbstractSpinBoxPrivate::effectiveSpinRepeatRate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('effectiveSpinRepeatRate', value, int, float)
    #  writes the data member qreal
    #      QAbstractSpinBoxPrivate::effectiveSpinRepeatRate
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate23effectiveSpinRepeatRate',
        value,
    )

  @acceleration.SET
  def _setAcceleration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSpinBoxPrivate::acceleration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acceleration', value, int)
    #  writes the data member int QAbstractSpinBoxPrivate::acceleration
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate12acceleration', value,
    )

  @wheelDeltaRemainder.SET
  def _setWheelDeltaRemainder(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractSpinBoxPrivate::wheelDeltaRemainder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wheelDeltaRemainder', value, int)
    #  writes the data member int
    #      QAbstractSpinBoxPrivate::wheelDeltaRemainder
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate19wheelDeltaRemainder', value,
    )

  @keyboardModifiers.SET
  def _setKeyboardModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QAbstractSpinBoxPrivate::keyboardModifiers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('keyboardModifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QAbstractSpinBoxPrivate::keyboardModifiers
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate17keyboardModifiers',
        value.value,
    )

  @stepModifier.SET
  def _setStepModifier(self, value: Qt.KeyboardModifier) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifier
    QAbstractSpinBoxPrivate::stepModifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifier):
      raise TypeException('stepModifier', value, Qt.KeyboardModifier)
    #  writes the data member Qt::KeyboardModifier
    #      QAbstractSpinBoxPrivate::stepModifier
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate12stepModifier', value.value,
    )

  @correctionMode.SET
  def _setCorrectionMode(
      self,
      value: QAbstractSpinBox.CorrectionMode,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractSpinBox::CorrectionMode
    QAbstractSpinBoxPrivate::correctionMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSpinBox.CorrectionMode):
      raise TypeException(
          'correctionMode', value, QAbstractSpinBox.CorrectionMode)
    #  writes the data member QAbstractSpinBox::CorrectionMode
    #      QAbstractSpinBoxPrivate::correctionMode
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate14correctionMode', value.value,
    )

  @stepType.SET
  def _setStepType(self, value: QAbstractSpinBox.StepType) -> None:
    """
    Writes Qt's data member 'QAbstractSpinBox::StepType
    QAbstractSpinBoxPrivate::stepType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSpinBox.StepType):
      raise TypeException('stepType', value, QAbstractSpinBox.StepType)
    #  writes the data member QAbstractSpinBox::StepType
    #      QAbstractSpinBoxPrivate::stepType
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate8stepType', value.value,
    )

  @buttonSymbols.SET
  def _setButtonSymbols(self, value: QAbstractSpinBox.ButtonSymbols) -> None:
    """
    Writes Qt's data member 'QAbstractSpinBox::ButtonSymbols
    QAbstractSpinBoxPrivate::buttonSymbols'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSpinBox.ButtonSymbols):
      raise TypeException(
          'buttonSymbols', value, QAbstractSpinBox.ButtonSymbols)
    #  writes the data member QAbstractSpinBox::ButtonSymbols
    #      QAbstractSpinBoxPrivate::buttonSymbols
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate13buttonSymbols', value.value,
    )

  @hoverControl.SET
  def _setHoverControl(self, value: QStyle.SubControl) -> None:
    """
    Writes Qt's data member 'QStyle::SubControl
    QAbstractSpinBoxPrivate::hoverControl'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.SubControl):
      raise TypeException('hoverControl', value, QStyle.SubControl)
    #  writes the data member QStyle::SubControl
    #      QAbstractSpinBoxPrivate::hoverControl
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate12hoverControl', value.value,
    )

  @cachedState.SET
  def _setCachedState(self, value: QValidator.State) -> None:
    """
    Writes Qt's data member 'QValidator::State
    QAbstractSpinBoxPrivate::cachedState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QValidator.State):
      raise TypeException('cachedState', value, QValidator.State)
    #  writes the data member QValidator::State
    #      QAbstractSpinBoxPrivate::cachedState
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate11cachedState', value.value,
    )

  @buttonState.SET
  def _setButtonState(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::buttonState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('buttonState', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::buttonState
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate11buttonState', value,
    )

  @pendingEmit.SET
  def _setPendingEmit(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::pendingEmit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pendingEmit', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::pendingEmit
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate11pendingEmit', value,
    )

  @readOnly.SET
  def _setReadOnly(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::readOnly'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readOnly', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::readOnly
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate8readOnly', value,
    )

  @wrapping.SET
  def _setWrapping(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::wrapping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wrapping', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::wrapping
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate8wrapping', value,
    )

  @ignoreCursorPositionChanged.SET
  def _setIgnoreCursorPositionChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QAbstractSpinBoxPrivate::ignoreCursorPositionChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ignoreCursorPositionChanged', value, int)
    #  writes the data member uint
    #      QAbstractSpinBoxPrivate::ignoreCursorPositionChanged
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate27ignoreCursorPositionChanged',
        value,
    )

  @frame.SET
  def _setFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::frame'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frame', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::frame
    self.uglySide.call('ritual_set_23QAbstractSpinBoxPrivate5frame', value)

  @accelerate.SET
  def _setAccelerate(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::accelerate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('accelerate', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::accelerate
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate10accelerate', value,
    )

  @keyboardTracking.SET
  def _setKeyboardTracking(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::keyboardTracking'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keyboardTracking', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::keyboardTracking
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate16keyboardTracking', value,
    )

  @cleared.SET
  def _setCleared(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::cleared'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cleared', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::cleared
    self.uglySide.call('ritual_set_23QAbstractSpinBoxPrivate7cleared', value)

  @ignoreUpdateEdit.SET
  def _setIgnoreUpdateEdit(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSpinBoxPrivate::ignoreUpdateEdit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ignoreUpdateEdit', value, int)
    #  writes the data member uint QAbstractSpinBoxPrivate::ignoreUpdateEdit
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate16ignoreUpdateEdit', value,
    )

  @showGroupSeparator.SET
  def _setShowGroupSeparator(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QAbstractSpinBoxPrivate::showGroupSeparator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('showGroupSeparator', value, int)
    #  writes the data member uint
    #      QAbstractSpinBoxPrivate::showGroupSeparator
    self.uglySide.call(
        'ritual_set_23QAbstractSpinBoxPrivate18showGroupSeparator', value,
    )

  @overload(QVariant, QVariant)
  def setRange(self, min: QVariant, max: QVariant) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::setRange(const QVariant &min,
    const QVariant &max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#setRange

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QAbstractSpinBoxPrivate::setRange(const QVariant &min, const
    #      QVariant &max)
    ritual = 'ritual_ZN23QAbstractSpinBoxPrivate8setRangeERK8QVariantS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QAbstractSpinBoxPrivate8setRangeERK8QVariantS2_')
    self.uglySide.call(ritual, self._valueOf(min), self._valueOf(max))

  @overload(QVariant, EmitPolicy)
  @overload(QVariant, EmitPolicy, bool)
  def setValue(
      self,
      val: QVariant,
      ep: EmitPolicy,
      updateEdit: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::setValue(const QVariant &val,
    EmitPolicy ep, bool updateEdit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#setValue

    Parameters
    ----------

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    ep : EmitPolicy
      Passed on as its number.

    updateEdit : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QAbstractSpinBoxPrivate::setValue(const QVariant &val, EmitPolicy
    #      ep, bool updateEdit)
    self.uglySide.call(
        'ritual_ZN23QAbstractSpinBoxPrivate8setValueERK8QVariant10EmitPolic'
        'yb',
        self._valueOf(val), ep.value, updateEdit,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAbstractSpinBoxPrivate::QAbstractSpinBoxPrivate()': leans on
    'QAbstractSpinBoxPrivate::interpret(EmitPolicy)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractSpinBoxPrivate.__init__' has no cute function yet. Qt's "
        "'QAbstractSpinBoxPrivate::QAbstractSpinBoxPrivate()': leans on "
        "'QAbstractSpinBoxPrivate::interpret(EmitPolicy)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  def q_func(self) -> Optional[QAbstractSpinBox]:
    """
    Calls Qt's 'QAbstractSpinBox *QAbstractSpinBoxPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#q_func

    Returns
    -------

    Optional[QAbstractSpinBox]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSpinBox *QAbstractSpinBoxPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QAbstractSpinBoxPrivate6q_funcEv',
    )
    return QAbstractSpinBox._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractspinboxprivate.html#init
    """
    #  void QAbstractSpinBoxPrivate::init()
    self.uglySide.call('ritual_ZN23QAbstractSpinBoxPrivate4initEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractspinboxprivate.html#reset
    """
    #  void QAbstractSpinBoxPrivate::reset()
    self.uglySide.call('ritual_ZN23QAbstractSpinBoxPrivate5resetEv')

  def updateEdit(self) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::updateEdit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#updateEdit
    """
    #  void QAbstractSpinBoxPrivate::updateEdit()
    ritual = 'ritual_ZN23QAbstractSpinBoxPrivate10updateEditEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QAbstractSpinBoxPrivate10updateEditEv'
    self.uglySide.call(ritual)

  @overload(EmitPolicy, QVariant)
  def emitSignals(self, ep: EmitPolicy, old: QVariant) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::emitSignals(EmitPolicy ep,
    const QVariant &old)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#emitSignals

    Parameters
    ----------

    ep : EmitPolicy
      Passed on as its number.

    old : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QAbstractSpinBoxPrivate::emitSignals(EmitPolicy ep, const
    #      QVariant &old)
    ritual = (
        'ritual_ZN23QAbstractSpinBoxPrivate11emitSignalsE10EmitPolicyRK8QVa'
        'riant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QAbstractSpinBoxPrivate11emitSignalsE10EmitPolicy'
          'RK8QVariant')
    self.uglySide.call(ritual, ep.value, self._valueOf(old))

  @overload(EmitPolicy)
  def interpret(self, ep: EmitPolicy) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::interpret(EmitPolicy ep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#interpret

    Parameters
    ----------

    ep : EmitPolicy
      Passed on as its number.
    """
    #  void QAbstractSpinBoxPrivate::interpret(EmitPolicy ep)
    self.uglySide.call(
        'ritual_ZN23QAbstractSpinBoxPrivate9interpretE10EmitPolicy',
        ep.value,
    )

  @overload(str)
  def editorTextChanged(self, t: str) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::editorTextChanged(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#editorTextChanged

    Parameters
    ----------

    t : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractSpinBoxPrivate::editorTextChanged(const QString &a0)
    self.uglySide.call(
        'ritual_ZN23QAbstractSpinBoxPrivate17editorTextChangedERK7QString',
        t,
    )

  @overload(int, int)
  def editorCursorPositionChanged(self, oldpos: int, newpos: int) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::editorCursorPositionChanged(int
    oldpos, int newpos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html

    Parameters
    ----------

    oldpos : int
      Passed on as it is.

    newpos : int
      Passed on as it is.
    """
    #  void QAbstractSpinBoxPrivate::editorCursorPositionChanged(int oldpos,
    #      int newpos)
    ritual = (
        'ritual_ZN23QAbstractSpinBoxPrivate27editorCursorPositionChangedEii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QAbstractSpinBoxPrivate27editorCursorPositionChan'
          'gedEii')
    self.uglySide.call(ritual, oldpos, newpos)

  @overload(QPoint)
  def newHoverControl(self, pos: QPoint) -> QStyle.SubControl:
    """
    Calls Qt's 'QStyle::SubControl
    QAbstractSpinBoxPrivate::newHoverControl(const QPoint &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#newHoverControl

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QStyle.SubControl
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QStyle.SubControl(number)' gives.
    """
    #  QStyle::SubControl QAbstractSpinBoxPrivate::newHoverControl(const
    #      QPoint &pos)
    ritual = 'ritual_ZN23QAbstractSpinBoxPrivate15newHoverControlERK6QPoint'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QAbstractSpinBoxPrivate15newHoverControlERK6QPoin'
          't')
    return QStyle.SubControl(self.uglySide.call(ritual, self._valueOf(pos)))

  @overload(QPoint)
  def updateHoverControl(self, pos: QPoint) -> bool:
    """
    Calls Qt's 'bool QAbstractSpinBoxPrivate::updateHoverControl(const QPoint
    &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#updateHoverControl

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QAbstractSpinBoxPrivate::updateHoverControl(const QPoint &pos)
    return self.uglySide.call(
        'ritual_ZN23QAbstractSpinBoxPrivate18updateHoverControlERK6QPoint',
        self._valueOf(pos),
    )

  def clearCache(self) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::clearCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html#clearCache
    """
    #  void QAbstractSpinBoxPrivate::clearCache() const
    ritual = 'ritual_ZNK23QAbstractSpinBoxPrivate10clearCacheEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QAbstractSpinBoxPrivate10clearCacheEv'
    self.uglySide.call(ritual)

  def updateEditFieldGeometry(self) -> None:
    """
    Calls Qt's 'void QAbstractSpinBoxPrivate::updateEditFieldGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractspinboxprivate.html
    """
    #  void QAbstractSpinBoxPrivate::updateEditFieldGeometry()
    ritual = 'ritual_ZN23QAbstractSpinBoxPrivate23updateEditFieldGeometryEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QAbstractSpinBoxPrivate23updateEditFieldGeometryE'
          'v')
    self.uglySide.call(ritual)

  @staticmethod
  def updateState(*__, **_) -> Never:
    """
    Qt's 'void QAbstractSpinBoxPrivate::updateState(bool up, bool
    fromKeyboard)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: no matching literal operator
    for call to 'operator""ms' with argument of type 'unsigned long long' or
    'const char *', and no matching literal operator template.
    """
    raise NotImplementedError(
        "'QAbstractSpinBoxPrivate.updateState' has no cute function yet. "
        "Qt's 'void QAbstractSpinBoxPrivate::updateState(bool up, bool "
        "fromKeyboard)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: no matching "
        "literal operator for call to 'operator\"\"ms' with argument of "
        "type 'unsigned long long' or 'const char *', and no matching "
        "literal operator template.")
