//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry(const QByteArray
//      &nm, QSSGRenderComponentType type, quint32 numComponents, quint32
//      firstItemOffset)
extern "C" Q_DECL_EXPORT
QSSGRenderVertexBufferEntry *ritual_ZN27QSSGRenderVertexBufferEntryC1ERK10QByteArray23QSSGRenderComponentTypejj(
    const QByteArray *nm,
    QSSGRenderComponentType type,
    quint32 numComponents,
    quint32 firstItemOffset) {
  return new QSSGRenderVertexBufferEntry(
      *nm,
      type,
      numComponents,
      firstItemOffset);
}

//  QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry()
extern "C" Q_DECL_EXPORT
QSSGRenderVertexBufferEntry *ritual_ZN27QSSGRenderVertexBufferEntryC1Ev() {
  return new QSSGRenderVertexBufferEntry();
}

//  QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry(const
//      QSSGRenderVertexBufferEntry &inOther)
extern "C" Q_DECL_EXPORT
QSSGRenderVertexBufferEntry *ritual_ZN27QSSGRenderVertexBufferEntryC1ERKS_(
    const QSSGRenderVertexBufferEntry *inOther) {
  return new QSSGRenderVertexBufferEntry(*inOther);
}

//  QSSGRenderVertexBufferEntry &QSSGRenderVertexBufferEntry::operator=(const
//      QSSGRenderVertexBufferEntry &inOther)
extern "C" Q_DECL_EXPORT
QSSGRenderVertexBufferEntry *ritual_ZN27QSSGRenderVertexBufferEntryaSERKS_(
    QSSGRenderVertexBufferEntry *self,
    const QSSGRenderVertexBufferEntry *inOther) {
  return &(self->operator=(*inOther));
}

//  QSSGRenderVertexBufferEntry::~QSSGRenderVertexBufferEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSSGRenderVertexBufferEntryD1Ev(
    QSSGRenderVertexBufferEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGRenderVertexBufferEntry::m_name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_27QSSGRenderVertexBufferEntry6m_name(
    QSSGRenderVertexBufferEntry *self) {
  return &self->m_name;
}

//  writes the data member QByteArray QSSGRenderVertexBufferEntry::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGRenderVertexBufferEntry6m_name(
    QSSGRenderVertexBufferEntry *self,
    const QByteArray *value) {
  self->m_name = *value;
}

//  reads the data member QSSGRenderComponentType
//      QSSGRenderVertexBufferEntry::m_componentType
extern "C" Q_DECL_EXPORT
QSSGRenderComponentType ritual_get_27QSSGRenderVertexBufferEntry15m_componentType(
    QSSGRenderVertexBufferEntry *self) {
  return self->m_componentType;
}

//  writes the data member QSSGRenderComponentType
//      QSSGRenderVertexBufferEntry::m_componentType
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGRenderVertexBufferEntry15m_componentType(
    QSSGRenderVertexBufferEntry *self,
    QSSGRenderComponentType value) {
  self->m_componentType = value;
}

//  reads the data member quint32
//      QSSGRenderVertexBufferEntry::m_numComponents
extern "C" Q_DECL_EXPORT
quint32 ritual_get_27QSSGRenderVertexBufferEntry15m_numComponents(
    QSSGRenderVertexBufferEntry *self) {
  return self->m_numComponents;
}

//  writes the data member quint32
//      QSSGRenderVertexBufferEntry::m_numComponents
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGRenderVertexBufferEntry15m_numComponents(
    QSSGRenderVertexBufferEntry *self,
    quint32 value) {
  self->m_numComponents = value;
}

//  reads the data member quint32
//      QSSGRenderVertexBufferEntry::m_firstItemOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_27QSSGRenderVertexBufferEntry17m_firstItemOffset(
    QSSGRenderVertexBufferEntry *self) {
  return self->m_firstItemOffset;
}

//  writes the data member quint32
//      QSSGRenderVertexBufferEntry::m_firstItemOffset
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGRenderVertexBufferEntry17m_firstItemOffset(
    QSSGRenderVertexBufferEntry *self,
    quint32 value) {
  self->m_firstItemOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderVertexBufferEntry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderVertexBufferEntry() {
  return new QMetaType(QMetaType::fromType<QSSGRenderVertexBufferEntry>());
}
