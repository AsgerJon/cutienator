//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlibrary_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(library)
#if QT_CONFIG(library)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlibrary_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLibraryScanResult::~QLibraryScanResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QLibraryScanResultD1Ev(QLibraryScanResult *self) {
  delete self;
}

#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(library)
#if QT_CONFIG(library)

//  QLibraryScanResult::QLibraryScanResult()
extern "C" Q_DECL_EXPORT
QLibraryScanResult *ritual_ZN18QLibraryScanResultC1Ev() {
  return new QLibraryScanResult();
}

//  QLibraryScanResult::QLibraryScanResult(const QLibraryScanResult &other)
extern "C" Q_DECL_EXPORT
QLibraryScanResult *ritual_ZN18QLibraryScanResultC1ERKS_(
    const QLibraryScanResult *other) {
  return new QLibraryScanResult(*other);
}

//  reads the data member qsizetype QLibraryScanResult::pos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_18QLibraryScanResult3pos(QLibraryScanResult *self) {
  return self->pos;
}

//  writes the data member qsizetype QLibraryScanResult::pos
extern "C" Q_DECL_EXPORT
void ritual_set_18QLibraryScanResult3pos(
    QLibraryScanResult *self,
    qsizetype value) {
  self->pos = value;
}

//  reads the data member qsizetype QLibraryScanResult::length
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_18QLibraryScanResult6length(QLibraryScanResult *self) {
  return self->length;
}

//  writes the data member qsizetype QLibraryScanResult::length
extern "C" Q_DECL_EXPORT
void ritual_set_18QLibraryScanResult6length(
    QLibraryScanResult *self,
    qsizetype value) {
  self->length = value;
}

#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(library)
#if QT_CONFIG(library)

//  the QMetaType of QLibraryScanResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLibraryScanResult() {
  return new QMetaType(QMetaType::fromType<QLibraryScanResult>());
}

#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library)
