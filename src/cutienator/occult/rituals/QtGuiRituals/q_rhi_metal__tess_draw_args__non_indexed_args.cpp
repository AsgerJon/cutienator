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

//  QRhiMetal::TessDrawArgs::NonIndexedArgs::~NonIndexedArgs()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiMetal12TessDrawArgs14NonIndexedArgsD1Ev(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  QRhiMetal::TessDrawArgs::NonIndexedArgs::NonIndexedArgs()
extern "C" Q_DECL_EXPORT
QRhiMetal::TessDrawArgs::NonIndexedArgs *ritual_ZN9QRhiMetal12TessDrawArgs14NonIndexedArgsC1Ev() {
  return new QRhiMetal::TessDrawArgs::NonIndexedArgs();
}

//  QRhiMetal::TessDrawArgs::NonIndexedArgs::NonIndexedArgs(const
//      QRhiMetal::TessDrawArgs::NonIndexedArgs &other)
extern "C" Q_DECL_EXPORT
QRhiMetal::TessDrawArgs::NonIndexedArgs *ritual_ZN9QRhiMetal12TessDrawArgs14NonIndexedArgsC1ERKS1_(
    const QRhiMetal::TessDrawArgs::NonIndexedArgs *other) {
  return new QRhiMetal::TessDrawArgs::NonIndexedArgs(*other);
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::vertexCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs14NonIndexedArgs11vertexCount(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self) {
  return self->vertexCount;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs14NonIndexedArgs11vertexCount(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self,
    quint32 value) {
  self->vertexCount = value;
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::instanceCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs14NonIndexedArgs13instanceCount(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self) {
  return self->instanceCount;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs14NonIndexedArgs13instanceCount(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self,
    quint32 value) {
  self->instanceCount = value;
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::firstVertex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs14NonIndexedArgs11firstVertex(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self) {
  return self->firstVertex;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::firstVertex
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs14NonIndexedArgs11firstVertex(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self,
    quint32 value) {
  self->firstVertex = value;
}

//  reads the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::firstInstance
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiMetal12TessDrawArgs14NonIndexedArgs13firstInstance(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self) {
  return self->firstInstance;
}

//  writes the data member quint32
//      QRhiMetal::TessDrawArgs::NonIndexedArgs::firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs14NonIndexedArgs13firstInstance(
    QRhiMetal::TessDrawArgs::NonIndexedArgs *self,
    quint32 value) {
  self->firstInstance = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QRhiMetal::TessDrawArgs::NonIndexedArgs, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiMetal_TessDrawArgs_NonIndexedArgs() {
  return new QMetaType(QMetaType::fromType<QRhiMetal::TessDrawArgs::NonIndexedArgs>());
}

#endif  // QT_CONFIG(metal)
