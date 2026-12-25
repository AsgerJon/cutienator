"""ClassFileExpert reads which function of C++ each function of a class file
calls."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import re
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]


class ClassFileExpert:
  """
  Reads a class file and gives its calls: for each function of the cute
  class that calls one of C++, how it is called in Python and the
  declaration of the one of C++.

    expert = ClassFileExpert()
    expert.setClassFile('src/cutienator/QtCore/_q_line_f.py')
    expert.getClassName()    # 'QLineF'
    expert.getCalls()        # a record for each

  The class file says it itself: each function has the declaration as a
  comment under its docstring,

    #  QPointF QLineF::pointAt(qreal t) const

  and a function kept by hand has it as well. So Charon tests what is
  shipped, not what ClassGenerator would write.

  A record
  --------

  - 'name': the name in Python, as 'pointAt', '__eq__' or '__init__'.
  - 'declaration': the line above, whole.
  - 'gives': the type of C++ it gives, '' for a constructor.
  - 'parameters': a tuple '(type, name, default)' of texts for each, the
    default '' where there is none.
  - 'hints': the hint of each argument in Python, without 'self', and
    'given' the hint of what it gives.
  - 'fewest': how many arguments Python has to be handed.
  - 'static', 'const': whether it is.
  - 'friend': whether C++ declares it outside the class, as most operators.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def splitList(text: str) -> List[str]:
    """Splits what stands between the brackets of a declaration at its
    commas, but not at those inside of other brackets."""
    out, depth, part = [], 0, ''
    for letter in text:
      depth += (letter in '<({[') - (letter in '>)}]')
      if letter == ',' and not depth:
        out.append(part.strip())
        part = ''
      else:
        part += letter
    return [*out, part.strip()] if part.strip() else out

  @staticmethod
  def _readParameter(text: str) -> Tuple[str, str, str]:
    """Gives the type, the name and the default of one parameter."""
    text, _, default = text.partition('=')
    found = re.match(r'(.*[\s&*>])([A-Za-z_]\w*)$', text.strip())
    if found is None:
      return text.strip(), '', default.strip()
    return found.group(1).strip(), found.group(2), default.strip()

  @staticmethod
  def readDeclaration(text: str) -> Optional[Record]:
    """
    Gives what a declaration of C++ says, or None for a text that is none.

    Parameters
    ----------

    text : str
      The declaration, as 'QPointF QLineF::pointAt(qreal t) const'.
    """
    found = re.match(
        r'(?P<head>.*?)(?P<name>(?:\w+(?:<[^()]*>)?::)*'
        r'(?:operator\s*(?:\(\)|[^\s(]+|\s\w[\w:]*(?:\s*[*&])?)|~?\w+))'
        r'\((?P<inside>.*)\)(?P<tail>[^()]*)$', text)
    if found is None:
      return None
    head = found.group('head').strip()
    words = head.split()
    whole, _, last = found.group('name').rpartition('::')
    return {
        'declaration': text,
        'gives': ' '.join(
            word for word in words if word not in ('static', 'constexpr')),
        'scope': whole, 'called': last,
        'parameters': (*(ClassFileExpert._readParameter(each)
                         for each in ClassFileExpert.splitList(
                             found.group('inside')) if each != 'void'),),
        'static': 'static' in words,
        'const': 'const' in found.group('tail').split(),
        'friend': not whole,
    }

  @staticmethod
  def _findComment(lines: List[str], function: ast.FunctionDef) -> str:
    """Gives the first comment under the docstring of a function as one
    line, or ''. A line that goes on is indented further."""
    body = function.body
    start = body[0].end_lineno if ast.get_docstring(function) else (
        function.lineno)
    out = []
    for line in lines[start:function.end_lineno]:
      found = re.match(r'\s*#  (\s*)(.*)$', line)
      if found is None or (out and not found.group(1)):
        break
      out.append(found.group(2))
    return ' '.join(out)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  __class_file__ = None  # type: Optional[str]
  __file_text__ = None  # type: Optional[str]
  __class_node__ = None  # type: Any

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getClassFile(self) -> str:
    """
    Gives the path of the class file.

    Raises
    ------

    MissingVariable
      'setClassFile' has not been called.
    """
    if self.__class_file__ is None:
      raise MissingVariable(self, '__class_file__', str)
    return self.__class_file__

  def getClassName(self) -> str:
    """Gives the name of the cute class of the file."""
    return self._getClassNode().name

  def getCalls(self) -> List[Record]:
    """Gives a record for each function that names the one of C++ it calls,
    as they stand in the file; see the class."""
    body = self._getClassNode().body
    lines, out = self.__file_text__.split('\n'), []
    for node in body:
      if not isinstance(node, ast.FunctionDef):
        continue
      record = self.readDeclaration(self._findComment(lines, node))
      if record is None or record['called'].startswith('~'):
        continue
      isStatic = any(
          isinstance(each, ast.Name) and each.id == 'staticmethod'
          for each in node.decorator_list)
      arguments = node.args.args if isStatic else node.args.args[1:]
      record.update({
          'name': node.name, 'static': isStatic,
          'hints': (*(ast.unparse(each.annotation) if each.annotation else ''
                      for each in arguments),),
          'given': ast.unparse(node.returns) if node.returns else '',
          'fewest': len(arguments) - len(node.args.defaults),
          'starred': node.args.vararg is not None,
      })
      out.append(record)
    return out

  def _getClassNode(self) -> ast.ClassDef:
    """Gives the class statement of the file: the one whose body says which
    class of Qt it stands for."""
    if self.__class_node__ is None:
      with open(self.getClassFile(), encoding='utf-8') as file:
        self.__file_text__ = file.read()
      for node in ast.parse(self.__file_text__).body:
        if isinstance(node, ast.ClassDef) and '__qt_class__' in [
            target.id for each in node.body if isinstance(each, ast.Assign)
            for target in each.targets if isinstance(target, ast.Name)]:
          self.__class_node__ = node
          break
      else:
        infoSpec = """'%s' has no class that says which class of Qt it
        stands for."""
        info = infoSpec % self.getClassFile()
        raise ValueError(' '.join(info.split()))
    return self.__class_node__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setClassFile(self, classFile: str) -> None:
    """
    Takes the path of the class file.

    Raises
    ------

    TypeException
      It is no text.
    """
    if not isinstance(classFile, str):
      raise TypeException('classFile', classFile, str)
    self.__class_file__ = classFile
    self.__class_node__ = None
