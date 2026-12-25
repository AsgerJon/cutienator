"""
GlUgly is the Ugly of an object whose functions call OpenGL: it looks first
whether they can.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import functools
import re
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from . import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, FrozenSet, Optional, Set, Tuple

  Look = Optional[Tuple[Callable, FrozenSet[int], Optional[str]]]


class GlUgly(Ugly):
  """
  Stands for one C++ object whose functions call OpenGL, as a
  QOpenGLFunctions_4_5_Core or a QOpenGLTexture.

  Such a function calls OpenGL through addresses Qt has looked up in a
  QOpenGLContext. Many of them do not look whether the object has any, and
  none whether a context is current: called on an object that was never made
  ready, or with no current context, it ends the program. So 'call', which
  every one of the thousands of these functions goes through, asks a ritual
  of C++ first ('callAt'), and raises 'RuntimeError', saying what is missing,
  before anything reaches OpenGL. That ritual is asked straight, without
  what 'Rituals.callFrom' does around a call, so it costs a small part of
  what the call itself does. What makes an object that needs a context
  before there is one calls 'needContext'.

  A cute class says in '__ugly_class__' that its objects are stood for by
  one of these; see 'CuteMixin._createUgly'.

  Which functions are looked at, and what of the answer they are refused
  for, is in '__gl_rules__'. The answers:

  - 0: OpenGL can be called.
  - 1: the object was never made ready, by 'initializeOpenGLFunctions' or
    'create', or has nothing of OpenGL any more.
  - 2: no context is current on this thread.
  - 3: both of these.
  - 4: the object was made ready in a context that shares nothing with the
    current one, and may be gone, and the addresses with it.
  - 8: the context the object belongs to is gone, and the object with it;
    see 'setContext'. Or the context it was made in is, or each sharing with
    that one, as that of a QOpenGLTexture, and with it what the object calls
    OpenGL through; see '_noteMade'.
  - 10: as 8, and no context is current either.
  - 16: a QOpenGLTextureBlitter that was made and destroyed, which Qt cannot
    make again.
  - 32: a QOpenGLTimeMonitor whose timers all have a sample, where Qt would
    read past them for the next one.
  - 64: a QOpenGLTimeMonitor with no sample yet, where Qt would read before
    its timers for the last one.

  A function of Qt that looks itself whether the object was made ready is
  refused for no more than a context missing: it does nothing, or gives
  False, for an object that was not, as in C++. One that makes the object
  itself, as 'setWrapMode' of a QOpenGLTexture does, needs no more than a
  context either.

  Two more looks. A function of a QOpenGLFunctions is looked for in the
  current context, once for each object: Qt calls through nothing where the
  context has it not; see '_needFunction'. And the removal of a C++ object
  Python owns, whose destructor asks OpenGL as well, as that of a
  QOpenGLTexture: where it cannot, the C++ object is left as it is; see
  '_remove' and 'askBefore'. A QObject is removed by Qt, and looks itself:
  see 'cuteLeave' in the ritual files of the two timers.

  Written by hand on 2026-12-22 (the ledger's P207 and P217).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def needContext(function: str) -> None:
    """
    Raises where no context is current on this thread, for what calls
    OpenGL with no C++ object to ask: a constructor or a static function.

    Parameters
    ----------

    function : str
      The class or the function, for the words of the error.

    Raises
    ------

    RuntimeError
      No context is current on this thread.
    """
    if Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext14currentContextEv') is None:
      info = GlUgly.__no_context__ % function
      raise RuntimeError(' '.join(info.split()))

  @classmethod
  def _createLook(cls, ritualName: str) -> Look:
    """
    Finds how a ritual is looked at, notes it for the next call, and gives
    it: the function of C asking C++, the answers the ritual is refused for,
    and what '_noteMade' notes after it, or None; None alone for a ritual
    that is not looked at. The ritual asking C++ is run once through
    'Rituals.callFrom', on no object, which raises where this machine has it
    not.

    Parameters
    ----------

    ritualName : str
      The name of the ritual about to be run.
    """
    found = None
    for partName, className, pattern, refused, noting in cls.__gl_rules__:
      if re.match(r'ritual_([a-z]+_)?ZNK?(%s)$' % pattern, ritualName):
        lookName = 'ritual_cute_gl_look_%s' % className
        Rituals.callFrom(partName, lookName, None, None)
        asking = getattr(Rituals.getOpened(partName), lookName)
        found = asking, frozenset(refused), noting
        break
    cls.__gl_looks__[ritualName] = found
    return found

  @staticmethod
  def _isRefused(
      ritualName: str,
      address: int,
      watcher: Optional[int],
  ) -> bool:
    """
    Says whether a ritual cannot call OpenGL on a C++ object now, for one
    that raises nothing: a removal.

    Parameters
    ----------

    ritualName : str
      The name of the ritual.

    address : int
      The address of the C++ object.

    watcher : Optional[int]
      Where the C++ QPointer watching the context it was made in is, or None
      for one that was never made.
    """
    try:
      found = GlUgly.__gl_looks__[ritualName]
    except KeyError:
      found = GlUgly._createLook(ritualName)
    return found is not None and (
        found[0](int(address), watcher) in found[1])

  @staticmethod
  def _remove(
      partName: str,
      ritualName: str,
      address: int,
      watched: Set[int],
  ) -> None:
    """
    Removes the C++ object of a GlUgly that went, as '_release' of 'Ugly'
    has it, by the ritual of its destructor; or leaves it as it is where that
    would ask a context that is gone, as '~QOpenGLTexture()' does where
    another one is current. What it had of OpenGL went with its context.

    Parameters
    ----------

    partName : str
      The part of Qt the ritual is of.

    ritualName : str
      The ritual of the destructor.

    address : int
      The address of the C++ object.

    watched : Set[int]
      The '__gl_watched__' of the GlUgly.
    """
    watcher = next(iter(watched), None)
    if not GlUgly._isRefused(ritualName, address, watcher):
      Rituals.callFrom(partName, ritualName, address)

  @staticmethod
  def _removeAfter(remove: Callable, other: GlUgly, ritualName: str) -> None:
    """
    Removes the C++ object of a GlUgly that went, by 'remove', unless its
    destructor runs a function of the C++ object of 'other' that cannot call
    OpenGL now, that of 'ritualName'; see 'askBefore'.
    """
    if not GlUgly._isRefused(
        ritualName, other.__cpp_address__, other.__gl_watcher__):
      remove()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  For the functions of each kind: the part of Qt, and the end of the name
  #  of the ritual, as that of 'ritual_cute_gl_look_QOpenGLTexture', which
  #  says whether they can call OpenGL; what the names of their rituals are
  #  like, without 'ritual_ZN'; the answers they are refused for; and what is
  #  noted after one that can make the object, or is handed one made
  #  elsewhere: the 'context' it was made in, or the 'group' of contexts
  #  sharing with that one where all of them do for it; see '_noteMade'. Or
  #  'function' for one that is looked for in the current context, and 'anew'
  #  for what has each looked for again; see '_needFunction'.
  __gl_rules__ = (
      #  'initializeOpenGLFunctions' looks the addresses up in the current
      #  context, in the place of those of another one as well.
      ('QtGui', 'QOpenGLFunctions',
       r'16QOpenGLFunctions25initializeOpenGLFunctionsEv', (2, 3, 8),
       'anew'),
      #  These two give nothing for an object never made ready.
      ('QtGui', 'QOpenGLFunctions',
       r'16QOpenGLFunctions\d+(openGLFeatures|hasOpenGLFeature)E.*',
       (2, 4, 8), None),
      ('QtGui', 'QOpenGLFunctions',
       r'\d+QOpenGL(Extra)?Functions\d+gl[A-Z].*', (1, 2, 3, 4, 8),
       'function'),
      #  The classes of one version of OpenGL. An object made ready once
      #  says so without a context.
      ('QtOpenGL', 'QAbstractOpenGLFunctions',
       r'\d+QOpenGLFunctions_\w+25initializeOpenGLFunctionsEv', (3, 8),
       None),
      ('QtOpenGL', 'QAbstractOpenGLFunctions',
       r'\d+QOpenGLFunctions_\d_\d(_Core|_Compatibility)?\d+gl[A-Z].*',
       (1, 2, 3, 8), None),
      #  What takes a location, or a matrix by a name, and what is of the
      #  program OpenGL uses now.
      ('QtOpenGL', 'QOpenGLShaderProgram',
       r'20QOpenGLShaderProgram\d+('
       r'((setUniformValue(Array)?|setAttribute(Value|Array|Buffer)|'
       r'(en|dis)ableAttributeArray)Ei.*)|'
       r'(setUniformValueEPKcRK(10QMatrix4x4|14QGenericMatrix\w+))|'
       r'((release|maxGeometryOutputVertices|setPatchVertexCount|'
       r'patchVertexCount)E.*))', (1, 2, 3), 'context'),
      #  What makes the program. What adds the source of a shader is refused
      #  for a kind of shader Qt asks the context for, or keeps for later;
      #  see '_refuse'.
      ('QtOpenGL', 'made_QOpenGLShaderProgram',
       r'20QOpenGLShaderProgram\d+(create|programId)Ev', (), 'context'),
      ('QtOpenGL', 'made_QOpenGLShaderProgram',
       r'20QOpenGLShaderProgram\d+add(Cacheable)?ShaderFromSource\w+',
       (2, 3, 10), 'context'),
      ('QtOpenGL', 'made_QOpenGLShaderProgram',
       r'20QOpenGLShaderProgram\d+(addShader|bindAttributeLocation)E.*',
       (2, 10), 'context'),
      #  What looks for a program itself.
      ('QtOpenGL', 'made_QOpenGLShaderProgram',
       r'20QOpenGLShaderProgram\d+(link|bind|(uniform|attribute)Location|'
       r'removeShader|removeAllShaders|setUniformValue(Array)?|'
       r'setAttribute(Value|Array|Buffer)|(en|dis)ableAttributeArray)E.*',
       (2, 10), None),
      ('QtOpenGL', 'made_QOpenGLShaderProgram',
       r'20QOpenGLShaderProgram\d+\w+LevelsE.*', (2, 8, 10), None),
      ('QtOpenGL', 'QOpenGLShader',
       r'13QOpenGLShader\d+(compileSource\w+|sourceCode)E.*', (2,), None),
      #  A texture is made by 'create', and by what sets something of it.
      #  What binds it is not, nor what hands it pixels, but for a QImage;
      #  that for a face of a cube looks whether it has room for them.
      ('QtOpenGL', 'QOpenGLTexture',
       r'14QOpenGLTexture\d+(bind|release|isBound|generateMipMaps)E.*',
       (1, 2, 3, 8, 10), 'context'),
      ('QtOpenGL', 'QOpenGLTexture',
       r'14QOpenGLTexture\d+set(Compressed)?DataE'
       r'(i*(NS_11PixelFormatE|PKv)|i{8}NS_11CubeMapFaceE).*',
       (1, 2, 3, 8, 10), 'context'),
      #  'setSize' sets the wrap mode for some sizes; see '_refuse'.
      ('QtOpenGL', 'QOpenGLTexture',
       r'14QOpenGLTexture\d+(setSize|'
       r'setMip(BaseLevel|MaxLevel|LevelRange)|setSwizzleMask|'
       r'setDepthStencilMode|setComparison(Function|Mode)|'
       r'set(Mini|Magni)ficationFilter|setMinMagFilters|'
       r'setMaximumAnisotropy|setWrapMode|setBorderColor|'
       r'set(Minimum|Maximum)LevelOfDetail|setLevelOfDetailRange|'
       r'setLevelofDetailBias)E.*', (2, 3, 8, 10), 'context'),
      ('QtOpenGL', 'QOpenGLTexture',
       r'14QOpenGLTexture\d+(setData|setCompressedData|allocateStorage|'
       r'createTextureView)E.*', (2, 8, 10), 'context'),
      #  Without a context 'destroy' only warns, and so does the destructor.
      #  One made of a QImage has its context from the start.
      ('QtOpenGL', 'QOpenGLTexture',
       r'14QOpenGLTextureD1Ev', (8,), 'context'),
      ('QtOpenGL', 'QOpenGLTexture',
       r'14QOpenGLTexture7destroyEv', (8,), 'context'),
      ('QtOpenGL', 'QOpenGLTexture',
       r'14QOpenGLTexture\d+(create|setFormat|setMipLevels|setLayers|'
       r'setSamples|setFixedSamplePositions)E.*', (), 'context'),
      ('QtOpenGL', 'QOpenGLBuffer', r'13QOpenGLBuffer4readE.*', (1, 2, 3),
       None),
      ('QtOpenGL', 'QOpenGLBuffer',
       r'13QOpenGLBuffer\d+(write|allocate|size|map|mapRange|unmap)E.*|'
       r'13QOpenGLBuffer7releaseEv', (2,), None),
      ('QtOpenGL', 'QOpenGLFramebufferObject',
       r'24QOpenGLFramebufferObject18addColorAttachmentE.*', (1, 2, 3),
       None),
      ('QtOpenGL', 'QOpenGLVertexArrayObject',
       r'24QOpenGLVertexArrayObject\d+(bind|release)Ev', (2, 8, 10),
       'context'),
      ('QtOpenGL', 'QOpenGLVertexArrayObject',
       r'24QOpenGLVertexArrayObject\d+(create|destroy)Ev', (), 'context'),
      #  Making a Binder calls 'create' and 'bind' of the object it is
      #  handed: 'create' makes one whose context is gone anew.
      ('QtOpenGL', 'QOpenGLVertexArrayObject',
       r'24QOpenGLVertexArrayObject6BinderC1EPS_', (2, 10), 'context'),
      ('QtOpenGL', 'QOpenGLTextureBlitter',
       r'21QOpenGLTextureBlitter4blitE.*', (1, 2, 3, 8, 10, 16), None),
      ('QtOpenGL', 'QOpenGLTextureBlitter',
       r'21QOpenGLTextureBlitter\d+(bind|release)E.*', (2, 8, 10, 16), None),
      ('QtOpenGL', 'QOpenGLTextureBlitter',
       r'21QOpenGLTextureBlitter6createEv', (16,), 'group'),
      ('QtOpenGL', 'QOpenGLTimerQuery',
       r'17QOpenGLTimerQuery\d+(begin|end|recordTimestamp|waitForTimestamp|'
       r'isResultAvailable|waitForResult)Ev', (1, 2, 3), None),
      ('QtOpenGL', 'QOpenGLTimeMonitor',
       r'18QOpenGLTimeMonitor12recordSampleEv', (1, 2, 3, 32), None),
      ('QtOpenGL', 'QOpenGLTimeMonitor',
       r'18QOpenGLTimeMonitor17isResultAvailableEv', (1, 2, 3, 64), None),
      ('QtOpenGL', 'QOpenGLTimerQuery',
       r'17QOpenGLTimerQuery7destroyEv', (2,), None),
      ('QtOpenGL', 'QOpenGLTimeMonitor',
       r'18QOpenGLTimeMonitor7destroyEv', (2,), None),
  )
  #  What '_createLook' found for each ritual run so far.
  __gl_looks__ = dict()  # type: Dict[str, Look]
  #  Each GlUgly whose C++ object belongs to a context, for as long as it
  #  lives; see 'setContext' and 'endContext'.
  __gl_given__ = weakref.WeakSet()
  #  What is said where no context is current.
  __no_context__ = """'%s' calls OpenGL, and no QOpenGLContext is current on
  this thread: make one current first, by its 'makeCurrent', or that of a
  QOpenGLWidget or a QOpenGLWindow."""
  #  'QOpenGLTexture::TargetRectangle'.
  __gl_rectangle__ = 0x84F5

  #  Fallback Variables

  #  Private Variables
  #  The Ugly of the QOpenGLContext the C++ object belongs to; see
  #  'setContext'.
  __gl_context__ = None  # type: Optional[Ugly]
  #  Where the C++ QPointer watching that context is, or the context the C++
  #  object was made in, or its group; None for one never made. And what
  #  removes the QPointer of the latter; see '_noteMade'.
  __gl_watcher__ = None  # type: Optional[int]
  __gl_unwatch__ = None  # type: Optional[Callable]
  #  Where the QPointer '_noteMade' made is, alone in a set, or an empty one
  #  for none. The removal of a C++ object Python owns holds the set as well,
  #  and asks the QPointer after this GlUgly went; it goes with the set.
  __gl_watched__ = None  # type: Optional[Set[int]]
  #  The rituals whose functions of OpenGL were looked for and found; see
  #  '_needFunction'.
  __gl_found__ = None  # type: Optional[Set[str]]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isGone(self) -> bool:
    """
    Says whether Qt has removed the C++ object: one that belongs to a
    context goes with it. See 'Ugly.isGone'.
    """
    if self.__gl_context__ is None:
      return Ugly.isGone(self)
    return self.__gl_context__.isGone()

  def getAddress(self) -> int:
    """
    Gives where the C++ object is in memory, as 'Ugly.getAddress'.

    Raises
    ------

    RuntimeError
      As there; for one that went with its context, with what to do.
    """
    try:
      return Ugly.getAddress(self)
    except RuntimeError:
      if self.__gl_context__ is None or not self.isGone():
        raise
    infoSpec = """The C++ object at %s belonged to a QOpenGLContext that is
    gone, and went with it: ask the current context for its own."""
    info = infoSpec % hex(self.__cpp_address__)
    raise RuntimeError(' '.join(info.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setContext(self, context: Ugly) -> None:
    """
    Tells this GlUgly that its C++ object belongs to a QOpenGLContext,
    which removes it as it goes itself, as the one 'functions()' of a
    context gives.

    Parameters
    ----------

    context : Ugly
      The Ugly of the context, whose C++ object Qt watches.

    Raises
    ------

    TypeException
      'context' is no 'Ugly'.

    RuntimeError
      Qt does not watch the C++ object of 'context', so nobody can tell
      when it goes.
    """
    if not isinstance(context, Ugly):
      raise TypeException('context', context, Ugly)
    if not context.isWatched():
      infoSpec = """The C++ object at %s is not watched by Qt, so nobody can
      tell when it goes, and what belongs to it."""
      info = infoSpec % hex(context.getAddress())
      raise RuntimeError(' '.join(info.split()))
    self.__gl_context__ = context
    self.__gl_watcher__ = context.__watcher_address__
    GlUgly.__gl_given__.add(self)

  def setDeleteRitual(self, ritualName: str) -> None:
    """
    As 'Ugly.setDeleteRitual'. A destructor that asks OpenGL is looked at
    first, as each function is; see '_remove'. And one that has something of
    OpenGL already, as a QOpenGLTexture made of a QImage, is of the context
    current now.
    """
    Ugly.setDeleteRitual(self, ritualName)
    address = self.getAddress()
    look = self._look(address, ritualName, ())
    if look is not None:
      self._noteMade(look, address)
    if GlUgly.__gl_looks__[ritualName] is None:
      return
    if self.__gl_watched__ is None:
      self.__gl_watched__ = set()
    self.__removal__['remove'] = functools.partial(
        GlUgly._remove, self.__part_name__, ritualName, address,
        self.__gl_watched__)

  def askBefore(self, other: GlUgly, ritualName: str) -> None:
    """
    Tells this GlUgly that the destructor of its C++ object, which Python
    owns, runs a function of the QObject of 'other', as '~Binder()' runs
    'release' of the QOpenGLVertexArrayObject it binds. Where that cannot
    call OpenGL, or Qt has removed that QObject, this C++ object is left as
    it is. See 'Ugly.readFrom'.

    Parameters
    ----------

    other : GlUgly
      The Ugly of the QObject.

    ritualName : str
      The ritual of the function.
    """
    self.readFrom(other)
    self.__removal__['remove'] = functools.partial(
        GlUgly._removeAfter, self.__removal__['remove'], other, ritualName)

  @classmethod
  def endContext(cls, context: Ugly, reason: str) -> None:
    """
    Tells each GlUgly whose C++ object belongs to a QOpenGLContext that Qt
    has removed it, with the context staying, as 'create' of a context
    created before does. From here on each is as after 'Ugly.endLoan'.

    Parameters
    ----------

    context : Ugly
      The Ugly of the context.

    reason : str
      As for 'Ugly.setEmptied'.
    """
    for ugly in list(cls.__gl_given__):
      if ugly.__gl_context__ is context:
        cls.__gl_given__.discard(ugly)
        ugly.__gl_context__ = ugly.__gl_watcher__ = None
        ugly.endLoan(reason)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteMade(self, look: Look, address: int) -> None:
    """
    Notes the context current now as the one the C++ object was made in,
    where 'look', what '_createLook' gave for the ritual that ran, says that
    OpenGL can be called on it. A QPointer of C++ watches that context from
    here on, which each look is handed: a QOpenGLTexture and a
    QOpenGLVertexArrayObject call OpenGL through what their context has, and
    a QOpenGLTextureBlitter through what its group has, and Qt does not look
    whether that is gone. A QOpenGLShaderProgram cannot be asked without a
    context whether it was made, nor a QOpenGLTextureBlitter whether it was
    destroyed, so what was noted here says it.
    """
    if look[0](int(address), None):
      return
    watched = Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext14currentContextEv')
    if look[2] == 'group':
      watched = Rituals.callFrom(
          'QtGui', 'ritual_ZNK14QOpenGLContext10shareGroupEv', watched)
    watcher = Rituals.callFrom('QtCore', self.__watch_make_ritual__, watched)
    before = self.__gl_unwatch__
    if self.__gl_watched__ is None:
      self.__gl_watched__ = set()
    self.__gl_unwatch__ = weakref.finalize(
        self.__gl_watched__, Rituals.callFrom, 'QtCore',
        self.__watch_drop_ritual__, watcher)
    self.__gl_unwatch__.atexit = False
    self.__gl_watched__.clear()
    self.__gl_watched__.add(watcher)
    self.__gl_watcher__ = watcher
    if before is not None:
      #  The object was destroyed and made anew.
      before()

  @staticmethod
  def _refuse(
      address: int,
      ritualName: str,
      answer: int,
      args: Tuple[Any, ...],
  ) -> None:
    """
    Raises what 'callAt' says of an answer of C++, naming the function; or
    does nothing for three calls that never reach OpenGL. The location -1 is
    that of no uniform and no attribute, and Qt does nothing for it, but for
    a matrix. The source of a shader of vertices or fragments that is not
    kept for later ('Cacheable') is only refused by Qt, with False: it asks
    no context for those two. And 'setSize' of a QOpenGLTexture without a
    context only notes a size whose numbers are powers of two, or that of a
    rectangle; for any other it sets the wrap mode too, through nothing.
    """
    cls, name, rest = GlUgly._namesIn(ritualName)
    if cls == 'QOpenGLShaderProgram' and args:
      if name.startswith('addShaderFrom') and not args[0] & 0x3C:
        return
      if args[0] == -1 and re.match(
          r'Ei(?!RK10QMatrix4x4|RK14QGenericMatrix)', rest) and (
          name != 'setPatchVertexCount'):
        return
    if name == 'setSize' and answer in (2, 3):
      target = Rituals.callFrom(
          'QtOpenGL', 'ritual_ZNK14QOpenGLTexture6targetEv', address)
      if target == GlUgly.__gl_rectangle__ or not any(
          side & (side - 1) for side in args):
        return
    if answer & 2:
      infoSpec = GlUgly.__no_context__
    elif answer == 16:
      infoSpec = """'%s' was called on an object its 'destroy' has ended: Qt
      cannot make that one again. Make a new one."""
    elif answer == 32:
      infoSpec = """'%s' was called with a sample in every timer, and Qt
      would read past them: call 'reset' before a new round, or
      'setSampleCount' and 'create' for more timers."""
    elif answer == 64:
      infoSpec = """'%s' was called before any sample, and Qt would read
      before the timers for the last one: call 'recordSample' first."""
    elif answer == 8:
      infoSpec = """'%s' was called on an object made in a QOpenGLContext
      that is gone, and what it calls OpenGL through went with it: make a
      new one while a context is current."""
    elif answer == 4:
      infoSpec = """'%s' was called on an object made ready in another
      QOpenGLContext, which shares nothing with the current one or is gone:
      call its 'initializeOpenGLFunctions' again."""
    elif cls == 'QOpenGLShaderProgram':
      infoSpec = """'%s' was called on a program OpenGL has none for: it was
      used first while no QOpenGLContext was current, or its context is
      gone. Make a new one while a context is current."""
    elif cls == 'QOpenGLFramebufferObject':
      infoSpec = """'%s' was called on a framebuffer OpenGL has none for, as
      its 'isValid' says: OpenGL refused it as it was made, or its context
      is gone. Make a new one while a context is current."""
    elif 'Functions' in cls:
      infoSpec = """'%s' was called on an object that has no function of
      OpenGL yet: call its 'initializeOpenGLFunctions' first, while a
      QOpenGLContext is current. One of a version of OpenGL gives False
      there where the context has not that version."""
    else:
      infoSpec = """'%s' was called on an object OpenGL has nothing for: call
      its 'create' first, while a QOpenGLContext is current, and look what
      that gives."""
    info = infoSpec % ('%s.%s' % (cls, name))
    raise RuntimeError(' '.join(info.split()))

  def _needFunction(self, ritualName: str) -> None:
    """
    Raises for a function of a QOpenGLFunctions the current context has not,
    as 'glDispatchCompute' of an OpenGL before 4.3 on macOS and Windows,
    which Qt would call through nothing. Each is looked for at its first
    call, and again after 'initializeOpenGLFunctions'.

    Raises
    ------

    RuntimeError
      The context has it not.
    """
    if self.__gl_found__ is None:
      self.__gl_found__ = set()
    elif ritualName in self.__gl_found__:
      return
    cls, name = self._namesIn(ritualName)[:2]
    if not Rituals.callFrom(
        'QtGui', 'ritual_cute_gl_has_function', name.encode()):
      infoSpec = """'%s.%s' was called, and the current QOpenGLContext does
      not have that function of OpenGL: its 'format' says which version of
      OpenGL it is of, and its 'hasExtension' what it has beside that."""
      raise RuntimeError(' '.join((infoSpec % (cls, name)).split()))
    self.__gl_found__.add(ritualName)

  @staticmethod
  def _namesIn(ritualName: str) -> Tuple[str, str, str]:
    """Gives the class and the function in the name of a ritual, and what
    the compiler writes after them for the arguments."""
    words = []
    rest = re.sub(r'^ritual_([a-z]+_)?ZNK?', '', ritualName)
    while len(words) < 2:
      count = re.match(r'\d+', rest).group()
      rest = rest[len(count):]
      words.append(rest[:int(count)])
      rest = rest[int(count):]
    return words[0], words[1], rest

  def _look(
      self,
      address: int,
      ritualName: str,
      args: Tuple[Any, ...],
  ) -> Look:
    """
    Raises where a ritual is about to call OpenGL and cannot; the words say
    what is missing. Gives what '_noteMade' is handed once the ritual ran,
    or None where there is nothing to note.
    """
    try:
      found = GlUgly.__gl_looks__[ritualName]
    except KeyError:
      found = GlUgly._createLook(ritualName)
    if found is None:
      return None
    asking, refused, noting = found
    #  A plain number, as the function of C is called as it is: that of an
    #  object with several halves is the first, whose Ugly this is.
    answer = asking(int(address), self.__gl_watcher__)
    if answer and answer in refused:
      self._refuse(address, ritualName, answer, args)
    if noting == 'function':
      self._needFunction(ritualName)
      return None
    if noting == 'anew':
      self.__gl_found__ = None
      return None
    if noting and (answer or self.__gl_watcher__ is None):
      return found
    return None

  def callAt(self, address: int, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual, and looks first whether OpenGL can be called on the C++
    object now, where the ritual calls it.

    Parameters
    ----------

    address : int
      The address of the C++ object, or of its part that is a
      QOpenGLFunctions, as a QAbstract3DGraph has one.

    ritualName : str
      The ritual.

    *args : Any
      What the ritual takes after the address.

    Returns
    -------

    Any
      What the ritual returns.

    Raises
    ------

    RuntimeError
      OpenGL cannot be called: the words say what is missing.
    """
    look = self._look(address, ritualName, args)
    out = Rituals.callFrom(self.__part_name__, ritualName, address, *args)
    if look is not None:
      self._noteMade(look, address)
    return out

  def call(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual on the C++ object, as 'Ugly.call', by 'callAt' where the
    ritual is looked at. What 'Ugly.call' notes of an object Qt was handed
    and may keep is left out there: a ritual handed one, as that of
    'addShader', runs by 'Ugly.call' after the look.

    Raises
    ------

    RuntimeError
      OpenGL cannot be called now; see 'callAt'. Or as 'Ugly.call' raises
      it.
    """
    if ritualName not in GlUgly.__gl_looks__:
      GlUgly._createLook(ritualName)
    if GlUgly.__gl_looks__[ritualName] is None:
      return Ugly.call(self, ritualName, *args)
    address = self.getAddress()
    if not Ugly.__handed_over__:
      return self.callAt(address, ritualName, *args)
    try:
      look = self._look(address, ritualName, args)
    except RuntimeError:
      #  Qt was not handed it after all.
      for ugly in Ugly.takeHanded(*args):
        ugly.keepFor()
      raise
    out = Ugly.call(self, ritualName, *args)
    if look is not None:
      self._noteMade(look, address)
    return out
