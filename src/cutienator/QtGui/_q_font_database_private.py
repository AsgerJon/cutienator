"""
QFontDatabasePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QFontDatabasePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QFont, QtFontStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray
  from . import QFontDef, QFontEngine, QFontPrivate, QtFontFamily
  from . import QtFontFoundry, QtFontSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QFontDef = WAIT['QFontDef']
  QFontPrivate = WAIT['QFontPrivate']
  QtFontFamily = WAIT['QtFontFamily']
  QtFontFoundry = WAIT['QtFontFoundry']
  QtFontSize = WAIT['QtFontSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontDatabasePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontDatabasePrivate: a plain Python object standing
  in front of one C++ QFontDatabasePrivate.

  What exists
  -----------

  Every function of Qt's QFontDatabasePrivate that has a ritual and that
  Python can call so far, 19 names in all: 'clearFamilies', 'family',
  'addAppFont', 'isApplicationFont', 'setApplicationFallbackFontFamilies',
  'applicationFallbackFontFamilies', 'removeApplicationFallbackFontFamily',
  'addApplicationFallbackFontFamily', 'instance', 'parseFontName',
  'resolveFontFamilyAlias', 'findFont', 'load', 'ensureFontDatabase',
  'invalidate', 'match', 'bestFoundry', 'loadSingleEngine', 'loadEngine'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QFontDatabasePrivate that Python can read are attributes, 4 in all:
  'count', 'families', 'populated', 'applicationFonts'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontDatabasePrivate::~QFontDatabasePrivate()': the destructor:
    Python never removes a C++ QFontDatabasePrivate.
  - Qt's 'writes the data member QtFontFamily **
    QFontDatabasePrivate::families': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QFontDatabasePrivate is created at the first use, not by
    'QFontDatabasePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFontDatabasePrivate.
  """

  #  The enums Qt writes inside QFontDatabasePrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class ExtendedScript(CuteNum):
    """
    The enum 'QFontDatabasePrivate::ExtendedScript' of Qt, with the 4 names
    Qt gives in it.
    """

    Script_Common = Kee[int](2)
    Script_Latin = Kee[int](3)
    Script_Emoji = Kee[int](175)
    ScriptCount = Kee[int](176)

  class FamilyRequestFlags(CuteNum):
    """
    The enum 'QFontDatabasePrivate::FamilyRequestFlags' of Qt, with the 3
    names Qt gives in it.
    """

    RequestFamily = Kee[int](0)
    EnsureCreated = Kee[int](1)
    EnsurePopulated = Kee[int](2)

  #  The classes Qt writes inside QFontDatabasePrivate, each a class in here
  #  as in C++.

  class ApplicationFont(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontDatabasePrivate::ApplicationFont: a plain
    Python object standing in front of one C++
    QFontDatabasePrivate::ApplicationFont.

    C++ hands a QFontDatabasePrivate::ApplicationFont around as a copy, so
    every C++ QFontDatabasePrivate::ApplicationFont behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QFontDatabasePrivate::ApplicationFont that has a
    ritual and that Python can call so far, 2 names in all: 'isNull',
    'isPopulated'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QFontDatabasePrivate::ApplicationFont that Python
    can read are attributes, 3 in all: 'fileName', 'data', 'properties'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontDatabasePrivate::ApplicationFont::~ApplicationFont()': the
      destructor: Python removes its C++
      QFontDatabasePrivate::ApplicationFont by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QFontDatabasePrivate::ApplicationFont is created at the first
      use, not by 'QFontDatabasePrivate::ApplicationFont(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFontDatabasePrivate::ApplicationFont back gives a
      copy the ritual made for Python, in a new cute
      QFontDatabasePrivate::ApplicationFont.
    """

    #  The classes Qt writes inside QFontDatabasePrivate::ApplicationFont,
    #  each a class in here as in C++.

    class Properties(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QFontDatabasePrivate::ApplicationFont::Properties: a plain Python
      object standing in front of one C++
      QFontDatabasePrivate::ApplicationFont::Properties.

      C++ hands a QFontDatabasePrivate::ApplicationFont::Properties around as
      a copy, so every C++ QFontDatabasePrivate::ApplicationFont::Properties
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QFontDatabasePrivate::ApplicationFont::Properties
      yet. It can be made from Python, in 2 ways; see '__init__'. The data
      members of Qt's QFontDatabasePrivate::ApplicationFont::Properties that
      Python can read are attributes, 5 in all: 'familyName', 'styleName',
      'weight', 'style', 'stretch'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QFontDatabasePrivate::ApplicationFont::Properties::~Properties()':
        the destructor: Python removes its C++
        QFontDatabasePrivate::ApplicationFont::Properties by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QFontDatabasePrivate::ApplicationFont::Properties is created
        at the first use, not by
        'QFontDatabasePrivate::ApplicationFont::Properties(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QFontDatabasePrivate::ApplicationFont::Properties
        back gives a copy the ritual made for Python, in a new cute
        QFontDatabasePrivate::ApplicationFont::Properties.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QFontDatabasePrivate::ApplicationFont::Properties'

      #  Qt's '~QFontDatabasePrivate::ApplicationFont::Properties()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QFontDatabasePrivate::ApplicationFont::Properties behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN20QFontDatabasePrivate15ApplicationFont10PropertiesD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QFontDatabasePrivate::ApplicationFont::Properties, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      familyName = Field()
      styleName = Field()
      weight = Field()
      style = Field()
      stretch = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @familyName.GET
      def _getFamilyName(self) -> str:
        """
        Reads Qt's data member 'QString
        QFontDatabasePrivate::ApplicationFont::Properties::familyName'.
        """
        #  reads the data member QString
        #      QFontDatabasePrivate::ApplicationFont::Properties::familyName
        return self.uglySide.call(
            'ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties'
            '10familyName',
        )

      @styleName.GET
      def _getStyleName(self) -> str:
        """
        Reads Qt's data member 'QString
        QFontDatabasePrivate::ApplicationFont::Properties::styleName'.
        """
        #  reads the data member QString
        #      QFontDatabasePrivate::ApplicationFont::Properties::styleName
        return self.uglySide.call(
            'ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties'
            '9styleName',
        )

      @weight.GET
      def _getWeight(self) -> int:
        """
        Reads Qt's data member 'int
        QFontDatabasePrivate::ApplicationFont::Properties::weight'.
        """
        #  reads the data member int
        #      QFontDatabasePrivate::ApplicationFont::Properties::weight
        return self.uglySide.call(
            'ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties'
            '6weight',
        )

      @style.GET
      def _getStyle(self) -> QFont.Style:
        """
        Reads Qt's data member 'QFont::Style
        QFontDatabasePrivate::ApplicationFont::Properties::style'.
        """
        #  reads the data member QFont::Style
        #      QFontDatabasePrivate::ApplicationFont::Properties::style
        return QFont.Style(self.uglySide.call(
            'ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties'
            '5style',
        ))

      @stretch.GET
      def _getStretch(self) -> int:
        """
        Reads Qt's data member 'int
        QFontDatabasePrivate::ApplicationFont::Properties::stretch'.
        """
        #  reads the data member int
        #      QFontDatabasePrivate::ApplicationFont::Properties::stretch
        return self.uglySide.call(
            'ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties'
            '7stretch',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @familyName.SET
      def _setFamilyName(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QFontDatabasePrivate::ApplicationFont::Properties::familyName'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('familyName', value, str)
        #  writes the data member QString
        #      QFontDatabasePrivate::ApplicationFont::Properties::familyName
        self.uglySide.call(
            'ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties'
            '10familyName',
            value,
        )

      @styleName.SET
      def _setStyleName(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QFontDatabasePrivate::ApplicationFont::Properties::styleName'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('styleName', value, str)
        #  writes the data member QString
        #      QFontDatabasePrivate::ApplicationFont::Properties::styleName
        self.uglySide.call(
            'ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties'
            '9styleName',
            value,
        )

      @weight.SET
      def _setWeight(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QFontDatabasePrivate::ApplicationFont::Properties::weight'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('weight', value, int)
        #  writes the data member int
        #      QFontDatabasePrivate::ApplicationFont::Properties::weight
        self.uglySide.call(
            'ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties'
            '6weight',
            value,
        )

      @style.SET
      def _setStyle(self, value: QFont.Style) -> None:
        """
        Writes Qt's data member 'QFont::Style
        QFontDatabasePrivate::ApplicationFont::Properties::style'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QFont.Style):
          raise TypeException('style', value, QFont.Style)
        #  writes the data member QFont::Style
        #      QFontDatabasePrivate::ApplicationFont::Properties::style
        self.uglySide.call(
            'ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties'
            '5style',
            value.value,
        )

      @stretch.SET
      def _setStretch(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QFontDatabasePrivate::ApplicationFont::Properties::stretch'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('stretch', value, int)
        #  writes the data member int
        #      QFontDatabasePrivate::ApplicationFont::Properties::stretch
        self.uglySide.call(
            'ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties'
            '7stretch',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Properties:
        """
        Gives a new QFontDatabasePrivate::ApplicationFont::Properties made by
        Qt's copy constructor: a C++
        QFontDatabasePrivate::ApplicationFont::Properties of its own, which
        Python owns, holding what this one holds.
        """
        return QFontDatabasePrivate.ApplicationFont.Properties(self)

      def __deepcopy__(self, memo: dict) -> Properties:
        """As '__copy__': C++ copies a QFontDatabasePrivate::ApplicationFont::Properties whole."""
        return QFontDatabasePrivate.ApplicationFont.Properties(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QFontDatabasePrivate::ApplicationFont::Properties::Properties()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qfontdatabaseprivate-applicationfont-properties.html
        """
        #  QFontDatabasePrivate::ApplicationFont::Properties::Properties()
        self._noteCreation(
            QFontDatabasePrivate.ApplicationFont.Properties,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN20QFontDatabasePrivate15ApplicationFont10Properti'
                'esC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QFontDatabasePrivate.ApplicationFont.Properties,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QFontDatabasePrivate::ApplicationFont::Properties::Properties(const
        QFontDatabasePrivate::ApplicationFont::Properties &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qfontdatabaseprivate-applicationfont-properties.html

        Parameters
        ----------

        other : QFontDatabasePrivate.ApplicationFont.Properties
          Passed on as a value: Qt reads the C++
          QFontDatabasePrivate::ApplicationFont::Properties, which stays
          Python's own.
        """
        #  QFontDatabasePrivate::ApplicationFont::Properties::Properties(
        #      const QFontDatabasePrivate::ApplicationFont::Properties
        #      &other)
        self._noteCreation(
            QFontDatabasePrivate.ApplicationFont.Properties,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN20QFontDatabasePrivate15ApplicationFont10Properti'
                'esC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Qt's 'QList<QFontDatabasePrivate::ApplicationFont::Properties>': the
    #  list of QFontDatabasePrivate::ApplicationFont::Properties, which
    #  'QList[Properties]' gives. It is made here, so that there is one as
    #  soon as there can be a
    #  QFontDatabasePrivate::ApplicationFont::Properties.
    QList.createSpecialization(
        Properties, 'value',
        make='ritual_list_make_QFontDatabasePrivate__ApplicationFont__Properties',
        add='ritual_list_add_QFontDatabasePrivate__ApplicationFont__Properties',
        size='ritual_list_size_QFontDatabasePrivate__ApplicationFont__Properties',
        at='ritual_list_at_QFontDatabasePrivate__ApplicationFont__Properties',
        drop='ritual_list_drop_QFontDatabasePrivate__ApplicationFont__Properties',
    )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontDatabasePrivate::ApplicationFont'

    #  Qt's '~QFontDatabasePrivate::ApplicationFont()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QFontDatabasePrivate::ApplicationFont behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QFontDatabasePrivate15ApplicationFontD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFontDatabasePrivate::ApplicationFont, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    fileName = Field()
    data = Field()
    properties = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileName.GET
    def _getFileName(self) -> str:
      """
      Reads Qt's data member 'QString
      QFontDatabasePrivate::ApplicationFont::fileName'.
      """
      #  reads the data member QString
      #      QFontDatabasePrivate::ApplicationFont::fileName
      return self.uglySide.call(
          'ritual_get_20QFontDatabasePrivate15ApplicationFont8fileName',
      )

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QFontDatabasePrivate::ApplicationFont::data' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QFontDatabasePrivate::ApplicationFont. It keeps this object alive while
      it is held.
      """
      #  reads the data member QByteArray
      #      QFontDatabasePrivate::ApplicationFont::data
      address = self.uglySide.call(
          'ritual_get_20QFontDatabasePrivate15ApplicationFont4data',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @properties.GET
    def _getProperties(self) -> QList[Properties]:
      """
      Reads Qt's data member
      'QList<QFontDatabasePrivate::ApplicationFont::Properties>
      QFontDatabasePrivate::ApplicationFont::properties' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QFontDatabasePrivate::ApplicationFont. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<Properties>
      #      QFontDatabasePrivate::ApplicationFont::properties
      address = self.uglySide.call(
          'ritual_get_20QFontDatabasePrivate15ApplicationFont10properties',
      )
      return QList[QFontDatabasePrivate.ApplicationFont.Properties]._cuteInside(address, self)

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QFontDatabasePrivate::ApplicationFont::isNull()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontdatabaseprivate-applicationfont.html#isNull
      """
      #  bool QFontDatabasePrivate::ApplicationFont::isNull() const
      return self.uglySide.call(
          'ritual_ZNK20QFontDatabasePrivate15ApplicationFont6isNullEv',
      )

    def isPopulated(self) -> bool:
      """
      Calls Qt's 'bool QFontDatabasePrivate::ApplicationFont::isPopulated()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontdatabaseprivate-applicationfont.html
      """
      #  bool QFontDatabasePrivate::ApplicationFont::isPopulated() const
      return self.uglySide.call(
          'ritual_ZNK20QFontDatabasePrivate15ApplicationFont11isPopulatedEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileName.SET
    def _setFileName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QFontDatabasePrivate::ApplicationFont::fileName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('fileName', value, str)
      #  writes the data member QString
      #      QFontDatabasePrivate::ApplicationFont::fileName
      self.uglySide.call(
          'ritual_set_20QFontDatabasePrivate15ApplicationFont8fileName',
          value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QFontDatabasePrivate::ApplicationFont::data'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray
      #      QFontDatabasePrivate::ApplicationFont::data
      self.uglySide.call(
          'ritual_set_20QFontDatabasePrivate15ApplicationFont4data',
          self._valueOf(value),
      )

    @properties.SET
    def _setProperties(self, value: QList[Properties]) -> None:
      """
      Writes Qt's data member
      'QList<QFontDatabasePrivate::ApplicationFont::Properties>
      QFontDatabasePrivate::ApplicationFont::properties'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QFontDatabasePrivate.ApplicationFont.Properties](value)
      if not isinstance(value, QList[QFontDatabasePrivate.ApplicationFont.Properties]):
        raise TypeException(
            'properties', value, QList[QFontDatabasePrivate.ApplicationFont.Properties])
      #  writes the data member QList<Properties>
      #      QFontDatabasePrivate::ApplicationFont::properties
      self.uglySide.call(
          'ritual_set_20QFontDatabasePrivate15ApplicationFont10properties',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ApplicationFont:
      """
      Gives a new QFontDatabasePrivate::ApplicationFont made by Qt's copy
      constructor: a C++ QFontDatabasePrivate::ApplicationFont of its own,
      which Python owns, holding what this one holds.
      """
      return QFontDatabasePrivate.ApplicationFont(self)

    def __deepcopy__(self, memo: dict) -> ApplicationFont:
      """As '__copy__': C++ copies a QFontDatabasePrivate::ApplicationFont whole."""
      return QFontDatabasePrivate.ApplicationFont(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFontDatabasePrivate::ApplicationFont::ApplicationFont()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontdatabaseprivate-applicationfont.html
      """
      #  QFontDatabasePrivate::ApplicationFont::ApplicationFont()
      self._noteCreation(
          QFontDatabasePrivate.ApplicationFont, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QFontDatabasePrivate15ApplicationFontC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QFontDatabasePrivate.ApplicationFont) -> None:
      """
      Notes what was given, for Qt's
      'QFontDatabasePrivate::ApplicationFont::ApplicationFont(const
      QFontDatabasePrivate::ApplicationFont &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontdatabaseprivate-applicationfont.html

      Parameters
      ----------

      other : QFontDatabasePrivate.ApplicationFont
        Passed on as a value: Qt reads the C++
        QFontDatabasePrivate::ApplicationFont, which stays Python's own.
      """
      #  QFontDatabasePrivate::ApplicationFont::ApplicationFont(const
      #      QFontDatabasePrivate::ApplicationFont &other)
      self._noteCreation(
          QFontDatabasePrivate.ApplicationFont, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QFontDatabasePrivate15ApplicationFontC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QFontDatabasePrivate::ApplicationFont>': the list of
  #  QFontDatabasePrivate::ApplicationFont, which 'QList[ApplicationFont]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QFontDatabasePrivate::ApplicationFont.
  QList.createSpecialization(
      ApplicationFont, 'value',
      make='ritual_list_make_QFontDatabasePrivate__ApplicationFont',
      add='ritual_list_add_QFontDatabasePrivate__ApplicationFont',
      size='ritual_list_size_QFontDatabasePrivate__ApplicationFont',
      at='ritual_list_at_QFontDatabasePrivate__ApplicationFont',
      drop='ritual_list_drop_QFontDatabasePrivate__ApplicationFont',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> Optional[QFontDatabasePrivate]:
    """
    Calls Qt's 'QFontDatabasePrivate *QFontDatabasePrivate::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabaseprivate.html#instance

    Returns
    -------

    Optional[QFontDatabasePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontDatabasePrivate *QFontDatabasePrivate::instance()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN20QFontDatabasePrivate8instanceEv',
    )
    return QFontDatabasePrivate._cuteAt(address)

  @staticmethod
  @overload(str, str, str)
  def parseFontName(name: str, foundry: str, family: str) -> Tuple[str, str]:
    """
    Calls Qt's 'void QFontDatabasePrivate::parseFontName(const QString &name,
    QString &foundry, QString &family)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#parseFontName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    foundry : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    family : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[str, str]
      What Qt left in 'foundry' and 'family', in that order.
    """
    #  void QFontDatabasePrivate::parseFontName(const QString &name, QString
    #      &foundry, QString &family)
    foundry = Rituals.holdText(foundry)
    family = Rituals.holdText(family)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QFontDatabasePrivate13parseFontNameERK7QStringRS0_S3_',
        name, foundry, family,
    )
    return Rituals.releaseText(foundry), Rituals.releaseText(family)

  @staticmethod
  @overload(str)
  def resolveFontFamilyAlias(family: str) -> str:
    """
    Calls Qt's 'QString QFontDatabasePrivate::resolveFontFamilyAlias(const
    QString &family)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#resolveFontFamilyAlias

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontDatabasePrivate::resolveFontFamilyAlias(const QString
    #      &family)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QFontDatabasePrivate22resolveFontFamilyAliasERK7QString',
        family,
    )

  @staticmethod
  @overload(QFontDef, int)
  @overload(QFontDef, int, bool)
  def findFont(
      request: QFontDef,
      script: int,
      preferScriptOverFamily: bool = False,
  ) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFontDatabasePrivate::findFont(const QFontDef
    &request, int script, bool preferScriptOverFamily)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabaseprivate.html#findFont

    Parameters
    ----------

    request : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.

    script : int
      Passed on as it is.

    preferScriptOverFamily : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFontDatabasePrivate::findFont(const QFontDef &request,
    #      int script, bool preferScriptOverFamily)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN20QFontDatabasePrivate8findFontERK8QFontDefib',
        CuteMixin._valueOf(request), script, preferScriptOverFamily,
    )
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @staticmethod
  @overload(QFontPrivate, int)
  @overload(NoneType, int)
  def load(d: Optional[QFontPrivate], script: int) -> None:
    """
    Calls Qt's 'void QFontDatabasePrivate::load(const QFontPrivate *d, int
    script)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabaseprivate.html#load

    Parameters
    ----------

    d : Optional[QFontPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    script : int
      Passed on as it is.
    """
    #  void QFontDatabasePrivate::load(const QFontPrivate *d, int script)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN20QFontDatabasePrivate4loadEPK12QFontPrivatei',
        CuteMixin._addressOf(d), script,
    )

  @staticmethod
  def ensureFontDatabase() -> Optional[QFontDatabasePrivate]:
    """
    Calls Qt's 'QFontDatabasePrivate
    *QFontDatabasePrivate::ensureFontDatabase()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#ensureFontDatabase

    Returns
    -------

    Optional[QFontDatabasePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontDatabasePrivate *QFontDatabasePrivate::ensureFontDatabase()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN20QFontDatabasePrivate18ensureFontDatabaseEv',
    )
    return QFontDatabasePrivate._cuteAt(address)

  @staticmethod
  @overload(int, QFontDef, str, str, int, QList[int])
  @overload(int, QFontDef, str, str, NoneType, QList[int])
  def match(
      script: int,
      request: QFontDef,
      family_name: str,
      foundry_name: str,
      desc: Optional[int],
      blacklistedFamilies: QList[int],
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'int QFontDatabasePrivate::match(int script, const QFontDef
    &request, const QString &family_name, const QString &foundry_name,
    QtFontDesc *desc, const QList<int> &blacklistedFamilies, unsigned int
    *resultingScore)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabaseprivate.html#match

    Parameters
    ----------

    script : int
      Passed on as it is.

    request : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.

    family_name : str
      Passed on as it is: a QString is made of it for the call.

    foundry_name : str
      Passed on as it is: a QString is made of it for the call.

    desc : Optional[int]
      The address of a 'QtFontDesc', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    blacklistedFamilies : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'resultingScore'.
    """
    #  int QFontDatabasePrivate::match(int script, const QFontDef &request,
    #      const QString &family_name, const QString &foundry_name,
    #      QtFontDesc *desc, const QList<int> &blacklistedFamilies, unsigned
    #      int *resultingScore)
    resultingScore = ctypes.c_uint()
    given = Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QFontDatabasePrivate5matchEiRK8QFontDefRK7QStringS5_P10'
        'QtFontDescRK5QListIiEPj',
        script, CuteMixin._valueOf(request), family_name, foundry_name, desc,
        CuteMixin._valueOf(blacklistedFamilies),
        ctypes.addressof(resultingScore),
    )
    return given, resultingScore.value

  @staticmethod
  @overload(int, int, int, QtFontFamily, str, QtFontStyle.Key, int, str, int)
  @overload(
      int, int, int, QtFontFamily, str, QtFontStyle.Key, int, str, NoneType,
  )
  @overload(int, int, int, NoneType, str, QtFontStyle.Key, int, str, int)
  @overload(
      int, int, int, NoneType, str, QtFontStyle.Key, int, str, NoneType,
  )
  @overload(
      int, int, int, QtFontFamily, str, QtFontStyle.Key, int, str, int, str,
  )
  @overload(
      int, int, int, QtFontFamily, str, QtFontStyle.Key, int, str, NoneType,
      str,
  )
  @overload(
      int, int, int, NoneType, str, QtFontStyle.Key, int, str, int, str,
  )
  @overload(
      int, int, int, NoneType, str, QtFontStyle.Key, int, str, NoneType, str,
  )
  def bestFoundry(
      script: int,
      score: int,
      styleStrategy: int,
      family: Optional[QtFontFamily],
      foundry_name: str,
      styleKey: QtFontStyle.Key,
      pixelSize: int,
      pitch: str,
      desc: Optional[int],
      styleName: str = '',
  ) -> int:
    """
    Calls Qt's 'unsigned int QFontDatabasePrivate::bestFoundry(int script,
    unsigned int score, int styleStrategy, const QtFontFamily *family, const
    QString &foundry_name, QtFontStyle::Key styleKey, int pixelSize, char
    pitch, QtFontDesc *desc, const QString &styleName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#bestFoundry

    Parameters
    ----------

    script : int
      Passed on as it is.

    score : int
      Passed on as it is.

    styleStrategy : int
      Passed on as it is.

    family : Optional[QtFontFamily]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    foundry_name : str
      Passed on as it is: a QString is made of it for the call.

    styleKey : QtFontStyle.Key
      Passed on as a value: Qt reads the C++ QtFontStyle::Key, which stays
      Python's own.

    pixelSize : int
      Passed on as it is.

    pitch : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    desc : Optional[int]
      The address of a 'QtFontDesc', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    styleName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  unsigned int QFontDatabasePrivate::bestFoundry(int script, unsigned
    #      int score, int styleStrategy, const QtFontFamily *family, const
    #      QString &foundry_name, QtFontStyle::Key styleKey, int pixelSize,
    #      char pitch, QtFontDesc *desc, const QString &styleName)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QFontDatabasePrivate11bestFoundryEijiPK12QtFontFamilyRK'
        '7QStringN11QtFontStyle3KeyEicP10QtFontDescS5_',
        script, score, styleStrategy, CuteMixin._addressOf(family),
        foundry_name, CuteMixin._valueOf(styleKey), pixelSize,
        pitch.encode('latin-1'), desc, styleName,
    )

  @staticmethod
  @overload(
      int, QFontDef, QtFontFamily, QtFontFoundry, QtFontStyle, QtFontSize,
  )
  @overload(
      int, QFontDef, QtFontFamily, QtFontFoundry, QtFontStyle, NoneType,
  )
  @overload(int, QFontDef, QtFontFamily, QtFontFoundry, NoneType, QtFontSize)
  @overload(int, QFontDef, QtFontFamily, QtFontFoundry, NoneType, NoneType)
  @overload(int, QFontDef, QtFontFamily, NoneType, QtFontStyle, QtFontSize)
  @overload(int, QFontDef, QtFontFamily, NoneType, QtFontStyle, NoneType)
  @overload(int, QFontDef, QtFontFamily, NoneType, NoneType, QtFontSize)
  @overload(int, QFontDef, QtFontFamily, NoneType, NoneType, NoneType)
  @overload(int, QFontDef, NoneType, QtFontFoundry, QtFontStyle, QtFontSize)
  @overload(int, QFontDef, NoneType, QtFontFoundry, QtFontStyle, NoneType)
  @overload(int, QFontDef, NoneType, QtFontFoundry, NoneType, QtFontSize)
  @overload(int, QFontDef, NoneType, QtFontFoundry, NoneType, NoneType)
  @overload(int, QFontDef, NoneType, NoneType, QtFontStyle, QtFontSize)
  @overload(int, QFontDef, NoneType, NoneType, QtFontStyle, NoneType)
  @overload(int, QFontDef, NoneType, NoneType, NoneType, QtFontSize)
  @overload(int, QFontDef, NoneType, NoneType, NoneType, NoneType)
  def loadSingleEngine(
      script: int,
      request: QFontDef,
      family: Optional[QtFontFamily],
      foundry: Optional[QtFontFoundry],
      style: Optional[QtFontStyle],
      size: Optional[QtFontSize],
  ) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFontDatabasePrivate::loadSingleEngine(int
    script, const QFontDef &request, QtFontFamily *family, QtFontFoundry
    *foundry, QtFontStyle *style, QtFontSize *size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#loadSingleEngine

    Parameters
    ----------

    script : int
      Passed on as it is.

    request : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.

    family : Optional[QtFontFamily]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    foundry : Optional[QtFontFoundry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    style : Optional[QtFontStyle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : Optional[QtFontSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFontDatabasePrivate::loadSingleEngine(int script, const
    #      QFontDef &request, QtFontFamily *family, QtFontFoundry *foundry,
    #      QtFontStyle *style, QtFontSize *size)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QFontDatabasePrivate16loadSingleEngineEiRK8QFontDefP12Q'
        'tFontFamilyP13QtFontFoundryP11QtFontStyleP10QtFontSize',
        script, CuteMixin._valueOf(request), CuteMixin._addressOf(family),
        CuteMixin._addressOf(foundry), CuteMixin._addressOf(style),
        CuteMixin._addressOf(size),
    )
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @staticmethod
  @overload(
      int, QFontDef, QtFontFamily, QtFontFoundry, QtFontStyle, QtFontSize,
  )
  @overload(
      int, QFontDef, QtFontFamily, QtFontFoundry, QtFontStyle, NoneType,
  )
  @overload(int, QFontDef, QtFontFamily, QtFontFoundry, NoneType, QtFontSize)
  @overload(int, QFontDef, QtFontFamily, QtFontFoundry, NoneType, NoneType)
  @overload(int, QFontDef, QtFontFamily, NoneType, QtFontStyle, QtFontSize)
  @overload(int, QFontDef, QtFontFamily, NoneType, QtFontStyle, NoneType)
  @overload(int, QFontDef, QtFontFamily, NoneType, NoneType, QtFontSize)
  @overload(int, QFontDef, QtFontFamily, NoneType, NoneType, NoneType)
  @overload(int, QFontDef, NoneType, QtFontFoundry, QtFontStyle, QtFontSize)
  @overload(int, QFontDef, NoneType, QtFontFoundry, QtFontStyle, NoneType)
  @overload(int, QFontDef, NoneType, QtFontFoundry, NoneType, QtFontSize)
  @overload(int, QFontDef, NoneType, QtFontFoundry, NoneType, NoneType)
  @overload(int, QFontDef, NoneType, NoneType, QtFontStyle, QtFontSize)
  @overload(int, QFontDef, NoneType, NoneType, QtFontStyle, NoneType)
  @overload(int, QFontDef, NoneType, NoneType, NoneType, QtFontSize)
  @overload(int, QFontDef, NoneType, NoneType, NoneType, NoneType)
  def loadEngine(
      script: int,
      request: QFontDef,
      family: Optional[QtFontFamily],
      foundry: Optional[QtFontFoundry],
      style: Optional[QtFontStyle],
      size: Optional[QtFontSize],
  ) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFontDatabasePrivate::loadEngine(int script,
    const QFontDef &request, QtFontFamily *family, QtFontFoundry *foundry,
    QtFontStyle *style, QtFontSize *size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#loadEngine

    Parameters
    ----------

    script : int
      Passed on as it is.

    request : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.

    family : Optional[QtFontFamily]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    foundry : Optional[QtFontFoundry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    style : Optional[QtFontStyle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : Optional[QtFontSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFontDatabasePrivate::loadEngine(int script, const
    #      QFontDef &request, QtFontFamily *family, QtFontFoundry *foundry,
    #      QtFontStyle *style, QtFontSize *size)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QFontDatabasePrivate10loadEngineEiRK8QFontDefP12QtFontF'
        'amilyP13QtFontFoundryP11QtFontStyleP10QtFontSize',
        script, CuteMixin._valueOf(request), CuteMixin._addressOf(family),
        CuteMixin._addressOf(foundry), CuteMixin._addressOf(style),
        CuteMixin._addressOf(size),
    )
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontDatabasePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontDatabasePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  count = Field()
  families = Field()
  populated = Field()
  applicationFonts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QFontDatabasePrivate::count'.
    """
    #  reads the data member int QFontDatabasePrivate::count
    return self.uglySide.call('ritual_get_20QFontDatabasePrivate5count')

  @families.GET
  def _getFamilies(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtFontFamily ** QFontDatabasePrivate::families'.
    """
    #  reads the data member QtFontFamily ** QFontDatabasePrivate::families
    return self.uglySide.call('ritual_get_20QFontDatabasePrivate8families')

  @populated.GET
  def _getPopulated(self) -> bool:
    """
    Reads Qt's data member 'bool QFontDatabasePrivate::populated'.
    """
    #  reads the data member bool QFontDatabasePrivate::populated
    return self.uglySide.call('ritual_get_20QFontDatabasePrivate9populated')

  @applicationFonts.GET
  def _getApplicationFonts(self) -> QList[ApplicationFont]:
    """
    Reads Qt's data member 'QList<QFontDatabasePrivate::ApplicationFont>
    QFontDatabasePrivate::applicationFonts' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QFontDatabasePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ApplicationFont>
    #      QFontDatabasePrivate::applicationFonts
    address = self.uglySide.call(
        'ritual_get_20QFontDatabasePrivate16applicationFonts',
    )
    return QList[QFontDatabasePrivate.ApplicationFont]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFontDatabasePrivate::count'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QFontDatabasePrivate::count
    self.uglySide.call('ritual_set_20QFontDatabasePrivate5count', value)

  @populated.SET
  def _setPopulated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontDatabasePrivate::populated'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('populated', value, bool)
    #  writes the data member bool QFontDatabasePrivate::populated
    self.uglySide.call('ritual_set_20QFontDatabasePrivate9populated', value)

  @applicationFonts.SET
  def _setApplicationFonts(self, value: QList[ApplicationFont]) -> None:
    """
    Writes Qt's data member 'QList<QFontDatabasePrivate::ApplicationFont>
    QFontDatabasePrivate::applicationFonts'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QFontDatabasePrivate.ApplicationFont](value)
    if not isinstance(value, QList[QFontDatabasePrivate.ApplicationFont]):
      raise TypeException(
          'applicationFonts', value, QList[QFontDatabasePrivate.ApplicationFont])
    #  writes the data member QList<ApplicationFont>
    #      QFontDatabasePrivate::applicationFonts
    self.uglySide.call(
        'ritual_set_20QFontDatabasePrivate16applicationFonts',
        self._valueOf(value),
    )

  @overload(ExtendedScript, QStringList)
  def setApplicationFallbackFontFamilies(
      self,
      script: ExtendedScript,
      familyNames: QStringList,
  ) -> None:
    """
    Calls Qt's 'void
    QFontDatabasePrivate::setApplicationFallbackFontFamilies(ExtendedScript
    script, const QStringList &familyNames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html

    Parameters
    ----------

    script : ExtendedScript
      Passed on as its number.

    familyNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFontDatabasePrivate::setApplicationFallbackFontFamilies(
    #      ExtendedScript script, const QStringList &familyNames)
    self.uglySide.call(
        'ritual_ZN20QFontDatabasePrivate34setApplicationFallbackFontFamilie'
        'sENS_14ExtendedScriptERK5QListI7QStringE',
        script.value, self._valueOf(familyNames),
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
    'QFontDatabasePrivate::QFontDatabasePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#QFontDatabasePrivate
    """
    #  QFontDatabasePrivate::QFontDatabasePrivate()
    self._noteCreation(QFontDatabasePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QFontDatabasePrivateC1Ev',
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

  def clearFamilies(self) -> None:
    """
    Calls Qt's 'void QFontDatabasePrivate::clearFamilies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#clearFamilies
    """
    #  void QFontDatabasePrivate::clearFamilies()
    self.uglySide.call('ritual_ZN20QFontDatabasePrivate13clearFamiliesEv')

  @overload(str)
  @overload(str, FamilyRequestFlags)
  def family(
      self,
      f: str,
      flags: FamilyRequestFlags = FamilyRequestFlags.EnsurePopulated,
  ) -> Optional[QtFontFamily]:
    """
    Calls Qt's 'QtFontFamily *QFontDatabasePrivate::family(const QString &f,
    FamilyRequestFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabaseprivate.html#family

    Parameters
    ----------

    f : str
      Passed on as it is: a QString is made of it for the call.

    flags : FamilyRequestFlags
      Passed on as its number. May be left out, as in Qt: it is then
      FamilyRequestFlags.EnsurePopulated.

    Returns
    -------

    Optional[QtFontFamily]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtFontFamily *QFontDatabasePrivate::family(const QString &f,
    #      FamilyRequestFlags flags)
    address = self.uglySide.call(
        'ritual_ZN20QFontDatabasePrivate6familyERK7QStringNS_18FamilyReques'
        'tFlagsE',
        f, flags.value,
    )
    from . import QtFontFamily
    return QtFontFamily._cuteAt(address)

  @overload(QByteArray, str)
  def addAppFont(self, fontData: QByteArray, fileName: str) -> int:
    """
    Calls Qt's 'int QFontDatabasePrivate::addAppFont(const QByteArray
    &fontData, const QString &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#addAppFont

    Parameters
    ----------

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QFontDatabasePrivate::addAppFont(const QByteArray &fontData, const
    #      QString &fileName)
    return self.uglySide.call(
        'ritual_ZN20QFontDatabasePrivate10addAppFontERK10QByteArrayRK7QStri'
        'ng',
        self._valueOf(fontData), fileName,
    )

  @overload(str)
  def isApplicationFont(self, fileName: str) -> bool:
    """
    Calls Qt's 'bool QFontDatabasePrivate::isApplicationFont(const QString
    &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#isApplicationFont

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabasePrivate::isApplicationFont(const QString &fileName)
    return self.uglySide.call(
        'ritual_ZN20QFontDatabasePrivate17isApplicationFontERK7QString',
        fileName,
    )

  @overload(ExtendedScript)
  def applicationFallbackFontFamilies(
      self,
      script: ExtendedScript,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList
    QFontDatabasePrivate::applicationFallbackFontFamilies(ExtendedScript
    script)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html

    Parameters
    ----------

    script : ExtendedScript
      Passed on as its number.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFontDatabasePrivate::applicationFallbackFontFamilies(
    #      ExtendedScript script)
    address = self.uglySide.call(
        'ritual_ZN20QFontDatabasePrivate31applicationFallbackFontFamiliesEN'
        'S_14ExtendedScriptE',
        script.value,
    )
    return QStringList._cuteOwning(address)

  @overload(ExtendedScript, str)
  def removeApplicationFallbackFontFamily(
      self,
      script: ExtendedScript,
      familyName: str,
  ) -> bool:
    """
    Calls Qt's 'bool
    QFontDatabasePrivate::removeApplicationFallbackFontFamily(ExtendedScript
    script, const QString &familyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html

    Parameters
    ----------

    script : ExtendedScript
      Passed on as its number.

    familyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabasePrivate::removeApplicationFallbackFontFamily(
    #      ExtendedScript script, const QString &familyName)
    return self.uglySide.call(
        'ritual_ZN20QFontDatabasePrivate35removeApplicationFallbackFontFami'
        'lyENS_14ExtendedScriptERK7QString',
        script.value, familyName,
    )

  @overload(ExtendedScript, str)
  def addApplicationFallbackFontFamily(
      self,
      script: ExtendedScript,
      familyName: str,
  ) -> None:
    """
    Calls Qt's 'void
    QFontDatabasePrivate::addApplicationFallbackFontFamily(ExtendedScript
    script, const QString &familyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html

    Parameters
    ----------

    script : ExtendedScript
      Passed on as its number.

    familyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFontDatabasePrivate::addApplicationFallbackFontFamily(
    #      ExtendedScript script, const QString &familyName)
    self.uglySide.call(
        'ritual_ZN20QFontDatabasePrivate32addApplicationFallbackFontFamilyE'
        'NS_14ExtendedScriptERK7QString',
        script.value, familyName,
    )

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QFontDatabasePrivate::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabaseprivate.html#invalidate
    """
    #  void QFontDatabasePrivate::invalidate()
    self.uglySide.call('ritual_ZN20QFontDatabasePrivate10invalidateEv')
