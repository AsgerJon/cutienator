//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmemory_resource_tlsf_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmemory_resource_tlsf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QTlsfMemoryResource::QTlsfMemoryResource(std::size_t
//      preallocatedBytes, pmr::memory_resource *upstream)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QTlsfMemoryResource *ritual_ZN19QtMultimediaPrivate19QTlsfMemoryResourceC1EmPNSt3pmr15memory_resourceE(
    std::size_t preallocatedBytes,
    QtMultimediaPrivate::pmr::memory_resource *upstream) {
  return new QtMultimediaPrivate::QTlsfMemoryResource(
      preallocatedBytes,
      upstream);
}

//  QtMultimediaPrivate::QTlsfMemoryResource::~QTlsfMemoryResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate19QTlsfMemoryResourceD1Ev(
    QtMultimediaPrivate::QTlsfMemoryResource *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QtPrivate::tlsf_t
//      QtMultimediaPrivate::QTlsfMemoryResource::m_tlsf
extern "C" Q_DECL_EXPORT
QtPrivate::tlsf_t ritual_get_19QtMultimediaPrivate19QTlsfMemoryResource6m_tlsf(
    QtMultimediaPrivate::QTlsfMemoryResource *self) {
  return self->m_tlsf;
}

//  writes the data member QtPrivate::tlsf_t
//      QtMultimediaPrivate::QTlsfMemoryResource::m_tlsf
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate19QTlsfMemoryResource6m_tlsf(
    QtMultimediaPrivate::QTlsfMemoryResource *self,
    QtPrivate::tlsf_t value) {
  self->m_tlsf = value;
}

//  reads the data member const size_t
//      QtMultimediaPrivate::QTlsfMemoryResource::m_allocationSize
extern "C" Q_DECL_EXPORT
size_t ritual_get_19QtMultimediaPrivate19QTlsfMemoryResource16m_allocationSize(
    QtMultimediaPrivate::QTlsfMemoryResource *self) {
  return self->m_allocationSize;
}

//  reads the data member std::byte *
//      QtMultimediaPrivate::QTlsfMemoryResource::m_buffer
extern "C" Q_DECL_EXPORT
std::byte *ritual_get_19QtMultimediaPrivate19QTlsfMemoryResource8m_buffer(
    QtMultimediaPrivate::QTlsfMemoryResource *self) {
  return self->m_buffer;
}

//  writes the data member std::byte *
//      QtMultimediaPrivate::QTlsfMemoryResource::m_buffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate19QTlsfMemoryResource8m_buffer(
    QtMultimediaPrivate::QTlsfMemoryResource *self,
    std::byte *value) {
  self->m_buffer = value;
}

//  reads the data member pmr::memory_resource *
//      QtMultimediaPrivate::QTlsfMemoryResource::m_upstream
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::pmr::memory_resource *ritual_get_19QtMultimediaPrivate19QTlsfMemoryResource10m_upstream(
    QtMultimediaPrivate::QTlsfMemoryResource *self) {
  return self->m_upstream;
}

//  writes the data member pmr::memory_resource *
//      QtMultimediaPrivate::QTlsfMemoryResource::m_upstream
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate19QTlsfMemoryResource10m_upstream(
    QtMultimediaPrivate::QTlsfMemoryResource *self,
    QtMultimediaPrivate::pmr::memory_resource *value) {
  self->m_upstream = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMultimediaPrivate::QTlsfMemoryResource, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_QTlsfMemoryResource() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::QTlsfMemoryResource>());
}
