//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractDeclarativeData::~QAbstractDeclarativeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractDeclarativeDataD1Ev(
    QAbstractDeclarativeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractDeclarativeData::QAbstractDeclarativeData()
extern "C" Q_DECL_EXPORT
QAbstractDeclarativeData *ritual_ZN24QAbstractDeclarativeDataC1Ev() {
  return new QAbstractDeclarativeData();
}

//  QAbstractDeclarativeData::QAbstractDeclarativeData(const
//      QAbstractDeclarativeData &other)
extern "C" Q_DECL_EXPORT
QAbstractDeclarativeData *ritual_ZN24QAbstractDeclarativeDataC1ERKS_(
    const QAbstractDeclarativeData *other) {
  return new QAbstractDeclarativeData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractDeclarativeData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractDeclarativeData() {
  return new QMetaType(QMetaType::fromType<QAbstractDeclarativeData>());
}
