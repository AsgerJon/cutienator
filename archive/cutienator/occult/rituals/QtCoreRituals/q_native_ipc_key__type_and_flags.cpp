//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtipccommon.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)
#include <QtCore/qtipccommon.h>

//  void QNativeIpcKey::TypeAndFlags::swap(TypeAndFlags &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QNativeIpcKey12TypeAndFlags4swapERS0_(
    QNativeIpcKey::TypeAndFlags *self,
    QNativeIpcKey::TypeAndFlags *other) {
  self->swap(*other);
}

//  bool operator==(const TypeAndFlags &lhs, const TypeAndFlags &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN13QNativeIpcKey12TypeAndFlagsES2_(
    const QNativeIpcKey::TypeAndFlags *lhs,
    const QNativeIpcKey::TypeAndFlags *rhs) {
  return operator==(*lhs, *rhs);
}

//  QNativeIpcKey::TypeAndFlags::TypeAndFlags()
extern "C" Q_DECL_EXPORT
QNativeIpcKey::TypeAndFlags *ritual_ZN13QNativeIpcKey12TypeAndFlagsC1Ev() {
  return new QNativeIpcKey::TypeAndFlags();
}

//  reads the data member Type QNativeIpcKey::TypeAndFlags::type
extern "C" Q_DECL_EXPORT
QNativeIpcKey::Type ritual_get_13QNativeIpcKey12TypeAndFlags4type(
    QNativeIpcKey::TypeAndFlags *self) {
  return self->type;
}

//  writes the data member Type QNativeIpcKey::TypeAndFlags::type
extern "C" Q_DECL_EXPORT
void ritual_set_13QNativeIpcKey12TypeAndFlags4type(
    QNativeIpcKey::TypeAndFlags *self,
    QNativeIpcKey::Type value) {
  self->type = value;
}

//  reads the data member quint16 QNativeIpcKey::TypeAndFlags::reserved1
extern "C" Q_DECL_EXPORT
quint16 ritual_get_13QNativeIpcKey12TypeAndFlags9reserved1(
    QNativeIpcKey::TypeAndFlags *self) {
  return self->reserved1;
}

//  writes the data member quint16 QNativeIpcKey::TypeAndFlags::reserved1
extern "C" Q_DECL_EXPORT
void ritual_set_13QNativeIpcKey12TypeAndFlags9reserved1(
    QNativeIpcKey::TypeAndFlags *self,
    quint16 value) {
  self->reserved1 = value;
}

//  reads the data member quint32 QNativeIpcKey::TypeAndFlags::reserved2
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13QNativeIpcKey12TypeAndFlags9reserved2(
    QNativeIpcKey::TypeAndFlags *self) {
  return self->reserved2;
}

//  writes the data member quint32 QNativeIpcKey::TypeAndFlags::reserved2
extern "C" Q_DECL_EXPORT
void ritual_set_13QNativeIpcKey12TypeAndFlags9reserved2(
    QNativeIpcKey::TypeAndFlags *self,
    quint32 value) {
  self->reserved2 = value;
}

#endif  // QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  QNativeIpcKey::TypeAndFlags::~TypeAndFlags()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QNativeIpcKey12TypeAndFlagsD1Ev(
    QNativeIpcKey::TypeAndFlags *self) {
  delete self;
}

#endif  // QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  the QMetaType of QNativeIpcKey::TypeAndFlags, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeIpcKey_TypeAndFlags() {
  return new QMetaType(QMetaType::fromType<QNativeIpcKey::TypeAndFlags>());
}

#endif  // QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)
