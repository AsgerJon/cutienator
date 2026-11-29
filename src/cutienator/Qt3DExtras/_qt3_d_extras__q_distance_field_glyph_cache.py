"""
Qt3DExtras::QDistanceFieldGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qdistancefieldglyphcache_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QDistanceFieldGlyphCache to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QRawFont
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRawFont = WAIT['QRawFont']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDistanceFieldGlyphCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DExtras::QDistanceFieldGlyphCache: a plain Python
  object standing in front of one C++ Qt3DExtras::QDistanceFieldGlyphCache.

  C++ hands a Qt3DExtras::QDistanceFieldGlyphCache around as a copy, so every
  C++ Qt3DExtras::QDistanceFieldGlyphCache behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QDistanceFieldGlyphCache that has a
  ritual and that Python can call so far, 3 names in all: 'setRootNode',
  'rootNode', 'fontKey'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's Qt3DExtras::QDistanceFieldGlyphCache
  that Python can read are attributes, 1 in all: 'm_rootNode'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::QDistanceFieldGlyphCache::~QDistanceFieldGlyphCache()':
    the destructor: Python removes its C++
    Qt3DExtras::QDistanceFieldGlyphCache by it, and has no other use for it.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 the
  compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ Qt3DExtras::QDistanceFieldGlyphCache is created at the first use,
    not by 'Qt3DExtras::QDistanceFieldGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DExtras::QDistanceFieldGlyphCache back gives a
    copy the ritual made for Python, in a new cute
    Qt3DExtras::QDistanceFieldGlyphCache.
  - Each name of Qt's Qt3DExtras::QDistanceFieldGlyphCache that has no cute
    function yet, 'derefGlyph', 'derefGlyphs', 'doubleGlyphResolution',
    'getOrCreateDistanceFieldFont', 'refGlyph', 'refGlyphs', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DExtras::QDistanceFieldGlyphCache, each
  #  a class in here as in C++.

  class Glyph(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DExtras::QDistanceFieldGlyphCache::Glyph: a
    plain Python object standing in front of one C++
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph.

    C++ hands a Qt3DExtras::QDistanceFieldGlyphCache::Glyph around as a copy,
    so every C++ Qt3DExtras::QDistanceFieldGlyphCache::Glyph behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DExtras::QDistanceFieldGlyphCache::Glyph yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's Qt3DExtras::QDistanceFieldGlyphCache::Glyph that Python can read are
    attributes, 3 in all: 'texture', 'glyphPathBoundingRect', 'texCoords';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DExtras::QDistanceFieldGlyphCache::Glyph::~Glyph()': the
      destructor: Python removes its C++
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ Qt3DExtras::QDistanceFieldGlyphCache::Glyph is created at the
      first use, not by 'Qt3DExtras::QDistanceFieldGlyphCache::Glyph(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DExtras::QDistanceFieldGlyphCache::Glyph back
      gives a copy the ritual made for Python, in a new cute
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DExtras::QDistanceFieldGlyphCache::Glyph'

    #  Qt's '~Qt3DExtras::QDistanceFieldGlyphCache::Glyph()'. Naming it makes
    #  this a value class: Python owns every C++
    #  Qt3DExtras::QDistanceFieldGlyphCache::Glyph behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache5GlyphD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DExtras::QDistanceFieldGlyphCache::Glyph,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    texture = Field()
    glyphPathBoundingRect = Field()
    texCoords = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.GET
    def _getTexture(self) -> Optional[Qt3DRender.QAbstractTexture]:
      """
      Reads Qt's data member 'Qt3DRender::QAbstractTexture *
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texture'.
      """
      #  reads the data member Qt3DRender::QAbstractTexture *
      #      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texture
      address = self.uglySide.call(
          'ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph7texture',
      )
      return Qt3DRender.QAbstractTexture._cuteAt(address)

    @glyphPathBoundingRect.GET
    def _getGlyphPathBoundingRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::glyphPathBoundingRect' in
      place: what it gives stands for the member itself, and a change made
      through it changes this Qt3DExtras::QDistanceFieldGlyphCache::Glyph. It
      keeps this object alive while it is held.
      """
      #  reads the data member QRectF
      #      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::
      #      glyphPathBoundingRect
      address = self.uglySide.call(
          'ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph21glyphPa'
          'thBoundingRect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @texCoords.GET
    def _getTexCoords(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texCoords' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DExtras::QDistanceFieldGlyphCache::Glyph. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRectF
      #      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texCoords
      address = self.uglySide.call(
          'ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph9texCoord'
          's',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.SET
    def _setTexture(self, value: Qt3DRender.QAbstractTexture) -> None:
      """
      Writes Qt's data member 'Qt3DRender::QAbstractTexture *
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texture'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
        raise TypeException(
            'texture', value, Qt3DRender.QAbstractTexture, NoneType)
      #  writes the data member Qt3DRender::QAbstractTexture *
      #      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texture
      self.uglySide.call(
          'ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph7texture',
          self._addressOf(value),
      )

    @glyphPathBoundingRect.SET
    def _setGlyphPathBoundingRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::glyphPathBoundingRect'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('glyphPathBoundingRect', value, QRectF)
      #  writes the data member QRectF
      #      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::
      #      glyphPathBoundingRect
      self.uglySide.call(
          'ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph21glyphPa'
          'thBoundingRect',
          self._valueOf(value),
      )

    @texCoords.SET
    def _setTexCoords(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texCoords'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('texCoords', value, QRectF)
      #  writes the data member QRectF
      #      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texCoords
      self.uglySide.call(
          'ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph9texCoord'
          's',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Glyph:
      """
      Gives a new Qt3DExtras::QDistanceFieldGlyphCache::Glyph made by Qt's
      copy constructor: a C++ Qt3DExtras::QDistanceFieldGlyphCache::Glyph of
      its own, which Python owns, holding what this one holds.
      """
      return QDistanceFieldGlyphCache.Glyph(self)

    def __deepcopy__(self, memo: dict) -> Glyph:
      """As '__copy__': C++ copies a Qt3DExtras::QDistanceFieldGlyphCache::Glyph whole."""
      return QDistanceFieldGlyphCache.Glyph(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QDistanceFieldGlyphCache::Glyph::Glyph()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qdistancefieldglyphcache-glyph.html
      """
      #  Qt3DExtras::QDistanceFieldGlyphCache::Glyph::Glyph()
      self._noteCreation(
          QDistanceFieldGlyphCache.Glyph, lambda: Rituals.call(
              'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache5GlyphC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDistanceFieldGlyphCache.Glyph) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QDistanceFieldGlyphCache::Glyph::Glyph(const
      Qt3DExtras::QDistanceFieldGlyphCache::Glyph &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qdistancefieldglyphcache-glyph.html

      Parameters
      ----------

      other : QDistanceFieldGlyphCache.Glyph
        Passed on as a value: Qt reads the C++
        Qt3DExtras::QDistanceFieldGlyphCache::Glyph, which stays Python's
        own.
      """
      #  Qt3DExtras::QDistanceFieldGlyphCache::Glyph::Glyph(const
      #      Qt3DExtras::QDistanceFieldGlyphCache::Glyph &other)
      self._noteCreation(
          QDistanceFieldGlyphCache.Glyph, lambda: Rituals.call(
              'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache5GlyphC1ERKS1'
              '_',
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

  #  Qt's 'QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>': the list of
  #  Qt3DExtras::QDistanceFieldGlyphCache::Glyph, which 'QList[Glyph]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  Qt3DExtras::QDistanceFieldGlyphCache::Glyph.
  QList.createKind(
      Glyph, 'value',
      make='ritual_list_make_Qt3DExtras__QDistanceFieldGlyphCache__Glyph',
      add='ritual_list_add_Qt3DExtras__QDistanceFieldGlyphCache__Glyph',
      size='ritual_list_size_Qt3DExtras__QDistanceFieldGlyphCache__Glyph',
      at='ritual_list_at_Qt3DExtras__QDistanceFieldGlyphCache__Glyph',
      drop='ritual_list_drop_Qt3DExtras__QDistanceFieldGlyphCache__Glyph',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRawFont)
  def fontKey(font: QRawFont) -> str:
    """
    Calls Qt's 'QString Qt3DExtras::QDistanceFieldGlyphCache::fontKey(const
    QRawFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdistancefieldglyphcache.html#fontKey

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DExtras::QDistanceFieldGlyphCache::fontKey(const QRawFont
    #      &font)
    return Rituals.call(
        'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache7fontKeyERK8QRawFon'
        't',
        CuteMixin._valueOf(font),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QDistanceFieldGlyphCache'

  #  Qt's '~Qt3DExtras::QDistanceFieldGlyphCache()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DExtras::QDistanceFieldGlyphCache
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QDistanceFieldGlyphCache, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rootNode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootNode.GET
  def _getM_rootNode(self) -> Optional[Qt3DCore.QNode]:
    """
    Reads Qt's data member 'Qt3DCore::QNode *
    Qt3DExtras::QDistanceFieldGlyphCache::m_rootNode'.
    """
    #  reads the data member Qt3DCore::QNode *
    #      Qt3DExtras::QDistanceFieldGlyphCache::m_rootNode
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache10m_rootNode',
    )
    return Qt3DCore.QNode._cuteAt(address)

  def rootNode(self) -> Optional[Qt3DCore.QNode]:
    """
    Calls Qt's 'Qt3DCore::QNode
    *Qt3DExtras::QDistanceFieldGlyphCache::rootNode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdistancefieldglyphcache.html#rootNode

    Returns
    -------

    Optional[Qt3DCore.QNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QNode *Qt3DExtras::QDistanceFieldGlyphCache::rootNode()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras24QDistanceFieldGlyphCache8rootNodeEv',
    )
    return Qt3DCore.QNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootNode.SET
  def _setM_rootNode(self, value: Qt3DCore.QNode) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNode *
    Qt3DExtras::QDistanceFieldGlyphCache::m_rootNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QNode, NoneType)):
      raise TypeException('m_rootNode', value, Qt3DCore.QNode, NoneType)
    #  writes the data member Qt3DCore::QNode *
    #      Qt3DExtras::QDistanceFieldGlyphCache::m_rootNode
    self.uglySide.call(
        'ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache10m_rootNode',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def setRootNode(self, rootNode: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QDistanceFieldGlyphCache::setRootNode(Qt3DCore::QNode
    *rootNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdistancefieldglyphcache.html

    Parameters
    ----------

    rootNode : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QDistanceFieldGlyphCache::setRootNode(Qt3DCore::QNode
    #      *rootNode)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache11setRootNodeEPN8Qt'
        '3DCore5QNodeE',
        self._addressOf(rootNode),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDistanceFieldGlyphCache:
    """
    Gives a new Qt3DExtras::QDistanceFieldGlyphCache made by Qt's copy
    constructor: a C++ Qt3DExtras::QDistanceFieldGlyphCache of its own, which
    Python owns, holding what this one holds.
    """
    return QDistanceFieldGlyphCache(self)

  def __deepcopy__(self, memo: dict) -> QDistanceFieldGlyphCache:
    """As '__copy__': C++ copies a Qt3DExtras::QDistanceFieldGlyphCache whole."""
    return QDistanceFieldGlyphCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QDistanceFieldGlyphCache::QDistanceFieldGlyphCache()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdistancefieldglyphcache.html
    """
    #  Qt3DExtras::QDistanceFieldGlyphCache::QDistanceFieldGlyphCache()
    self._noteCreation(QDistanceFieldGlyphCache, lambda: Rituals.call(
        'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCacheC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDistanceFieldGlyphCache) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QDistanceFieldGlyphCache::QDistanceFieldGlyphCache(const
    Qt3DExtras::QDistanceFieldGlyphCache &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qdistancefieldglyphcache.html

    Parameters
    ----------

    other : QDistanceFieldGlyphCache
      Passed on as a value: Qt reads the C++
      Qt3DExtras::QDistanceFieldGlyphCache, which stays Python's own.
    """
    #  Qt3DExtras::QDistanceFieldGlyphCache::QDistanceFieldGlyphCache(const
    #      Qt3DExtras::QDistanceFieldGlyphCache &other)
    self._noteCreation(QDistanceFieldGlyphCache, lambda: Rituals.call(
        'ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCacheC1ERKS0_',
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
  def derefGlyph(*__, **_) -> Never:
    """
    Qt's 'void Qt3DExtras::QDistanceFieldGlyphCache::derefGlyph(const
    QRawFont &font, quint32 glyph)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: member access
    into incomplete type 'DistanceFieldFont'.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QDistanceFieldGlyphCache.derefGlyph' has no cute "
        "function yet. Qt's 'void "
        "Qt3DExtras::QDistanceFieldGlyphCache::derefGlyph(const QRawFont "
        "&font, quint32 glyph)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: member "
        "access into incomplete type 'DistanceFieldFont'.")

  @staticmethod
  def derefGlyphs(*__, **_) -> Never:
    """
    Qt's 'void Qt3DExtras::QDistanceFieldGlyphCache::derefGlyphs(const
    QGlyphRun &run)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type 'DistanceFieldFont'.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QDistanceFieldGlyphCache.derefGlyphs' has no cute "
        "function yet. Qt's 'void "
        "Qt3DExtras::QDistanceFieldGlyphCache::derefGlyphs(const QGlyphRun "
        "&run)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'DistanceFieldFont'.")

  @staticmethod
  def doubleGlyphResolution(*__, **_) -> Never:
    """
    Qt's 'bool
    Qt3DExtras::QDistanceFieldGlyphCache::doubleGlyphResolution(const
    QRawFont &font)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type 'DistanceFieldFont'.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QDistanceFieldGlyphCache.doubleGlyphResolution' has no "
        "cute function yet. Qt's 'bool "
        "Qt3DExtras::QDistanceFieldGlyphCache::doubleGlyphResolution(const "
        "QRawFont &font)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'DistanceFieldFont'.")

  @staticmethod
  def getOrCreateDistanceFieldFont(*__, **_) -> Never:
    """
    Qt's 'DistanceFieldFont
    *Qt3DExtras::QDistanceFieldGlyphCache::getOrCreateDistanceFieldFont(const
    QRawFont &font)': the compiler refuses its ritual as it would be written
    here: unknown type name 'DistanceFieldFont'; did you mean
    'Qt3DExtras::DistanceFieldFont'?.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QDistanceFieldGlyphCache.getOrCreateDistanceFieldFont' "
        "has no cute function yet. Qt's 'DistanceFieldFont "
        "*Qt3DExtras::QDistanceFieldGlyphCache::getOrCreateDistanceFieldFont"
        "(const QRawFont &font)': the compiler refuses its ritual as it "
        "would be written here: unknown type name 'DistanceFieldFont'; did "
        "you mean 'Qt3DExtras::DistanceFieldFont'?.")

  @staticmethod
  def refGlyph(*__, **_) -> Never:
    """
    Qt's 'Glyph Qt3DExtras::QDistanceFieldGlyphCache::refGlyph(const QRawFont
    &font, quint32 glyph)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'refAndGetGlyph'.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QDistanceFieldGlyphCache.refGlyph' has no cute "
        "function yet. Qt's 'Glyph "
        "Qt3DExtras::QDistanceFieldGlyphCache::refGlyph(const QRawFont "
        "&font, quint32 glyph)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'refAndGetGlyph'.")

  @staticmethod
  def refGlyphs(*__, **_) -> Never:
    """
    Qt's 'QList<Glyph> Qt3DExtras::QDistanceFieldGlyphCache::refGlyphs(const
    QGlyphRun &run)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'refAndGetGlyph'.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QDistanceFieldGlyphCache.refGlyphs' has no cute "
        "function yet. Qt's 'QList<Glyph> "
        "Qt3DExtras::QDistanceFieldGlyphCache::refGlyphs(const QGlyphRun "
        "&run)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'refAndGetGlyph'.")
