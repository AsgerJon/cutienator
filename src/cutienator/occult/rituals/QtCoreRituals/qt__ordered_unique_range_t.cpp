//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qflatmap_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qflatmap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt::OrderedUniqueRange_t::OrderedUniqueRange_t()
extern "C" Q_DECL_EXPORT
Qt::OrderedUniqueRange_t *ritual_ZN2Qt20OrderedUniqueRange_tC1Ev() {
  return new Qt::OrderedUniqueRange_t();
}

//  Qt::OrderedUniqueRange_t::~OrderedUniqueRange_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN2Qt20OrderedUniqueRange_tD1Ev(Qt::OrderedUniqueRange_t *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt::OrderedUniqueRange_t::OrderedUniqueRange_t(const
//      Qt::OrderedUniqueRange_t &other)
extern "C" Q_DECL_EXPORT
Qt::OrderedUniqueRange_t *ritual_ZN2Qt20OrderedUniqueRange_tC1ERKS0_(
    const Qt::OrderedUniqueRange_t *other) {
  return new Qt::OrderedUniqueRange_t(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt::OrderedUniqueRange_t, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt_OrderedUniqueRange_t() {
  return new QMetaType(QMetaType::fromType<Qt::OrderedUniqueRange_t>());
}
