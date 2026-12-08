//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4staticvalue_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: added by hand, instances of templates of the class: 3.
//  Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4staticvalue_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Encode::undefined()
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV46Encode9undefinedEv() {
  return QV4::Encode::undefined();
}

//  ReturnedValue QV4::Encode::null()
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV46Encode4nullEv() {
  return QV4::Encode::null();
}

//  QV4::Encode::Encode(bool b)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1Eb(bool b) {
  return new QV4::Encode(b);
}

//  QV4::Encode::Encode(double d)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1Ed(double d) {
  return new QV4::Encode(d);
}

//  QV4::Encode::Encode(int i)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1Ei(int i) {
  return new QV4::Encode(i);
}

//  QV4::Encode::Encode(uint i)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1Ej(uint i) {
  return new QV4::Encode(i);
}

//  QV4::Encode::Encode(ReturnedValue v)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1Ey(QV4::ReturnedValue v) {
  return new QV4::Encode(v);
}

//  QV4::Encode::Encode(StaticValue v)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1ENS_11StaticValueE(
    const QV4::StaticValue *v) {
  return new QV4::Encode(*v);
}

//  QV4::Encode::Encode(StaticValue *o)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1EPNS_11StaticValueE(QV4::StaticValue *o) {
  return new QV4::Encode(o);
}

//  ReturnedValue QV4::Encode::smallestNumber(double d)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV46Encode14smallestNumberEd(double d) {
  return QV4::Encode::smallestNumber(d);
}

//  ReturnedValue QV4::Encode::operator unsigned long long() const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK3QV46EncodecvyEv(const QV4::Encode *self) {
  return self->operator QV4::ReturnedValue();
}

//  QV4::Encode::~Encode()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV46EncodeD1Ev(QV4::Encode *self) {
  delete self;
}

#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4string_p.h>

//  QV4::Encode::Encode<QV4::Heap::Base>(QV4::Heap::Base *o)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC2INS_4Heap4BaseEEEPT_(QV4::Heap::Base *o) {
  return new QV4::Encode(o);
}

//  QV4::Encode::Encode<QV4::Heap::Object>(QV4::Heap::Object *o)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC2INS_4Heap6ObjectEEEPT_(
    QV4::Heap::Object *o) {
  return new QV4::Encode(o);
}

//  QV4::Encode::Encode<QV4::Heap::String>(QV4::Heap::String *o)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC2INS_4Heap6StringEEEPT_(
    QV4::Heap::String *o) {
  return new QV4::Encode(o);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Encode::Encode(const QV4::Encode &other)
extern "C" Q_DECL_EXPORT
QV4::Encode *ritual_ZN3QV46EncodeC1ERKS0_(const QV4::Encode *other) {
  return new QV4::Encode(*other);
}

//  reads the data member quint64 QV4::Encode::val
extern "C" Q_DECL_EXPORT
quint64 ritual_get_3QV46Encode3val(QV4::Encode *self) {
  return self->val;
}

//  writes the data member quint64 QV4::Encode::val
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46Encode3val(QV4::Encode *self, quint64 value) {
  self->val = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Encode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Encode() {
  return new QMetaType(QMetaType::fromType<QV4::Encode>());
}
