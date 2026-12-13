"""
NoId is the enumerating class of the four ids of
'QScxmlExecutableContent' that say "there is none": 'NoContainer',
'NoString', 'NoInstruction' and 'NoEvaluator'. The name 'NoId' is
cutienator's own, not Qt's.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-13 (the ledger's P74) and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No generator writes this file: Qt writes
#  the enums without names, so the records of Qt hold no enum of them.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


#  Qt writes four enums without a name in 'qscxmlexecutablecontent.h',
#  each with one member, each right after the type of id it belongs to:
#
#    typedef qint32 ContainerId;
#    enum { NoContainer = -1 };
#    typedef qint32 StringId;
#    enum { NoString = -1 };
#    typedef qint32 InstructionId;
#    enum { NoInstruction = -1 };
#    typedef qint32 EvaluatorId;
#    enum { NoEvaluator = -1 };
#
#  C++ then has only 'QScxmlExecutableContent::NoString' and the like, and
#  no type for them. A member of an enumerating class is never a plain
#  number here, so they get a class (his rule of 2026-12-13), and a class
#  needs a name. Qt has none to give, so cutienator invents one, and says
#  so: 'invented=True', 'NoId.isInvented()'.
#
#  Why 'NoId', and why one class for four enums: each member is the id
#  that says there is no such thing, 'No' and what the id is of, and the
#  four types of id are one type of number, 'qint32'. One class named
#  'NoId' says what all four are. The names of the types themselves,
#  'ContainerId' and the like, are Qt's names for the numbers, and are
#  left alone.
#
#  All four are -1. Each is a member of its own all the same: 'NoString
#  is NoContainer' is False, and each equals -1, which is what Qt hands
#  out where there is none: 'info.name == NoString'.
#
#  C++ has the members as names of the namespace itself, and so has the
#  package: 'QScxmlExecutableContent.NoString'. Qt's documentation and
#  every program of C++ write that short name. Do not look for
#  'QScxmlExecutableContent::NoId' in Qt's documentation: it is not there.
class NoId(CuteNum, inside='QScxmlExecutableContent', invented=True):
  """
  The four enums Qt writes in 'QScxmlExecutableContent' without a name,
  of one name each: 'NoContainer', 'NoString', 'NoInstruction' and
  'NoEvaluator', each -1, the id that says there is none. The name 'NoId'
  is cutienator's own, not Qt's; see the comment over this class.
  """

  NoContainer = Kee[int](-1)
  NoString = Kee[int](-1)
  NoInstruction = Kee[int](-1)
  NoEvaluator = Kee[int](-1)
