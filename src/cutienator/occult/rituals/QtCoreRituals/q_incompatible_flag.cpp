//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qflags.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qflags.h>

//  QIncompatibleFlag::QIncompatibleFlag(int i)
extern "C" Q_DECL_EXPORT
QIncompatibleFlag *ritual_ZN17QIncompatibleFlagC1Ei(int i) {
  return new QIncompatibleFlag(i);
}

//  int QIncompatibleFlag::operator int() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QIncompatibleFlagcviEv(const QIncompatibleFlag *self) {
  return self->operator int();
}

//  QIncompatibleFlag::~QIncompatibleFlag()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QIncompatibleFlagD1Ev(QIncompatibleFlag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QIncompatibleFlag::QIncompatibleFlag(const QIncompatibleFlag &other)
extern "C" Q_DECL_EXPORT
QIncompatibleFlag *ritual_ZN17QIncompatibleFlagC1ERKS_(
    const QIncompatibleFlag *other) {
  return new QIncompatibleFlag(*other);
}

//  reads the data member int QIncompatibleFlag::i
extern "C" Q_DECL_EXPORT
int ritual_get_17QIncompatibleFlag1i(QIncompatibleFlag *self) {
  return self->i;
}

//  writes the data member int QIncompatibleFlag::i
extern "C" Q_DECL_EXPORT
void ritual_set_17QIncompatibleFlag1i(QIncompatibleFlag *self, int value) {
  self->i = value;
}
