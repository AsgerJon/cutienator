//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4profiling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Profiling::MemoryAllocationProperties::~MemoryAllocationProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49Profiling26MemoryAllocationPropertiesD1Ev(
    QV4::Profiling::MemoryAllocationProperties *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))
#include <QtCore/qlist.h>

//  QV4::Profiling::MemoryAllocationProperties::MemoryAllocationProperties()
extern "C" Q_DECL_EXPORT
QV4::Profiling::MemoryAllocationProperties *ritual_ZN3QV49Profiling26MemoryAllocationPropertiesC1Ev() {
  return new QV4::Profiling::MemoryAllocationProperties();
}

//  QV4::Profiling::MemoryAllocationProperties::MemoryAllocationProperties(co
//      nst QV4::Profiling::MemoryAllocationProperties &other)
extern "C" Q_DECL_EXPORT
QV4::Profiling::MemoryAllocationProperties *ritual_ZN3QV49Profiling26MemoryAllocationPropertiesC1ERKS1_(
    const QV4::Profiling::MemoryAllocationProperties *other) {
  return new QV4::Profiling::MemoryAllocationProperties(*other);
}

//  reads the data member qint64
//      QV4::Profiling::MemoryAllocationProperties::timestamp
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV49Profiling26MemoryAllocationProperties9timestamp(
    QV4::Profiling::MemoryAllocationProperties *self) {
  return self->timestamp;
}

//  writes the data member qint64
//      QV4::Profiling::MemoryAllocationProperties::timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling26MemoryAllocationProperties9timestamp(
    QV4::Profiling::MemoryAllocationProperties *self,
    qint64 value) {
  self->timestamp = value;
}

//  reads the data member qint64
//      QV4::Profiling::MemoryAllocationProperties::size
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV49Profiling26MemoryAllocationProperties4size(
    QV4::Profiling::MemoryAllocationProperties *self) {
  return self->size;
}

//  writes the data member qint64
//      QV4::Profiling::MemoryAllocationProperties::size
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling26MemoryAllocationProperties4size(
    QV4::Profiling::MemoryAllocationProperties *self,
    qint64 value) {
  self->size = value;
}

//  reads the data member MemoryType
//      QV4::Profiling::MemoryAllocationProperties::type
extern "C" Q_DECL_EXPORT
QV4::Profiling::MemoryType ritual_get_3QV49Profiling26MemoryAllocationProperties4type(
    QV4::Profiling::MemoryAllocationProperties *self) {
  return self->type;
}

//  writes the data member MemoryType
//      QV4::Profiling::MemoryAllocationProperties::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling26MemoryAllocationProperties4type(
    QV4::Profiling::MemoryAllocationProperties *self,
    QV4::Profiling::MemoryType value) {
  self->type = value;
}

//  QList<QV4::Profiling::MemoryAllocationProperties>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Profiling::MemoryAllocationProperties> *ritual_list_make_QV4__Profiling__MemoryAllocationProperties() {
  return new QList<QV4::Profiling::MemoryAllocationProperties>();
}

//  void QList<QV4::Profiling::MemoryAllocationProperties>::append(const
//      QV4::Profiling::MemoryAllocationProperties &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Profiling__MemoryAllocationProperties(
    QList<QV4::Profiling::MemoryAllocationProperties> *self,
    const QV4::Profiling::MemoryAllocationProperties *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Profiling::MemoryAllocationProperties>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Profiling__MemoryAllocationProperties(
    const QList<QV4::Profiling::MemoryAllocationProperties> *self) {
  return self->size();
}

//  const QV4::Profiling::MemoryAllocationProperties
//      &QList<QV4::Profiling::MemoryAllocationProperties>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QV4::Profiling::MemoryAllocationProperties *ritual_list_at_QV4__Profiling__MemoryAllocationProperties(
    const QList<QV4::Profiling::MemoryAllocationProperties> *self,
    long long index) {
  return new QV4::Profiling::MemoryAllocationProperties(self->at(index));
}

//  QList<QV4::Profiling::MemoryAllocationProperties>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Profiling__MemoryAllocationProperties(
    QList<QV4::Profiling::MemoryAllocationProperties> *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QV4::Profiling::MemoryAllocationProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Profiling_MemoryAllocationProperties() {
  return new QMetaType(QMetaType::fromType<QV4::Profiling::MemoryAllocationProperties>());
}

//  the QMetaType of QList<QV4::Profiling::MemoryAllocationProperties>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Profiling__MemoryAllocationProperties() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Profiling::MemoryAllocationProperties>>());
}

//  the QMetaSequence of QList<QV4::Profiling::MemoryAllocationProperties>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Profiling__MemoryAllocationProperties() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Profiling::MemoryAllocationProperties>>());
}

#endif  // !(!QT_CONFIG(qml_debug))
