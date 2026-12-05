"""
QQuickStyledText binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickstyledtext_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickStyledText to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QQuickStyledText(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStyledText: a plain Python object standing in
  front of one C++ QQuickStyledText.

  C++ hands a QQuickStyledText around as a copy, so every C++
  QQuickStyledText behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickStyledText yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickStyledText that Python
  can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickStyledText::QQuickStyledText(const QString &string,
    QTextLayout &layout, QList<QQuickStyledTextImgTag *> &imgTags, const QUrl
    &baseUrl, QQmlContext *context, bool preloadImages, bool
    *fontSizeModified)': takes a number, text or list to change, which a
    constructor cannot give back.
  - Qt's 'QQuickStyledText::~QQuickStyledText()': the destructor: Python
    removes its C++ QQuickStyledText by it, and has no other use for it.
  - Qt's 'writes the data member QQuickStyledTextPrivate *
    QQuickStyledText::d': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'QQuickStyledTextPrivate.

  What to expect
  --------------

  - The C++ QQuickStyledText is created at the first use, not by
    'QQuickStyledText(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStyledText back gives a copy the ritual made
    for Python, in a new cute QQuickStyledText.
  - Each name of Qt's QQuickStyledText that has no cute function yet,
    'parse', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyledText'

  #  Qt's '~QQuickStyledText()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickStyledText behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QQuickStyledTextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStyledText, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickStyledTextPrivate * QQuickStyledText::d'.
    """
    #  reads the data member QQuickStyledTextPrivate * QQuickStyledText::d
    return self.uglySide.call('ritual_get_16QQuickStyledText1d')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickStyledText:
    """
    Gives a new QQuickStyledText made by Qt's copy constructor: a C++
    QQuickStyledText of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickStyledText(self)

  def __deepcopy__(self, memo: dict) -> QQuickStyledText:
    """As '__copy__': C++ copies a QQuickStyledText whole."""
    return QQuickStyledText(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQuickStyledText) -> None:
    """
    Notes what was given, for Qt's 'QQuickStyledText::QQuickStyledText(const
    QQuickStyledText &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyledtext.html#QQuickStyledText

    Parameters
    ----------

    other : QQuickStyledText
      Passed on as a value: Qt reads the C++ QQuickStyledText, which stays
      Python's own.
    """
    #  QQuickStyledText::QQuickStyledText(const QQuickStyledText &other)
    self._noteCreation(QQuickStyledText, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickStyledTextC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'void QQuickStyledText::parse(const QString &string, QTextLayout
    &layout, QList<QQuickStyledTextImgTag *> &imgTags, const QUrl &baseUrl,
    QQmlContext *context, bool preloadImages, bool *fontSizeModified)': leans
    on 'QQuickStyledTextPrivate::doubleQuote', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyledText.parse' has no cute function yet. Qt's 'void "
        "QQuickStyledText::parse(const QString &string, QTextLayout "
        "&layout, QList<QQuickStyledTextImgTag *> &imgTags, const QUrl "
        "&baseUrl, QQmlContext *context, bool preloadImages, bool "
        "*fontSizeModified)': leans on "
        "'QQuickStyledTextPrivate::doubleQuote', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
