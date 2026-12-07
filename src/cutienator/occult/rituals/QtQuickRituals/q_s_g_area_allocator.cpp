//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgareaallocator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgareaallocator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qpoint.h>

//  QSGAreaAllocator::QSGAreaAllocator(const QSize &size)
extern "C" Q_DECL_EXPORT
QSGAreaAllocator *ritual_ZN16QSGAreaAllocatorC1ERK5QSize(const QSize *size) {
  return new QSGAreaAllocator(*size);
}

//  QSGAreaAllocator::~QSGAreaAllocator()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGAreaAllocatorD1Ev(QSGAreaAllocator *self) {
  delete self;
}

//  QRect QSGAreaAllocator::allocate(const QSize &size)
extern "C" Q_DECL_EXPORT
QRect *ritual_ZN16QSGAreaAllocator8allocateERK5QSize(
    QSGAreaAllocator *self,
    const QSize *size) {
  return new QRect(self->allocate(*size));
}

//  bool QSGAreaAllocator::deallocate(const QRect &rect)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QSGAreaAllocator10deallocateERK5QRect(
    QSGAreaAllocator *self,
    const QRect *rect) {
  return self->deallocate(*rect);
}

//  bool QSGAreaAllocator::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSGAreaAllocator7isEmptyEv(const QSGAreaAllocator *self) {
  return self->isEmpty();
}

//  QSize QSGAreaAllocator::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK16QSGAreaAllocator4sizeEv(const QSGAreaAllocator *self) {
  return new QSize(self->size());
}

//  QByteArray QSGAreaAllocator::serialize()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN16QSGAreaAllocator9serializeEv(QSGAreaAllocator *self) {
  return new QByteArray(self->serialize());
}

//  const char *QSGAreaAllocator::deserialize(const char *data, int size)
extern "C" Q_DECL_EXPORT
const char *ritual_ZN16QSGAreaAllocator11deserializeEPKci(
    QSGAreaAllocator *self,
    const char *data,
    int size) {
  return self->deserialize(data, size);
}

//  bool QSGAreaAllocator::allocateInNode(const QSize &size, QPoint &result,
//      const QRect &currentRect, QSGAreaAllocatorNode *node)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QSGAreaAllocator14allocateInNodeERK5QSizeR6QPointRK5QRectP20QSGAreaAllocatorNode(
    QSGAreaAllocator *self,
    const QSize *size,
    QPoint *result,
    const QRect *currentRect,
    QSGAreaAllocatorNode *node) {
  return self->allocateInNode(*size, *result, *currentRect, node);
}

//  bool QSGAreaAllocator::deallocateInNode(const QPoint &pos,
//      QSGAreaAllocatorNode *node)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QSGAreaAllocator16deallocateInNodeERK6QPointP20QSGAreaAllocatorNode(
    QSGAreaAllocator *self,
    const QPoint *pos,
    QSGAreaAllocatorNode *node) {
  return self->deallocateInNode(*pos, node);
}

//  void QSGAreaAllocator::mergeNodeWithNeighbors(QSGAreaAllocatorNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGAreaAllocator22mergeNodeWithNeighborsEP20QSGAreaAllocatorNode(
    QSGAreaAllocator *self,
    QSGAreaAllocatorNode *node) {
  self->mergeNodeWithNeighbors(node);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGAreaAllocator::QSGAreaAllocator(const QSGAreaAllocator &other)
extern "C" Q_DECL_EXPORT
QSGAreaAllocator *ritual_ZN16QSGAreaAllocatorC1ERKS_(
    const QSGAreaAllocator *other) {
  return new QSGAreaAllocator(*other);
}

//  reads the data member QSGAreaAllocatorNode * QSGAreaAllocator::m_root
extern "C" Q_DECL_EXPORT
QSGAreaAllocatorNode *ritual_get_16QSGAreaAllocator6m_root(
    QSGAreaAllocator *self) {
  return self->m_root;
}

//  writes the data member QSGAreaAllocatorNode * QSGAreaAllocator::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGAreaAllocator6m_root(
    QSGAreaAllocator *self,
    QSGAreaAllocatorNode *value) {
  self->m_root = value;
}

//  reads the data member QSize QSGAreaAllocator::m_size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_16QSGAreaAllocator6m_size(QSGAreaAllocator *self) {
  return &self->m_size;
}

//  writes the data member QSize QSGAreaAllocator::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGAreaAllocator6m_size(
    QSGAreaAllocator *self,
    const QSize *value) {
  self->m_size = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGAreaAllocator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGAreaAllocator() {
  return new QMetaType(QMetaType::fromType<QSGAreaAllocator>());
}
