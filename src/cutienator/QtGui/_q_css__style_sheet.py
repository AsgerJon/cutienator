"""
QCss::StyleSheet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::StyleSheet to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QCss


class StyleSheet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::StyleSheet: a plain Python object standing in
  front of one C++ QCss::StyleSheet.

  C++ hands a QCss::StyleSheet around as a copy, so every C++
  QCss::StyleSheet behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCss::StyleSheet that has a ritual and that Python
  can call so far, 1 name in all: 'buildIndexes'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCss::StyleSheet that
  Python can read are attributes, 7 in all: 'styleRules', 'mediaRules',
  'pageRules', 'animationRules', 'importRules', 'origin', 'depth'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::StyleSheet::~StyleSheet()': the destructor: Python removes
    its C++ QCss::StyleSheet by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::StyleSheet is created at the first use, not by
    'QCss::StyleSheet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::StyleSheet back gives a copy the ritual made
    for Python, in a new cute QCss::StyleSheet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::StyleSheet'

  #  Qt's '~QCss::StyleSheet()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::StyleSheet behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss10StyleSheetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::StyleSheet, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  styleRules = Field()
  mediaRules = Field()
  pageRules = Field()
  animationRules = Field()
  importRules = Field()
  origin = Field()
  depth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @styleRules.GET
  def _getStyleRules(self) -> QList[QCss.StyleRule]:
    """
    Reads Qt's data member 'QList<QCss::StyleRule>
    QCss::StyleSheet::styleRules' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCss::StyleSheet. It keeps this object alive while it is held.
    """
    #  reads the data member QList<StyleRule> QCss::StyleSheet::styleRules
    address = self.uglySide.call('ritual_get_4QCss10StyleSheet10styleRules')
    return QList[QCss.StyleRule]._cuteInside(address, self)

  @mediaRules.GET
  def _getMediaRules(self) -> QList[QCss.MediaRule]:
    """
    Reads Qt's data member 'QList<QCss::MediaRule>
    QCss::StyleSheet::mediaRules' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCss::StyleSheet. It keeps this object alive while it is held.
    """
    #  reads the data member QList<MediaRule> QCss::StyleSheet::mediaRules
    address = self.uglySide.call('ritual_get_4QCss10StyleSheet10mediaRules')
    return QList[QCss.MediaRule]._cuteInside(address, self)

  @pageRules.GET
  def _getPageRules(self) -> QList[QCss.PageRule]:
    """
    Reads Qt's data member 'QList<QCss::PageRule>
    QCss::StyleSheet::pageRules' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCss::StyleSheet. It keeps this object alive while it is held.
    """
    #  reads the data member QList<PageRule> QCss::StyleSheet::pageRules
    address = self.uglySide.call('ritual_get_4QCss10StyleSheet9pageRules')
    return QList[QCss.PageRule]._cuteInside(address, self)

  @animationRules.GET
  def _getAnimationRules(self) -> QList[QCss.AnimationRule]:
    """
    Reads Qt's data member 'QList<QCss::AnimationRule>
    QCss::StyleSheet::animationRules' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCss::StyleSheet. It keeps this object alive while it is held.
    """
    #  reads the data member QList<AnimationRule>
    #      QCss::StyleSheet::animationRules
    address = self.uglySide.call(
        'ritual_get_4QCss10StyleSheet14animationRules',
    )
    return QList[QCss.AnimationRule]._cuteInside(address, self)

  @importRules.GET
  def _getImportRules(self) -> QList[QCss.ImportRule]:
    """
    Reads Qt's data member 'QList<QCss::ImportRule>
    QCss::StyleSheet::importRules' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCss::StyleSheet. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ImportRule> QCss::StyleSheet::importRules
    address = self.uglySide.call('ritual_get_4QCss10StyleSheet11importRules')
    return QList[QCss.ImportRule]._cuteInside(address, self)

  @origin.GET
  def _getOrigin(self) -> QCss.StyleSheetOrigin:
    """
    Reads Qt's data member 'QCss::StyleSheetOrigin QCss::StyleSheet::origin'.
    """
    #  reads the data member StyleSheetOrigin QCss::StyleSheet::origin
    return QCss.StyleSheetOrigin(self.uglySide.call(
        'ritual_get_4QCss10StyleSheet6origin',
    ))

  @depth.GET
  def _getDepth(self) -> int:
    """
    Reads Qt's data member 'int QCss::StyleSheet::depth'.
    """
    #  reads the data member int QCss::StyleSheet::depth
    return self.uglySide.call('ritual_get_4QCss10StyleSheet5depth')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @styleRules.SET
  def _setStyleRules(self, value: QList[QCss.StyleRule]) -> None:
    """
    Writes Qt's data member 'QList<QCss::StyleRule>
    QCss::StyleSheet::styleRules'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.StyleRule](value)
    if not isinstance(value, QList[QCss.StyleRule]):
      raise TypeException('styleRules', value, QList[QCss.StyleRule])
    #  writes the data member QList<StyleRule> QCss::StyleSheet::styleRules
    self.uglySide.call(
        'ritual_set_4QCss10StyleSheet10styleRules', self._valueOf(value),
    )

  @mediaRules.SET
  def _setMediaRules(self, value: QList[QCss.MediaRule]) -> None:
    """
    Writes Qt's data member 'QList<QCss::MediaRule>
    QCss::StyleSheet::mediaRules'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.MediaRule](value)
    if not isinstance(value, QList[QCss.MediaRule]):
      raise TypeException('mediaRules', value, QList[QCss.MediaRule])
    #  writes the data member QList<MediaRule> QCss::StyleSheet::mediaRules
    self.uglySide.call(
        'ritual_set_4QCss10StyleSheet10mediaRules', self._valueOf(value),
    )

  @pageRules.SET
  def _setPageRules(self, value: QList[QCss.PageRule]) -> None:
    """
    Writes Qt's data member 'QList<QCss::PageRule>
    QCss::StyleSheet::pageRules'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.PageRule](value)
    if not isinstance(value, QList[QCss.PageRule]):
      raise TypeException('pageRules', value, QList[QCss.PageRule])
    #  writes the data member QList<PageRule> QCss::StyleSheet::pageRules
    self.uglySide.call(
        'ritual_set_4QCss10StyleSheet9pageRules', self._valueOf(value),
    )

  @animationRules.SET
  def _setAnimationRules(self, value: QList[QCss.AnimationRule]) -> None:
    """
    Writes Qt's data member 'QList<QCss::AnimationRule>
    QCss::StyleSheet::animationRules'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.AnimationRule](value)
    if not isinstance(value, QList[QCss.AnimationRule]):
      raise TypeException('animationRules', value, QList[QCss.AnimationRule])
    #  writes the data member QList<AnimationRule>
    #      QCss::StyleSheet::animationRules
    self.uglySide.call(
        'ritual_set_4QCss10StyleSheet14animationRules', self._valueOf(value),
    )

  @importRules.SET
  def _setImportRules(self, value: QList[QCss.ImportRule]) -> None:
    """
    Writes Qt's data member 'QList<QCss::ImportRule>
    QCss::StyleSheet::importRules'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.ImportRule](value)
    if not isinstance(value, QList[QCss.ImportRule]):
      raise TypeException('importRules', value, QList[QCss.ImportRule])
    #  writes the data member QList<ImportRule> QCss::StyleSheet::importRules
    self.uglySide.call(
        'ritual_set_4QCss10StyleSheet11importRules', self._valueOf(value),
    )

  @origin.SET
  def _setOrigin(self, value: QCss.StyleSheetOrigin) -> None:
    """
    Writes Qt's data member 'QCss::StyleSheetOrigin
    QCss::StyleSheet::origin'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCss.StyleSheetOrigin):
      raise TypeException('origin', value, QCss.StyleSheetOrigin)
    #  writes the data member StyleSheetOrigin QCss::StyleSheet::origin
    self.uglySide.call('ritual_set_4QCss10StyleSheet6origin', value.value)

  @depth.SET
  def _setDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCss::StyleSheet::depth'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depth', value, int)
    #  writes the data member int QCss::StyleSheet::depth
    self.uglySide.call('ritual_set_4QCss10StyleSheet5depth', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StyleSheet:
    """
    Gives a new QCss::StyleSheet made by Qt's copy constructor: a C++
    QCss::StyleSheet of its own, which Python owns, holding what this one
    holds.
    """
    return StyleSheet(self)

  def __deepcopy__(self, memo: dict) -> StyleSheet:
    """As '__copy__': C++ copies a QCss::StyleSheet whole."""
    return StyleSheet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::StyleSheet::StyleSheet()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-stylesheet.html#StyleSheet
    """
    #  QCss::StyleSheet::StyleSheet()
    self._noteCreation(StyleSheet, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10StyleSheetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StyleSheet) -> None:
    """
    Notes what was given, for Qt's 'QCss::StyleSheet::StyleSheet(const
    QCss::StyleSheet &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-stylesheet.html#StyleSheet

    Parameters
    ----------

    other : StyleSheet
      Passed on as a value: Qt reads the C++ QCss::StyleSheet, which stays
      Python's own.
    """
    #  QCss::StyleSheet::StyleSheet(const QCss::StyleSheet &other)
    self._noteCreation(StyleSheet, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10StyleSheetC1ERKS0_', self._valueOf(other),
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

  @overload()
  @overload(Qt.CaseSensitivity)
  def buildIndexes(
      self,
      nameCaseSensitivity: Qt.CaseSensitivity = (
          Qt.CaseSensitivity.CaseSensitive),
  ) -> None:
    """
    Calls Qt's 'void QCss::StyleSheet::buildIndexes(Qt::CaseSensitivity
    nameCaseSensitivity)'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-stylesheet.html#buildIndexes

    Parameters
    ----------

    nameCaseSensitivity : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  void QCss::StyleSheet::buildIndexes(Qt::CaseSensitivity
    #      nameCaseSensitivity)
    self.uglySide.call(
        'ritual_ZN4QCss10StyleSheet12buildIndexesEN2Qt15CaseSensitivityE',
        nameCaseSensitivity.value,
    )


#  Qt's 'QList<QCss::StyleSheet>': the list of QCss::StyleSheet, which
#  'QList[StyleSheet]' gives. It is made here, so that there is one as soon
#  as there can be a QCss::StyleSheet.
QList.createSpecialization(
    StyleSheet, 'value',
    make='ritual_list_make_QCss__StyleSheet',
    add='ritual_list_add_QCss__StyleSheet',
    size='ritual_list_size_QCss__StyleSheet',
    at='ritual_list_at_QCss__StyleSheet',
    drop='ritual_list_drop_QCss__StyleSheet',
)
