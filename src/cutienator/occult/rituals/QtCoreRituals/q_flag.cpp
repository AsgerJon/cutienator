//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qflags.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qflags.h>

//  QFlag::QFlag(int value)
extern "C" Q_DECL_EXPORT
QFlag *ritual_ZN5QFlagC1Ei(int value) {
  return new QFlag(value);
}

//  int QFlag::operator int() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QFlagcviEv(const QFlag *self) {
  return self->operator int();
}

#if !defined(Q_CC_MSVC)
//  QFlag::QFlag(uint value)
extern "C" Q_DECL_EXPORT
QFlag *ritual_ZN5QFlagC1Ej(uint value) {
  return new QFlag(value);
}
#endif  // !defined(Q_CC_MSVC)

#if !defined(Q_CC_MSVC)
//  QFlag::QFlag(short value)
extern "C" Q_DECL_EXPORT
QFlag *ritual_ZN5QFlagC1Es(short value) {
  return new QFlag(value);
}
#endif  // !defined(Q_CC_MSVC)

#if !defined(Q_CC_MSVC)
//  QFlag::QFlag(ushort value)
extern "C" Q_DECL_EXPORT
QFlag *ritual_ZN5QFlagC1Et(ushort value) {
  return new QFlag(value);
}
#endif  // !defined(Q_CC_MSVC)

#if !defined(Q_CC_MSVC)
//  uint QFlag::operator unsigned int() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK5QFlagcvjEv(const QFlag *self) {
  return self->operator uint();
}
#endif  // !defined(Q_CC_MSVC)

//  QFlag::~QFlag()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QFlagD1Ev(QFlag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFlag::QFlag(const QFlag &other)
extern "C" Q_DECL_EXPORT
QFlag *ritual_ZN5QFlagC1ERKS_(const QFlag *other) {
  return new QFlag(*other);
}

//  reads the data member int QFlag::i
extern "C" Q_DECL_EXPORT
int ritual_get_5QFlag1i(QFlag *self) {
  return self->i;
}

//  writes the data member int QFlag::i
extern "C" Q_DECL_EXPORT
void ritual_set_5QFlag1i(QFlag *self, int value) {
  self->i = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFlag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFlag() {
  return new QMetaType(QMetaType::fromType<QFlag>());
}
