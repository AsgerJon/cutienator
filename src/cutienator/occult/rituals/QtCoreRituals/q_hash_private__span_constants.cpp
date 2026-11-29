//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qhash.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qhash.h>

//  QHashPrivate::SpanConstants::~SpanConstants()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHashPrivate13SpanConstantsD1Ev(
    QHashPrivate::SpanConstants *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHashPrivate::SpanConstants::SpanConstants()
extern "C" Q_DECL_EXPORT
QHashPrivate::SpanConstants *ritual_ZN12QHashPrivate13SpanConstantsC1Ev() {
  return new QHashPrivate::SpanConstants();
}

//  QHashPrivate::SpanConstants::SpanConstants(const
//      QHashPrivate::SpanConstants &other)
extern "C" Q_DECL_EXPORT
QHashPrivate::SpanConstants *ritual_ZN12QHashPrivate13SpanConstantsC1ERKS0_(
    const QHashPrivate::SpanConstants *other) {
  return new QHashPrivate::SpanConstants(*other);
}
