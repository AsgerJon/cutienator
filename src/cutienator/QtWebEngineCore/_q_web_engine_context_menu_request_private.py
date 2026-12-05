"""
QWebEngineContextMenuRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginecontextmenurequest_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineContextMenuRequestPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList
from . import QtWebEngineCore


class QWebEngineContextMenuRequestPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineContextMenuRequestPrivate: a plain Python
  object standing in front of one C++ QWebEngineContextMenuRequestPrivate.

  C++ hands a QWebEngineContextMenuRequestPrivate around as a copy, so every
  C++ QWebEngineContextMenuRequestPrivate behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QWebEngineContextMenuRequestPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineContextMenuRequestPrivate that Python can read are attributes, 21
  in all: 'm_accepted', 'm_hasImageContent', 'm_isEditable',
  'm_isSpellCheckerEnabled', 'm_mediaType', 'm_mediaFlags', 'm_editFlags',
  'm_position', 'm_filteredLinkUrl', 'm_unfilteredLinkUrl', 'm_mediaUrl',
  'm_altText', 'm_linkText', 'm_titleText', 'm_selectedText',
  'm_suggestedFileName', 'm_misspelledWord', 'm_spellCheckerSuggestions',
  'm_pageUrl', 'm_frameUrl', 'm_referrerPolicy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineContextMenuRequestPrivate::
    ~QWebEngineContextMenuRequestPrivate()': the destructor: Python removes
    its C++ QWebEngineContextMenuRequestPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QWebEngineContextMenuRequestPrivate is created at the first use,
    not by 'QWebEngineContextMenuRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineContextMenuRequestPrivate back gives a copy
    the ritual made for Python, in a new cute
    QWebEngineContextMenuRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineContextMenuRequestPrivate'

  #  Qt's '~QWebEngineContextMenuRequestPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QWebEngineContextMenuRequestPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QWebEngineContextMenuRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineContextMenuRequestPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_accepted = Field()
  m_hasImageContent = Field()
  m_isEditable = Field()
  m_isSpellCheckerEnabled = Field()
  m_mediaType = Field()
  m_mediaFlags = Field()
  m_editFlags = Field()
  m_position = Field()
  m_filteredLinkUrl = Field()
  m_unfilteredLinkUrl = Field()
  m_mediaUrl = Field()
  m_altText = Field()
  m_linkText = Field()
  m_titleText = Field()
  m_selectedText = Field()
  m_suggestedFileName = Field()
  m_misspelledWord = Field()
  m_spellCheckerSuggestions = Field()
  m_pageUrl = Field()
  m_frameUrl = Field()
  m_referrerPolicy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_accepted.GET
  def _getM_accepted(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_accepted'.
    """
    #  reads the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_accepted
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate10m_accepted',
    )

  @m_hasImageContent.GET
  def _getM_hasImageContent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_hasImageContent'.
    """
    #  reads the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_hasImageContent
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate17m_hasImageConten'
        't',
    )

  @m_isEditable.GET
  def _getM_isEditable(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_isEditable'.
    """
    #  reads the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_isEditable
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate12m_isEditable',
    )

  @m_isSpellCheckerEnabled.GET
  def _getM_isSpellCheckerEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_isSpellCheckerEnabled'.
    """
    #  reads the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_isSpellCheckerEnabled
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate23m_isSpellChecker'
        'Enabled',
    )

  @m_mediaType.GET
  def _getM_mediaType(self) -> int:
    """
    Reads Qt's data member 'uint
    QWebEngineContextMenuRequestPrivate::m_mediaType'.
    """
    #  reads the data member uint
    #      QWebEngineContextMenuRequestPrivate::m_mediaType
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate11m_mediaType',
    )

  @m_mediaFlags.GET
  def _getM_mediaFlags(self) -> int:
    """
    Reads Qt's data member 'uint
    QWebEngineContextMenuRequestPrivate::m_mediaFlags'.
    """
    #  reads the data member uint
    #      QWebEngineContextMenuRequestPrivate::m_mediaFlags
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate12m_mediaFlags',
    )

  @m_editFlags.GET
  def _getM_editFlags(self) -> int:
    """
    Reads Qt's data member 'uint
    QWebEngineContextMenuRequestPrivate::m_editFlags'.
    """
    #  reads the data member uint
    #      QWebEngineContextMenuRequestPrivate::m_editFlags
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate11m_editFlags',
    )

  @m_position.GET
  def _getM_position(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QWebEngineContextMenuRequestPrivate::m_position' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebEngineContextMenuRequestPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPoint
    #      QWebEngineContextMenuRequestPrivate::m_position
    address = self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate10m_position',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_filteredLinkUrl.GET
  def _getM_filteredLinkUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_filteredLinkUrl' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWebEngineContextMenuRequestPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_filteredLinkUrl
    address = self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate17m_filteredLinkUr'
        'l',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_unfilteredLinkUrl.GET
  def _getM_unfilteredLinkUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_unfilteredLinkUrl' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWebEngineContextMenuRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_unfilteredLinkUrl
    address = self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate19m_unfilteredLink'
        'Url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_mediaUrl.GET
  def _getM_mediaUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_mediaUrl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebEngineContextMenuRequestPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_mediaUrl
    address = self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate10m_mediaUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_altText.GET
  def _getM_altText(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_altText'.
    """
    #  reads the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_altText
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate9m_altText',
    )

  @m_linkText.GET
  def _getM_linkText(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_linkText'.
    """
    #  reads the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_linkText
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate10m_linkText',
    )

  @m_titleText.GET
  def _getM_titleText(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_titleText'.
    """
    #  reads the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_titleText
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate11m_titleText',
    )

  @m_selectedText.GET
  def _getM_selectedText(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_selectedText'.
    """
    #  reads the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_selectedText
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate14m_selectedText',
    )

  @m_suggestedFileName.GET
  def _getM_suggestedFileName(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_suggestedFileName'.
    """
    #  reads the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_suggestedFileName
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate19m_suggestedFileN'
        'ame',
    )

  @m_misspelledWord.GET
  def _getM_misspelledWord(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_misspelledWord'.
    """
    #  reads the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_misspelledWord
    return self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate16m_misspelledWord',
    )

  @m_spellCheckerSuggestions.GET
  def _getM_spellCheckerSuggestions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QWebEngineContextMenuRequestPrivate::m_spellCheckerSuggestions' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWebEngineContextMenuRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList
    #      QWebEngineContextMenuRequestPrivate::m_spellCheckerSuggestions
    address = self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate25m_spellCheckerSu'
        'ggestions',
    )
    return QStringList._cuteInside(address, self)

  @m_pageUrl.GET
  def _getM_pageUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_pageUrl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebEngineContextMenuRequestPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_pageUrl
    address = self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate9m_pageUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_frameUrl.GET
  def _getM_frameUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_frameUrl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebEngineContextMenuRequestPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_frameUrl
    address = self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate10m_frameUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_referrerPolicy.GET
  def _getM_referrerPolicy(self) -> QtWebEngineCore.ReferrerPolicy:
    """
    Reads Qt's data member 'QtWebEngineCore::ReferrerPolicy
    QWebEngineContextMenuRequestPrivate::m_referrerPolicy'.
    """
    #  reads the data member QtWebEngineCore::ReferrerPolicy
    #      QWebEngineContextMenuRequestPrivate::m_referrerPolicy
    return QtWebEngineCore.ReferrerPolicy(self.uglySide.call(
        'ritual_get_35QWebEngineContextMenuRequestPrivate16m_referrerPolicy',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_accepted.SET
  def _setM_accepted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_accepted'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_accepted', value, bool)
    #  writes the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_accepted
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate10m_accepted',
        value,
    )

  @m_hasImageContent.SET
  def _setM_hasImageContent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_hasImageContent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasImageContent', value, bool)
    #  writes the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_hasImageContent
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate17m_hasImageConten'
        't',
        value,
    )

  @m_isEditable.SET
  def _setM_isEditable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_isEditable'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isEditable', value, bool)
    #  writes the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_isEditable
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate12m_isEditable',
        value,
    )

  @m_isSpellCheckerEnabled.SET
  def _setM_isSpellCheckerEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineContextMenuRequestPrivate::m_isSpellCheckerEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isSpellCheckerEnabled', value, bool)
    #  writes the data member bool
    #      QWebEngineContextMenuRequestPrivate::m_isSpellCheckerEnabled
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate23m_isSpellChecker'
        'Enabled',
        value,
    )

  @m_mediaType.SET
  def _setM_mediaType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QWebEngineContextMenuRequestPrivate::m_mediaType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mediaType', value, int)
    #  writes the data member uint
    #      QWebEngineContextMenuRequestPrivate::m_mediaType
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate11m_mediaType',
        value,
    )

  @m_mediaFlags.SET
  def _setM_mediaFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QWebEngineContextMenuRequestPrivate::m_mediaFlags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mediaFlags', value, int)
    #  writes the data member uint
    #      QWebEngineContextMenuRequestPrivate::m_mediaFlags
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate12m_mediaFlags',
        value,
    )

  @m_editFlags.SET
  def _setM_editFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QWebEngineContextMenuRequestPrivate::m_editFlags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_editFlags', value, int)
    #  writes the data member uint
    #      QWebEngineContextMenuRequestPrivate::m_editFlags
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate11m_editFlags',
        value,
    )

  @m_position.SET
  def _setM_position(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QWebEngineContextMenuRequestPrivate::m_position'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_position', value, QPoint)
    #  writes the data member QPoint
    #      QWebEngineContextMenuRequestPrivate::m_position
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate10m_position',
        self._valueOf(value),
    )

  @m_filteredLinkUrl.SET
  def _setM_filteredLinkUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_filteredLinkUrl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_filteredLinkUrl', value, QUrl)
    #  writes the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_filteredLinkUrl
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate17m_filteredLinkUr'
        'l',
        self._valueOf(value),
    )

  @m_unfilteredLinkUrl.SET
  def _setM_unfilteredLinkUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_unfilteredLinkUrl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_unfilteredLinkUrl', value, QUrl)
    #  writes the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_unfilteredLinkUrl
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate19m_unfilteredLink'
        'Url',
        self._valueOf(value),
    )

  @m_mediaUrl.SET
  def _setM_mediaUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_mediaUrl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_mediaUrl', value, QUrl)
    #  writes the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_mediaUrl
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate10m_mediaUrl',
        self._valueOf(value),
    )

  @m_altText.SET
  def _setM_altText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_altText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_altText', value, str)
    #  writes the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_altText
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate9m_altText', value,
    )

  @m_linkText.SET
  def _setM_linkText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_linkText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_linkText', value, str)
    #  writes the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_linkText
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate10m_linkText',
        value,
    )

  @m_titleText.SET
  def _setM_titleText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_titleText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_titleText', value, str)
    #  writes the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_titleText
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate11m_titleText',
        value,
    )

  @m_selectedText.SET
  def _setM_selectedText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_selectedText'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_selectedText', value, str)
    #  writes the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_selectedText
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate14m_selectedText',
        value,
    )

  @m_suggestedFileName.SET
  def _setM_suggestedFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_suggestedFileName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_suggestedFileName', value, str)
    #  writes the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_suggestedFileName
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate19m_suggestedFileN'
        'ame',
        value,
    )

  @m_misspelledWord.SET
  def _setM_misspelledWord(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineContextMenuRequestPrivate::m_misspelledWord'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_misspelledWord', value, str)
    #  writes the data member QString
    #      QWebEngineContextMenuRequestPrivate::m_misspelledWord
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate16m_misspelledWord',
        value,
    )

  @m_spellCheckerSuggestions.SET
  def _setM_spellCheckerSuggestions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QWebEngineContextMenuRequestPrivate::m_spellCheckerSuggestions'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_spellCheckerSuggestions', value, QStringList)
    #  writes the data member QStringList
    #      QWebEngineContextMenuRequestPrivate::m_spellCheckerSuggestions
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate25m_spellCheckerSu'
        'ggestions',
        self._valueOf(value),
    )

  @m_pageUrl.SET
  def _setM_pageUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_pageUrl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_pageUrl', value, QUrl)
    #  writes the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_pageUrl
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate9m_pageUrl',
        self._valueOf(value),
    )

  @m_frameUrl.SET
  def _setM_frameUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineContextMenuRequestPrivate::m_frameUrl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_frameUrl', value, QUrl)
    #  writes the data member QUrl
    #      QWebEngineContextMenuRequestPrivate::m_frameUrl
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate10m_frameUrl',
        self._valueOf(value),
    )

  @m_referrerPolicy.SET
  def _setM_referrerPolicy(
      self,
      value: QtWebEngineCore.ReferrerPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QtWebEngineCore::ReferrerPolicy
    QWebEngineContextMenuRequestPrivate::m_referrerPolicy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtWebEngineCore.ReferrerPolicy):
      raise TypeException(
          'm_referrerPolicy', value, QtWebEngineCore.ReferrerPolicy)
    #  writes the data member QtWebEngineCore::ReferrerPolicy
    #      QWebEngineContextMenuRequestPrivate::m_referrerPolicy
    self.uglySide.call(
        'ritual_set_35QWebEngineContextMenuRequestPrivate16m_referrerPolicy',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineContextMenuRequestPrivate:
    """
    Gives a new QWebEngineContextMenuRequestPrivate made by Qt's copy
    constructor: a C++ QWebEngineContextMenuRequestPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebEngineContextMenuRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineContextMenuRequestPrivate:
    """As '__copy__': C++ copies a QWebEngineContextMenuRequestPrivate whole."""
    return QWebEngineContextMenuRequestPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QWebEngineContextMenuRequestPrivate::
    QWebEngineContextMenuRequestPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecontextmenurequestprivate.html
    """
    #  QWebEngineContextMenuRequestPrivate::
    #      QWebEngineContextMenuRequestPrivate()
    self._noteCreation(
        QWebEngineContextMenuRequestPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN35QWebEngineContextMenuRequestPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWebEngineContextMenuRequestPrivate) -> None:
    """
    Notes what was given, for Qt's 'QWebEngineContextMenuRequestPrivate::
    QWebEngineContextMenuRequestPrivate(const
    QWebEngineContextMenuRequestPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecontextmenurequestprivate.html

    Parameters
    ----------

    other : QWebEngineContextMenuRequestPrivate
      Passed on as a value: Qt reads the C++
      QWebEngineContextMenuRequestPrivate, which stays Python's own.
    """
    #  QWebEngineContextMenuRequestPrivate::
    #      QWebEngineContextMenuRequestPrivate(const
    #      QWebEngineContextMenuRequestPrivate &other)
    self._noteCreation(
        QWebEngineContextMenuRequestPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN35QWebEngineContextMenuRequestPrivateC1ERKS_',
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
