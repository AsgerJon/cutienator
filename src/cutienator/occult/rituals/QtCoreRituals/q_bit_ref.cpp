//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbitarray.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbitarray.h>

//  QBitRef::QBitRef(QBitArray &array, qsizetype idx)
extern "C" Q_DECL_EXPORT
QBitRef *ritual_ZN7QBitRefC1ER9QBitArrayx(QBitArray *array, qsizetype idx) {
  return new QBitRef(*array, idx);
}

//  bool QBitRef::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QBitRefcvbEv(const QBitRef *self) {
  return self->operator bool();
}

//  bool QBitRef::operator!() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QBitRefntEv(const QBitRef *self) {
  return self->operator!();
}

//  QBitRef &QBitRef::operator=(const QBitRef &val)
extern "C" Q_DECL_EXPORT
QBitRef *ritual_ZN7QBitRefaSERKS_(QBitRef *self, const QBitRef *val) {
  return &(self->operator=(*val));
}

//  QBitRef &QBitRef::operator=(bool val)
extern "C" Q_DECL_EXPORT
QBitRef *ritual_ZN7QBitRefaSEb(QBitRef *self, bool val) {
  return &(self->operator=(val));
}

//  QBitRef::~QBitRef()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBitRefD1Ev(QBitRef *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBitRef::QBitRef(const QBitRef &other)
extern "C" Q_DECL_EXPORT
QBitRef *ritual_ZN7QBitRefC1ERKS_(const QBitRef *other) {
  return new QBitRef(*other);
}

//  reads the data member QBitArray & QBitRef::a
extern "C" Q_DECL_EXPORT
QBitArray *ritual_get_7QBitRef1a(QBitRef *self) {
  return &(self->a);
}

//  reads the data member qsizetype QBitRef::i
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_7QBitRef1i(QBitRef *self) {
  return self->i;
}

//  writes the data member qsizetype QBitRef::i
extern "C" Q_DECL_EXPORT
void ritual_set_7QBitRef1i(QBitRef *self, qsizetype value) {
  self->i = value;
}
