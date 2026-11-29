//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4qobjectwrapper_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4qobjectwrapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::QObjectMethodData::~QObjectMethodData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap17QObjectMethodDataD1Ev(
    QV4::Heap::QObjectMethodData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::QObjectMethodData::QObjectMethodData()
extern "C" Q_DECL_EXPORT
QV4::Heap::QObjectMethodData *ritual_ZN3QV44Heap17QObjectMethodDataC1Ev() {
  return new QV4::Heap::QObjectMethodData();
}

//  QV4::Heap::QObjectMethodData::QObjectMethodData(const
//      QV4::Heap::QObjectMethodData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::QObjectMethodData *ritual_ZN3QV44Heap17QObjectMethodDataC1ERKS1_(
    const QV4::Heap::QObjectMethodData *other) {
  return new QV4::Heap::QObjectMethodData(*other);
}
