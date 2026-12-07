//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qthreadstorage.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(thread)
#include <QtCore/qthreadstorage.h>

//  QThreadStorageData::QThreadStorageData(void (*)(void *) func)
extern "C" Q_DECL_EXPORT
QThreadStorageData *ritual_ZN18QThreadStorageDataC1EPFvPvE(void *func) {
  return new QThreadStorageData(reinterpret_cast<void (*)(void *)>(func));
}

//  QThreadStorageData::~QThreadStorageData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QThreadStorageDataD1Ev(QThreadStorageData *self) {
  delete self;
}

//  void **QThreadStorageData::get() const
extern "C" Q_DECL_EXPORT
void **ritual_ZNK18QThreadStorageData3getEv(const QThreadStorageData *self) {
  return self->get();
}

//  void **QThreadStorageData::set(void *p)
extern "C" Q_DECL_EXPORT
void **ritual_ZN18QThreadStorageData3setEPv(
    QThreadStorageData *self,
    void *p) {
  return self->set(p);
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(thread)

//  QThreadStorageData::QThreadStorageData(const QThreadStorageData &other)
extern "C" Q_DECL_EXPORT
QThreadStorageData *ritual_ZN18QThreadStorageDataC1ERKS_(
    const QThreadStorageData *other) {
  return new QThreadStorageData(*other);
}

//  reads the data member int QThreadStorageData::id
extern "C" Q_DECL_EXPORT
int ritual_get_18QThreadStorageData2id(QThreadStorageData *self) {
  return self->id;
}

//  writes the data member int QThreadStorageData::id
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadStorageData2id(
    QThreadStorageData *self,
    int value) {
  self->id = value;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)

//  the QMetaType of QThreadStorageData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QThreadStorageData() {
  return new QMetaType(QMetaType::fromType<QThreadStorageData>());
}

#endif  // QT_CONFIG(thread)
