//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qscatterdataitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/qscatterdataitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/qscatterdataitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataitem.cpp, line 141, as _ZN23QScatterDataItemPrivateD1Ev
inline QScatterDataItemPrivate::~QScatterDataItemPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataitem.cpp, line 137, as _ZN23QScatterDataItemPrivateC1Ev
inline QScatterDataItemPrivate::QScatterDataItemPrivate()
{
}
//  -----------------------------------------------------------------------

//  QScatterDataItemPrivate::QScatterDataItemPrivate()
extern "C" Q_DECL_EXPORT
QScatterDataItemPrivate *ritual_ZN23QScatterDataItemPrivateC1Ev() {
  return new QScatterDataItemPrivate();
}

//  QScatterDataItemPrivate::~QScatterDataItemPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScatterDataItemPrivateD1Ev(QScatterDataItemPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScatterDataItemPrivate::QScatterDataItemPrivate(const
//      QScatterDataItemPrivate &other)
extern "C" Q_DECL_EXPORT
QScatterDataItemPrivate *ritual_ZN23QScatterDataItemPrivateC1ERKS_(
    const QScatterDataItemPrivate *other) {
  return new QScatterDataItemPrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScatterDataItemPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScatterDataItemPrivate() {
  return new QMetaType(QMetaType::fromType<QScatterDataItemPrivate>());
}
