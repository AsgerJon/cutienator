"""
QQuickMnemonicLabel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qquickmnemoniclabel_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickMnemonicLabel to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtQuick import QQuickItem, QQuickText

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMnemonicLabel(QQuickText):
  """
  The cute side of Qt's QQuickMnemonicLabel: a plain Python object standing
  in front of one C++ QQuickMnemonicLabel.

  It is built on the cute 'QQuickText', as Qt's QQuickMnemonicLabel is built
  on Qt's QQuickText, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickMnemonicLabel that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr', 'text',
  'setText', 'isMnemonicVisible', 'setMnemonicVisible', 'updateMnemonic'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickMnemonicLabel that Python can read are attributes, 2 in all:
  'm_mnemonicVisible', 'm_fullText'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickMnemonicLabel::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickMnemonicLabel::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickMnemonicLabel is created at the first use, not by
    'QQuickMnemonicLabel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMnemonicLabel.
  - Qt tells when it has removed the C++ QQuickMnemonicLabel. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQuickMnemonicLabel::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmnemoniclabel.html#tr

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
    #  QString QQuickMnemonicLabel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickControls2Impl', 'ritual_ZN19QQuickMnemonicLabel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMnemonicLabel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMnemonicLabel, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_mnemonicVisible = Field()
  m_fullText = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mnemonicVisible.GET
  def _getM_mnemonicVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMnemonicLabel::m_mnemonicVisible'.
    """
    #  reads the data member bool QQuickMnemonicLabel::m_mnemonicVisible
    return self.uglySide.call(
        'ritual_get_19QQuickMnemonicLabel17m_mnemonicVisible',
    )

  @m_fullText.GET
  def _getM_fullText(self) -> str:
    """
    Reads Qt's data member 'QString QQuickMnemonicLabel::m_fullText'.
    """
    #  reads the data member QString QQuickMnemonicLabel::m_fullText
    return self.uglySide.call('ritual_get_19QQuickMnemonicLabel10m_fullText')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickMnemonicLabel::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmnemoniclabel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickMnemonicLabel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickMnemonicLabel10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString QQuickMnemonicLabel::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmnemoniclabel.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickMnemonicLabel::text() const
    return self.uglySide.call('ritual_ZNK19QQuickMnemonicLabel4textEv')

  def isMnemonicVisible(self) -> bool:
    """
    Calls Qt's 'bool QQuickMnemonicLabel::isMnemonicVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmnemoniclabel.html#isMnemonicVisible
    """
    #  bool QQuickMnemonicLabel::isMnemonicVisible() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickMnemonicLabel17isMnemonicVisibleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mnemonicVisible.SET
  def _setM_mnemonicVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMnemonicLabel::m_mnemonicVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mnemonicVisible', value, bool)
    #  writes the data member bool QQuickMnemonicLabel::m_mnemonicVisible
    self.uglySide.call(
        'ritual_set_19QQuickMnemonicLabel17m_mnemonicVisible', value,
    )

  @m_fullText.SET
  def _setM_fullText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickMnemonicLabel::m_fullText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fullText', value, str)
    #  writes the data member QString QQuickMnemonicLabel::m_fullText
    self.uglySide.call('ritual_set_19QQuickMnemonicLabel10m_fullText', value)

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QQuickMnemonicLabel::setText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmnemoniclabel.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickMnemonicLabel::setText(const QString &text)
    self.uglySide.call(
        'ritual_ZN19QQuickMnemonicLabel7setTextERK7QString', text,
    )

  @overload(bool)
  def setMnemonicVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickMnemonicLabel::setMnemonicVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmnemoniclabel.html#setMnemonicVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickMnemonicLabel::setMnemonicVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN19QQuickMnemonicLabel18setMnemonicVisibleEb', visible,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickMnemonicLabel::QQuickMnemonicLabel(QQuickItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmnemoniclabel.html#QQuickMnemonicLabel

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickMnemonicLabel::QQuickMnemonicLabel(QQuickItem *parent)
    self._noteCreation(QQuickMnemonicLabel, lambda: Rituals.callFrom(
        'QtQuickControls2Impl',
        'ritual_ZN19QQuickMnemonicLabelC1EP10QQuickItem',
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

  def updateMnemonic(self) -> None:
    """
    Calls Qt's 'void QQuickMnemonicLabel::updateMnemonic()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmnemoniclabel.html#updateMnemonic
    """
    #  void QQuickMnemonicLabel::updateMnemonic()
    self.uglySide.call('ritual_ZN19QQuickMnemonicLabel14updateMnemonicEv')
