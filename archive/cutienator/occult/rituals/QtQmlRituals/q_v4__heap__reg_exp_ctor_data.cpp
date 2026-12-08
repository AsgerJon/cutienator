//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4regexpobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4regexpobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::RegExpCtorData::~RegExpCtorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap14RegExpCtorDataD1Ev(
    QV4::Heap::RegExpCtorData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::RegExpCtorData::RegExpCtorData()
extern "C" Q_DECL_EXPORT
QV4::Heap::RegExpCtorData *ritual_ZN3QV44Heap14RegExpCtorDataC1Ev() {
  return new QV4::Heap::RegExpCtorData();
}

//  QV4::Heap::RegExpCtorData::RegExpCtorData(const QV4::Heap::RegExpCtorData
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::RegExpCtorData *ritual_ZN3QV44Heap14RegExpCtorDataC1ERKS1_(
    const QV4::Heap::RegExpCtorData *other) {
  return new QV4::Heap::RegExpCtorData(*other);
}

//  reads the data member int QV4::Heap::RegExpCtorData::lastMatchStart
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Heap14RegExpCtorData14lastMatchStart(
    QV4::Heap::RegExpCtorData *self) {
  return self->lastMatchStart;
}

//  writes the data member int QV4::Heap::RegExpCtorData::lastMatchStart
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14RegExpCtorData14lastMatchStart(
    QV4::Heap::RegExpCtorData *self,
    int value) {
  self->lastMatchStart = value;
}

//  reads the data member int QV4::Heap::RegExpCtorData::lastMatchEnd
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Heap14RegExpCtorData12lastMatchEnd(
    QV4::Heap::RegExpCtorData *self) {
  return self->lastMatchEnd;
}

//  writes the data member int QV4::Heap::RegExpCtorData::lastMatchEnd
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14RegExpCtorData12lastMatchEnd(
    QV4::Heap::RegExpCtorData *self,
    int value) {
  self->lastMatchEnd = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::RegExpCtorData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_RegExpCtorData() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::RegExpCtorData>());
}
