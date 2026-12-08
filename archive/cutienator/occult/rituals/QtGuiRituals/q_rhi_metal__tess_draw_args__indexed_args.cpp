//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiMetal::TessDrawArgs::IndexedArgs::~IndexedArgs()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiMetal12TessDrawArgs11IndexedArgsD1Ev(
    QRhiMetal::TessDrawArgs::IndexedArgs *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  QRhiMetal::TessDrawArgs::IndexedArgs::IndexedArgs()
extern "C" Q_DECL_EXPORT
QRhiMetal::TessDrawArgs::IndexedArgs *ritual_ZN9QRhiMetal12TessDrawArgs11IndexedArgsC1Ev() {
  return new QRhiMetal::TessDrawArgs::IndexedArgs();
}

//  QRhiMetal::TessDrawArgs::IndexedArgs::IndexedArgs(const
//      QRhiMetal::TessDrawArgs::IndexedArgs &other)
extern "C" Q_DECL_EXPORT
QRhiMetal::TessDrawArgs::IndexedArgs *ritual_ZN9QRhiMetal12TessDrawArgs11IndexedArgsC1ERKS1_(
    const QRhiMetal::TessDrawArgs::IndexedArgs *other) {
  return new QRhiMetal::TessDrawArgs::IndexedArgs(*other);
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::indexCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs11IndexedArgs10indexCount(
    QRhiMetal::TessDrawArgs::IndexedArgs *self) {
  return self->indexCount;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::indexCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs11IndexedArgs10indexCount(
    QRhiMetal::TessDrawArgs::IndexedArgs *self,
    quint32 value) {
  self->indexCount = value;
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::instanceCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs11IndexedArgs13instanceCount(
    QRhiMetal::TessDrawArgs::IndexedArgs *self) {
  return self->instanceCount;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs11IndexedArgs13instanceCount(
    QRhiMetal::TessDrawArgs::IndexedArgs *self,
    quint32 value) {
  self->instanceCount = value;
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::firstIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs11IndexedArgs10firstIndex(
    QRhiMetal::TessDrawArgs::IndexedArgs *self) {
  return self->firstIndex;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::firstIndex
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs11IndexedArgs10firstIndex(
    QRhiMetal::TessDrawArgs::IndexedArgs *self,
    quint32 value) {
  self->firstIndex = value;
}

//  reads the data member qint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::vertexOffset
extern "C" Q_DECL_EXPORT
qint32 ritual_get_9QRhiMetal12TessDrawArgs11IndexedArgs12vertexOffset(
    QRhiMetal::TessDrawArgs::IndexedArgs *self) {
  return self->vertexOffset;
}

//  writes the data member qint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::vertexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs11IndexedArgs12vertexOffset(
    QRhiMetal::TessDrawArgs::IndexedArgs *self,
    qint32 value) {
  self->vertexOffset = value;
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::firstInstance
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs11IndexedArgs13firstInstance(
    QRhiMetal::TessDrawArgs::IndexedArgs *self) {
  return self->firstInstance;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::IndexedArgs::firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs11IndexedArgs13firstInstance(
    QRhiMetal::TessDrawArgs::IndexedArgs *self,
    quint32 value) {
  self->firstInstance = value;
}

//  reads the data member void *
//      QRhiMetal::TessDrawArgs::IndexedArgs::indexBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_9QRhiMetal12TessDrawArgs11IndexedArgs11indexBuffer(
    QRhiMetal::TessDrawArgs::IndexedArgs *self) {
  return self->indexBuffer;
}

//  writes the data member void *
//      QRhiMetal::TessDrawArgs::IndexedArgs::indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs11IndexedArgs11indexBuffer(
    QRhiMetal::TessDrawArgs::IndexedArgs *self,
    void *value) {
  self->indexBuffer = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QRhiMetal::TessDrawArgs::IndexedArgs, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiMetal_TessDrawArgs_IndexedArgs() {
  return new QMetaType(QMetaType::fromType<QRhiMetal::TessDrawArgs::IndexedArgs>());
}

#endif  // QT_CONFIG(metal)
