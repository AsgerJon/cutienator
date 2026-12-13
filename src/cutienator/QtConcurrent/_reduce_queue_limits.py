"""
ReduceQueueLimits is the enumerating class of the two limits of the
reduce queue that Qt writes in the namespace 'QtConcurrent':
'QtConcurrent::ReduceQueueStartLimit' and
'QtConcurrent::ReduceQueueThrottleLimit'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-13 (the ledger's P74) and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No generator writes this file: C++ compiles
#  the enum without a name, so the records of Qt hold no enum of it.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


#  Qt writes this enum twice in 'qtconcurrentreducekernel.h'. For its
#  documentation it has a name:
#
#    #ifdef Q_QDOC
#    enum ReduceQueueLimits {
#        ReduceQueueStartLimit = 20,
#        ReduceQueueThrottleLimit = 30
#    };
#    #else
#    enum {
#        ReduceQueueStartLimit = 20,
#        ReduceQueueThrottleLimit = 30
#    };
#    #endif
#
#  So the compiler sees an enum with no name, and Qt's documentation shows
#  'enum QtConcurrent::ReduceQueueLimits'. A member of an enumerating class
#  is never a plain number here, so the enum gets a class (his rule of
#  2026-12-13), and the class gets the name Qt's own documentation gives
#  it. The name is Qt's, so the class does not say 'invented=True'.
#
#  C++ has both members as names of the namespace itself, and so has the
#  package: 'from cutienator.QtConcurrent import ReduceQueueStartLimit'.
class ReduceQueueLimits(CuteNum, inside='QtConcurrent'):
  """
  The enum of 'QtConcurrent' that Qt's documentation names
  'QtConcurrent::ReduceQueueLimits', with the 2 names Qt gives in it. C++
  compiles it without a name; see the comment over this class.

  When a map-reduce has more blocks waiting to be reduced than
  'ReduceQueueStartLimit' for each thread, it starts no new thread; when
  it has more than 'ReduceQueueThrottleLimit' for each thread, running
  threads are stopped.
  """

  ReduceQueueStartLimit = Kee[int](20)
  ReduceQueueThrottleLimit = Kee[int](30)
