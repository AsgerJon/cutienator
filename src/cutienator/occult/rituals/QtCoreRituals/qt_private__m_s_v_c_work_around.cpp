//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qpropertyprivate.h>

//  QtPrivate::MSVCWorkAround::~MSVCWorkAround()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14MSVCWorkAroundD1Ev(
    QtPrivate::MSVCWorkAround *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::MSVCWorkAround::MSVCWorkAround()
extern "C" Q_DECL_EXPORT
QtPrivate::MSVCWorkAround *ritual_ZN9QtPrivate14MSVCWorkAroundC1Ev() {
  return new QtPrivate::MSVCWorkAround();
}

//  QtPrivate::MSVCWorkAround::MSVCWorkAround(const QtPrivate::MSVCWorkAround
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::MSVCWorkAround *ritual_ZN9QtPrivate14MSVCWorkAroundC1ERKS0_(
    const QtPrivate::MSVCWorkAround *other) {
  return new QtPrivate::MSVCWorkAround(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::MSVCWorkAround, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_MSVCWorkAround() {
  return new QMetaType(QMetaType::fromType<QtPrivate::MSVCWorkAround>());
}
