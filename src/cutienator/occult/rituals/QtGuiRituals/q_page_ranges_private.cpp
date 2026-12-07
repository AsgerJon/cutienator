//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpageranges_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpageranges_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpageranges.h>
#include <QtGui/private/qpageranges_p.h>
#include <QtCore/qstack.h>
#include <QtCore/qdebug.h>
#include <QtCore/qdatastream.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qpageranges.cpp, line 16, as _ZN18QPageRangesPrivate14mergeIntervalsEv
inline void QPageRangesPrivate::mergeIntervals()
{
    const int count = intervals.size();

    if (count <= 1)
        return;

    std::sort(intervals.begin(), intervals.end());

    QStack<QPageRanges::Range> stack;
    stack.push(intervals[0]);

    for (int i = 1; i < count; ++i) {
        QPageRanges::Range &top = stack.top();

        if (top.to < intervals[i].from - 1)
            stack.push(intervals[i]);
        else if (top.to < intervals[i].to)
            top.to = intervals[i].to;
    }

    intervals = stack;
}
//  -----------------------------------------------------------------------

//  void QPageRangesPrivate::mergeIntervals()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPageRangesPrivate14mergeIntervalsEv(
    QPageRangesPrivate *self) {
  self->mergeIntervals();
}

//  QPageRangesPrivate::~QPageRangesPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPageRangesPrivateD1Ev(QPageRangesPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPageRangesPrivate::QPageRangesPrivate()
extern "C" Q_DECL_EXPORT
QPageRangesPrivate *ritual_ZN18QPageRangesPrivateC1Ev() {
  return new QPageRangesPrivate();
}

//  QPageRangesPrivate::QPageRangesPrivate(const QPageRangesPrivate &other)
extern "C" Q_DECL_EXPORT
QPageRangesPrivate *ritual_ZN18QPageRangesPrivateC1ERKS_(
    const QPageRangesPrivate *other) {
  return new QPageRangesPrivate(*other);
}

//  reads the data member QList<QPageRanges::Range>
//      QPageRangesPrivate::intervals
extern "C" Q_DECL_EXPORT
QList<QPageRanges::Range> *ritual_get_18QPageRangesPrivate9intervals(
    QPageRangesPrivate *self) {
  return &self->intervals;
}

//  writes the data member QList<QPageRanges::Range>
//      QPageRangesPrivate::intervals
extern "C" Q_DECL_EXPORT
void ritual_set_18QPageRangesPrivate9intervals(
    QPageRangesPrivate *self,
    const QList<QPageRanges::Range> *value) {
  self->intervals = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPageRangesPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPageRangesPrivate() {
  return new QMetaType(QMetaType::fromType<QPageRangesPrivate>());
}
