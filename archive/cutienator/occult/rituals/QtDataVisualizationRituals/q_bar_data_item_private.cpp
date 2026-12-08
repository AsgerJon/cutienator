//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/qbardataitem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/qbardataitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/qbardataitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/data/qbardataitem.cpp, line 113, as _ZN19QBarDataItemPrivateD1Ev
inline QBarDataItemPrivate::~QBarDataItemPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qbardataitem.cpp, line 109, as _ZN19QBarDataItemPrivateC1Ev
inline QBarDataItemPrivate::QBarDataItemPrivate()
{
}
//  -----------------------------------------------------------------------

//  QBarDataItemPrivate::QBarDataItemPrivate()
extern "C" Q_DECL_EXPORT
QBarDataItemPrivate *ritual_ZN19QBarDataItemPrivateC1Ev() {
  return new QBarDataItemPrivate();
}

//  QBarDataItemPrivate::~QBarDataItemPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBarDataItemPrivateD1Ev(QBarDataItemPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBarDataItemPrivate::QBarDataItemPrivate(const QBarDataItemPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QBarDataItemPrivate *ritual_ZN19QBarDataItemPrivateC1ERKS_(
    const QBarDataItemPrivate *other) {
  return new QBarDataItemPrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBarDataItemPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBarDataItemPrivate() {
  return new QMetaType(QMetaType::fromType<QBarDataItemPrivate>());
}
