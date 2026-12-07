//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qhashfunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qhashfunctions.h>

//  QHashSeed::QHashSeed(size_t d)
extern "C" Q_DECL_EXPORT
QHashSeed *ritual_ZN9QHashSeedC1Em(size_t d) {
  return new QHashSeed(d);
}

//  size_t QHashSeed::operator unsigned long() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK9QHashSeedcvmEv(const QHashSeed *self) {
  return self->operator size_t();
}

//  QHashSeed QHashSeed::globalSeed()
extern "C" Q_DECL_EXPORT
QHashSeed *ritual_ZN9QHashSeed10globalSeedEv() {
  return new QHashSeed(QHashSeed::globalSeed());
}

//  void QHashSeed::setDeterministicGlobalSeed()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHashSeed26setDeterministicGlobalSeedEv() {
  QHashSeed::setDeterministicGlobalSeed();
}

//  void QHashSeed::resetRandomGlobalSeed()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHashSeed21resetRandomGlobalSeedEv() {
  QHashSeed::resetRandomGlobalSeed();
}

//  QHashSeed::~QHashSeed()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHashSeedD1Ev(QHashSeed *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHashSeed::QHashSeed(const QHashSeed &other)
extern "C" Q_DECL_EXPORT
QHashSeed *ritual_ZN9QHashSeedC1ERKS_(const QHashSeed *other) {
  return new QHashSeed(*other);
}

//  reads the data member size_t QHashSeed::data
extern "C" Q_DECL_EXPORT
size_t ritual_get_9QHashSeed4data(QHashSeed *self) {
  return self->data;
}

//  writes the data member size_t QHashSeed::data
extern "C" Q_DECL_EXPORT
void ritual_set_9QHashSeed4data(QHashSeed *self, size_t value) {
  self->data = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHashSeed, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHashSeed() {
  return new QMetaType(QMetaType::fromType<QHashSeed>());
}
