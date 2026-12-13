"""CuteName is a name of Qt, of a class or an enum, as the cute side of
cutienator writes it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  Record = Dict[str, Any]


class CuteName:
  """
  A name of Qt, of a class or an enum, as the cute side of cutienator
  writes it. What the name is made of needs nothing else:

    name = CuteName()
    name.setName('QMetaObject::Connection')
    name.getParts()
    #  {'full': 'QMetaObject::Connection', 'own': 'Connection',
    #   'owner': 'QMetaObject', 'outermost': 'QMetaObject',
    #   'dotted': 'QMetaObject.Connection', 'depth': 1}
    name.getPythonName()   # 'Connection'
    name.getDottedName()   # 'QMetaObject.Connection'

  How the cute class being written names it depends on that class, and
  is asked of the 'ClassGenerator' writing it, the viewer, given with
  'setViewer': whether it has a cute class ('isCute'), how a signature
  and an annotation write it ('findClassEntry', 'findEnumEntry'), and
  where it is found ('findWhere'). What the file then needs, the
  viewer is told, as an owner to bring in.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getSpaceFolders(partName: str, spaceName: str) -> Tuple[str, ...]:
    """
    Gives the folders of the package of a namespace of Qt, inside the
    folder of the package of a part, one name for each namespace around
    the next: ('Qt',) for 'Qt' of QtCore, which is
    'cutienator/QtCore/Qt', and ('QV4', 'Heap') for 'QV4::Heap' of
    QtQml. This is the one rule of where a namespace lies (his rule of
    2026-12-13):

    - A namespace is a package, a folder with an '__init__.py', inside
      the package of what Qt writes it in.
    - A namespace that has the name of its part is the package of that
      part itself, and no folder inside it: () for 'QtConcurrent' of
      QtConcurrent, which is 'cutienator/QtConcurrent', and
      ('Render',) for 'Qt3DRender::Render' of Qt3DRender.
    - '' is no namespace: the package of the part, ().
    """
    pieces = spaceName.split('::') if spaceName else []
    if pieces and pieces[0] == partName:
      pieces = pieces[1:]
    return (*pieces,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  __qt_name__ = None  # type: Optional[str]
  __class_generator__ = None  # type: Any

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """
    Gives the full name, as Qt writes it, as 'QMetaObject::Connection'.

    Provided by you, through 'setName'.

    Raises
    ------

    MissingVariable
      'setName' has not been called.
    """
    if self.__qt_name__ is None:
      raise MissingVariable(self, '__qt_name__', str)
    return self.__qt_name__

  def getViewer(self) -> Any:
    """
    Gives the 'ClassGenerator' of the cute class the name is seen from.

    Provided by you, through 'setViewer'.

    Raises
    ------

    MissingVariable
      'setViewer' has not been called.
    """
    if self.__class_generator__ is None:
      raise MissingVariable(self, '__class_generator__', object)
    return self.__class_generator__

  def getParts(self) -> Record:
    """
    Gives what the name is made of: 'full', the name as Qt writes it;
    'own', its last name; 'owner', the class Qt writes it inside, or '';
    'outermost', the first name; 'dotted', the name as Python reaches it
    from the top of a file; 'depth', how many classes deep it stands.
    """
    full = self.getName()
    return dict(
        full=full, own=self.getPythonName(), owner=self.getOwnerName(),
        outermost=full.split('::')[0], dotted=self.getDottedName(),
        depth=full.count('::'))

  def getPythonName(self) -> str:
    """Gives the name the cute class has in Python: 'QSize' for 'QSize',
    and 'Connection' for 'QMetaObject::Connection'."""
    return self.getName().rpartition('::')[2]

  def getDottedName(self) -> str:
    """Gives the name by which Python reaches the cute class from the top
    of its file, as C++, PySide6 and PyQt have it: 'QSize' for 'QSize',
    and 'QMetaObject.Connection' for 'QMetaObject::Connection'."""
    return self.getName().replace('::', '.')

  def getOwnerName(self) -> str:
    """Gives the class Qt writes the name inside, as 'QMetaObject' for
    'QMetaObject::Connection', or '' for one written inside none."""
    return self.getName().rpartition('::')[0]

  def isNested(self) -> bool:
    """Says whether Qt writes the name inside a class, as
    'QMetaObject::Connection'. One Qt writes only inside a namespace,
    as 'Qt3DCore::QEntity', is not: it is a class of its own file."""
    return True if self.getHolderName() else False

  def getHolderName(self) -> str:
    """
    Gives the class Qt writes the name inside, the nearest: 'QMetaObject'
    for 'QMetaObject::Connection', 'Qt3DCore::QTransform' for a class
    inside that one; '' for a name Qt writes inside no class, as
    'QSize', 'Qt3DCore::QEntity' or 'QV4::Heap::Base'. What is a class
    is asked of the tree, through the viewer.
    """
    pieces = self.getName().split('::')
    for depth in range(len(pieces) - 1, 0, -1):
      if self.getViewer()._isClassName('::'.join(pieces[:depth])):
        return '::'.join(pieces[:depth])
    return ''

  def getTopClassName(self) -> str:
    """
    Gives the class whose file holds the cute class of the name: the
    outermost class Qt writes it inside, as 'QMetaObject' for
    'QMetaObject::Connection', or the name itself for one Qt writes
    inside no class, as 'QSize' or 'Qt3DCore::QEntity'.
    """
    pieces = self.getName().split('::')
    for depth in range(1, len(pieces)):
      if self.getViewer()._isClassName('::'.join(pieces[:depth])):
        return '::'.join(pieces[:depth])
    return self.getName()

  def getSpaceName(self) -> str:
    """Gives the namespace Qt writes the name inside, as 'Qt3DCore' for
    'Qt3DCore::QEntity' and 'QV4::Heap' for 'QV4::Heap::Base'; '' for a
    name inside no namespace."""
    return self.getTopClassName().rpartition('::')[0]

  def getLocalName(self) -> str:
    """Gives the name by which the file of its top class reaches the cute
    class: its dotted name without its namespace, as 'QEntity' for
    'Qt3DCore::QEntity' and 'QMetaObject.Connection' for
    'QMetaObject::Connection'."""
    spaceName = self.getSpaceName()
    local = self.getName()[len(spaceName) + 2:] if spaceName else (
        self.getName())
    return local.replace('::', '.')

  def isCute(self) -> bool:
    """Says whether the name, seen from the part of the viewer, stands
    for a class that has, or is about to get, a cute class."""
    return self.getViewer()._isCute(self.getName())

  def _findClosedReason(self) -> Optional[str]:
    """
    Gives the reason a function naming this class is no gap, when the
    class has no cute class because Qt keeps it out of its public API
    (see 'DependencyTree.isPublicClass'); cutienator covers that alone
    (his decision of 2026-12-08). None for any other class with no
    cute class, and for a name that is no class of the tree.
    """
    viewer = self.getViewer()
    tree, partName = viewer.getDependencyTree(), viewer.getPartName()
    try:
      public = tree.isPublicClass(self.getName(), partName)
    except LookupError:
      return None
    if public:
      return None
    infoSpec = """not a gap: names '%s', which Qt keeps out of its public
    API, and cutienator covers that alone"""
    return ' '.join((infoSpec % self.getName()).split())

  def findClassEntry(self) -> Optional[Record]:
    """
    Says how the body of the viewer names the cute class of the class
    of Qt this name stands for.

    Returns
    -------

    Optional[Record]
      None for a class that has no cute class. Else 'entry': what
      stands for it in a signature, as 'THIS' or 'QEvent'; 'name': how
      an annotation writes it; 'late': whether it is a late class;
      'bring': the class whose file holds it, or ''; 'hint': the class
      a type checker has to be shown for the annotation, or '';
      'holder': what a function writes to reach the class. Or the
      reason, in words, when the class cannot be named from here.
    """
    viewer, otherName = self.getViewer(), self.getName()
    className = viewer.getClassName()
    if otherName == className:
      name = viewer.getLocalName()
      return dict(
          entry='THIS', name=name, late=False, bring='', hint='',
          holder=name)
    if not self.isCute():
      return self._findClosedReason()
    mine = viewer.getCuteName().getTopClassName()
    theirs = self.getTopClassName()
    if className.startswith('%s::' % otherName):
      #  A class this one is written inside is made after it, in this
      #  very file, so it waits and nothing is brought in for it.
      if self.isNested():
        return 'names a class it is written two deep inside'
      local = self.getLocalName()
      return dict(
          entry=local, name=local, late=True, bring='', hint='',
          holder=local)
    if not self.isNested() and self.getSpaceName():
      return self._findSpacedEntry()
    ownerName = self.getHolderName()
    if not ownerName:
      #  A class this one is not built on is a late class: its file is
      #  brought in by the program that uses it, not by this one. A
      #  class that holds an enum or a class this one names is brought
      #  in for that already.
      late = otherName not in viewer._getBuiltOn() and (
          otherName not in (viewer.__owner_classes__ or ()))
      if mine == theirs:
        late = True
      return dict(
          entry=otherName, name=otherName, late=late, bring=otherName,
          hint=otherName, holder=otherName)
    name = self.getPythonName()
    dotted = self.getDottedName()
    if ownerName == className:
      #  A class written inside this one stands in the body under its
      #  own name. A function reaches it through the class.
      return dict(
          entry=name, name=name, late=False, bring='', hint='',
          holder=dotted)
    if mine == theirs:
      #  Written inside the same class as this one, beside it or deeper:
      #  a class body does not see the names of the body around it.
      infoSpec = """names '%s', which stands beside this class inside
      '%s' and cannot be named from here"""
      return ' '.join((infoSpec % (otherName, mine)).split())
    top = self.getTopClassName()
    pieces = otherName.split('::')
    for depth in range(top.count('::') + 1, len(pieces)):
      if not viewer._isCute('::'.join(pieces[:depth])):
        return None
    #  A class written inside another class is reached through that
    #  class, as Qt writes it, so the file of that class is brought in.
    viewer._note('owners', theirs)
    return dict(
        entry=dotted, name=dotted, late=False, bring='', hint='',
        holder=dotted)

  def _findSpacedEntry(self) -> Any:
    """
    Says how the body of the viewer names the cute class of a class Qt
    writes inside a namespace and no class, as 'Qt3DCore::QEntity': by
    the name Python reaches it by, 'Qt3DCore.QEntity', through the
    package of its namespace, which the file brings in at its top.
    Bringing in that package brings in no file of a class. A class this
    one is not built on waits in its signatures, as 'WAIT' names it
    right there, 'WAIT['Qt3DCore.QEntity']', since no line of a class
    body can bind a dotted name.
    """
    viewer, otherName = self.getViewer(), self.getName()
    dotted = self.getDottedName()
    builtOn = otherName in viewer._getBuiltOn()
    if not builtOn:
      viewer._note('top', 'WAIT')
    entry = dotted if builtOn else "WAIT['%s']" % (
        viewer.getWaitKeyOf(otherName))
    return dict(
        entry=entry, name=dotted, late=False, bring=otherName, hint='',
        holder=dotted)

  def findEnumEntry(self, flags: bool) -> Optional[Record]:
    """
    Says how the body of the viewer names the class of the enum of Qt
    this name stands for, as 'Qt::WindowType'.

    Parameters
    ----------

    flags : bool
      Whether the combinations of the enum are meant, which Qt names
      apart, as 'Qt::WindowFlags'.

    Returns
    -------

    Optional[Record]
      None for an enum the body cannot name. Else 'entry': the class as
      a signature writes it, as 'Qt.WindowFlags' or 'QPalette.ColorRole';
      'shown': the class as an annotation writes it, as
      'QPalette.ColorRole'; 'owner': the class it is reached through,
      or '' for an enum of a namespace, as 'Qt' or 'QSsl', for an enum
      of the class being written and for one brought in from its own
      file; 'generator': the 'EnumGenerator' of the enum.
    """
    viewer, enumName = self.getViewer(), self.getName()
    tree = viewer.getDependencyTree()
    try:
      record = tree.getEnumRecord(enumName, viewer.getPartName())
    except ValueError:
      return None
    generator = viewer._getEnumGenerator(enumName)
    if generator.findRefusal() is not None:
      return None
    ownName, ownerName = record['ownName'], record['ownerName']
    if flags:
      flagsName = generator.getFlagsName()
      if flagsName is None:
        return None
      #  The name of the combinations is bound beside the enum only where
      #  the class or namespace of the enum declares it; else the class
      #  of the enum stands for them, as it does for its combinations.
      if flagsName.rpartition('::')[0] == ownerName:
        ownName = flagsName.rpartition('::')[2]
    if ownerName == viewer.getClassName():
      return dict(
          entry=ownName, shown=ownName, owner='', generator=generator,
          own=True)
    if not ownerName:
      if record['insideClass']:
        return None
      #  An enum Qt writes at the top of a part, inside no class and no
      #  namespace, as 'QtMsgType': the package of the part holds it, as
      #  'TopEnumGenerator' writes it, and the file asks that part for it
      #  at its top, as it asks for a namespace.
      viewer._note('namespace', '%s:%s' % (record['partName'], ownName))
      return dict(
          entry=ownName, shown=ownName, owner='', generator=generator)
    if not record['insideClass']:
      #  An enum Qt writes in a namespace, as 'Qt::AlignmentFlag' or
      #  'QSsl::SslProtocol': the package of that namespace in the part
      #  the enum lies in holds it, and the file asks that part for the
      #  namespace at its top, as 'QSsl.SslProtocol'.
      viewer._note('namespace', '%s:%s' % (
          record['partName'], ownerName.split('::')[0]))
      entry = '%s.%s' % (ownerName.replace('::', '.'), ownName)
      return dict(entry=entry, shown=entry, owner='', generator=generator)
    if not viewer._isCute(ownerName):
      return None
    className = viewer.getClassName()
    ownerTop = viewer.getCuteName(ownerName).getTopClassName()
    if ownerTop == viewer.getCuteName().getTopClassName():
      #  An enum of the class this one is written inside, or of a class
      #  beside it: a class body does not see the names of the body
      #  around it, and that class is not made yet.
      return None
    #  The enum stands inside its class, as Qt writes it, so the file of
    #  that class is brought in for it.
    viewer._note('owners', ownerTop)
    entry = '%s.%s' % (viewer.getDottedName(ownerName), ownName)
    return dict(
        entry=entry, shown=entry, owner=ownerName, generator=generator)

  def findWhere(self, how: str) -> Optional[str]:
    """
    Says where the cute class or enum this name stands for is found,
    when Qt hands it to a function as 'how' says, as 'QtGui:QPaintEvent'
    or 'QtCore:Qt.FocusPolicy', for the function that receives it from
    C++. Gives '' for a number and for text, the type of C for a number
    Qt hands to change, as 'int', and None when there is no cute class
    or enum for it.
    """
    viewer, what = self.getViewer(), self.getName()
    if how in ('number', 'nothing', 'text', 'text reference'):
      return ''
    if how == 'number reference':
      #  The type of C of the number, which Python reads and writes it
      #  by; see 'ReferenceExpert.handOver'.
      return what
    #  The combinations of an enum are values of the class of the enum.
    listed = how in ('enum', 'flags')
    holder = what.rpartition('::')[0] if listed else what
    if listed and not viewer._isClassName(holder):
      #  An enum of a namespace, as 'QSsl::SslProtocol', lies in the
      #  package of that namespace in the part of the enum.
      try:
        record = viewer.getDependencyTree().getEnumRecord(
            what, viewer.getPartName())
      except ValueError:
        return None
      if record['insideClass']:
        return None
      if viewer._getEnumGenerator(what).findRefusal() is not None:
        return None
      #  An enum of a namespace, or one at the top of a part, inside no
      #  namespace, as 'QtMsgType', which the package of the part holds.
      return '%s:%s' % (record['partName'], what.replace('::', '.'))
    if not viewer._isCute(holder):
      return None
    if not listed and not self.isCute():
      return None
    partName = viewer.getPartName(
        viewer.getCuteName(holder).getTopClassName())
    return '%s:%s' % (partName, what.replace('::', '.'))


  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setName(self, qtName: str) -> None:
    """
    Sets the full name, as Qt writes it, as 'QMetaObject::Connection'.

    Raises
    ------

    TypeException
      The name is not a text.
    """
    if not isinstance(qtName, str):
      raise TypeException('qtName', qtName, str)
    self.__qt_name__ = qtName

  def setViewer(self, viewer: Any) -> None:
    """Sets the 'ClassGenerator' of the cute class the name is seen
    from."""
    self.__class_generator__ = viewer
