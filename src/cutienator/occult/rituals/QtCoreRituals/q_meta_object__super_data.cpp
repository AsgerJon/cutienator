//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_super_data_meta_object, written by hand on 2026-12-07 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qobjectdefs.h>

//  QMetaObject::SuperData::SuperData()
extern "C" Q_DECL_EXPORT
QMetaObject::SuperData *ritual_ZN11QMetaObject9SuperDataC1Ev() {
  return new QMetaObject::SuperData();
}

//  QMetaObject::SuperData::SuperData(std::nullptr_t a0)
extern "C" Q_DECL_EXPORT
QMetaObject::SuperData *ritual_ZN11QMetaObject9SuperDataC1EDn() {
  return new QMetaObject::SuperData(nullptr);
}

//  QMetaObject::SuperData::SuperData(const QMetaObject *mo)
extern "C" Q_DECL_EXPORT
QMetaObject::SuperData *ritual_ZN11QMetaObject9SuperDataC1EPKS_(
    const QMetaObject *mo) {
  return new QMetaObject::SuperData(mo);
}

//  const QMetaObject *QMetaObject::SuperData::operator->() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QMetaObject9SuperDataptEv(
    const QMetaObject::SuperData *self) {
  return self->operator->();
}

#if !(defined(QT_NO_DATA_RELOCATION))
//  QMetaObject::SuperData::SuperData(Getter g)
extern "C" Q_DECL_EXPORT
QMetaObject::SuperData *ritual_ZN11QMetaObject9SuperDataC1EPFPKS_vE(
    void *g) {
  return new QMetaObject::SuperData(
      reinterpret_cast<QMetaObject::SuperData::Getter>(g));
}
#endif  // !(defined(QT_NO_DATA_RELOCATION))

#if !(defined(QT_NO_DATA_RELOCATION))
//  const QMetaObject *QMetaObject::SuperData::operator const QMetaObject *()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QMetaObject9SuperDatacvPKS_Ev(
    const QMetaObject::SuperData *self) {
  return self->operator const QMetaObject *();
}
#endif  // !(defined(QT_NO_DATA_RELOCATION))

//  QMetaObject::SuperData::~SuperData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject9SuperDataD1Ev(QMetaObject::SuperData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMetaObject::SuperData::SuperData(const QMetaObject::SuperData &other)
extern "C" Q_DECL_EXPORT
QMetaObject::SuperData *ritual_ZN11QMetaObject9SuperDataC1ERKS0_(
    const QMetaObject::SuperData *other) {
  return new QMetaObject::SuperData(*other);
}

//  reads the data member const QMetaObject * QMetaObject::SuperData::direct
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QMetaObject9SuperData6direct(
    QMetaObject::SuperData *self) {
  return self->direct;
}

//  writes the data member const QMetaObject * QMetaObject::SuperData::direct
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject9SuperData6direct(
    QMetaObject::SuperData *self,
    const QMetaObject *value) {
  self->direct = value;
}

//  Written by hand on 2026-12-07, for QMetaObject.__cast_as__: the meta
//  object a SuperData stands for, as C++ converts a SuperData wherever a
//  'const QMetaObject *' is taken. Qt declares 'operator const QMetaObject
//  *()' on every system, with two bodies: on Windows (QT_NO_DATA_RELOCATION)
//  it calls the getter the SuperData may hold, elsewhere it gives 'direct'.
//  The ritual of the operator above is left out on Windows; this one takes
//  whichever body Qt declares.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_super_data_meta_object(
    const QMetaObject::SuperData *self) {
  return static_cast<const QMetaObject *>(*self);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaObject::SuperData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaObject_SuperData() {
  return new QMetaType(QMetaType::fromType<QMetaObject::SuperData>());
}
