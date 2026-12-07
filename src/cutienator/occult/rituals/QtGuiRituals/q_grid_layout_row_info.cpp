//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qgridlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qglobal.h>
#include <QtGui/private/qgridlayoutengine_p.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/QtDebug>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/util/qgridlayoutengine.cpp, line 19, as local:qgridlayoutengine.cpp:insertOrRemoveItems
template<typename T>
static void insertOrRemoveItems(QList<T> &items, int index, int delta)
{
    int count = items.size();
    if (index < count) {
        if (delta > 0) {
            items.insert(index, delta, T());
        } else if (delta < 0) {
            items.remove(index, qMin(-delta, count - index));
        }
    }
}

//  from src/gui/util/qgridlayoutengine.cpp, line 729, as _ZN18QGridLayoutRowInfo18insertOrRemoveRowsEii
inline void QGridLayoutRowInfo::insertOrRemoveRows(int row, int delta)
{
    count += delta;

    insertOrRemoveItems(stretches, row, delta);
    insertOrRemoveItems(spacings, row, delta);
    insertOrRemoveItems(alignments, row, delta);
    insertOrRemoveItems(boxes, row, delta);
}
//  -----------------------------------------------------------------------

//  QGridLayoutRowInfo::QGridLayoutRowInfo()
extern "C" Q_DECL_EXPORT
QGridLayoutRowInfo *ritual_ZN18QGridLayoutRowInfoC1Ev() {
  return new QGridLayoutRowInfo();
}

//  QGridLayoutRowInfo::~QGridLayoutRowInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowInfoD1Ev(QGridLayoutRowInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QGridLayoutRowInfo::QGridLayoutRowInfo(const QGridLayoutRowInfo &other)
extern "C" Q_DECL_EXPORT
QGridLayoutRowInfo *ritual_ZN18QGridLayoutRowInfoC1ERKS_(
    const QGridLayoutRowInfo *other) {
  return new QGridLayoutRowInfo(*other);
}

//  reads the data member int QGridLayoutRowInfo::count
extern "C" Q_DECL_EXPORT
int ritual_get_18QGridLayoutRowInfo5count(QGridLayoutRowInfo *self) {
  return self->count;
}

//  writes the data member int QGridLayoutRowInfo::count
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowInfo5count(
    QGridLayoutRowInfo *self,
    int value) {
  self->count = value;
}

//  reads the data member QList<QStretchParameter>
//      QGridLayoutRowInfo::stretches
extern "C" Q_DECL_EXPORT
QList<QStretchParameter> *ritual_get_18QGridLayoutRowInfo9stretches(
    QGridLayoutRowInfo *self) {
  return &self->stretches;
}

//  writes the data member QList<QStretchParameter>
//      QGridLayoutRowInfo::stretches
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowInfo9stretches(
    QGridLayoutRowInfo *self,
    const QList<QStretchParameter> *value) {
  self->stretches = *value;
}

//  reads the data member QList<QGridLayoutBox> QGridLayoutRowInfo::boxes
extern "C" Q_DECL_EXPORT
QList<QGridLayoutBox> *ritual_get_18QGridLayoutRowInfo5boxes(
    QGridLayoutRowInfo *self) {
  return &self->boxes;
}

//  writes the data member QList<QGridLayoutBox> QGridLayoutRowInfo::boxes
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowInfo5boxes(
    QGridLayoutRowInfo *self,
    const QList<QGridLayoutBox> *value) {
  self->boxes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QGridLayoutRowInfo::insertOrRemoveRows(int row, int delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowInfo18insertOrRemoveRowsEii(
    QGridLayoutRowInfo *self,
    int row,
    int delta) {
  self->insertOrRemoveRows(row, delta);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGridLayoutRowInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGridLayoutRowInfo() {
  return new QMetaType(QMetaType::fromType<QGridLayoutRowInfo>());
}
