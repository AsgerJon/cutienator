//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiGlobalObjectIdGenerator::~QRhiGlobalObjectIdGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QRhiGlobalObjectIdGeneratorD1Ev(
    QRhiGlobalObjectIdGenerator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiGlobalObjectIdGenerator::QRhiGlobalObjectIdGenerator()
extern "C" Q_DECL_EXPORT
QRhiGlobalObjectIdGenerator *ritual_ZN27QRhiGlobalObjectIdGeneratorC1Ev() {
  return new QRhiGlobalObjectIdGenerator();
}

//  QRhiGlobalObjectIdGenerator::QRhiGlobalObjectIdGenerator(const
//      QRhiGlobalObjectIdGenerator &other)
extern "C" Q_DECL_EXPORT
QRhiGlobalObjectIdGenerator *ritual_ZN27QRhiGlobalObjectIdGeneratorC1ERKS_(
    const QRhiGlobalObjectIdGenerator *other) {
  return new QRhiGlobalObjectIdGenerator(*other);
}
