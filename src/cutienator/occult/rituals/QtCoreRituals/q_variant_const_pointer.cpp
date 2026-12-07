//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvariant.h, Qt 6.12.0. Edited by hand on 2026-11-27: the ritual of
//  the destructor the compiler writes for the class, which its cute class
//  calls to remove what Python holds, and which the generator no longer
//  writes for it. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#if QT_DEPRECATED_SINCE(6, 15)
#include <QtCore/qvariant.h>

//  QVariantConstPointer::QVariantConstPointer(QVariant variant)
extern "C" Q_DECL_EXPORT
QVariantConstPointer *ritual_ZN20QVariantConstPointerC1E8QVariant(
    const QVariant *variant) {
  return new QVariantConstPointer(*variant);
}

//  QVariant QVariantConstPointer::operator*() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QVariantConstPointerdeEv(
    const QVariantConstPointer *self) {
  return new QVariant(self->operator*());
}

//  const QVariant *QVariantConstPointer::operator->() const
extern "C" Q_DECL_EXPORT
const QVariant *ritual_ZNK20QVariantConstPointerptEv(
    const QVariantConstPointer *self) {
  return self->operator->();
}

//  QVariantConstPointer::~QVariantConstPointer()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVariantConstPointerD1Ev(QVariantConstPointer *self) {
  delete self;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_DEPRECATED_SINCE(6, 15)

//  reads the data member QVariant QVariantConstPointer::m_variant
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_20QVariantConstPointer9m_variant(
    QVariantConstPointer *self) {
  return &self->m_variant;
}

//  writes the data member QVariant QVariantConstPointer::m_variant
extern "C" Q_DECL_EXPORT
void ritual_set_20QVariantConstPointer9m_variant(
    QVariantConstPointer *self,
    const QVariant *value) {
  self->m_variant = *value;
}

#endif  // QT_DEPRECATED_SINCE(6, 15)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 15)

//  the QMetaType of QVariantConstPointer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVariantConstPointer() {
  return new QMetaType(QMetaType::fromType<QVariantConstPointer>());
}

#endif  // QT_DEPRECATED_SINCE(6, 15)
