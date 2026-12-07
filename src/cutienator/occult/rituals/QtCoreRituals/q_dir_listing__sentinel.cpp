//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qdirlisting.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qdirlisting.h>

//  bool operator==(sentinel a0, sentinel a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN11QDirListing8sentinelES0_(
    const QDirListing::sentinel *a0,
    const QDirListing::sentinel *a1) {
  return operator==(*a0, *a1);
}

//  bool operator!=(sentinel a0, sentinel a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN11QDirListing8sentinelES0_(
    const QDirListing::sentinel *a0,
    const QDirListing::sentinel *a1) {
  return operator!=(*a0, *a1);
}

//  QDirListing::sentinel::~sentinel()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDirListing8sentinelD1Ev(QDirListing::sentinel *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDirListing::sentinel::sentinel()
extern "C" Q_DECL_EXPORT
QDirListing::sentinel *ritual_ZN11QDirListing8sentinelC1Ev() {
  return new QDirListing::sentinel();
}

//  QDirListing::sentinel::sentinel(const QDirListing::sentinel &other)
extern "C" Q_DECL_EXPORT
QDirListing::sentinel *ritual_ZN11QDirListing8sentinelC1ERKS0_(
    const QDirListing::sentinel *other) {
  return new QDirListing::sentinel(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDirListing::sentinel, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDirListing_sentinel() {
  return new QMetaType(QMetaType::fromType<QDirListing::sentinel>());
}
